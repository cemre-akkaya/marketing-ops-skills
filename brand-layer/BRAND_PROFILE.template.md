---
brand: "<Brand name>"
profile_version: "YYYY-MM-DD"
owner: "<who keeps this current>"
growth_plan: ".claude/brand/GROWTH_PLAN.md"
markets: ["<country codes, e.g. US, UK, AE>"]
languages: ["<en, ...>"]
currency: "<ISO code>"
checks:            # brand checks every skill runs on final output, in this order
  - "ad-policy-pre-check"
  - "brand-lock"
overlays:
  all: ".claude/brand/overlay.md"
---

# <Brand> Brand Profile

Copy to `.claude/brand/BRAND_PROFILE.md` and fill every section. Keep it short: facts and pointers.
Long rules stay in your brand docs; this file points to them. Mark anything uncertain `verify: true`.
When sources disagree: brand docs win on rules, voice, and decision rights; newest dated evidence
wins on numbers. List every unresolved disagreement in Section 18 (`Open conflicts`).

## 0. Business model
Maker or curator/retailer; who sets prices; who funds promotions; fulfilment model; regulated category or not; named rivals (and whether stocked brands are partners).

## 1. Positioning
One line on what the brand is, the core promise, and the tagline. Pointer to the brand book.

## 2. Audience
2-4 segments with what each wants, in plain words. Pointer to research.

## 3. Voice
3-5 rules, plus a short say / never-say table or pointer.

## 4. Claims rules
What may and may not be claimed, by market. Name the regulator(s) and the automated check that enforces them.

## 5. Markets and calendar
Markets, languages, weekends, key seasonal windows, cultural rules.

## 6. Offers
Allowed offer types, banned ones, promotion permits needed, and what evidence says works.

## 7. Banned
Words, formats, imagery, professions/endorsements, or partners never to attack. (`never.md` already applies; list only brand-specific additions.)

## 8. Live numbers
Each with value, date, source, and staleness date. Past its stale date, a skill asks rather than assuming.

| Name | Value | Date | Source | Stale after |
|---|---|---|---|---|

## 8b. Evidence overrides
Where the brand's own measured results beat a general default. Precedence: brand rules > evidence overrides > general defaults.

| General default | Brand evidence | n / date | Confidence | Source |
|---|---|---|---|---|

## 9. Measurement
What counts as a conversion, where truth comes from (e.g., store orders vs platform-reported ROAS), and the minimum conversion gate for a money verdict.

## 10. People and approvals
Who approves what: claims sign-off, language checks, launches, budget moves.

## 11. Naming
File and ad naming rule (e.g. `MARKET_LANG_ROUTE_concept_FORMAT_v1`), plus brief format.

## 12. Where the docs live
Paths to brand book, strategy, claims sources, guidelines, data, and channel playbooks.

## 13. Lifecycle and consent
ESP and messaging tools; consented share per channel; definition of engaged (never opens); frequency caps; data-protection rules per market.

## 14. Store and site
Platform and theme; UI apps; payment methods; tax display; RTL needs; A/B testing tool; traffic level.

## 15. Search and entity
Domain, locales, Search Console property, `sameAs` links, allowed bylines, structured-data review policy.

## 16. Customer voice sources
Available sources, their tier (own buyers, own channels, reviews, community, search), consent and PII rules.

## 17. Social
Platforms, social operating playbook, creator permit rules, community rules.

## 18. Open conflicts
List unresolved disagreements explicitly so agents ask rather than guess.

| Topic | Source A | Source B |
|---|---|---|
