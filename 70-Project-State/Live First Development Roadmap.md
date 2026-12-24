---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first]
---
# Live First Development Roadmap

**Current A07 baseline (2026-12-16):** [Trade Alerts draft PR43](https://github.com/jenozu/trade-alerts/pull/43), `integration/live-first-mvp1-combined` @ `39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b`. Accepted synthetic/mock foundation, not merged, not live/Windows release acceptance. All 15 applicable hosted workflows passed; see [[Master Completion Checklist]] for exact evidence. New MVP1 application work starts at this SHA unless the coordinator accepts a successor. Do not branch from old main or isolated component heads.

Calendar evidence (B02/B08 D5): [accepted draft PR4](https://github.com/jenozu/trade-brain/blob/96b2757ff7a977439ec4c6b1588b06bd8767b4f8/70-Project-State/B02%20CME%20MNQ%20Calendar%20Verification.md). Eight owner-supplied MNQ exports, 24 observations / 18 dates / six repeated / zero overlapping contradictions per coordinator; candidate half-open no-matching UTC intervals: Thanksgiving 2026-11-26T18:00Z–23:00Z (PREOPEN, not CLOSED); Black Friday 2026-11-27T18:15Z–2026-11-29T23:00Z; Christmas 2026-12-24T18:15Z–2026-12-27T23:00Z; New Year 2026-12-31T22:00Z–2027-01-03T23:00Z. Evidence only, not activation. Bind exact contract and separate historical/live permission, effective dates and revalidation; recheck future schedules; validate shortened final 4h and other candles, DST, trade-date versus strategy sessions and CAL01–CAL12 synthetic regressions. No unexplained omissions or seed-only context; optional ATR-only exception remains disabled, conservative A05 fallback unchanged. No new permission or config activated.

## Remaining dependency map (proposed sequencing; checklist governs acceptance)
| Task | Readiness / dependency |
|---|---|
| A08 | documentation draft, coordinator acceptance pending |
| B01 | ready from A07; coordinate shared seams with B02 |
| B02 | implementation pending from A07; calendar evidence accepted; closure activation needs explicit approval; independent synthetic work can proceed with coordinated ownership |
| B03 | reuse existing analysis; prepare independently; integrate with B01/B02 valid context and approved strategy subset; withhold unapproved cases |
| B04/B05 | accepted, separate extension checkpoints; no duplicate work |
| B06 | preparation PR6; producer schema/lease/provenance, security-hardened extension and approved transport before implementation/practice acceptance |
| B07 | after B06 integration and applicable currentness gates; synthetic/practice safety |
| B08 | final approved B01–B07 combined checkpoint, scoped owner authorizations; accepted preparation already exists |
| B09 | after applicable B08 and independent review; explicit owner release/merge authorization |
| B10 | optional independent browser utility; not a release gate |
| C01 | independent owner decisions; PR5 draft |
| C02 | C01 applicable decisions + accepted MVP1 baseline; verify positive/negative strategy/audit |
| C03 | independent profiling preparation PR7; implementation on coordinated accepted baseline; no need to block B01 |
| C04 | isolated PR41 candidate; accepted MVP1 and validated strategy, re-review unique changes |
| C05 | C02/C03/C04 applicable dependencies; continuous current monitoring |
| C06 | C05 current/invalidation state plus owner opt-in and transport authorization |
| C07 | applicable C02–C06 acceptance; independent practice/audit |
| D01 | existing storage/replay; prepare independent synthetic verification; combined acceptance at applicable later checkpoint, recording separately authorized |
| D02 | existing journal; synthetic preparation independent; authorized sanitized formats only |
| D03 | existing analytics; validated journal and provenance |
| D04 | deferred; preserve |
| D05 | D01–D03 applicable review integration, ends at analytics |
| D06 | independent audit at exact release ref after applicable milestones; shared findings cannot be deferred |
| D07 | D06 and explicit owner release authorization, reproducibility/calendar/rollback |

Critical path: A07 → B01/B02 coordinated integration → B03 supported report; B06 producer work can be prepared in parallel but must share compatible B02 currentness, approved transport and existing B04/B05/PR3; B07 → final B08 → B09. B03 report work and B06 transport need not be serialized where independent. C01/C03 preparation and optional B10 do not block MVP1. No new formal phase. CI rationalization is a follow-up, not a B01 blocker.

## Historical record — superseded where inconsistent (preserved)

The material below records earlier observations or assignments. Do not use it to select the current baseline, task status or operating instructions; the current section and [[Master Completion Checklist]] control.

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
