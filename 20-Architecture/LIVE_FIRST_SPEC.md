---
type: architecture
status: active
created: 2026-12-11
updated: 2026-12-15
confidence: hypothesis
tags: [mnq, nq, live-first]
---
# MNQ Live Trading Assistant — Live First v1.3

> Current owner scope and implementation checkpoint (2026-12-16): A07 accepted synthetic/mock draft PR43 39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b is the MVP1 starting point. Barchart/download/repair, standalone historical strategy backtesting and D04 Trading Coach deferred. D05 ends at analytics; Telegram/VPS retired. Preserve original requirements below as historical product specification where superseded, not permission to activate providers, recording, coaching or transport. [[Master Completion Checklist]] and [[MVP Release Milestones]] govern current sequence, scope and acceptance.

> Historical status notice (2026-12-15): original December 11 product baseline below is preserved. Implementation assertions, parity and chart-permission statements in the original text are historical as of that date. For current evidence and unresolved gates see [[Current System State]], [[Original Signed SNR]], [[SNR Verification Findings]], [[Independent Contextual Levels]], [[TopstepX Integration Status]] and [[Strategy Owner Decisions]]. The original signed SNR formula and thresholds and the two SNR remediation priorities are already approved as recorded in [[SNR Verification Findings]] and [[Strategy Owner Decisions]]. Historical implementation, setup or deployment instructions and old acceptance status below are not active assignments; follow current state and authorized handoff. No new policy is approved by this notice.
**Master product and engineering specification | 11 December 2026 | Proposed baseline**

## 1. Purpose and scope
Replace the manual screenshot → ChatGPT analysis → chart markup workflow with a continuously updated, read-only MNQ assistant. The user remains responsible for every trade. Prioritize current-market forward observation over multi-year strategy optimization. Preserve all existing backtesting code, tests, archives and research branches; do not promote unvalidated research rules. No order submission, modification, cancellation or automated position management. No claim of profitability or calibrated probabilities.

## 2. Architecture and ownership
ProjectX market data → Python candle store and deterministic strategy engine → versioned market-state snapshot → dashboard, local chart import and optional Telegram. Run the engine, backend, dashboard and permitted session storage on the user's personal computer (32 GB RAM); no VPS currently exists. Default to loopback-only access. Browser chart integration runs locally. See [local-first deployment decision](../30-Decisions/Local%20First%20Deployment.md). The dashboard must remain usable even if chart integration fails.

| Repository | Responsibility |
|---|---|
| jenozu/trade-alerts | Data, strategy calculations, state machine, dashboard, snapshot contract, logging, alerts, session recording, replay and educational coaching |
| jenozu/topstep | Drawing-only Chrome extension; compatibility tests and local import |
| jenozu/trade-brain | Durable strategy requirements, decisions, provenance and unresolved conflicts |
| jenozu/trading | Existing companion playbook; retain, no immediate migration |
| jenozu/nq | Synthetic research UI prototype; optional design reuse only |

Existing evidence: trade-alerts contains projectx_client.py, market_state.py, trade_planner.py, premarket_refresh.py, live_setup_state.py, snr.py, liquidity_registry.py, structure.py, fvg.py, confluence_zones.py and telegram_transport.py. Its live assistant roadmap already describes completed-bar confirmation and alert deduplication. The 09:25 refresh cutoff and 09:30–10:30 monitor window need review. The documented 824-test checkpoint is historical, not a fresh test run. topstep is P01 diagnostic only, not a working extension. trade-brain is a knowledge layer; trade-alerts main/code/tests are implementation truth.

## 3. Dashboard requirements
Desktop-first responsive interface, compact enough to glance at during the open. Header: instrument and active contract, ET timestamp, last completed candle, feed health, analysis age, connection status. Prominent setup status: WAIT, WATCH, READY, ENTRY VALID, INVALIDATED or NO ANALYSIS. Show momentum weakening and target reached as separate observations, not replacement entry states.

Main chart: selectable 1m, 5m, 15m, 30m, 1h, 4h and daily candles; toggle session levels, structure, FVGs, entry/stop/target zones. Show exact prices and zone bounds, source timeframe, freshness and active scenario. Preserve zoom and user drawings when refreshing. Side panel: preferred and alternative scenario, higher-timeframe context, lower-timeframe momentum, location, trigger, confirmation checklist, invalidation, entry zone, stop, targets and risk distance. No forced directional bias when evidence is insufficient. No invented probability percentages.

