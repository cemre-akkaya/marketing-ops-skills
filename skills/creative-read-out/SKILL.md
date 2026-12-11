---
name: creative-read-out
description: Weekly creative performance read-out ("creative read-out", "Friday creative report", "which ads won this week", "diagnose creative performance"). Separates winners, losers, and "re-route to landing page" verdicts using conversion-count gates rather than premature spend gates. Read-only; proposes at most 5 decisions.
---

# Weekly Creative Read-Out

Delivers a disciplined weekly verdict on paid creative without killing good ads prematurely or
blaming ads for broken landing pages.

## 1. Gates before calling a verdict
Load `.claude/brand/BRAND_PROFILE.md` (Section 9 Measurement):
- **Minimum conversion gate:** do not call a statistical winner/loser before an ad clears your brand's minimum conversion or click-power threshold. Below the gate, label `HOLD — insufficient signal`.
- **Source of truth:** anchor money verdicts to store/order attribution, not platform-claimed ROAS alone.

## 2. Four verdicts (never just "good / bad")
1. **SCALE:** beats 14-day baseline on CPA/MER with sufficient volume; eligible for budget or fresh format variants (`ad-variants`).
2. **HOLD:** still inside learning window or below conversion gate.
3. **RE-ROUTE (page problem, not ad problem):** strong thumb-stop / CTR and qualified click cost, but weak landing-page conversion rate. **Never kill a working ad for a page problem** — route the fix to CRO/storefront.
4. **KILL / REFRESH:** clear failure past the conversion gate, or previously winning ad showing fatigue (hand to `fatigue-and-refresh`).

## 3. Output
Answer first (3 bullets), verdict table by concept, and at most **5 ranked decisions** with weekly spend at stake.
