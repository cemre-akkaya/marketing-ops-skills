---
name: creative-library
description: Use when refreshing the tagged creative library or running a creative diversity audit ("creative library", "tag our ads", "diversity audit", "how many concepts are live", "which ads break the naming rule"). Indexes active ads with copy, performance, tags (route, angle, format, persona, language, market, offer), counts distinct concepts per prospecting ad set (excluding retargeting/catalog), flags naming violations, and logs at most 5 proposals. Read-only.
---

# Creative Library & Diversity Audit

Turns a messy ad account into a searchable, tagged creative library and exposes hidden concentration
risk (e.g., 12 "ads" that are actually 2 concepts with tweaked headlines).

## 1. Read-only pull
Read active and recently spending ads via your read-only ad-platform client (never mutate campaigns).

## 2. Tag every ad consistently
Parse from the naming convention (`MARKET_LANG_ROUTE_concept_FORMAT_vN`) and inspect copy/asset metadata:
- `market`, `language`, `route` (creative pillar), `concept`, `angle`, `format` (`static / video / carousel / UGC`), `persona`, `offer`.
- Flag any live ad that **breaks the naming rule** in a dedicated fix list.

## 3. Creative diversity audit
- Count **distinct concepts** (grouped by underlying image/video asset, not ad ID) inside each **prospecting** ad set. Exclude retargeting and dynamic catalog ad sets so they don't inflate diversity counts.
- Compute spend share by `route`, `format`, `language`, and `market` against your `GROWTH_PLAN.md` mix targets.

## 4. Output (capped at 5 decisions)
1. Spend concentration table (where >60% of spend sits on one concept or route).
2. Naming violations list.
3. Top 3-5 gaps to feed into `creative-week`. Log decisions to your shared decision log with dollar spend at stake.