SNR panel: large signed current-timeframe value, simultaneous 1m/5m/15m/30m/1h/4h readings, optional daily, slope/change and history chart with ±1.25 reference lines. Red bearish, green bullish, neutral gray, plus text labels for accessibility. Show completed vs provisional values explicitly; unavailable data is not zero. Example: 1m −4.00, 5m −2.64, 15m −1.56 indicates aligned bearish momentum, not an automatic entry. Show latest update and per-timeframe candle timestamp.

Illustrative layout (not live data):
```
MNQ | 09:28 ET | FEED HEALTHY | WAIT FOR RETEST
------------------------------------------------
CHART / LEVELS              SNR 1m  -4.00
PDH / PMH / FVG             5m -2.64 | 15m -1.56
Entry zone / SL / TP zones  30m -0.84 | 1h +0.62
                            Momentum history
------------------------------------------------
Preferred: short reversal   Alternative: long reclaim
Sweep ✓  Displacement ✓     Trigger / invalidation
MSS ✓    Retest pending     Structural target zones
```

## 4. Strategy and numerical rules
Maintain higher-timeframe context separately from lower-timeframe momentum. CHoCH can represent a countertrend retracement; do not automatically flip session bias. Track PDH/PDL, Asia, London, overnight and premarket highs/lows, equal highs/lows, swing points, BOS/CHoCH/MSS, displacement, FVG lifecycle, support/resistance and draw on liquidity. Use existing session definitions and review their timezone/DST behavior. Distinguish liquidity targets from reversal confirmation.

Reversal sequence: liquidity reached → sweep → opposite displacement → MSS → retest holds → entry valid. Continuation: level reached → displacement break → acceptance → retest holds → micro BOS → entry valid. Audit these existing rules against current user strategy before changing them. WAIT when confirmation is absent; INVALIDATED when structural thesis fails. A confirmed setup is not an executed trade. Do not infer fills or positions from price alone.

Targets: derive from meaningful market zones, ranked by direction, proximity, structural relevance and obstacles. Return zero to four targets as justified; no mandatory 25/50/75/100-point spacing or 100-point final target. Distinguish zone bounds, optional proposed execution price and larger liquidity objective. Structural stop beyond invalidation; flag excessive risk rather than forcing a stop to fit. Prior preference for stops below 45 points is a reviewable guideline, not a hard new rule. Round executable prices to 0.25 MNQ ticks. Zone widths, offsets and ranking require explicit definitions and review.

SNR: proposed parity reference from earlier discussion is (close[t] − close[t−14]) / ATR(14), signed, with bullish > +1.25 and bearish < −1.25; exact Pine version, smoothing, warmup and indexing must be recovered and verified before adoption. Preserve any existing unsigned efficiency metric separately. Additional strength bands (e.g. |SNR| ≥ 3) are display proposals, not validated thresholds. SNR supports confirmation and management context; never independently triggers entry, exit or stop movement. Strong readings can occur at exhaustion.

## 5. Live data and reliability
Reuse read-only ProjectX REST authentication, contract search and historical bar retrieval for warmup. Verify current API access and active contract; use supported MarketHub streaming if available, otherwise documented rate-limited polling. Aggregate or reconcile completed candles; maintain sufficient warmup for all timeframes. Use UTC internally and America/New_York for sessions. Handle duplicates, gaps, out-of-order events, rollover and reconnect backfill. Never mix contracts silently. Validate freshness and bar completeness before advancing setup state. On stale feed, suppress actionable alerts and visibly mark existing levels stale.

Handle GatewayMarketDataReplaced by reconnecting/resubscribing without unnecessary login; HTTP 429 by closing unused connections and backing off; GatewayLogout by reauthenticating before reconnecting. Confirm against current provider documentation. Keep secrets in environment or protected local configuration; never commit or expose credentials. No order/account endpoints needed.

Proposed schedule: warmup before 07:00 ET; refresh every five minutes until 09:00, then each completed 1m candle through the open and configurable session end (initial proposal 11:30). Preserve 09:00, 09:25 and 09:28 snapshots. Do not wait for a manual request. Faster provisional updates may display but must not advance confirmed state. Measure observation-to-display latency rather than promise a fixed speed.

## 6. Shared interface (proposed v1 contract)
Publish atomic latest JSON plus timestamped snapshots. Agree schema with all agents before implementation; reuse existing schemas where compatible. Required fields: schema_version, snapshot_id, sequence, as_of_utc, symbol, contract_id, feed_status, last_completed_bar_utc, timeframe states, signed SNR readings, preferred/alternative scenarios, setup status, confirmations, invalidation, levels and zones. Each drawing has stable id, type, label, lower/upper price (equal for a line), timeframe, scenario_id if relevant, status and source. Include data quality and stale reason. Missing values are null; reject malformed or out-of-order snapshots. Exact schema and fixture must be versioned in trade-alerts and referenced by other repos. No credentials or account information in payloads.

