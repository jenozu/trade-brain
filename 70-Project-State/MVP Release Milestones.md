---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first, mvp]
---
# MVP Release Milestones

**Current A07 baseline (2026-12-16):** [Trade Alerts draft PR43](https://github.com/jenozu/trade-alerts/pull/43), `integration/live-first-mvp1-combined` @ `39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b`. Accepted synthetic/mock foundation, not merged, not live/Windows release acceptance. All 15 applicable hosted workflows passed; see [[Master Completion Checklist]] for exact evidence. New MVP1 application work starts at this SHA unless the coordinator accepts a successor. Do not branch from old main or isolated component heads.

MVP1 is timestamped premarket assistant with independently fresh context and approved chart synchronization/safety, not continuous trade confirmation. B04/P03 scoped desktop and B05/P04 offline accepted; B06/B07/B08/B09 outstanding. Manual plotting fallback does not equal automatic acceptance. B01 can proceed now from A07; B02/B03/B06 coordinate. MVP2 continuous strategy/discipline/alerts and MVP3 replay/journal/analytics remain later milestones; Barchart/download/repair, standalone historical strategy backtesting/optimization/reporting, and D04 Trading Coach are deferred; preserve code/history/tests. ProjectX read-only when authorized, same-contract SNR initialization, synthetic regressions, practice/session replay, journal, analytics, execution discipline and shared safety remain active. D05 ends at analytics; D06/D07 retain shared audit findings. B08 approved warm p95 target <=30s, zero safety failures; cold <90s and SNR/context <2s are proposals only. No deadline or passing synthetic CI overrides authorization.

## Historical record — superseded where inconsistent (preserved)

The material below records earlier observations or assignments. Do not use it to select the current baseline, task status or operating instructions; the current section and [[Master Completion Checklist]] control.

**Operational update 2026-12-16:** [[Master Completion Checklist]] is the current task order, latest exact-head evidence and agent naming reference for all three MVPs. Earlier checkpoint descriptions below are retained for provenance; use the checklist for current PR39/40/41 and P03 status. Full requirements and safety gates remain unchanged.

Owner clarification 2026-12-15 (America/Toronto): premarket preparation is the immediate goal; full analysis taking roughly 11–15 seconds is acceptable if results and plotting can be delivered within 30 seconds. Continuous actionable WAIT/READY/ENTRY VALID monitoring and notifications are not required for the first usable milestone. The full Live First v1.3 roadmap remains in scope over subsequent milestones. December 16 morning is a goal, not an acceptance waiver or delivery promise.

## Scope clarification — 2026-12-16

Owner has deferred Barchart, its historical download/repair tooling and standalone historical strategy backtesting/optimization/reporting until explicitly revisited. Neither is an active deliverable or independent release gate for MVP1, MVP2 or MVP3. Preserve inactive code, tests and research; no provider reactivation or new historical data collection. ProjectX remains the primary read-only provider. Signed SNR initialization, synthetic regression tests, validated session replay/practice, journal, analytics and all safety/security checks remain in scope. Trading Coach is separately deferred until the owner explicitly revisits it. Replay for reviewing a session is not standalone backtesting. Follow [[Master Completion Checklist]] for the current CI disposition and existing A06-FU05/A08 cleanup path; A07 verification is complete; do not rerun it or remove shared coverage.

## MVP 1 — Premarket Trading Assistant (active priority)

- Exact MNQ read-only market data, six signed SNR timeframes, validated session levels (PDH/PDL, London, overnight, premarket), existing eligible selected structural levels, higher-timeframe context and timestamped premarket analysis.
- Manual refresh; show analysis cutoff, completion time, exact contract, input readiness, scenario assumptions and invalidation only when supported by existing validated strategy rules. Do not invent levels or positive setup decisions. Clearly distinguish historical/as-of analysis from current status; previous result may be readable as historical, never represented as live/actionable, never reissue its lease. No forced current trade recommendation.
- Automatic horizontal plotting is the desired complete MVP1 milestone, subject to P03 acceptance, accepted upstream contextual interface, approved transport and P04/P05 applicable safety checks. Manual transfer of independently validated levels is a narrower fallback, explicitly not automatic plotting acceptance. Never mutate actual chart before required owner approval.
- Cold initialization may take longer than a warm refresh; proposed engineering targets: startup under 90s, SNR and contextual updates under 2s each where practical, warm analysis + plotting under 30s end to end, plotting within a few seconds of valid publication. Only the owner’s under-30s analysis-and-plotting goal is an expressed preference; other targets are coordinator proposals, not measured guarantees or reasons to relax safety. Measure cold start separately, warm click-to-result and click-to-plot latency separately, and report p50/p95 and failures.
- Typical optional workflow 09:00 start, 09:15 review, 09:25 and 09:28 refresh, manual execution during existing 09:30–10:30 ET window. No automated orders.
- Preserve all live stale/disconnect/expiry, exact instrument, no-lookahead, missing-data, drawing ownership and recording constraints. A historical analysis view is not a fresh canonical publication, active export, entry permission or a source of new plot mutations. Any current drawings must consume independently fresh context, not the old analysis result. No stale level can be promoted by a user refresh or heartbeat.

## MVP 2 — Live Trading Assistant

Retain original continuous monitoring, efficient update pipeline, live setup progression, confirmation/invalidation, WAIT/READY/ENTRY VALID and alerts as separately accepted features. Reverify owner decisions, positive and negative cases and measured end-to-end freshness. Continuous strategy processing optimization may be deferred from MVP1 only when the premarket path and independent context satisfy safety and latency; never bypass guards. No automated orders.

## MVP 3 — Trading Intelligence Platform

Session review, recording, replay, journal and analytics. Trading Coach (D04) is deferred; current integrated review ends at analytics, and coach-specific acceptance is not a release requirement. Preserve existing coach code, tests and research, shared regressions and security controls. C04 execution discipline remains in scope. See the Master Completion Checklist for CI disposition and scope accounting. Substantial components already implemented; reuse and verify rather than rebuild. Real provider recording remains disabled until retention permission verified. Keep provenance, replay integrity, actual-vs-practice separation and owner acceptance.

## Execution order and ownership

Keep active SNR PR39 and contextual runtime PR40 isolated until their CI/compatibility issues are resolved and coordinator reviews exact heads. PR38 is the parent of PR40; PR37 is the shared core integration base. The existing P03 owner desktop acceptance remains independent. P04 offline synthetic adapter/synchronization can proceed on its own branch; live transport/activation only after explicit scoped approval and dependencies. No duplicate runtime agent editing unfinished PR39/40.

Next assignment: existing Claude Code Windows/runtime agent, after SNR closure, prepares a premarket workflow design and synthetic acceptance plan; implementation on a coordinator-approved combined application checkpoint only. Reuse existing snapshot/analysis/dashboard interfaces, preserve live canonical freshness semantics, add the smallest isolated timestamped premarket presentation/refresh path needed. Do not launch a new strategy optimization project or merge unfinished branches. If independent premarket snapshot support already exists, validate and reuse it.

Evidence motivating reprioritization: Claude reported at PR39 da73af6771ca74c28835867839225f734bd4932e: cold first publication 56.5s, median full cycle 11.3s (SNR 0.82s, strategy ~10.5s); 169/253 dashboard polls withheld as stale. This is reported evidence, not combined acceptance. The stale live publication remains a real blocker; snapshot-style premarket display plus separately fresh contextual projection may meet MVP1 without requiring a full strategy engine rewrite.

See [[Live First Development Roadmap]], [[Strategy Owner Decisions]], [[Current System State]], [[Current Agent Responsibilities]], [[Known Issues]], [[Windows Local Acceptance]], [[TopstepX Integration Status]]. Full specification and original strategy rules are unchanged.
