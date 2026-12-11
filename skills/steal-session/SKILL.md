---
name: steal-session
description: Produce a monthly cross-category creative-intelligence brief — a production queue of at most three shippable ideas (not a newsletter). Triggers on "steal session", "monthly creative brief", "what did other brands do this month", or "creative intelligence".
---

# Steal Session

Produces one monthly cross-category creative-intelligence edition: a **production queue of at most
three shippable ideas**, each with a named owner, cost band, single metric, and kill date.

Read [`method.md`](method.md) once per edition — it explains the failure modes every gate enforces.

## Before researching
1. Read `.claude/brand/BRAND_PROFILE.md`, `method.md`, your `watchlist.md`, `kill-list.md`, and the previous edition.
2. **Close last month's loop first (Section 0).** If fewer than 2 of last month's 3 promoted ideas actually shipped, cap this edition at **one** promoted idea instead of three. State why in the header.
3. Set the **Season Ahead** window (3-4 months out) so ideas target what is being briefed now, not last month.
4. Check `kill-list.md` so already-rejected ideas never come back.

## Research rules
- Search the **current month** explicitly (never rely on stale model memory).
- Split research across watchlist tiers: structural twins (brands sharing your business model), adjacent consumer categories, regional/cultural leaders, and non-marketing categories (hospitality, aviation, editorial).
- **Capture, don't bookmark:** ad libraries delete paused ads, so save screenshots locally rather than linking to ephemeral URLs.
- Print evidence grade (`A / B / C` or explicit `"none public"`) next to every find. Label anything uncertain `UNVERIFIED` rather than guessing.

## Three mandatory gates (apply in order)
1. **Gate 1 — Mechanism, not aesthetic:** state the transferable principle **without naming the source brand or its category**. If it only works with their brand name in it, kill it.
2. **Gate 2 — The Brand Grid:** every adapted idea must name (a) a real existing brand asset it uses, (b) the business constraint it moves, (c) how it carries your own distinctive brand assets, (d) the Creative Commitment rung it requires and whether you can fund it, and (e) owner + cost + kill date.
3. **Gate 3 — Regional & Compliance Gate:** verify local language idioms, cultural calendar fit, and regulatory/claims compliance early — before creative production begins.

## Output rules (use [`template.md`](template.md))
- Maximum **3 promoted ideas** (or 1 if last month under-shipped).
- Always include **"Died in research"** (a brief with zero rejections hides survivorship bias).
- Always include **"Watch, don't act"** (stops the brief biasing toward tiny safe tweaks).
- Readable in **15 minutes**, decidable in **30 minutes**. If it grows longer, cut it.
