---
name: feed-and-stock-guard
description: Fail-closed product readiness check before featuring any SKU in ads, shopping feeds, email, or social ("stock guard", "feed check", "is this SKU ready to advertise", "which live ads point to low-stock products"). Checks policy eligibility, active status, minimum days of stock cover (default 21d), market price validity, and live landing URL. Read-only.
---

# Feed & Stock Guard (Fail-Closed)

Prevents spending media budget or sending email blasts to out-of-stock, low-cover, restricted, or
broken-URL products. **Fail-closed:** if any required signal is missing or stale, treat the SKU as
`ready=False` and print the exact reasons.

## 1. Five mandatory readiness checks per `(product, market)`
1. **Policy eligibility:** product is not on a restricted/banned category or market-exclusion list (fail-closed if unverified).
2. **Storefront status:** product is `ACTIVE` and published to the target sales channel.
3. **Stock cover:** available inventory / trailing 30-day velocity meets minimum cover (default **21 days**, configured per brand) so an ad doesn't sell out mid-learning.
4. **Market pricing:** valid non-zero price exists in the target market's currency and meets margin guardrails.
5. **Landing URL resolves:** canonical PDP URL returns HTTP 200 without redirecting to a 404 or generic collection page.

## 2. Two modes
- **Daily live-ad audit:** scan all active paid ads + Google Shopping feed against the 5 checks; emit `STOP` proposals for any live spend pointing to a `ready=False` SKU.
- **Pre-brief gate:** called by `creative-week`, email planners, and social calendars before featuring any SKU. Never feature a `ready=False` product.
