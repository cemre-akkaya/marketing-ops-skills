---
name: margin-to-scale-list
description: Ranks catalog SKUs to identify the best "hero products" to scale in paid acquisition and email ("margin to scale", "hero products", "which products should we push", "best acquisition SKUs"). Separates binary eligibility gates (stock cover, policy, margin floor) from a weighted scoring model (contribution margin, conversion rate, repeat pull, refund rate). Read-only.
---

# Margin-to-Scale Hero List

Answers *"which products should get acquisition budget this month?"* using unit economics instead
of revenue vanity or gut feel.

## 1. Binary eligibility gate (must pass ALL before scoring)
Keep the binary gate strictly separate from the continuous score:
- Passes `feed-and-stock-guard` (`ready=True`, >= 21 days stock cover).
- Contribution margin after COGS, payment fees, and shipping exceeds your brand's acquisition floor (from `.claude/brand/BRAND_PROFILE.md` Section 8).
- Refund/return rate is below the brand's quality cap.
- Allowed in target paid channels (no regulatory ad ban).

## 2. Weighted score (among eligible SKUs only)
Score eligible SKUs on configurable weights (never hardcode business constants in code):
- **First-order contribution profit ($)** (not just % margin — low-AOV high-% items can't pay for paid clicks).
- **PDP conversion rate** (with minimum click/session floor).
- **Repeat pull / 60-day LTV multiplier** (does buying this SKU lead to a second order?).
- **Review velocity & rating**.

## 3. Output
Ranked top 10–15 hero SKUs per market, plus a **"Disqualified despite high revenue"** table showing which bestsellers failed the margin, return-rate, or stock-cover gate and why.
