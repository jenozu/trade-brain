---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first]
---
# Live First Development Roadmap

**Operational update 2026-12-16:** [[Master Completion Checklist]] is the current task order, latest exact-head evidence and agent naming reference for all three MVPs. Earlier checkpoint descriptions below are retained for provenance; use the checklist for current PR39/40/41 and P03 status. Full requirements and safety gates remain unchanged.

Scope clarification 2026-12-15: [[MVP Release Milestones]] governs release ordering: MVP1 Premarket Trading Assistant, MVP2 Live Trading Assistant, MVP3 Trading Intelligence Platform. The following dependency roadmap is retained; do not initiate unrelated development. Continuous live strategy optimization and notifications are not required for MVP1, but freshness and drawing safety remain mandatory.

| Stage | State | Exit evidence |
|---|---|---|
| 1 Reliable exact MNQ market data | Implemented candidate, synthetic pass, local observations reported | Combined Windows reconnect, gap repair, rollover, closure expiry, freshness fail closed |
| 2 Original signed SNR | Implemented, synthetic pass; full parity blocked | Already approved: CME-aligned 4h (including shortened final candles) and same-contract pre-roll ATR initialization; publish fixes and verify all six timeframes against [[SNR Verification Findings]] |
| 3 Independent contextual levels | Implemented adapter/module + synthetic pass, runtime blocked | Actual observation feed at same cutoff, atomic sidecar, valid levels while SNR warmup, missing/stale tests |
| 4 Local dashboard | Integrated candidate PR37, PR38 display fixture pass | Runtime real contextual presentation, latency, stale/action/export safety, Windows acceptance |
| 5 TopstepX horizontal plotting | P02 owner live accepted; P03 implemented & synthetic pass | P03 browser acceptance; P04 approved context-only transport/projection, stable IDs, exact contract, owned only |
| 6 Integrated safety | Blocked | P05 integrated reliability/security, live acceptance, owner authorization, no orders/recording; review all critical findings |

Keep manual execution and narrow scope. Journal/storage/analytics merged individually, replay/coach/dashboard features draft integrated candidate; further advanced development Deferred to MVP3. No extensive historical backtesting/Rust; preserve historical research. Strategy owner decisions/positive setup acceptance remain a separate gate for actionable scenarios, not a prerequisite for basic valid contextual levels. No automatic plotting outside authorized scope. [[Current System State]], [[Known Issues]], [[Current Agent Responsibilities]].
