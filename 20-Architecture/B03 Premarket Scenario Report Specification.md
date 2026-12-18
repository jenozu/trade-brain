---
type: architecture
status: draft
created: 2026-12-17
updated: 2026-12-17
confidence: observed
tags: [mnq, live-first, mvp1, b03, premarket]
---
# B03 — MVP1 Premarket Scenario Report Specification

**Documentation checkpoint only.** Report is an informational, local, immutable as-of preparation aid for manual analysis, not a signal, order instruction, currentness certificate, or release approval. No strategy rule, new computation engine, scheduling, transport, persistence permission, live testing, chart activation, or application change authorized here. B03 remains unchecked until coordinator accepts applicable implementation/evidence. The proposed projection and tests below are not implemented or executed.

## 1. Authority and inspected baselines

- [Master Completion Checklist](https://github.com/jenozu/trade-brain/blob/4ae0f6e25de780a45153a721740d7dc630997467/70-Project-State/Master%20Completion%20Checklist.md): Phase A accepted; B01–B03 not accepted at initial read (B01 accepted during this assignment; see reconciliation below); manual-only, practice/synthetic first; B03 specifically calls for supported HTF/intraday context, signed SNR, eight session levels, existing validated significant structure/liquidity, confirmation/invalidation, manual fallback markup and withholding unapproved cases.
- Accepted A07 [PR43](https://github.com/jenozu/trade-alerts/pull/43) @ `39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b`, unmerged, synthetic/mock scope. Coordinator records 15 applicable hosted workflows successful, not live or desktop certification. Source inspection at that exact pin, not a new execution.
- B01 [PR44](https://github.com/jenozu/trade-alerts/pull/44) @ `43d30e93ed7c4ce343d507702d17c4b67d69317a`, draft against A07. Independently queried four hosted PR workflows, all success: 49992639146, 49992638970, 49992639008, 49992639003. B01 agent reports 24 local focused tests, build and browser verification; not independently run here. Synthetic runtime can exceed its 30s request deadline; no deadline relaxation. B01 now coordinator-accepted at the same exact head; see reconciliation below.
- B02/B08 calendar evidence [Trade Brain PR4](https://github.com/jenozu/trade-brain/pull/4) @ `96b2757ff7a977439ec4c6b1588b06bd8767b4f8`, evidence preparation accepted, not permission to activate closures. No B02 application branch found by targeted branch search; unpublished work unknown.
- C01 [Trade Brain PR5](https://github.com/jenozu/trade-brain/pull/5) @ `72f2e81de6cbd565d84e5f54246bfa6686cb926b` working register, all 29 decision IDs recorded, batch 1 awaiting explicit approval. No new policy approval inferred.
- Original strategy: directly read pinned [historical playbook](https://github.com/jenozu/trading/blob/a660e24198c2fd5a2783b40f5d5af66cb31732fa/docs/strategy.md), [[Live First Strategy Framework]], [[Original Signed SNR]], [[Premarket Breakout]], [[Market Structure]], [[Original Strategy Sources]], and the [original requirements reconciliation](https://github.com/jenozu/trade-alerts/blob/3f31489a64632961821602c8b4c231096d5f0b1c/docs/audit/ORIGINAL_STRATEGY_RECONCILIATION.md) from accepted audit PR35. Raw playbook/chat/PRD/rules/outline files are represented through the prior source review and audit crosswalk, not independently reread in this pass; targeted Library search returned the Pine audit rather than raw originals. No raw private examples copied. The current specification and recorded explicit decisions govern; historical 50-point aspirations, stop caps, VWAP/ORB, alternative ranking and illustrative JSON entry/SL/TP1–4 are not approval for new policy.

Source shorthand: all A07 paths below are relative to [accepted tree](https://github.com/jenozu/trade-alerts/tree/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b); all B01 paths to [candidate tree](https://github.com/jenozu/trade-alerts/tree/43d30e93ed7c4ce343d507702d17c4b67d69317a).

## 2. Product boundary and report flow

One explicit manual refresh (B01) → one causally eligible canonical publication → one detached report projection bound to that exact publication and request → read-only dashboard/history. Do not run a second analysis pipeline, recompute SNR, fetch another provider frame, or join a later /api/state response to an earlier request. B02's independent current context is a separate dashboard panel, not a replacement for frozen report data. B01 remains owner of request lifecycle; B03 only proposes an additive content projection at completion. No changes to canonical snapshot/recording schema or B01 completion semantics without dependency review.

Three separate concepts:
1. Market context: what the validated evidence describes at cutoff (HTF structure, local momentum, levels, evidence and their provenance).
2. Conditional scenario: a supported hypothesis and what evidence is observed, missing, contradicted or still required. No promise of direction, likelihood or execution.
3. Actual entry confirmation: only a separately authorized, candidate-specific causal ordered strategy evaluation can qualify; current reports never supply it. The legacy engine's state is not a B03 authorization. MVP2 C02/C04/C05 own full validated entry semantics and monitoring.

Keep manual new-entry window [09:30,10:30) America/New_York separate from report request/observation timing. Pre-open reports cannot certify an entry; no auto 09:25/09:28 refresh, no post-window entry, no inferred position, no recommendations, quantities, risk sizing, order buttons, notifications, or market-data export. No Barchart, historical batch backtest, coach, new provider, or AI dependency.

## 3. Existing implementation versus required work

| Capability | Verified by source inspection | B03 gap / ownership |
|---|---|---|
| Canonical snapshot | `src/live_contracts.py` validates snapshot, scenario, levels, drawing, evidence, timestamps, sequence and origin. `src/live_first_analysis.py` builds detached snapshots after validation. | Use canonical validators and identity; do not clone analysis or weaken contracts. |
| HTF structure | `live_first_analysis.py:330–367`: legacy aggregate `htf_context`, 1m internal trend, per-frame structure observations for configured 15m/30m/1h/4h; `bias.py` also supports 1d but adapter skips TF outside canonical six. | Display per-frame evidence and label aggregate legacy; Daily standalone unavailable unless separately validated/approved contract. No invented HTF hierarchy. 5m SNR not structural trend. |
| Momentum | `timeframes[tf].snr`; 1m completed direction populates `ltf_momentum`, `alignment` is only HTF aggregate vs 1m. `runtime_snr` / `display.warmup_snr` provide independent readings, bundle provisional SNR / alignment. | Six explicit rows and availability; separate structural alignment and momentum. B02 owns independent readiness. |
| Session levels | `src/contextual_publication.py`, `src/independent_chart_levels.py`, runtime atomic `display.contextual_levels`. Sidecar has exact identity, cutoff, readiness/coverage, paired canonical level+drawings. | Use sidecar authoritative for eight; no fallback to less strict legacy extrema. Preserve independently fresh context even when full strategy unavailable. |
| Structural/liquidity | Snapshot `support_resistance`, `liquidity`, `fair_value_gaps`, `draw_on_liquidity`, observations. Sidecar accepts selected canonical S/R and liquidity IDs only. Legacy generic S/R tagged 1m, DOL omitted when TF unknown, FVG lifecycle materialized as-of. | Report existing selected validated structure; no automatic significance ranking, no inferred OB/IFVG or fabricated TF; unavailable without authorized selection. |
| Scenario | Adapter `_adapt_scenarios` (443–568) exposes preferred/alternative, IDs, direction, family, confirmations, observations, invalidation text, entry/stop/targets and risk warnings. Legacy planner and `live_setup_state.py` advance state with some generic flags including CHoCH/recent BOS; adapter warns target/risk policy pending. | Not sufficient for linked displacement/retest/MSS/micro-BOS proof or approved significance/precedence. Safe filtered informational projection; suppress unsafe rank/state/entry/stop/targets. C01/C02 resolve policy and evidence links. |
| Dashboard | `dashboard/src/main.tsx` ScenarioCard already shows legacy entry/stop/TP and checks; current workspace has context levels and SNR; B01 adds PremarketPanel independent of analysis. | Add frozen report section inside B01 panel (not duplicate live card). No raw ScenarioCard reuse, action/export callbacks or changing existing live panel under B03 spec. |
| Manual refresh | B01 `src/premarket_refresh_service.py` stores result metadata/readiness, NOT snapshot content, in memory max 50; POST and two GET routes. Legacy `premarket_refresh.py` comparison helper remains unchanged. | Capture immutable report projection at exact B01 completion. Can't reconstruct past content from latest data. No scheduling or disk persistence. |
| Safety | A07 original lease, provider deadline, independent sidecar, stale/no-analysis gates; B01 reuses runtime currentness, validates origin and sequence, rejects expired/stale feed. | No report may revive live authority. B06 owns chart transport and original server deadline/provenance; B07/B08 own integrated/Windows verification. |

## 4. Report contents (normative proposed presentation contract)

### 4.1 Header and readiness

Label **Premarket scenario report — informational as-of, never actionable** permanently, including history, loading/error and printable/on-screen manual reference views. Show exact MNQ contract name/id, rollover identity, trading date (Globex 18:00 ET rollover), analysis cutoff ET with UTC available, analysis time and requested/completed ET, latency, source mode (synthetic/mock/live as authorized), origin and snapshot ID/sequence. Show B01 lifecycle pending/completed/failed, latest report vs historical; latest means latest completed request, never current market state. Show completion-time readiness, coverage, warnings and missing reasons; separate provider currentness (live panel only) from frozen report. If rollover/disconnect follows completion, historical content remains fixed and visibly as-of; show mismatch/stale warning outside immutable content, no relabel as current. No real data capture or disclosure authorized.

### 4.2 Top-down context

| Layer | Report |
|---|---|
| Daily | Original external structural map intent; explicit unavailable unless existing validated separate daily evidence is supplied. Not a seventh SNR row. |
| 4h / 1h | Completed structural observations, separately, including known-at and evidence ID. Existing legacy HTF composite labeled as such, not session-bias recommendation. |
| 30m / 15m | Intraday structure and conflicts with higher frames, location and causal evidence, without automatic precedence or flip. |
| 5m / 1m | Local execution-context observations if actually published; 1m internal structure separately from 1m signed momentum; 5m structural state may be unavailable. |

Describe agreement/disagreement using explicit per-frame evidence, not a new weighting algorithm. Example synthetic: 4h and 1h bullish structure, 15m bearish CHoCH, 1m bearish SNR → show conflicting/local bearish observations; higher context is unchanged absent separate validated HTF evidence. No inferred session bias or countertrend eligibility. Missing HTF vs neutral distinct. D02 hierarchy, D04 significance, D05 swing/close qualification and D28/D29 location/supply-demand open. Use existing named dealing-range or PD evidence only if canonical and causal; no new range, no generic S/R relabeled OB, no entry-zone location inferred from current-price percentile.

### 4.3 Six signed SNR rows

Exactly 1m, 5m, 15m, 30m, 1h, 4h, in that order. Show completed value (sign retained), canonical direction, change and slope where present, completed candle timestamp, known-at, availability reason, optional separate provisional preview (visually labeled and excluded from confirmations, completed history and alignment). Existing approved formula (Close − Close[14]) / Wilder ATR(14), SMA-14 seed then RMA, strict >+1.25 bullish, <-1.25 bearish, inclusive neutral otherwise. Classify using canonical unrounded value; display rounding never changes label (increase displayed precision or add boundary note if visually ambiguous). Zero ATR, history gap/insufficient seed or unavailable not zero. Completed observed reading needed; no historical seed-only current or context. Change current−prior; slope (current−three bars ago)/3 are existing engineering descriptors, not original Pine gates. Use same-contract validated seed/observed fallback per A05; no cross-contract stitching, no automatic omissions, CME-aligned 4h. Preserve six-frame reference acceptance scope, not a parity claim.

When B02 supplies validated independent completed warmup values, show them in live context even if full analysis unavailable. For a completed B01 report use only same-publication readings; snapshot and warmup disagreement is a reason to withhold affected row/scenario, not silently select the more attractive one. At the inspected B01 pin, if B01 cannot complete while warming, no full completed report: independent panel remains visible. B02 is now authorized to design explicitly distinct partial informational reporting; do not change B01 full-analysis completion semantics or count partial as full. Reconcile its final contract before B03 implementation. Label existing group alignment only if explicitly supplied with its definition; D19 proposal for two groups is not new policy. A07 aggregate HTF/1m alignment and group SNR alignment must not be conflated. No SNR-only direction, reversal, score, or mandatory veto.

### 4.4 Eight session levels

Always render eight labeled slots, paired by independent sidecar readiness. Fixed ET half-open windows, independently converted for DST; London is fixed ET.

| Level pair | Window | Finality |
|---|---|---|
| PDH / PDL | Prior RTH [09:30,16:00) | Available at next Globex open 18:00 when covered |
| London high / low (LOH/LOL) | [02:00,05:00) | 05:00 when covered |
| Overnight high / low (ONH/ONL) | Prior 18:00–09:30 | 09:30 when covered |
| Premarket high / low (PMH/PML) | [04:00,09:30) | 09:30 when covered |

For each: canonical ID, label, exact tick-aligned price or null, window/trading date, status final/developing/unavailable, freshness-at-cutoff separately, known-at, expected/observed/missing minutes and first missing/reason; preserve previous RTH date. Before window starts unavailable, developing only from valid completed received 1m prefix, final only with required complete coverage. At 09:28 PM/ON are developing, not final. No fabricated candles, fallback older RTH, provisional extremes or unverified closure permissions. Missing minute only affects intersecting windows. Stale as-of values can be shown only with historical qualification; no active drawing or export. B02 calendar applicability separate from candidate evidence; A05 conservative fallback and disabled optional exception unchanged. Asia/weekly/cash open/OR are not one of eight; no substitution or extra mandatory level.

### 4.5 Significant structure and liquidity

Use only canonical IDs in an explicitly selected and validated sidecar `entries` (categories support_resistance/liquidity) or separately validated, explicitly authorized context objects from same snapshot. Pair selection with evidence and source; preserve exact zone lower/upper, type, source timeframe, lifecycle/status, available-at, and drawing ID where applicable. Retain selected session lines independently of structure. Where a canonical FVG/DOL is supplied without approved significance selection, it may be disclosed as an **unranked existing observation**, not a significant level or target; do not silently promote it to selected structure. Show active/mitigated/swept/broken/invalidated state faithfully, never resurrect expired object as active. Null/no authorized selection = unavailable; empty evaluated selection = none. Sidecar `structural_unavailable` shown. No proximity/age/weight ranking, merging overlaps, inferred institutional order flow, target count or general swing detection; D04/D05/D10/D16/D17/D29. Existing legacy DOL is possible objective, not a guarantee or proof of reversal. No target/entry/stop price panel in MVP1 report.

### 4.6 Conditional scenarios and invalidation

Maximum two candidate slots from existing `preferred_scenario` and `alternative_scenario` (0, 1 or 2); preserve candidate IDs and source slot internally. Do not label "more likely", probability, preferred trade or force an opposite case. Use "Conditional observation A/B" in stable source-slot order; if D11 ranking unresolved no preferential styling. If candidate lacks validated meaningful location, direction/family, candidate-specific supporting evidence, or depends on unapproved policy, withhold hypothesis rather than invent it. Can show a separate generic family education/checklist with no direction or candidate price; explain withheld reason. A07 schema validity is necessary, not sufficient for strategy fidelity.

| Family | Descriptive condition sequence, not new algorithm |
|---|---|
| Reversal / rejection | Meaningful known level → sweep/reclaim → opposite displacement → qualifying MSS → matching later retest holds. Historical displacement-created FVG/OB relationship matters; exact reclaim, displacement, shift, retest identity/expiry open. |
| Continuation / breakout | Meaningful known level → decisive displacement break → acceptance → retest holds → distinct subsequent micro BOS. Generic continuation, wick, reused BOS or retest alone is insufficient. |

Mirror directions without manufacturing a second scenario. Long/short describe hypothesis direction only, not call to act. Each step has a fixed descriptive label, status observed / not yet observed / contradicted / unavailable / policy pending, evidence IDs and observed/available time, exact level/event/zone linkage where supplied. A completed canonical legacy check can be described explicitly as "legacy transition observed" only; do not upgrade generic CHoCH/recent BOS/FVG flag into verified MSS, micro BOS or candidate-specific retest. If evidence linkage/approval missing, mark policy pending/unavailable; no green confirmation banner or ENTRY VALID/READY/HOLD OFF signal. Even a future fully evidenced chain is displayed as historical observations and never entry authorization. No retest = no entry confirmation; no automatic flip after failure. Sweep alone not reversal, touch alone not break, pivot only after right-side confirmation, no same-candle creation as later retest. D06–D14, D28/D29 require explicit approval; B03 not C02 implementation.

Invalidation section: distinguish source candidate-specific invalidation condition text (unverified legacy description when appropriate) from observed event and time. Require candidate/event reference, same cutoff, exact known-level association and completed evidence; show "invalidation criteria pending owner definition" for unresolved wick/close, retest failure, expiry, DOL change and rearm. A price touch is not a structural invalidation or fill. If evidence shows invalidation of a validated candidate, mark historical thesis contradicted/invalidated; do not recast as opposite scenario. Do not extrapolate absent evidence. Feed loss, stale snapshot, expiry, contract/session mismatch are data-quality reasons to withhold, not market thesis invalidation. D14 governs. Stop/target/risk legacy numerical outputs suppressed (D15–17/D28); no fixed 25/50/75/100 targets, no squeezed stop, no recommended orders or position management. Confluence score not probability and not a confirmation substitute.

## 5. Proposed data contract (additive, not implemented)

Existing B01 envelope remains source of lifecycle: schema_version (currently 1.1.0), request_id, trigger, requested_utc, deadline_utc, completed_utc, latency_ms, baseline_snapshot_id, status, failure, last_rejection, historical, actionable=false; result currently contains snapshot_id/session_id/sequence/trading_date/analysis_cutoff_utc/analysis_at_utc/runtime_status_at_completion/contract/contract_identity/readiness. GET /api/premarket and GET /api/premarket/refresh/{id}; POST JSON /api/premarket/refresh remains manual, duplicates coalesce. No new endpoint needed in proposal; additive nested result.scenario_report with own version; B01 owns final naming/schema compatibility. Do not add current field. Unknown version fails closed for content, not fallback to raw legacy scenario.

| Proposed projection field | Source and required validation |
|---|---|
| report_version, request_id, source_ref | Versioned local display schema; source_ref copies B01 identifiers, exact full canonical instrument identity, analysis origin, dataset provenance, snapshot schema, cutoff, sequence, trading date, analysis time; compare against same bundle and sidecar. No credentials/provider payloads. |
| context_status, readiness, warnings | Frozen completion-time market and strategy health, explicit per-section reason. Separate absent/not evaluated/empty/stale/unapproved. No global readiness claim. |
| structure_context | Explicit Daily/4h/1h/30m/15m/5m/1m slots, nullable observed label, evidence ref, known-at, source; legacy aggregate separate. |
| signed_snr | Six keyed rows of validated Reading (value/direction/change/slope/candle_utc/available_at_utc/completed/availability), optional isolated provisional reading; exact source path and seed/coverage diagnostics only if supplied. |
| session_levels | Eight fixed keys, canonical level or null, per-pair sidecar readiness coverage/reason, market-feed-at-cutoff and prior RTH date. No duplicate pair or mismatch. |
| selected_structure, other_observations | Nullable selected list and unranked canonical observation list; IDs, zone bounds, TF, source, lifecycle, known-at and evidence refs. No raw engine payload storage. |
| scenarios | 0–2 filtered items: source candidate_id, source_slot, family/direction, authorized location ref, descriptive evidence refs and missing/pending steps, conditional invalidation text/evidence and blockers; withheld reasons without unapproved price/direction/rank. |
| evidence | Detached minimal canonical observation subset (id, kind, description, observed/available time, completed, candidate/object link only when proven). Every displayed ref resolves; no future, provisional or unrelated evidence can qualify a step. |
| actionable | Literal false invariant at both envelope and projection; no current, entry instruction, alert, order, chart/export payload, account, stop/target recommendation. |

At B01 completion, under its ownership/lock or equivalent atomic boundary, capture a detached projection from the exact validated publication passed to completion, not mutable references or subsequent reads. Validate bundle, expected engine origin, canonical identity, cutoff, sidecar and SNR provenance, ordering and evidence. Preserve original B01 currentness/deadline/receipt checks; no lease extension on projection, read or retry. If projection validation fails, retain B01 metadata status unchanged and return explicit unavailable content/reason; do not manufacture completed scenario or replace historical report. Pending/failed result has no new report. Once completed, content immutable for retained lifetime; only envelope historical flag may change on newer completion. A failure does not replace latest completed report. Eviction/restart follows B01 in-memory behavior; missing content explicitly unavailable. No separate recording/export, no actual data to repository/log/third party. B03 must not make a retained report eligible for Topstep; B06's current lease/provenance is independent.

## 6. Dashboard layout (proposed)

Use existing Live Trading PremarketPanel; header with refresh/status/time/contract and persistent informational warning; separate from live banner and live chart. Below: concise top-down context and conflicts; six SNR rows; eight session reference rows (four pairs) with badges/text for developing/final/unavailable and coverage; selected significant structure and optional unranked observations; zero–two neutral conditional cards with observations, missing conditions, invalidation and withheld explanations. Expand provenance/evidence details, not another analysis call. Latest and historical request selector reads stored projection only. Empty/loading/error sections remain visible; show old report alongside failed/pending request without suggesting old content updated. Mobile stacked cards, keyboard accessible controls, text labels not color-only, no clipped prices, horizontal scroll only where needed; educational explanation can expand without changing data.

Manual fallback markup: on-screen text-only reference list of eight levels and selected validated structural lines/zones with exact bounds, IDs, source, status and as-of cutoff; unavailable levels explicitly omitted from any price list but remain labeled. User can read these for manual chart reference if automatic plotting unavailable; no executable chart payload, file export, copy-to-broker control, automatic sync or active mutation. Historical values clearly labeled, not current references; stale/nonmatching contract blocks active markup eligibility. No B03 plotting capability or assertion B06 is ready. Avoid existing live ScenarioCard's entry/stop/TP controls and green READY cues in report. Proposed no-analysis mock: "Full analysis unavailable — 4h history insufficient. Current context is shown separately. No completed scenario report." No actual market prices or personal records in fixtures.

## 7. Deterministic acceptance plan (proposed, NOT run)

Use synthetic/mock exact-contract bundles, injected clock, fixed ET dates (winter/summer DST examples), canonical validators, deterministic fixture IDs; no actual provider/history, no new backtesting or model inference. Test projection pure function, B01 integration, dashboard browser and shared regressions at final coordinated pin. Compare normalized deterministic output; assert exact timestamps/IDs and immutable content, not just screenshots.

| ID | Fixture → required oracle |
|---|---|
| B03-01 | Pending/manual duplicate → same B01 request, no report before eligible publication; failure/no latest → explicit unavailable. No auto schedule. |
| B03-02 | Eligible completed snapshot/sidecar A then B / repeated GET → A frozen; B latest, A historical only; failed C leaves B latest. Mutation of input after capture cannot change A. |
| B03-03 | Same-time wrong contract/rollover/session/sequence/cutoff or unknown origin, missing sidecar → reject mismatch/withhold affected content; never combine old/new publications. |
| B03-04 | Deadline boundary, stale/disconnected publication, expired original lease, reconnect, retained identical prefix → B01 fail-closed preserved, no report grants action; no lease renewal. |
| B03-05 | Full strategy warmup 4h unavailable but valid independent rows/levels → live context still displayed, B01 cannot falsely complete a full report; explicitly distinct B02 partial context may be shown under its approved contract, never as full report. |
| B03-06 | Six SNR rows values at ±1.25, just above/below, zero, null and display-rounded near thresholds → exact canonical labels, null distinct, fixed order, no seventh row. |
| B03-07 | Provisional direction changes opposite completed; seed-only reading, gap, wrong seed contract → separate preview, no completed promotion; missing explicit, no entry. |
| B03-08 | Bullish 4h/1h, bearish 15m CHoCH and 1m SNR → separate labels; no session bias flip, no forced candidate. Missing Daily/5m structure → unavailable. |
| B03-09 | 04:59/05:00, 09:28/09:30 ET valid completed prefix → London developing/final; PM/ON developing/final; eight rows, exact PD RTH and rollover. |
| B03-10 | Missing minute in only one pair or overlapping windows, duplicate/off-grid/provisional late received bar → affected readiness only; no fabricated final, future suffix can't affect cutoff. |
| B03-11 | DST winter/summer, prior RTH holiday/shortened unknown closure, wrong trading date → canonical sidecar windows, conservative unavailable; no new closure permission. |
| B03-12 | Authorized selected S/R/liquidity vs null selection/empty evaluated selection, invalidated and same-price distinct IDs → exact lifecycle/provenance, no significance inferred, null ≠ empty; unknown TF withheld. |
| B03-13 | Unranked FVG/DOL, unknown OB, no approved range → no promotion to selected structure, target or entry; absence reason. |
| B03-14 | Reversal mirrored sequences with linked evidence versus sweep-only, CHoCH-only, generic flag, wrong/old/same-candle zone → descriptive observations only; missing/blocked steps, never ENTRY VALID; unresolved C01 definitions withheld even if legacy flags green. |
| B03-15 | Continuation mirrored break/accept/hold plus distinct later micro BOS vs no/reused BOS → missing/blocked step, no entry or recommendation. Event IDs must distinguish original break and later BOS. |
| B03-16 | Zero/one/two candidates, rank swap, unsupported family, absent location, high legacy score → no forced alternative/rank/probability; stable source IDs, withheld policy-dependent hypothesis; no score bypass. |
| B03-17 | Candidate A invalidation vs unrelated B event, touch vs validated close invalidation, feed loss → separate observations; no false invalidation or auto flip, no inferred fill. |
| B03-18 | Pre-open 09:29:59, open 09:30, end 10:30, later as-of → report informational at all cutoffs; entry window not extended; no scheduler. |
| B03-19 | Candidate raw ENTRY VALID/READY with legacy stop/TPs and validated snapshot → projection never actionable, no raw rank/state/entry/SL/targets/alert/plot/export payload; no recommendation even with all observations. |
| B03-20 | Unknown projection version, missing evidence reference, future availability, invalid bounds/NaN, malformed section → withhold safely with reason; no fallback to raw candidate. Valid unaffected context preserved. |
| B03-21 | Future-suffix and late-receipt invariance; serialized output read after rollover/restart/eviction → identical retained report, unavailable after loss, no refetch/reconstruction from current feed. |
| B03-22 | Browser pending/failed/complete/history/rollover/warmup/stale at desktop/mobile, keyboard → visible as-of warning, section reason, rows, no actionable control or stale chart mutation; current live context independent; manual list only. |
| B03-23 | Synthetic refresh slow beyond 30s → honest timeout, no extended lease or deadline, no duplicate work. Measure B08 end-to-end separately; no performance guarantee. |
| B03-24 | Privacy/shared contract regression → no disk capture/actual data logs, transport, provider/account calls, canonical snapshot modifications, chart export, test weakening. Preserve A06 workflow quarantine and applicable CI. |

Run affected deterministic tests first; coordinate final applicable full/shared and browser suites under reviewed CI plan (A08 proposal not yet implemented); no earlier SHA result counted for later code. B08 actual Windows/read-only provider acceptance separately authorized; this report specification does not establish B08, performance, profitability or live readiness.

## 8. Dependency coordination and release gates

| Workstream | Handoff / required agreement |
|---|---|
| B01 PR44 | Own lifecycle and routes. Capture frozen minimal content at same completion, version additively; no B03 code until accepted B01/B02 coordinated baseline and owner/coordinator assignment. Confirm retention/atomicity and failure semantics; no independent refresh service. Existing 30s timeout preserved. |
| B02 | Own independent SNR and contextual sidecar currentness, observed-only data, calendar/coverage, exact identity, warmup, stale/rollover and atomic publication. Supply stable same-cutoff evidence and reasons; no forced full analysis during warmup. Calendar PR4 is evidence only. |
| C01 PR5 | Keep D01–D03/D19 established portions; resolve D02/D04–14/D16–20/D28–29 relevant policy before using dependent hypotheses; D15/17 risk and D25 drawing scope also remain. C01 owns approval register; B03 cannot mark new rules accepted. Later C02 validates candidate-specific evidence, C04/C05 entry state. |
| B06/B07/B08 | Manual reference fallback only; B06 owns absolute original server deadline, provenance and drawing sequencing; B07 integrated safety, B08 exact final Windows acceptance and performance. No chart transport/activation or actual provider run. |
| Coordinator | Reconcile accepted dependency pins and explicit policy, approve narrowed report contract and assign isolated implementation if appropriate. Keep checklist unchecked until applicable implementation and verification. No merge. |

Open decisions are intentionally withheld, not design blockers for displaying verified context. For content-only MVP1, proposed safe defaults: no ranking, no actionable scenario price instructions, no new significance or hierarchy calculation, no storage, no auto schedule; require coordinator review of these presentation choices (not trading rules). Any change to baseline or owner approvals requires delta review and fixture update before implementation. No additional scope or parallel competing changes.

## 9. Concurrent Coordinator reconciliation (2026-12-17)

Main advanced during publication to [47dc11904a1b729ab6e96bdb376bea79c0f47860](https://github.com/jenozu/trade-brain/commit/47dc11904a1b729ab6e96bdb376bea79c0f47860); independently inspected the single checklist delta. B01 accepted at exactly the inspected PR44 pin, four workflows/six jobs successful per Coordinator; no new application changes. B02 is authorized from that pin for browser baseline, context-first independent SNR/context, explicitly distinct partial informational report, narrow measured optimization and CAL01–CAL12. Agent-reported 24/24 synthetic HTTP refreshes completed with warm p95 ~20–21s; browser latency not measured, not independent or release evidence. This supersedes the earlier unaccepted B01 status and the observed headless timeout limitation is not universally reproducible. Preserve B01 full-report acceptance, no timeout relaxation. B02 partial report contract is not yet inspected/accepted: require explicit partial vs full kind/readiness, own exact as-of source, no synthetic promotion, no conflation with latest full B01 report or entry eligibility. B03 consumes accepted B02 outputs without independently implementing partial refresh. Update B03-05/23 assertions against final B02 contract; no new policy. Main changed only checklist, no conflict with isolated new file. No rebase or merge required for this draft.

## 10. Coordinator handoff

B03 / MVP1 — specification prepared; implementation/acceptance outstanding.
Based on accepted A07 PR43 39a1fd38; B01 PR44 43d30e9 (four hosted PR checks independently observed green); C01 PR5 72f2e81; B02 calendar PR4 96b2757; Trade Brain main 4ae0f6e.
Existing analysis mapped to frozen B01 report projection, independent context, six SNR rows, eight session levels and conditional scenario/withholding rules.
24 deterministic acceptance cases specified, not executed; no application code, CI, provider, transport, recording or strategy changes.
Blockers: accepted B02 implementation pin (B01 now accepted), C01 unresolved policy and candidate-level causal evidence, B06 original lease/provenance for any future chart use.
Next: Coordinator review, reconcile dependency contracts, authorize isolated implementation only; no merge or live reliance.


## Owner-approved SNR presentation amendment — 2026-12-17

Owner-approved 2026-12-17 SNR presentation amendment (B03): replace proposed diverging bars with six fixed compact cards, ordered 1M, 5M, 15M, 30M, 1H, 4H; six across wide desktop, 3 columns × 2 rows smaller screens. Signed two-decimal values; classify unrounded values using strict +1.25/-1.25 thresholds, neutral inclusive; green/red/grey and explicit labels. Distinguish stale/provisional/unavailable, retain HTF/LTF momentum and independent entry confirmation status. Reuse original dashboard frame-grid where practical; no calculation, contract, strategy or activation changes. B03 dashboard owner (Trade Alerts PR51) implements on isolated branch, reconciles with accepted B02 before wiring; responsive desktop/mobile screenshots and boundary/state tests required. Specification amendment in Trade Brain PR9; no merge or completion authorized.

Acceptance: test exact ±1.25 and values immediately outside, signed rounding without reclassification, zero, missing/nonfinite values, stale and provisional states, fixed positions, responsive widths, and no SNR-only entry confirmation. Historical report readings retain as-of identity and never imply current readiness. Capture sanitized synthetic desktop/mobile screenshots. This amendment supersedes any conflicting visualization proposal.
