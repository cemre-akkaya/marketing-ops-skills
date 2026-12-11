# marketing-ops-skills

Generic AI marketing skills mostly lose to a plain prompt — we blind-tested them and watched them lose 6 of 8 head-to-head runs. What *did* make outputs safe, sharp, and shippable was two things: a **brand layer** (profile, guardrails, and an explicit conflict overlay) plus **gated operational skills** for the repetitive jobs that actually break in production (claims checks, 9:16 safe-zone resizing, fatigue detection, stock-cover guards, art-director QA, and monthly creative intelligence).

This repo ships all three: 16 production Claude Code skills, the Brand Layer templates, and three runnable local Python CLI tools.

## Try the tools in 60 seconds (no credentials required)

```bash
pip install -e ".[dev]"

# 1. Screen draft ad copy against an example policy rulepack (PASS / FIX / STOP)
ad-policy-check --markets US --line "Clinically proven to cure insomnia" \
  --line "Crafted for slow mornings, packed in recyclable glass"

# 2. Audit all 16 skills for valid frontmatter, name collisions, and brand leaks
skill-audit skills --deny "YourPrivateBrandName"

# 3. Generate 9:16, 4:5, and 1:1 ad variants with UI safe-zone guides & contact sheet
ad-variants --master path/to/master.png --market US --language EN --route R2 --concept craft-detail --version v1
```

## 1. The Brand Layer (`brand-layer/`)

Read [`brand-layer/README.md`](brand-layer/README.md) for the blind A/B test write-up. Every skill loads four files in Step 0:

- [`BRAND_PROFILE.template.md`](brand-layer/BRAND_PROFILE.template.md) — 19 short sections of facts and pointers, staleness dates, evidence overrides, and an explicit **Open conflicts** table so agents ask rather than guess.
- [`GROWTH_PLAN.template.md`](brand-layer/GROWTH_PLAN.template.md) — one-page binding constraints, targets, budget by job, bets with kill dates, and decision rights.
- [`never.md`](brand-layer/never.md) — universal practitioner guardrails (no fake urgency, no pre-ticked choices, no judging email on opens). Brands can add to it, never subtract from it.
- [`overlay.template.md`](brand-layer/overlay.template.md) — explicit `General says -> Brand does` conflict resolution.

## 2. Sixteen Claude Code marketing-ops skills (`skills/`)

Install any skill by copying its folder into `~/.claude/skills/` or your project's `.claude/skills/`.

| Skill | Job |
|---|---|
| [`ad-policy-pre-check`](skills/ad-policy-pre-check/SKILL.md) | `PASS / FIX / STOP` claims & platform-policy screen with rewrites (two-gate flow for email). |
| [`ad-variants`](skills/ad-variants/SKILL.md) | One master image -> `9:16`, `4:5`, `1:1` named by rule, with UI safe-zone guides & contact sheet. |
| [`art-director-review`](skills/art-director-review/SKILL.md) | Mandatory render-and-look visual QA at full size + 300px phone thumbnail; explicit AI-tells fail list. |
| [`asset-library`](skills/asset-library/SKILL.md) | Audits pack-shot coverage, format/language gaps, permit expiry (30d), and creator-rights expiry (14d). |
| [`brand-lock`](skills/brand-lock/SKILL.md) | Locks visual assets to approved colors, typography, grade, and distinctive brand assets. |
| [`creative-library`](skills/creative-library/SKILL.md) | Tags active ads, counts true distinct concepts per prospecting ad set, flags naming violations. |
| [`creative-read-out`](skills/creative-read-out/SKILL.md) | Weekly performance verdict (`SCALE / HOLD / RE-ROUTE / KILL`) using conversion-count gates. |
| [`creative-week`](skills/creative-week/SKILL.md) | Monday creative production queue capped at 3 picks / 5 decisions, claims- and stock-gated. |
| [`fatigue-and-refresh`](skills/fatigue-and-refresh/SKILL.md) | Catches tiring winners against their own peak baseline and drafts 3 locking-matrix refresh hooks. |
| [`feed-and-stock-guard`](skills/feed-and-stock-guard/SKILL.md) | Fail-closed readiness check (policy, active status, >= 21d stock cover, price, live URL). |
| [`insight-brief`](skills/insight-brief/SKILL.md) | PII-stripped Voice-of-Customer mining with source tiering and verbatim quote links. |
| [`margin-to-scale-list`](skills/margin-to-scale-list/SKILL.md) | Separates binary eligibility gates from weighted unit-economics scoring to pick hero SKUs. |
| [`moodboard`](skills/moodboard/SKILL.md) | Creative-director mood board (20-30 refs cut to 8-12 heroes, tokens, type specimen, Do/Don't). |
| [`regional-layer`](skills/regional-layer/SKILL.md) | Dialect/RTL, cultural calendar, imagery, and local permit gate for non-US markets. |
| [`steal-session`](skills/steal-session/SKILL.md) | Monthly cross-category creative intelligence brief with 3 gates ([`method.md`](skills/steal-session/method.md)) and self-reducing capacity. |
| [`weekly-digest`](skills/weekly-digest/SKILL.md) | One Monday cross-channel executive doc with an answer-first summary and <= 7 ranked decisions. |

## 3. Social Engagement Operating Model (`social-engagement/`)

[`social-engagement/README.md`](social-engagement/README.md) documents a 15-minute/day comment-section engine built around a free Radar watchlist account, traffic-light pre-clearance, and **zero automated posting** (because checkpointing a social page cascades to your ad account).

## Non-goals

- **No generic "how to write copy" skills.** Frontier models already know AIDA and PAS; put your effort into the Brand Layer and operational gates instead.
- **No ad-platform publishing or auto-posting code.** Everything here is read-only or local-file-only by design.
- **No company-specific regulatory legal advice.** `rules.example.yaml` is an illustrative starting point; have your legal/regulatory owner sign off your own rulepack.

MIT License.
