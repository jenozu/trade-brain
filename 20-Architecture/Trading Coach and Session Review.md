---
type: architecture
status: active
created: 2026-12-11
updated: 2026-12-15
confidence: hypothesis
tags: [nq, live-first, education, replay]
---
# Trading Coach, Market Replay and Session Review

> Owner scope decision 2026-12-16: D04 Trading Coach is explicitly deferred, including coach UI/LLM integration and coach-only gates. Keep all source, tests and historical requirements. D01–D03/D05 practice, replay, journal and analytics remain active; D05 ends at analytics. Actual provider recording requires separate rights and authorization. C04 execution discipline and shared security/compatibility remain active. See [[Master Completion Checklist]].

> Historical 2026-12-15 status notice: requirements preserved below. Storage/journal/analytics merged individually; replay/coach/dashboard feature work exists on draft branches and combined candidate. Further advanced work deferred; provider recording remains disabled. See [[Current System State]] and [[Live First Development Roadmap]].

Companion to [Live First master specification](LIVE_FIRST_SPEC.md). User approved the educational module on 2026-12-11. Requirements are not evidence of implementation or trading edge.

## Instrument requirement
MNQ is the primary instrument per [MNQ primary instrument decision](../30-Decisions/MNQ%20Primary%20Instrument.md). Match actual execution contract to recorded candles and calculate risk/P&L using the actual instrument multiplier; never substitute NQ data silently.

## Purpose and ownership
Implement in jenozu/trade-alerts, not a separate application. Help the user become an independent trader by explaining market evidence, reviewing decisions and enabling blind practice. TradeBrain preserves requirements; topstep remains drawing-only. No order execution, modification, cancellation or automatic position management.

## Capture from the beginning
As soon as permitted ProjectX data is available, record completed OHLCV candles, contract, timestamps, session boundaries, data gaps and quality flags. Preserve immutable as-of analysis snapshots with scenario IDs, strategy/config/schema versions, SNR by timeframe, structure, liquidity, FVGs, confirmation transitions, invalidations, entry/stop/target zones and evidence/reason codes. Record what was available at decision time, including receive timestamps and provisional observations separately. Preserve corrections as revisions, not silent rewrites. Use UTC storage and ET presentation; do not mix contracts. Verify provider retention and usage rights before persisting market data or sending it to an LLM. Keep personal journal and execution data private, outside GitHub. Proposed storage choice remains open; reuse existing storage where suitable.

## Dashboard and education
Add Live, Replay, Journal and Review views (proposed navigation). Live trading mode stays concise; optional educational mode expands each confirmation into what happened, why it matters, what evidence supports it, what remains uncertain and what invalidates the thesis. Explain sweep, displacement, MSS/BOS/CHoCH, retest, liquidity targets and signed multi-timeframe SNR using recorded facts. Strong SNR is not an independent entry/exit rule. Keep educational output asynchronous so it cannot delay live calculations. Lightweight Charts is a proposed chart library, subject to existing stack and licensing review.

## Causal replay
Reconstruct candles and overlays with timeframe selection, play/pause, step forward/back, seek and speed control. Default to hiding future candles, future indicators, outcomes and later annotations. At each cursor time show only data and confirmations actually available then; aggregate higher-timeframe bars without lookahead. Offer independent scenario prediction, entry/stop/target marking and reasoning before revealing recorded system analysis. Clearly distinguish original live snapshots from reconstructed historical analysis; never present reconstruction as a contemporaneous record. Flag gaps and ambiguous intrabar sequencing. Allow post-session reveal separately.

## Actual trade capture
Market candles alone cannot establish personal executions. Start with manual journal and user-provided TopstepX trade history CSV, subject to format verification. Capture execution timestamps, instrument/contract, side, quantities, fills, fees if available, scale-outs, initial plan, stop changes and reasons for entry/exit. Keep simulated trades separate. Read-only ProjectX execution history is a later optional integration requiring explicit authorization and verified provider permissions; no expansion of the chart extension's scope. Reconcile duplicate fills, partial fills and missing information; never infer personal fills from target touches.

## Session review and coaching
Generate a session timeline of premarket analysis, setup confirmation, entry, management, exit and subsequent market observations. Review what was done well, improvement opportunities, evidence, one educational lesson and a reflective journal question. Compare decisions with the plan and information available at that moment, not merely realized P&L. A losing trade may be well executed; a profitable one may violate the plan. Do not assume an early exit or tightened stop was a mistake without the user's reasoning and applicable risk rules. Separate subsequent price movement from decision-time evidence.

Compute points captured, gross/net P&L (net only if fees known), initial risk and R where defined, MFE/MAE during actual holding window, and separately labeled post-exit opportunity through a stated horizon. Use correct contract multiplier, quantities and scale-outs; candle-only excursion may be approximate, especially entry/exit bars. No invented fills or intrabar ordering. Track entry confirmation adherence, SNR at entry/exit, directional alignment, stop changes, target touches, reentries and setup families. Longitudinal patterns require sample sizes, missing-data flags and uncertainty; no causal claims from correlations.

Optional LLM coach consumes structured evidence and user journal, cites snapshot/event IDs and timestamps, explains rather than dictates, and explicitly marks uncertainty. Deterministic engine remains numerical authority. No fabricated rationale, predictions, scores or guaranteed improvement. Do not send credentials, account identifiers or private data to external services without permission.

## Delivery sequence and acceptance
1. During ProjectX connectivity and candle processing, verify retention rights and implement permitted session capture and versioned snapshots.
2. During live dashboard work, add educational explanations and shared chart components without blocking live analysis.
3. Add manual journal/CSV ingestion, validated trade matching and session timeline.
4. Add blind replay and reveal controls.
5. Add deterministic review metrics and optional evidence-grounded coach.
6. Add longitudinal analytics only after enough observations; preserve historical research and defer extensive backtests/Rust.

Acceptance tests: restart-safe recording; no duplicate events; missing-data and contract-rollover handling; replay cannot see future bars or annotations; original vs reconstructed analysis labeled; fixture-based fill/scale-out/fee/MFE/MAE checks; no actual-trade claims without execution evidence; coach distinguishes plan adherence from outcome; no order actions; no private data in GitHub; live latency unaffected. Use synthetic fixtures before real data. Open decisions: retention rights, storage, CSV format, optional trade-history access, review horizon, chart library and LLM provider/privacy. No implementation claimed by this note.
