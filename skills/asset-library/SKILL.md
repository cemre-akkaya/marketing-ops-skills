---
name: asset-library
description: Use when auditing creative readiness before a weekly brief ("what assets do we have for <product>", "missing formats or languages", "expiring creator rights", "approved claims per product"). Indexes product pack shots, finished creatives with format/language coverage, approved claims registers, regulatory permit expiry dates (30-day window), and creator usage-rights expiry (14-day window). Read-only; never uploads or approves anything.
---

# Asset Library Audit

Indexes what is actually ready to run before briefing new creative — preventing briefs for products
missing pack shots, localized versions, or active usage rights.

## 1. Inputs
- `.claude/brand/BRAND_PROFILE.md` (hero product list, markets, naming rule)
- Finished creatives folder (named `MARKET_LANG_ROUTE_concept_FORMAT_vN`)
- Registers (CSV/YAML): approved claims register, market permit register (with expiry dates), creator rights register (`creator, asset, ads_using_it, paid_end_date, organic_end_date, markets, consent_file`)

## 2. Checks to run
1. **Pack-shot coverage:** every hero SKU has clean, high-resolution, current-label pack images.
2. **Format & language matrix:** for each active concept, verify `9:16`, `4:5`, `1:1` and required market languages exist.
3. **Permit expiry gate:** flag any regulatory/ad permit already expired (`STOP`) or expiring within **30 days** (`WARN`).
4. **Creator rights gate:** flag any creator clip whose paid-usage window has ended (`STOP — pause ads using it`) or ends within **14 days** (`WARN`). Never invent or overwrite a rights row.

## 3. Output
A gap table grouped by `STOP (expired)`, `WARN (expiring soon)`, and `MISSING (needed before Monday brief)`, capped at 5 ranked decisions.
