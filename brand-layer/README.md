# Why the Brand Layer Beats Generic Method Skills

When teams adopt AI skills for marketing, the default instinct is to install 30 generic "method" skills ("how to write hooks", "how to plan an email sequence", "how to write landing page copy").

We tested that assumption blind.

## What happened in blind A/B testing

We took four carefully researched marketing method skills (rebuilt from ~190 practitioner and platform sources) and compared each against a plain prompt — **with the same brand layer loaded on both sides**, run twice across two brands (one real, one invented), judged blind by a separate model.

- **Result:** the generic method skills won **1 of 8** comparisons, tied **1**, and lost **6**.
- **Why they lost:** capable frontier models already know standard copywriting and campaign frameworks. Adding a 1,000-word generic method skill mostly added extra template blanks and boilerplate steps that made outputs *less* ready to ship.
- **What actually made outputs safe, specific, and usable:** the **brand layer** — the dated brand profile, the one-page growth plan, the explicit `General says -> Brand does` overlay, and the shared `never.md` guardrail list. Both arms stayed brand-safe and regulator-compliant because of the brand layer.

## The architecture that actually works

1. **Brand layer first (Step 0).** Every skill reads `BRAND_PROFILE.md`, `GROWTH_PLAN.md`, `never.md`, and the brand overlay *before* doing anything. Brand rules beat generic defaults; newest dated evidence beats old benchmarks.
2. **List open conflicts instead of guessing.** Every real brand has unresolved internal disagreements (e.g., whether a promotion rule applies to bundles, who signs off claims). Put them in Section 18 (`Open conflicts`) so agents escalate instead of hallucinating a policy.
3. **Never print a pretend `PASS`.** Any check that did not execute must print `NOT RUN`. Blocking checks belong in code (see `marketing_ops_tools/policy_check.py`), not just in prompt prose.
4. **Build skills only where the job is operational, gated, or repeatable:** policy pre-checks, format resizing with UI safe-zone checks, fatigue detection, stock/feed guards, art-director visual QA loops, and monthly creative-intelligence rituals.

## Files in this folder

- [`BRAND_PROFILE.template.md`](BRAND_PROFILE.template.md) — 19-section brand profile (facts & pointers, staleness dates, evidence overrides, open conflicts).
- [`GROWTH_PLAN.template.md`](GROWTH_PLAN.template.md) — One-page binding constraints, targets, budget by job, bets with kill dates, and decision rights.
- [`never.md`](never.md) — Universal practitioner guardrails a brand can add to, never subtract from.
- [`overlay.template.md`](overlay.template.md) — Explicit `General says -> Brand does` conflict table.
