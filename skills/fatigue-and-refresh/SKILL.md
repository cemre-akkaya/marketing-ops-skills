---
name: fatigue-and-refresh
description: Detects fatigued winning ads before performance craters ("fatigue check", "which winners are tiring", "creative refresh", "hooks for tired ads"). Checks frequency, CTR decay, and CPA drift against each ad's own peak baseline, then drafts 3 policy-pre-checked refresh hooks per tired winner. Read-only.
---

# Fatigue & Refresh

Catches winning ads entering decay *while they still have momentum*, and proposes minimal-effort
refreshes (new first 3 seconds / headline / visual crop) instead of throwing away proven concepts.

## 1. Fatigue signals (compare against each ad's own peak, not account average)
Flag an active winner when **two or more** hold over the last 7 days vs its prior 14-day peak:
- Prospecting frequency rises above your brand's threshold (fallback: `> 2.5` in 7d, labelled fallback).
- Hook/thumb-stop rate or outbound CTR drops `>= 20%`.
- CPA rises `>= 25%` while landing-page conversion rate stays stable (confirming creative fatigue, not a site issue).

## 2. Refresh strategy (lock one half at a time)
For each fatigued winner, draft **3 refresh variants** using a locking variation matrix so you know what worked:
- **Variant A (lock visual, vary hook):** new opening line / headline drawn from `insight-brief` customer language.
- **Variant B (lock copy, vary visual):** new focal crop, background contrast, or first-3-second motion beat.
- **Variant C (format shift):** turn a winning static into a 10-second motion cut or carousel (or vice versa).

## 3. Mandatory gates
- Run all 3 refresh drafts through `ad-policy-pre-check` before presenting.
- Verify the featured SKU still passes `feed-and-stock-guard`.
- Cap at **5 decisions** ranked by weekly spend at risk.
