---
name: insight-brief
description: Mines real customer voice (reviews, support tickets, quiz answers, post-purchase surveys, ad comments) into a structured monthly Insight Brief of verbatim language, objections, triggers, and ranked messaging angles. Triggers on "insight brief", "voice of customer", "mine reviews", "what are customers saying". Read-only; PII stripped.
---

# Customer Insight Brief

Extracts real buyer language so ad hooks, landing pages, and lifecycle emails use words customers
actually say — never invented quotes or generic marketing clichés.

## 1. Source hierarchy (from `.claude/brand/BRAND_PROFILE.md` Section 16)
Label every insight with its source tier and sample size (`n`):
1. **Tier 1 (highest signal):** own verified buyer reviews, support tickets, post-purchase surveys, quiz responses.
2. **Tier 2:** own ad comments, email replies, on-site search queries.
3. **Tier 3:** competitor reviews, public community discussions (Reddit/forums).

## 2. Synthesis rules
- **Strip PII** (names, emails, order numbers, phone numbers) before saving or quoting.
- **No invented quotes:** every verbatim quote must link to a real record ID and date; never smooth away natural phrasing.
- Group findings into four buckets:
  1. **Buying triggers** (the exact moment or situation that prompted purchase).
  2. **Pre-purchase objections** (doubts around price, delivery, trust, sizing, ingredients).
  3. **Unexpected use cases / outcomes** (how buyers describe value in their own words).
  4. **Friction & complaints** (feed directly to Ops/CRO, not just Marketing).

## 3. Handoff
Deliver 5-7 evidence-backed messaging angles with verbatim phrases ready for `creative-week` and `fatigue-and-refresh`.
