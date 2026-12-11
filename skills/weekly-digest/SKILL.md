---
name: weekly-digest
description: Cross-channel Monday executive digest ("weekly digest", "Monday doc", "this week across marketing"). Rolls up store-level revenue scoreboard, channel sections (paid, social, email, CRO), and a single ranked decision table capped at 7 decisions for the lead from the shared decision log. Read-only.
---

# Weekly Cross-Channel Digest

Replaces four separate Monday morning reports with **one scannable executive document** where
every channel follows the same answer-first contract and human attention is capped.

## 1. Inputs
- Store-level weekly scoreboard (actual revenue, orders, new vs returning, blended MER/CAC vs plan).
- Shared append-only decision log (`decisions.csv` or engine DB): pull only open items assigned to the executive lead (`expires_on >= today`), sorted by `stake_usd` descending.
- Channel sections (`weekly/<YYYY-Www>/<channel>.md`): paid creative, social, email, CRO. If a channel section does not exist yet, print `"Not built yet"` rather than inventing bullets.

## 2. Hard caps (non-negotiable)
- **Answer first:** 3-line executive summary at the very top (what moved, what broke, what needs a decision).
- **Maximum 7 decisions** for the lead across *all* channels combined, ranked by weekly dollars at stake. Lower-stakes items stay with channel owners.
- **No decision tables inside channel sections:** all decisions route through the single ranked table at the top so nothing gets buried on page 4.
- **Honest status:** any metric or check that failed to refresh prints `STALE` or `NOT RUN` with timestamp.

## 3. Output
Write `weekly/<YYYY-Www>/digest.md` and surface a 10-line pointer summary with numbered items ready for quick approval (`pick 1 3 5`).
