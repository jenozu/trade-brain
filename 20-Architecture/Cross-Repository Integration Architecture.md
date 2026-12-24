---
type: architecture
status: active
created: 2026-12-15
updated: 2026-12-15
confidence: observed
tags: [mnq, live-first]
---
# Cross-Repository Integration Architecture

> Current status (2026-12-16): accepted A07 PR43 39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b includes A04 contextual runtime and A06. P03 desktop and P04 offline are separately accepted; producer original lease/timestamp/ordering/provenance and authorized transport remain B06 gaps. Older PR37/38 status below is historical. See [[Repository and Branch Registry]] and [[TopstepX Integration Status]]. D04 coach deferred; D05 ends at analytics.

Local Windows personal PC, 32 GB RAM; no current VPS. Python engine + loopback browser dashboard; read-only ProjectX REST warmup/completed reconciliation and MarketHub observations. Exact MNQ contract and rollover metadata, UTC internally, ET sessions; no NQ substitution. Deterministic numeric authority in trade-alerts, no automated orders, positions, account management or inferred fills. 

```text
ProjectX read-only -> receipt-aware candles / validated feed
  -> signed SNR + strategy engine -> canonical snapshot -> dashboard
  -> independent contextual calculator -> display-only publication sidecar
                                             -> dashboard
                                             -> future authorized local import -> TopstepX owned lines
```

PR37 integrated candidate (not main) contains app, provider, SNR, dashboard and review features; PR38 adds independent calculator and presentation seam but not runtime integration. Canonical snapshot remains immutable/recordable; sidecar not added to recording or current export. Context may be available with strategy NO ANALYSIS; stale/updating cannot expose action. No new protocol or independent strategy calculations in extension. P04 must review and explicitly approve canonical context-only projection, exact identity, freshness and local transport. No network requests or chart account/trade reads; user-created drawings untouchable. Manual chart marking remains fallback.

Storage/review: synthetic and actual data separate; provider recording disabled until retention rights verified; private journal outside public repo. Replay causal, no hindsight; coaching evidence-grounded and not on live critical path. Manual trade execution only. [[TopstepX Integration Status]], [[Independent Contextual Levels]], [[Windows Local Acceptance]], [master specification](LIVE_FIRST_SPEC.md), [coach requirements](Trading%20Coach%20and%20Session%20Review.md).
