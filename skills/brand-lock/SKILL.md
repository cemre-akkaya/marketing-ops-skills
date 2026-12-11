---
name: brand-lock
description: Locks any visual deliverable (ad, banner, social post, carousel, mood board, key visual, slide, HTML page, or image prompt) to the approved brand guidelines. Use whenever creating or reviewing visual assets for color, typography, layout, photography direction, or brand consistency.
---

# Brand Lock

Enforces visual consistency against your brand's source-of-truth documents before anything leaves
draft.

## 1. Source-of-truth precedence
1. Approved channel visual guidelines (Ad/Banner Guidelines, Social Guidelines).
2. Brand Book (voice, tagline, positioning) in `.claude/brand/BRAND_PROFILE.md`.
3. Universal guardrails (`brand-layer/never.md`) + brand overlay (`overlay.md`).

If this skill and your brand guidelines disagree, the guidelines win.

## 2. Checks per visual asset
- **Color world:** background, surface, accent, and text tokens match approved hex values (no improvised gradients or off-palette tints).
- **Typography:** approved font family, weight hierarchy, minimum mobile legibility (>= 40px on 1080px-wide 9:16 frames), clean line rags.
- **Photography & product fidelity:** lighting direction, grade, real product label intact (never AI-regenerated text on packaging).
- **Distinctive brand assets:** can someone identify the brand in 1 second with the logo covered?
- **Safe zones:** `9:16` assets keep text, prices, and logos out of the top 14% and bottom 35% platform UI overlays.

## 3. Verdict
Return `PASS` or `FIX` with exact token/layout corrections, then hand off to `art-director-review`.
