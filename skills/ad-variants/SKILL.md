---
name: ad-variants
description: Use when turning one approved ad master (PNG/JPG) into 9:16, 4:5, and 1:1 formats named by a consistent naming convention. Produces zero-stretch resized/cropped/padded files, 9:16 UI safe-zone review overlays (top 14%, bottom 35%), a contact sheet, UI-zone text-collision metrics, and a human pre-upload checklist. Local files only; never uploads.
---

# Ad Variants

Turns one approved master asset into upload-ready `9:16`, `4:5`, and `1:1` variants without stretching.

## 1. Collect inputs (ask only for what is missing)
- Master image path (PNG or JPG)
- Naming fields: `market` (e.g. `US`, `UK`, `AE`), `language` (`EN`, `AR`, `DE`, ...), `route` (`R1`–`R4` creative pillar code), `concept` (`lowercase-hyphenated`), `version` (`v1`, `v2`, ...)
- Optional overrides: `--mode auto|crop|pad`, `--focus 0.0-1.0` (vertical crop centre), `--bg auto|blur|#RRGGBB`

## 2. Run the local resizer
```bash
ad-variants \
  --master path/to/master.png \
  --market US --language EN --route R2 --concept craft-detail --version v1
```

## 3. Review outputs before upload
1. Open `review/*_CONTACT.png` and `review/*_GUIDE.png` visually (never upload `_GUIDE` files).
2. Check the generated `README.md` table:
   - If `in_ui_zone` exceeds `1.5%` on the `9:16` variant, move captions/CTAs/logos out of the top 14% and bottom 35% Reels/Stories UI zones.
   - If `cropped_off` exceeds `5%`, confirm no word, price, or pack edge was clipped.
3. Complete the human checklist (native-language rewrite for non-EN markets, policy pre-check, stock-cover verification, UTM check).
