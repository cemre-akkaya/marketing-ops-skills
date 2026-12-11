---
name: creative-week
description: Monday creative operating brief orchestrator ("creative week", "Monday creative brief", "what should we make this week"). Combines scoreboard, hero products from margin-to-scale-list, stock/feed readiness, fatigued winners, and fresh hooks into one prioritized weekly brief capped at 5 decisions. Read-only; proposes only.
---

# Creative Week Orchestrator

Assembles the weekly creative production queue in one pass so teams build what moves margin and
replenishes tired winners — instead of brainstorming from scratch every Monday.

## 1. Gather inputs in order
1. **Scoreboard:** last week's spend, orders, CAC/MER by market vs plan.
2. **Margin-to-scale heroes:** top eligible products from `margin-to-scale-list`, verified through `feed-and-stock-guard` (fail-closed: skip any SKU failing stock cover, margin, or policy readiness).
3. **Fatigue queue:** tired winners from `fatigue-and-refresh` needing hook/visual refreshes.
4. **Diversity gaps:** under-represented routes, formats, or languages from `creative-library`.
5. **Customer voice:** fresh angles/phrases from `insight-brief`.

## 2. Build the weekly brief
- Propose **6-8 numbered idea cards** (each with 3 hook/copy variants, target market/language, hero SKU, and creative route).
- Enforce mix targets from `GROWTH_PLAN.md` (e.g., balance new concepts vs winner refreshes).
- Screen every draft line through `ad-policy-pre-check` before presenting.
- Cap the human decision ask to **pick top 3** (at most 5 total decisions in the doc).

## 3. Guardrails
- Never propose a product with `ready=False` from `feed-and-stock-guard`.
- Every decision item logs to the shared decision log with `stake_usd` and a 7-day expiry.
