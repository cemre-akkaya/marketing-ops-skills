---
name: regional-layer
description: Regional fluency, language, cultural calendar, and local compliance check applied after any generic skill drafts copy or visuals for non-US/multi-market campaigns (e.g. GCC/Arabic RTL, EU, APAC). Checks dialect/RTL layout, cultural norms, seasonal timing, local permit requirements, and market-specific phrasing. Returns PASS / FIX / STOP per item.
---

# Regional Localization Layer

Generic marketing skills assume a US English cultural baseline. Run this gate whenever adapting
copy, visuals, or campaigns for international markets (especially right-to-left languages or
high-context regional markets).

## 1. Load market context
- Read `.claude/brand/BRAND_PROFILE.md` (Section 5 Markets & calendar, Section 4 Claims rules) and run `ad-policy-pre-check` for regulatory claims first.

## 2. Check every deliverable and mark `PASS` / `FIX` / `STOP`
1. **Language & dialect craft:** flag literal English-to-target translations; require native rewrite in the target market's actual dialect (e.g., Gulf/Saudi Arabic vs stiff textbook phrasing).
2. **RTL & visual layout (when applicable):** verify right-to-left reading flow, punctuation/number alignment, mirrored directional icons, and clean Arabic/non-Latin font rendering.
3. **Cultural & imagery fit:** check modesty, social context, weekend days, and local sensitivities without relying on clichés.
4. **Seasonal calendar accuracy:** verify exact seasonal windows (e.g., Ramadan/Eid, Diwali, Golden Week, Singles' Day) and ensure creative production starts 3-4 months ahead.
5. **Local permits & disclosures:** verify mandatory advertiser/influencer permits or product registration numbers are present where required by market rules. Never quote unverified fine amounts.

## 3. Output
Per-item `PASS / FIX / STOP` table with exact rewrites or escalation triggers to the native market reviewer.
