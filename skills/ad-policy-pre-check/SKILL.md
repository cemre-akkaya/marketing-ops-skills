---
name: ad-policy-pre-check
description: Use before any ad, hook, social caption, comment reply, marketplace listing, or email goes live, or when asked "is this allowed", "claims check", "policy check", or "pre-check". Screens copy against platform personal-attributes rules, regional regulatory rulepacks, and brand house rules, returning PASS / FIX / STOP per line with concrete rewrites. Read-only; never publishes or edits anything.
---

# Ad Policy Pre-Check

Run this gate before any customer-facing copy ships — and re-run after every edit. **A `FIX` is not fixed until the rewritten line passes a fresh check.**

## 1. Load rules & brand layer
- Read `.claude/brand/BRAND_PROFILE.md` (Section 4 Claims rules, Section 7 Banned) and `brand-layer/never.md`.
- Load the YAML rulepack for the target markets (see `marketing_ops_tools/rules.example.yaml`).

## 2. Run the automated pre-check
```bash
ad-policy-check --rules path/to/rules.yaml --markets US,UK --file draft.txt
```
Or check inline:
```bash
ad-policy-check --rules path/to/rules.yaml --markets US --line "Clinically proven to cure brain fog in 7 days"
```

## 3. Interpret verdicts
- **`PASS`**: Clear on automated rules. Still confirm visual/pack claims if an image is attached.
- **`FIX`**: Rewrite the flagged phrase using the rule's guidance, then **re-run the tool** on the new line.
- **`STOP`**: Hard regulatory or platform violation (disease claim, personal-attribute targeting, banned phrase, missing permit). Do not ship; escalate to the designated claims owner.
- **`NOT RUN`**: If a check could not execute (missing rulepack or unverified SKU), print `NOT RUN` explicitly — never report a pretend `PASS`.

## 4. Email two-gate rule
For email campaigns, run `ad-policy-pre-check` twice: once at `copy_check` (subject, preheader, body, product blocks) and again at `final_draft` (including button URLs and footer disclaimers).
