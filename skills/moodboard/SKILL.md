---
name: moodboard
description: Builds a creative-director mood board for a campaign or shoot (brief, 3-5 intent words, 20-30 raw references cut to 8-12 with clear heroes, texture/color chips, typography specimen, and explicit Do/Don't rules) as a self-contained HTML board, then QA'd via art-director-review. Triggers on "make a mood board", "moodboard", "art direction for shoot", "visual direction", "look and feel".
---

# Art-Direction Mood Board

Builds a real creative-director mood board rather than a collage of generic stock photos.

## 1. Lock the brief first
- Read `.claude/brand/BRAND_PROFILE.md` and `brand-lock`.
- Define **1 campaign objective**, **3-5 concrete intent words** (avoid hollow words like "modern", "clean", "elevated"), and **3 explicit anti-references** (what this campaign must *not* look like).

## 2. Curate ruthlessly (20-30 -> 8-12)
- Collect 20-30 real visual references across photography lighting, texture, editorial layout, color, and motion — pulling at least half from **outside** your direct product category.
- Cut down to **8-12 frames** with 2-3 unmistakable hero frames. Every frame needs a one-line note stating *what* is being borrowed (lighting angle, crop, color temperature, shadow hardness — never "vibe").

## 3. Assemble the self-contained HTML board
Include five clear zones:
1. Brief header + intent words + anti-references.
2. Hero reference cluster (large, asymmetric grid — not equal rounded cards).
3. Color palette & tactile material/texture chips with exact hex tokens.
4. Typography specimen (real headline + subhead + caption at real ratios).
5. Explicit **Do / Don't** framing and lighting notes for photographers or designers.

## 4. Mandatory QA
Render the HTML board to PNG and run `art-director-review` before showing it to the lead.
