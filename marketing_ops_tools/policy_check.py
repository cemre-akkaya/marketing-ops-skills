#!/usr/bin/env python3
"""ad-policy-check: YAML-driven PASS / FIX / STOP copy pre-checker.

Read-only and local. Evaluates ad copy, captions, or email lines against configurable
platform, regulatory, and brand house rules, returning per-line verdicts and rewrites.
A FIX is never cleared until the rewritten line is re-run through the checker.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import yaml

SEVERITY_ORDER = {"PASS": 0, "FIX": 1, "STOP": 2}
DEFAULT_RULES = Path(__file__).resolve().parent / "rules.example.yaml"


@dataclass
class Finding:
    rule: str
    verdict: str
    cite: str
    reason: str
    match: str
    rewrite: str


def load_rules(path: Path | str | None = None) -> list[dict[str, Any]]:
    rule_path = Path(path) if path else DEFAULT_RULES
    raw = yaml.safe_load(rule_path.read_text()) or {}
    return raw.get("rules") or []


def _worst(verdicts: list[str]) -> str:
    return max(verdicts, key=lambda v: SEVERITY_ORDER.get(v, 0), default="PASS")


def check_lines(
    lines: list[str | dict[str, Any]],
    *,
    markets: list[str] | tuple[str, ...] = ("US",),
    channel: str = "ad",
    rules_path: Path | str | None = None,
    gate: str | None = None,
) -> dict[str, Any]:
    """Screen a list of copy lines (or {'field', 'text'} dicts) against a YAML rulepack."""
    if channel != "email" and gate:
        raise ValueError("gate is only valid when channel='email'")
    market_set = {m.upper() for m in markets}
    rules = load_rules(rules_path)
    active_rules = [
        r
        for r in rules
        if (not r.get("markets") or "*" in r["markets"] or bool(market_set & set(r["markets"])))
        and (not r.get("channels") or "*" in r["channels"] or channel in r["channels"])
    ]

    line_results: list[dict[str, Any]] = []
    for item in lines:
        if isinstance(item, dict):
            field = str(item.get("field", "body"))
            text = str(item.get("text", ""))
        else:
            field = "body"
            text = str(item)
        findings: list[Finding] = []
        for rule in active_rules:
            for pattern in rule.get("patterns") or []:
                m = re.search(pattern, text, flags=re.IGNORECASE)
                if m:
                    findings.append(
                        Finding(
                            rule=rule["id"],
                            verdict=rule["verdict"].upper(),
                            cite=rule.get("cite", "house-rule"),
                            reason=rule.get("reason", ""),
                            match=m.group(0),
                            rewrite=rule.get("rewrite", ""),
                        )
                    )
                    break
        verdict = _worst([f.verdict for f in findings])
        line_results.append(
            {
                "field": field,
                "text": text,
                "verdict": verdict,
                "findings": [asdict(f) for f in findings],
            }
        )

    overall = _worst([r["verdict"] for r in line_results])
    out: dict[str, Any] = {
        "verdict": overall,
        "channel": channel,
        "markets": sorted(market_set),
        "lines": line_results,
    }
    if channel == "email":
        out["gate"] = gate or "copy_check"
        out["note"] = "A FIX is not fixed until re-run at both copy_check and final_draft."
    return out


def check_line(text: str, **kwargs: Any) -> dict[str, Any]:
    res = check_lines([text], **kwargs)
    return res["lines"][0]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Screen ad/marketing copy against a YAML policy rulepack.")
    ap.add_argument("--rules", default=str(DEFAULT_RULES), help="Path to YAML rulepack")
    ap.add_argument("--markets", default="US", help="Comma-separated market codes (e.g. US,UK,AE)")
    ap.add_argument("--channel", default="ad", choices=["ad", "email", "social_caption", "listing"])
    ap.add_argument("--gate", choices=["copy_check", "final_draft"])
    ap.add_argument("--line", action="append", default=[], help="Copy line to check (repeatable)")
    ap.add_argument("--file", help="Text file with one copy line per line")
    ap.add_argument("--json", action="store_true", dest="as_json")
    args = ap.parse_args(argv)

    lines: list[str] = list(args.line)
    if args.file:
        lines.extend(
            ln.strip() for ln in Path(args.file).read_text().splitlines() if ln.strip()
        )
    if not lines:
        ap.error("Provide at least one --line or --file")

    res = check_lines(
        lines,
        markets=[m.strip() for m in args.markets.split(",") if m.strip()],
        channel=args.channel,
        rules_path=args.rules,
        gate=args.gate,
    )
    if args.as_json:
        print(json.dumps(res, indent=2))
    else:
        print(f"OVERALL VERDICT: {res['verdict']} (channel={res['channel']}, markets={','.join(res['markets'])})")
        for idx, lr in enumerate(res["lines"], 1):
            print(f"  {idx}. [{lr['verdict']}] {lr['text']}")
            for f in lr["findings"]:
                print(f"       -> {f['rule']} ({f['cite']}): matched '{f['match']}' — {f['reason']}")
                if f["rewrite"]:
                    print(f"          rewrite: {f['rewrite']}")
    return 1 if res["verdict"] == "STOP" else 0


if __name__ == "__main__":
    sys.exit(main())