Chart integration: current documented permission covers local horizontal drawings only, no network requests, no reading trade/account/market data. Start with paste/import of labeled prices; update only extension-owned drawings and never touch orders or user drawings. Test chart API compatibility, timeframe switching, symbol mismatch and reload. Zones, SNR overlay and automatic external delivery require technical verification and scope approval before implementation. Until approved, show zones/SNR on independent dashboard and import lines manually. Do not bypass platform restrictions.

Telegram: optional concise WATCH/READY/ENTRY VALID/INVALIDATED and target-reached notifications, deduplicated by scenario and event; stale warning takes priority. Do not imply execution. AI may summarize deterministic facts but cannot invent or change numeric levels.

## 7. Delivery and acceptance
A. Audit current main, rules, open PRs, schemas, tests and existing live orchestration; record conflicts and baseline. B. Prove read-only API auth, correct active MNQ contract, warmup and fresh completed candles; test reconnect and stale behavior. C. Verify SNR parity against original Pine with identical candles and warmup; test sign, threshold, zero ATR and missing values. D. Build continuous state/plan refresh and dashboard; demonstrate 09:25/09:28 updates, both scenario paths and invalidation; preserve prior snapshots. E. Complete chart diagnostic and local import with synthetic fixture; test idempotence and ownership. F. Run shadow/paper sessions, compare automated vs manual analysis and log latency, false/missed confirmations, target touches, MFE/MAE where defined. Proposed initial observation period: 20 sessions, not proof of edge. G. Review approved automatic chart delivery only after scope clearance. Historical research and Rust optimization deferred; profile only if measured live bottlenecks warrant it.

Acceptance: no lookahead; no entry-valid on incomplete/stale bars; no arbitrary targets; no duplicate drawings or alerts; no order actions; no secrets in logs; recovery after restart; visible freshness; tests and reproducible evidence for each milestone. Preserve existing research behavior and use opt-in live changes. Do not run expensive remote experiments without explicit authorization.

## 8. Trading Coach, Market Replay and Session Review (v1.1 addition)
User approved this module on 2026-12-11. See [detailed module specification](Trading%20Coach%20and%20Session%20Review.md). Implement in trade-alerts. Start permitted candle and as-of snapshot recording during live data integration, not after the dashboard is finished. Add educational mode, blind causal replay, manual journal/CSV execution import, deterministic review metrics and optional evidence-grounded coaching. Review decision quality rather than P&L alone. Verify retention and privacy permissions; optional read-only execution history requires separate authorization. No automated orders or expansion of topstep scope.

## 9. Local-first deployment (v1.2 addition)
The user no longer has the former VPS. Do not instruct them to use SSH, /docker/trade-alerts or systemd for current setup. Confirm local OS, shell, repository checkout, Python environment and secure credential availability first. Provide native local commands, a simple start/stop workflow and restart recovery. Existing VPS scripts remain historical/optional. Keep data services on loopback, monitor disk and memory, and mark feed gaps after sleep/shutdown. Consider hosting later only if needed and permitted; no VPS purchase is required for initial development.

## 10. Primary instrument — MNQ (v1.3 addition)
The user trades MNQ, not NQ. Default all live data, charting, analysis, fixtures, replay and review to the exact MNQ contract. Preserve the existing MNQ default if present; supersede earlier NQ-only instructions. MNQ tick size 0.25, USD 2/point and USD 0.50/tick; verify contract metadata before financial calculations. NQ is a distinct instrument and may only be used as explicitly labeled optional context. Do not silently substitute its candles or volume. Historical research instrument provenance remains unverified; preserve archived results and audit actual contract IDs and multipliers before interpreting them. See [MNQ primary instrument decision](../30-Decisions/MNQ%20Primary%20Instrument.md).

## 11. References and open decisions
Repository sources reviewed in this conversation: https://github.com/jenozu/trade-alerts/blob/main/REPOSITORY_STATE.md ; https://github.com/jenozu/trade-alerts/blob/main/docs/LIVE_EXECUTION_ASSISTANT_ROADMAP.md ; https://github.com/jenozu/topstep ; https://github.com/jenozu/trade-brain . Existing source excerpts were inspected, not executed. Current API connectivity, original Pine parity, chart compatibility, local environment readiness and expanded extension permission remain unverified. Dashboard framework, precise schema, zone ranking, refresh end time and delivery transport are proposed or open. No repository changes are made by this specification.
