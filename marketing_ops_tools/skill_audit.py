#!/usr/bin/env python3
"""skill-audit: catalogue Claude Code skills, check frontmatter, detect name collisions, and run brand-leak scans.

Built to enforce two practical hygiene rules on any skill library:
1. Near-identical skill names (e.g. `ad-creative` vs `ads-creative`) cause wrong skill loads.
2. Public/general skills must pass a hard brand-leak scan so private brand terms never slip in.
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml


def parse_frontmatter(path: Path) -> tuple[dict[str, Any], str]:
    text = path.read_text(errors="replace")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, flags=re.DOTALL)
    if not m:
        return {}, text
    meta = yaml.safe_load(m.group(1)) or {}
    return meta, m.group(2)


def audit_skills(
    skills_dir: Path,
    *,
    banned_terms: list[str] | None = None,
    similarity_threshold: float = 0.80,
) -> dict[str, Any]:
    skills: list[dict[str, Any]] = []
    errors: list[str] = []
    leaks: list[dict[str, str]] = []
    banned = [t for t in (banned_terms or []) if t.strip()]

    for skill_md in sorted(skills_dir.rglob("SKILL.md")):
        meta, body = parse_frontmatter(skill_md)
        name = str(meta.get("name") or "")
        desc = str(meta.get("description") or "")
        rel = str(skill_md.relative_to(skills_dir))
        if not name:
            errors.append(f"{rel}: missing frontmatter 'name'")
        if not desc:
            errors.append(f"{rel}: missing frontmatter 'description'")
        words = len(body.split())
        skills.append({"name": name or skill_md.parent.name, "path": rel, "words": words, "description": desc})

        full_text = skill_md.read_text(errors="replace")
        for term in banned:
            if re.search(re.escape(term), full_text, flags=re.IGNORECASE):
                leaks.append({"path": rel, "term": term})

    collisions: list[dict[str, Any]] = []
    names = [s["name"] for s in skills]
    for i, a in enumerate(names):
        for b in names[i + 1 :]:
            ratio = difflib.SequenceMatcher(None, a, b).ratio()
            if ratio >= similarity_threshold:
                collisions.append({"a": a, "b": b, "similarity": round(ratio, 2)})

    return {
        "count": len(skills),
        "skills": skills,
        "errors": errors,
        "collisions": collisions,
        "leaks": leaks,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Audit a SKILL.md directory for frontmatter, collisions, and brand leaks.")
    ap.add_argument("skills_dir", help="Path to skills directory")
    ap.add_argument("--deny", action="append", default=[], help="Brand or secret term that must not appear (repeatable)")
    ap.add_argument("--threshold", type=float, default=0.80, help="Name collision similarity threshold")
    ap.add_argument("--json", action="store_true", dest="as_json")
    args = ap.parse_args(argv)

    report = audit_skills(Path(args.skills_dir), banned_terms=args.deny, similarity_threshold=args.threshold)
    if args.as_json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Audited {report['count']} skills: {len(report['errors'])} errors, {len(report['collisions'])} collisions, {len(report['leaks'])} leaks")
        for err in report["errors"]:
            print("  ERROR:     " + err)
        for col in report["collisions"]:
            print(f"  COLLISION: {col['a']} <-> {col['b']} (similarity {col['similarity']})")
        for leak in report["leaks"]:
            print(f"  LEAK:      {leak['path']} matched '{leak['term']}'")
    return 1 if (report["errors"] or report["leaks"]) else 0


if __name__ == "__main__":
    sys.exit(main())
