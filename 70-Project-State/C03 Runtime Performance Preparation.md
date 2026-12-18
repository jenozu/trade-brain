# C03 Runtime Performance Preparation

**Status: preparation only; implementation and acceptance unchecked.** 2026-12-16 ET. No application, provider, extension, workflow or other branch changes authorized by this document. No live data access, recording, or new provider sessions. This is a static source investigation and benchmark specification, not a measured combined-runtime performance report. No additional development phase or approval gate.

## 1. Evidence register and checkpoints

| Source | Exact inspected checkpoint / scope |
|---|---|
| trade-alerts [PR43](https://github.com/jenozu/trade-alerts/pull/43) | integration/live-first-mvp1-combined, 39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b, open draft, unmerged; verified through PR metadata. All source line references below refer to this SHA unless otherwise indicated. |
| trade-brain main | bb77ad10d16ece7107ac7f5356721c3f57aed813; checklist, milestones, A06, architecture, independent context, known issues, original SNR and strategy framework reviewed. This is the documentation branch base. |
| A05 PR39 | 0afd8abf5f3821d9bc30188ded3216f6a2590318; LIVE_FIRST_SNR_REMEDIATION.md and A05_SNR_OWNER_POLICY.md. Historical measurement checkpoint da73af6771ca74c28835867839225f734bd4932e identified by milestones lines 42–45; commit existence verified, not a rerun or proof of exact local working tree. |
| A04 PR40 | 9e12f920178d48b329b2da3c0483513862dca47d; CONTEXTUAL_RUNTIME_P04_HANDOFF.md. |
| B08 | 47f1f558bbca379e64410be3bcb7d6250726d0d8, B08 Windows Acceptance Preparation.md; D1–D8 and M1–M10. |
| Calendar PR4 | trade-brain 96b2757ff7a977439ec4c6b1588b06bd8767b4f8, draft evidence document and CAL01–CAL12 reviewed; main accepts preparation, not activation. Original XLSX evidence not independently reopened here. CAL01–CAL12 remain B02/B08-owned. |
| Audit PR35 | trade-alerts 3f31489a64632961821602c8b4c231096d5f0b1c, original strategy reconciliation and PR handoff reviewed; earlier audit production SHA 027108f2ab62acfc59a7cb6c97bf6b51968882ec, not re-audited here. 29 strategy decisions pending in that handoff. |
| topstep | default branch claude/topstepx-auto-levels-917jaj, 556d75c3a20916a72b3e6db57f70d53eaed93dd8; tree/metadata inspected only, interface context based on A04/A07 handoffs; no extension audit or changes. |

PR43 reports A04 + A05 + A06 reconciliation, Windows 1270 passed/1 skipped, focused 147/1 skipped, six combined runtime tests, 14 browser fixtures and other browser checks. These are agent-reported, not rerun. Hosted runs independently queried at the pinned head: integrated application 49952665215, performance analytics 49952665133, coach 49952664844 and dashboard feature integration 49952664962 were in progress; A06 security 49952665101, independent levels 49952665341, live dashboard 49952664964, contextual publication 49952665307, signed SNR 49952665098, analysis 49952665251, journal 49952664974, Barchart repairs 49952665105, contracts 49952664948 and storage 49952665091 succeeded; history scan 49952665157 skipped. This was the initial point-in-time observation. At final readback, all 14 non-skipped PR-triggered workflows succeeded, including coach 49952664844. The separate manual redacted history scan 49952703928 was independently verified successful at the identical SHA. The skipped PR-triggered scan is not a pass; its separate manual run is the evidence. A07 remains draft/unmerged; coordinator acceptance is not implied. No runs triggered.

Concurrent main advanced to 45618c96c3e4fb779ac1d638e81ccfd74bbe8362 during preparation (two commits affecting checklist and milestones only). Latest milestone defers Trading Coach until explicitly revisited, and latest checklist preserves shared/overlay, Windows, replay and compatibility coverage. Dedicated coach-only checks may become optional/manual after accepted A08/A06-FU05 inventory; no CI changes or new coach work here. No overlapping document changes; branch remains based on original inspected main.

Source authority: original strategy framework and PR35 original-strategy crosswalk distinguish external structure/DOL, LTF momentum and confirmation; reversal and continuation are ordered, distinct families. Owner decisions govern unresolved location, retest identity, expiry and cadence. Do not infer strategy rules from a performance proposal. Signed SNR is descriptive context and not the legacy unsigned scoring metric.

## 2. Historical performance: what is and is not established

Source: [A05 remediation lines 208–226](https://github.com/jenozu/trade-alerts/blob/0afd8abf5f3821d9bc30188ded3216f6a2590318/docs/LIVE_FIRST_SNR_REMEDIATION.md#L208-L226), milestones line 42. Live read-only app with **sim subscription**, 2026-12-15 approximately 16:15 ET, versus baseline 6c89036d (no seed). Historical reported values, not independently measured.

| Metric | Baseline | A05 reported | Definition / caveat |
|---|---:|---:|---|
| Seed fetch + build | n/a | 40.0s | one-time, ~36 throttled REST requests; network vs CPU breakdown unavailable |
| First published bundle | 6.3s | 56.5s | baseline 4h warming, NO ANALYSIS; seeded all six available/gate ready. Not health endpoint readiness or equal workload |
| Processing per cycle | 1.0s median | 11.3s median / 11.5s p95 | baseline engine idle; seeded full strategy active |
| SNR share | 0.50s | 0.82s | seeded measurement described as synthetic same-size; not interchangeable with live stage timing |
| Full strategy | idle | ~10.5s | reported approximate share; no independent function-level profile |
| Publication age at poll | 1.2s median / 2.8s max | 1.1s / 2.6s | successful visible publication age, not all-attempt latency |
| completed_bar_expired polls | 0/209 | 169/253 (66.8%) | API status; can represent receipt deadline OR completed candle bound, not necessarily slow HTTP |

Exact historical hardware, Python/dependency versions, sample count of processing cycles, percentile method, raw timers, clock origin and raw poll sequence are not established by this table. Do not invent them. The cited checkpoint is reported by milestones; the later A05 doc preserves historical results, including older narrative about reviewed closures/59-minute omissions superseded by the owner policy at its top. Latest strict source governs. These timings do not prove 10.5s is greater than 15s: source receipt age before work + processing + time until poll can exceed the deadline. 169/253 is poll fraction, not cycle or trade failure rate. Compare identical histories, readiness and clocks on final combined head; repeat all timing categories, plus context-first and browser/plot metrics. Historical 10.5s dominates reported full-cycle budget; do not start with indicator micro-optimization. Earlier Known Issues dashboard figures (13.5–17s, ~2.28MB, PR36 555ms median/703ms p95) are separately reported historical observations, not current payload measurements.

A04 changed independent context construction, diagnostic-only gap handling, atomic sidecar, actual observation cutoff, unchanged-prefix retention and original lease/deadline protection. A07 retained A04 no-renewal and added A05 seeded minute boundary check, uses runtime_snr and exposes seed quality/context side by side. A07 does not eliminate the full legacy work or move contextual calculation ahead of it; confirmed below. Stale availability must be remeasured; no claim that historical A05 staleness persists at same rate or has been resolved.

## 3. Actual pipeline and dependencies

Source links use pinned [tree](https://github.com/jenozu/trade-alerts/tree/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b). Existing runtime:

```mermaid
flowchart TD
  A["Feed thread: source.step under feed_lock"] --> B["Discover exact contract / history / seed / hub / reconcile"]
  B --> C["CandleStore normalize, seal, health"]
  C --> D["Runtime thread: detached source.view + deadlines under feed_lock"]
  D --> E["Release feed_lock: Orchestrator.consume"]
  E --> F["Exact identity, seed digest, prefix/gap/receipt checks"]
  F --> G{"Retain eligible unchanged snapshot?"}
  G -- yes --> H["Return; no lease renewal"]
  G -- no --> I["Mark updating; retain old only until original lease"]
  I --> J["Full aggregation + seed join + signed SNR"]
  I --> K["Diagnostic-only: skip aggregation and SNR"]
  J --> L["ContinuousAnalysis.update; full strategy if fresh/ready"]
  K --> L
  L --> M["Canonical snapshot validation"]
  M --> N["Final prefix only: context from observed bars + canonical structural selection"]
  N --> O["Recheck receipt and completed expiry"]
  O --> P["Publication.set: atomic deep copy under lock"]
  P --> Q["API get: expiry + deep copy under lock; JSON serialization outside"]
  Q --> R["Dashboard poll / validate / render"]
  Q -. "Future approved B06 only" .-> S["Context projection / original deadlines / owned drawings"]
  F -. "Future B02 opportunity; not current path" .-> N
```

| Stage | Actual file/function and lines | Behavior |
|---|---|---|
| Provider / exact instrument | src/live_projectx.py:66–158 active_instrument, ReadOnlyREST; 159–262 MarketHub; 799–865 _discover/_connect/step | exact active MNQ metadata; generation changes on contract; sequential initial history then hub subscription then overlap reconciliation; regular rediscovery/reconcile |
| Candle normalization | live_projectx.py:271–279 candle; 444–652 CandleStore.ingest, _ingest_one, _seal_preview, reconcile, completed | completed authoritative REST rows, provisional stream, no silent correction; sorted validated series |
| Feed health and expected history | live_projectx.py:649–686 completed/health, 866–878 view | health calls completed, then view calls it again; gap/age/minimum check; detached payload |
| Seed | live_projectx.py:280–426 build_snr_seed, 746–798 _history/_seed | one-minute history plus five native TF cross-checks; longest validated suffix; regular schedule only |
| Threads | src/live_first_app.py:27–109 create_app/pump/worker | live pump and runtime share feed_lock; pump holds it during source.step including blocking REST/hub; runtime captures view and provider expiry then computes outside lock; stop.wait(interval=1) after work, not fixed-rate |
| Validation / scheduling | src/live_first_runtime.py:266–369 Orchestrator.consume | seed digest, metadata, full series & canonical byte prefix check; fail closed on changes; eligible retained shortcut; sequential catch-up prefixes, only final publish |
| Session alignment | src/live_contracts.py:38–154 session_bucket, candle_close, schedule; runtime:57–117 aggregate | UTC buckets 1m–1h; CME ET 4h including shortened regular 14–17 ET final; exact gaps and complete bucket membership |
| Signed SNR | runtime:118–237 seed_inputs, expected_observed_opens, runtime_snr; src/signed_snr.py:29–193 | validates seed/junction and all visible TF histories; ATR, slope, alignment; separate provisional; expected observed bucket check |
| Legacy strategy | src/live_first_analysis.py:68–103 _frame/legacy_features; 189–322 update | repeated candle normalization, coverage, legacy resample (different semantic path from signed aggregation), quality validation; HTF bias, sessions, VWAP, volume, unsigned SNR, swings, liquidity, FVG/PD arrays, structure, dealing ranges, DOL, scoring, market state, adapter |
| Structural selection | live_first_analysis.py:323–576 _adapt/_adapt_scenarios; src/market_state.py:309–553 build_market_state | canonical levels, scenarios, observations, drawing IDs and state; receipt-aware known-time calculation |
| Independent contextual calculation | runtime:405–419, src/contextual_runtime.py:14–106 observation_feed, selected_structural_ids, contextual_display; src/contextual_publication.py:11–72 publish_contextual_levels; src/independent_chart_levels.py:110–274 | full exact observed prefix; independent session windows/coverage, actual source feed; selected existing structural drawings only; seed excluded. Context is after strategy, shares same-cutoff snapshot identity; diagnostic path stale only |
| Schema and publication | live_contracts.py:279–362 and 469–581 validators; analysis:310–322; runtime:238–265 and 395–440 | validation before mutable state commit; snapshot validated again in orchestrator; 240-bar display tails per TF; atomic envelope bundle+display, no live recorder; original lease on retained envelope |
| API | live_first_app.py:137–146 state | Publication.get lease and copy; wall clock receipt and completed age guard; JSONResponse no-store |
| Browser | dashboard/src/main.tsx:25–48 Chart, 58–81 App | 1s after completion poll, 3s timeout; parse/validate, replace bundle, overlay selection; updating not actionable; no proof of actual rendering cost |
| Future extension | A04 handoff 13–15, A07 integration doc 95–121 | no active export; B06 must consume authenticated same-envelope provenance and original absolute deadlines, not reconstruct them from poll time |

The independent window calculator is independent of strategy validity, not independently scheduled today. When full strategy runs, it delays all new contextual values. The diagnostic branch publishes only stale window diagnostics when its narrow coverage exception qualifies; no fresh promotion.

## 4. Root causes: code findings versus timings

Rank by evidence and expected impact, not fabricated percentages. N = observed minutes, N_tf = completed TF count, G = FVG objects, W = configured tracking limit, A_i = active pools at row i, E = events, P = output payload size. Bounds exclude library internals unless inspected.

| Rank | Static finding | Scaling / resource | Confidence |
|---|---|---|---|
| 1 | ContinuousAnalysis.update:260–309 rebuilds frame, resampling, validation, all legacy features and market state on every fresh non-shortcut cycle, even with unchanged completed bars and changed preview. legacy_features:80–103 uses entire prefix. | At least O(N); many dataframe copies/scans; CPU/allocation candidate. Historical engine ~10.5s; no current breakdown | High existence; high historical priority |
| 2 | DOL registry snapshot materialization (dol.py:372–460) rebuilds registry, sorts events then iterates active pools at every row, retaining per-row DOLTarget lists. liquidity_registry.py:574 onward loops row/candidates. PD lifecycle (pd_arrays.py:285–410) scans forward per FVG/IFVG up to tracking cap. structure.py:224–267,303–340,431–488,544–585,644–683 row loops. | DOL O(E log E + N + sum A_i) plus registry build, memory O(sum A_i); if active population grows with N, potentially quadratic. PD O(G·min(W,N)), not unconditionally quadratic. Profile actual active counts, caps and call stacks. | High code existence; individual timing unmeasured |
| 3 | _history/_seed/_connect synchronous under feed_lock: 90-day exact-contract minute + five native requests, seed build, then connect/reconcile. | network throttling, normalization/aggregation CPU, blocking startup/lock; reported 40s. Cannot remove cross-check simply because minute data overlaps native TFs. | High |
| 4 | aggregate:57–117 regroups N rows for five higher TFs, validates all; signed_snr.py:43–147 recreates ATR/history state over each full TF prefix; seed_inputs validates seed each cycle. | O(5N + sum N_tf) before gap classification; history list copied up to 100 each available reading; seed digest/validation repeated. Historical ~0.82s SNR share only, do not infer aggregation breakdown. | High code / medium benefit |
| 5 | CandleStore.health & view: duplicate completed() sorting/validation; Orchestrator.validate_candle_series and canonical prefix serialization; engine.update:204–215 validation/prefix serialization; aggregate and context validate again. | sort O(N log N) per completed call, linear canonical copies; feed lock held for source work and view. Some validation is intentional trust boundary. | High existence / medium benefit |
| 6 | Catch-up loops over all newly completed prefixes; intermediate late prefixes not actionable. | k arrivals can repeat full scans O(kN + k²) for linear stages; engine gate disconnected for intermediate prefixes, so not k full strategy runs. Profile gap recovery separately. | High existence / impact workload-dependent |
| 7 | ContinuousAnalysis._history list (164–187, 314–322) appends canonical bytes every accepted update; _prefix full tuple, _records copied per update; Publication.set/get deep-copy under lock. | history growth proportional to total accepted updates × snapshot size within epoch (unbounded by explicit count there); P per copy, lock hold and serialization cost unknown. Verify retention consumers before changing. | High existence / unmeasured growth |
| 8 | API serializes entire current bundle each poll; browser parses/validates/render. | O(P); payload chart capped but snapshot objects vary. No measured lock wait, CPU, browser or disk breakdown. | High existence / low confidence benefit |

No evidence that live disk I/O is the primary bottleneck: recording prohibited; workspace and synthetic recording are separate. No evidence that GIL contention, rate limit, browser chart rendering or redundant REST requests beyond documented overlap are dominant; instrument before choosing. Full completed-series revalidation is currently needed at trust boundaries; reuse only validated immutable prefix with proved identity, not skip external validation.

## 5. Incremental calculation design (future MVP2, not implementation)

Reference is accepted full calculation on **same input prefix and as-of**, with identical causal order, receipt visibility, contract, calendar and config. Maintain full path as oracle and fallback. Use in-memory validated state; no actual provider market-data persistence. No rewrite. Let N grow in synthetic tests to expose scaling. Do not truncate ATR warmup or change seed choice to gain speed.

| Component | Initial state / append procedure | Correction, invalidation, restart and equivalence |
|---|---|---|
| 1m observed | Ordered immutable validated completed candles keyed by exact identity/open; coverage intervals, highest known receipt and source revision. On append validate new rows, predecessor, gaps and expected coverage; detect any old content/provenance change via trusted source revision/content, not timestamp. | Current provider correction requires restart/fail closed (live_projectx.step; runtime.consume). Do not silently support repair in C03. Approved new epoch rebuilds strict reference; rollover clears state. Compare validation reasons and exact prefix. |
| 5m/15m/30m/1h/4h | Use existing session_bucket and candle_close. Keep current bucket members, expected opens, first O/latest C, max H/min L, volume sum/availability, max received time. Append completed 1m, finalize only exact complete member set and cutoff; keep provisional computation on detached copy. Retain completed aggregate list and gap classifications. | Corrected constituent invalidates its bucket and downstream indicators/coverage. Rebuild from validated epoch/checkpoint or fail closed per existing policy. On calendar/gap/config revision recalc affected boundaries; DST/halt/shortened session must match full path. Exact OHLCV, known/receipt times and gaps; no partial bucket becomes completed. |
| Wilder ATR | First true range per reference, SMA14 seed then same recurrence with same floating-point operation order; retain last close, seed count/sum or list, ATR, last end and known time. | Earlier correction changes all subsequent ATR; replay from before earliest affected bucket with identical prior state, otherwise full rebuild. Never reseed rolling last 14. Gap classification/seed change invalidates. Restart recomputes; no cross-contract state. |
| Signed SNR and slope | Retain 14-close deque, prior 3 values, history tail (default 100), availability/gap/zero-ATR state, expected observed boundary, seed policy and max-known time. For new eligible completed candle use (close − close[14])/ATR14; compute change and (value−value 3 bars earlier)/3 with existing null rules. Strict >+1.25 / <−1.25, equality neutral. Preview uses temporary ATR/read without state commit; update alignment from six readings. | Missing expected observed bucket invalidates current even if no new candle; seed-only not current. Corrections replay downstream ATR and momentum; seed/contract/calendar reset. Preserve momentum-start semantics only as reference for disabled exception. Same-input ATR/SNR/change/slope absolute ≤1e−9 and exact direction/availability/known time/history, including near thresholds; no rounding to hide label difference. |
| Session levels | Cache validated window definition, expected opens, observed membership and extrema for PD/London/overnight/premarket; derive developing/completed state by actual cutoff. Keep finalized session result with exact provenance, independent of SNR. | Only current exact observed prefix; missing windows unavailable, seed excluded. Correction invalidates full affected window, not just append extrema (old max may disappear). Calendar, session/DST, new dataset/contract reset appropriate entries and IDs. Preserve stable IDs within canonical session, new IDs on epoch/session as reference. Exact prices to tick and missing counts/first missing/status. |
| Structure/PD arrays/liquidity/DOL | Start from full accepted reference; retain causal swing confirmation queue, active objects and IDs, lifecycle event times, active registry membership, ranking inputs; update on new visible completed data in existing event order. Retain rolling windows and higher-frame dependencies as actual config requires. | Do not implement until C01/C02 rules fixed and profile proves value. Correction or historical repair replay all affected downstream states; right-side pivot cannot exist before known time; full fallback if dependency unknown. Preserve every canonical selection, event ordering, tie-break, scenario evidence and known time. No replacement ranking. |
| Strategy transitions | Separate pure features from stateful evaluation, preserve exact cutoff, session, sequence/revision, scenario records, expiry clocks and new_bar logic. Reuse pure feature result only when its dependencies match. | Time/preview/session changes may require evaluation without new completed bar. Replay state from verified origin or fail closed; no duplicate events, no stale READY, no new triggers. C01/C02/C04/C05 own cadence/semantics. |

No persistence across restart until separately authorized; reset generation on rollover, recovery and policy changes consistent with reference. Warm restart may reuse synthetic in-process fixture state only for benchmark, not claim production restart cache.

## 6. Cache and invalidation contract

Suggested computational key: (source namespace, exact contract_id + contract_name + rollover_id + metadata digest, dataset/generation, session identity, TF, completed end, validated ordered content revision/digest including receipt/availability fields, observed versus seed namespace and seed provenance/policy digest, calendar/approved gap digest, strategy config digest, schema/algorithm version). Preview key adds provisional content/revision and receipt; time-sensitive read adds cutoff/expiry dependency. Never treat timestamp equality as identity. A digest calculated on every full prefix still costs O(N); future producer-owned append identity may be efficient only if every correction/conflict is detectable and boundary validation remains. Canonical digest semantics must match current exact byte comparisons; no unchecked hash supplied by untrusted provider. Bound cache by active generation, TF, object count/bytes; evict old immutable computations only where not needed by history/consumer. Track hit/miss and memory high-water.

| Change | Invalidate / re-evaluate |
|---|---|
| New completed minute | update affected completed aggregations + previews, coverage, derived SNR and dependent features; expected cutoff, expiry and publication recheck |
| Provisional revision | preview-only state; time-sensitive/current scenario presentation if existing policy depends on it; no mutation of completed state |
| Corrected minute, late repair or conflicting response | fail closed as currently required; invalidate generation and affected suffix, approved rebuild only; never silently overwrite prefix |
| Seed revision or provenance change | new epoch per Orchestrator.key; SNR recompute; never treat seed as observed context |
| Session change | close/finalize windows per accepted policy, switch session IDs/state and recompute dependent context; ATR continuation only if same exact contract and accepted reference permits |
| Rollover or metadata mismatch | reset all contract-derived state, refuse incorrect rollover configuration, no old drawing eligibility |
| Calendar/closure or strategy/schema/config change | invalidate affected state or entire generation, full reference fallback; never retroactively grant permissions |
| Restart/disconnect/reconnect | no persisted actual provider state, clear publication eligibility; new validated observation/epoch and coverage; use current recovery logic |
| Unchanged observation/user refresh | reuse computation only; original receipt/completed/lease deadlines unchanged; re-evaluate currentness/time gates; no renewed lease from repeated request |

Separate calculation result from publication authorization. Candidate carries immutable observation identity, cutoff, exact provider receipt, expected completed boundary and applicable original deadlines. At commit check generation/current ordering and all expiry guards against actual time. Expired value may be historical/as-of only where B01 explicitly supports it, never actionable or a plot authorization.

## 7. Independent context and scheduling

MVP1 opportunity: B02 should own a minimal context-first publication path that can construct and validate an eligible canonical NO ANALYSIS snapshot + sidecar from the same observed prefix and cutoff when full strategy is unavailable/busy, **if** compatible with accepted canonical/session identity. Existing runtime sequence diagram above is not this proposal. Do not attach a new sidecar to an older snapshot or reuse structural selections without validated same-cutoff provenance. A04 diagnostic-only gap branch remains stale-only. Preserve exact identity, per-window coverage, selected active canonical liquidity/SR, no new significance, aliases, atomic bundle/sidecar, seed separation and deadlines. Independently valid SNR readiness should not depend on legacy strategy readiness; B02 owns eligibility design and calendar. B01 owns timestamped report; historical report separate from current actionable stream. If B02 chooses two logical producers, single-writer publication coordinator validates same immutable observation and snapshot ID/session/cutoff, monotonic sequence/revision, supersession and provenance, rejects out-of-order completions; each envelope atomic and consumers accept only compatible version. Avoid inventing separate protocol or issuing new lease to old observation. B06 reviews consumer semantics before use. Fallback: leave affected context unavailable rather than mixing revisions.

MVP2 sequence: first remove redundant pure work, then incrementally compute aggregates/SNR; next measured legacy feature bottleneck. Prefer one ordered provider producer, one bounded computation worker or existing runtime with immutable captured view, and one single writer. Coalesce refresh notifications only when they are equivalent and no required completed event is lost; preserve all completed event transitions and explicitly record skipped presentation opportunities. At most one pending newest observation for replaceable calculations, bounded queue for indispensable events; if capacity exceeded, fail closed/rebuild rather than drop strategy events. Cancel superseded work cooperatively at safe stage boundaries, discard result on newer generation/revision or deadline; shutdown stop token plus join and publish stopped after writer disabled. Measure feed lag and lock wait. Threads may help I/O but do not assume CPU-bound Python gains due to GIL; pandas/native may release GIL, measure. Windows process-based spawn copies large data/IPC and complicates cancellation/leases, so defer until profiling shows need; no provider sessions in worker processes. Do not parallelize provider sessions or relax rate limits. Investigate splitting source lock into immutable view publication and provider-owned mutation only if justified; never take locks in inverse order.

## 8. Cold startup

Observed code: ConnectionManager defaults 14-day warmup, 3600 minimum bars, 15s receipt, 90s completed; rollover policy overrides minimum and bounds observation start; app uses SNR_SEED_DAYS (90-day opt-in per A05); up to 500 seed bars per TF, minimum config 15 (first SNR after 15 bars; change after 16; slope after 18). 4h regular session has six buckets, last 3h, so theoretical 15 buckets span ~2.5 full sessions, not a fixed 60h calendar lookback. Actual longest verified suffix and native agreement determine readiness. _connect calls _history(warmup), which reconciles observed history then _seed before authentication/subscription; _seed serial minute/native pulls, build_snr_seed re-aggregates for cross-check. Then second overlap _history post subscription ensures gap coverage; periodic 15s reconcile with five-minute or earlier overlap, rediscovery 300s. These overlapping requests are not proven redundant. Keep reconciliation and cross-check. The entire source.step is under feed_lock; docstring 'never blocks live feed' refers to failure behavior, not latency (initial hub connection waits). A05 ~36 REST requests and 40s reported.

Safe opportunity: B02/coordinator evaluate staging observed-history and fresh hub establishment before optional seed completion with same contract, coverage and rate limits; seed remains separately validated and only installed atomically at approved epoch, no context from seed, no overlapping provider sessions. Confirm provider policy and gap recovery, cancellation, monotonic receipts; no current output before actual fresh observation. Optimize repeated validation/grouping of already verified seed in memory, not omit native cross-check, reduce lookback arbitrarily, or persist actual bars. Strict longest cross-checked same-contract contiguous suffix -> shorter strict seed -> observed-only. No default scheduled omission; optional 59-minute ATR-only exception disabled; reviewed calendar permissions separate. Synthetic mock latency should model serial requests and distinguish wait from CPU. No Barchart, no new paid sources.

## 9. Freshness safety and B06

- Provider receipt deadline calculated in live_first_app:84–90 as minimum(last_event, last_trade, last_trade_time)+receipt_age (15s default); CandleStore.health checks ages and integrity.
- Completed bound default 90s (configuration controls actual value); runtime.consume checks cutoff and at publication actual time; API repeats check, combined receipt/completed status completed_bar_expired. Do not confuse snapshot.analysis_at with source cutoff.
- Publication lease default 20s monotonic; set only for newly validated envelope, updating retains original lease; get expiry >=. Retained shortcut also checks exact observed prefix, preview, current context, source deadline ordering, current health, minute boundary and seeded wall-clock minute. No renewal of retained envelope. Verify repeated same-source recomputation vs new evidence explicitly; do not assume all recomputed snapshots represent new evidence. This is a future regression focus, not a confirmed bypass.
- Dashboard 3s response abort, stale/updating/invalid suppression; original server lease is not exported as absolute UTC deadline; response sequence/provenance gap per A07 docs:95–121. B06 owns trustworthy provenance, original absolute server lease, ordering, consumer deadline, authenticated transport and no-store current snapshot. A07 exposes provider_expires_utc, not original absolute lease. No reconstruction from receipt/poll time; no chart mutation on expired envelope (including remove/update/create); separate authorized clear/restore only.
- Optimize inside existing deadlines; never extend lease, alter receipt clocks, reduce validation, relabel stale results or infer freshness from cache. Compare with original guard values at every stage, and deliberately inject over-budget work to ensure rejection. Zero safety violations. No actual live trading reliance.

## 10. Evaluation cadence and dependencies

| Input change | Pure computation proposal | Existing policy to preserve |
|---|---|---|
| Completed 1m | update 1m and developing higher buckets; update contextual windows; recompute dependent LTF features | process every required completed event in order, known-time and new_bar rules |
| Higher TF completes | finalize exact bucket, recalc affected HTF SNR/structure and alignment | no early close / provisional leakage |
| Provisional changes | update preview only; reuse unchanged completed pure features | strategy may depend on current observation, time, entry expiry; C01/C04/C05 determine cadence |
| Session develops / new session | update windows, current membership and session phase | finalized levels, missing windows, stable IDs; B02 calendar |
| Provider correction | reject existing epoch; replay only under approved recovery | current fail-closed behavior, C02 validation |
| Nothing changed | reuse pure results; recheck currentness, deadlines, expected bucket and time conditions | no heartbeat-based renewal, no skipped expiry |
| Explicit refresh | B01 request identity and timestamped report from eligible evidence; coalesce identical work only if semantics preserved | historical output not current; independent fresh drawings B06 |
| Expiry/time tick | cheap state/currentness gate at required time even absent new bar | C01/C04/C05 own actual WAIT/READY/ENTRY rules; no new cadence/trigger approved here |

C02 must establish valid positive/negative family-specific references before structural/strategy state optimization; never preserve a known defect as desired trading behavior merely for equivalence. Pin the corrected reference and explicitly document accepted strategy changes separate from optimization.

## 11. Reproducible benchmark protocol (not executed)

Run after coordinator pins accepted A07 and, for actual MVP1 acceptance, final B01–B07 integration SHA. Use isolated clean Windows checkout per B08, plus optional Linux developer profile. No live invocation, secrets, actual market-data capture, or chart mutations in C03 preparation. Existing mock and synthetic modes are provider-independent. Use venv exact versions per B08, record OS build, CPU/core count/RAM/power state, Python/Node/browser versions, pip freeze and npm tree (sanitize), SHA/config/calendar digest, run mode, fixture hash, N per TF, seed count, clocks, sample count, timeout, run order and fixture generation time separately. No claiming synthetic proves actual provider/desktop performance. Use B08 Windows scripts and commands as authority; confirm on pinned accepted SHA.

Offline existing entry points:
```powershell
git rev-parse HEAD
git status --short
python --version
python -m pytest -q tests/test_snr_remediation.py tests/test_signed_snr.py tests/test_live_first_runtime.py tests/test_a07_combined_runtime.py tests/test_contextual_runtime.py tests/test_live_projectx.py tests/test_independent_chart_levels.py tests/test_contextual_publication.py
# After dashboard dependencies/build per B08:
python -m src.live_first_app --mode synthetic --port 8765
# in another terminal, use B08 health/state poller with timestamps/status only
# separate run with existing mock source:
python -m src.live_first_app --mode mock --port 8765
```
No live flags or provider configuration, no workspace recording flags. Stop between modes. For profiling future C03 implement an untracked/synthetic-only harness (not included in this documentation PR): use time.perf_counter_ns for wall stage boundaries; time.process_time_ns and per-thread time where supported; cProfile.Profile enable/disable around single consume (sort cumulative/self, top 30; save only synthetic stats in ignored temp); tracemalloc separately (allocation overhead distorts timings); process RSS/peak via OS performance counters; instrument lock acquire wait and hold, count REST/mock calls. Use plain unprofiled timing for percentiles. Warm imports before warm trials; fresh process each cold trial; preconstruct deterministic fixture outside timers, report setup cost separately. Disable unnecessary external tasks; keep CPU conditions documented. Do not benchmark pytest runtime as per-cycle latency.

Fixture construction: use src/live_first_sources.history (START 2026-12-06 18 ET, FIRST Dec10 09:24 ET, tick-aligned deterministic rows; fixture-only values). For seeded mock, reuse tests/test_snr_remediation.py:33–59 session_minutes, :193–220 provider_rows/native/thin_session_rows, :338–436 seeded_case/SeedREST/SeededMock, and tests/test_a07_combined_runtime.py:25–38 seeded/published, frozen clock :72–96. Extend generator for exact whole session windows and approved closures, no fabricated missing minutes; use fixed deterministic variations for rising/falling/flat/alternating/structural dense history, separate exact contract IDs. Use 3600 (minimum default), 6900 (five regular 1380-minute sessions), ~13,800 (ten full regular sessions, approximate 14-calendar-day warmup), 27,600 and near 60,000 (CandleStore cap; do not exceed except explicit failure test); use exact actual sizes recorded, align boundaries and ensure readiness; use 90 calendar day seed request fixture with native cross-check, retained <=500 each. Calendar schedules from accepted B02 evidence only, synthetic closure cases do not activate permissions. For same-input comparisons freeze cutoff, receipts and deterministic run/dataset identity or normalize only documented random IDs with bijection; compare identity relationships, not discard provenance. Test both actual wall and controlled fake clocks, never derive elapsed performance from virtual time.

| Case | Setup and timed operation | Samples / assertion |
|---|---|---|
| Cold | fresh process synthetic app; health then first eligible context and all-six SNR/first complete analysis, separate mock seed build with controlled latency | 5 independent launches each relevant mode; note warming and failures |
| Warm repeated init | same fixture, fresh orchestrator versus already initialized state; separate times | 30 attempts; distinguish actual restart from warmed in-process |
| Initial SNR | seeded mock strict success, shorter suffix, rejected seed/observed-only, 14/15/16/18 bars, six TFs | stage timings and readiness exact; 30 repeated synthetic measurements of ready case |
| Context first | full eligible window while 4h missing; independently incomplete and diagnostic-only window cases | 30 updates; compare first context vs first strategy; measure contextual_processing_ms |
| New completed minute | warmed identical starting state, append one validated 1m; keep preview fixed/absent | 30 attempts per size; measure aggregate/SNR/full strategy and end-to-end |
| Unchanged | identical observation, later receipt/clock as separate variants, within minute and across lease/minute boundary | 30; count shortcut, no renewed old lease, due-bucket check |
| Preview | vary OHLC receipt within same minute, no completed change; preview expired/overlap | 30; completed feature equivalence, no lookahead |
| HTF boundary | append minutes ending 5/15/30/60/240m and regular final shortened 4h | 30 combined or per TF if comparing, log count; exact boundary |
| Historical correction | same timestamp changed OHLC/receipt, missing repair/conflict | 30 synthetic; fail closed current reference, approved rebuild oracle separate |
| Session / DST / holiday | developing to finalized, day/weekend, approved shortened session & spring/fall transitions | CAL01–CAL12 coordinate B02/B08; count all outcomes, don't invent permission |
| Rollover | exact old/new IDs and generation, mismatch and stale seed | 30 synthetic or existing regression; no cross-contract data |
| Reconnect / catch-up | simulate outage, stale receipt, gaps, k=1/5/30 new minutes, out-of-order | 30 per representative case; time recovery, reject invalid data; no overlapping provider |
| Sustained | 300 cycles (then 1h synthetic sustained if feasible), mixed append/preview/unchanged, at representative long prefix | record RSS slope, _history length, queues, lock waits, p95 and error; repeat with dense structure |
| Long prefix | 3600, 6900, 13800, 27600, near cap, same fixture pattern | 30 each, separate scaling curves, no truncation of reference |
| API/browser | synthetic app actual loopback, existing check_contextual_runtime_browser.py and check_live_integration_browser.py; profile JSON bytes/parse/render with no route mocking | 30 refresh attempts; chart sync 20 only approved B06 fixture/actual B08 authorization |
| Slow injection | delay compute past receipt/completed/lease and supersede candidate while running | no stale publication/action; deliberately withheld count separately |

Stage microbench procedure: reset or clone state outside timer for equivalent independent trials, run one fixed observation per sample; also measure sustained advancing observations with true state. Include both unseeded warmup and fully ready path; avoid comparing idle vs active. Isolate CandleStore.completed/health/view, aggregate, seed_inputs, runtime_snr, legacy_features stages, market_state, context, schema validators, Publication.set/get, API serialization and UI parse/render. Mock REST deterministic fixed response delays with no real connection; run zero latency vs configured delay, record chosen delay, calls and fixture construction separately. For seed build use native synthetic series generated before timer. Use actual loopback browser and synthetic chart IDs only. Baseline then future optimization alternating run blocks on same machine/config; raw synthetic timing rows allowed, actual provider only sanitized metadata in separately authorized B08.

## 12. Instrumentation and measurement format

Existing runtime bundle.processing_ms measures consume to context completion (not network, lock wait before view, final set copy, JSON or browser); display.contextual_processing_ms measures contextual_display + readiness/display overhead; engine snapshot.analysis_at records engine end clock, not sidecar completion. API poll age is not end-to-end refresh latency. Existing runtime.processed counts prefixes, not successful publishes. Measure exact start/end boundaries; no telemetry payload dumping, log only timing/counts/digests/boolean identity.

| Layer | Proposed instrumentation (future only) |
|---|---|
| Startup | process invocation→health; first valid source receipt; initial observation history; seed request aggregate wait vs build/validation; first eligible context, all six SNR, first report |
| Feed | REST count/latency by endpoint category, normalization/reconcile, expected coverage, event lag, lock wait/hold, captured revision, gap/reconnect counters |
| CPU stages | aggregate per TF; seed digest/join; SNR per TF; frame/coverage/quality; legacy resample, bias/session/VWAP/volume/unsigned SNR, swings, registry/FVG/PD/structure/DOL/scorer, planner/adapter; validation; context per window |
| Publication | queue depth, coalesced/cancelled/superseded counts; compute cutoff-to-commit, validation and lock copy/wait; expiry cause separate receipt/completed/server; attempts/current/withheld/stale |
| API/browser | lock get, serialization, bytes, HTTP RTT, parse/contract check, React commit and chart paint; request id for B01 result visibility; B06 last owned drawing confirmation and original deadlines |
| Resources | process CPU vs wall, per-thread if available, RSS/peak, tracemalloc in separate run, history/cache count and bytes, hit/miss by component, growth per cycle; no unbounded queues |

CSV schema (synthetic or sanitized authorized metrics only): run_id, sha, fixture_id, case, attempt, stage, duration_ms, cutoff_age_ms, result_status, withheld_reason_category, timeout_bool, error_category, safety_violation_bool, bars_count, tf, queue_depth, rss_bytes, calls_count, cache_hit, original_deadline_valid_bool. Separate run manifest with toolchain/config. Do not persist actual data, account/contract IDs or raw provider logs; use boolean match flags in authorized live evidence. Record every attempted run; separate synthetic from authorized provider/browser/plot results. For successes p50 median, nearest-rank p95 sorted index ceil(.95*n)-1 (5 -> 5th, 30 -> 29th, 20 -> 19th), max; report attempted/successful counts, timeouts/errors, stale/withheld, all-attempt failure rate and zero safety failures. Report timed-out attempts as censored/failed, not zero or dropped; if target cannot be established do not report pass. Deliberate unsafe withheld expected in fault tests, separate from latency failure. Compare publication availability per poll and per expected eligible event, denominators explicit.

## 13. Acceptance targets — B08 source of truth

B08 section 6/D3: five cold startups, thirty warm refresh attempts after all six ready and one full refresh, twenty end-to-end plotting attempts. Owner target warm analysis+plot nearest-rank p95 <=30s; separate M5 click→timestamped result, M6 click→rendered result, M7 click→drawings applied on practice chart, M8 click→last drawing. Measure M1 health, M2 first fresh bundle, M3 context readiness, M4 first completed SNR per TF (six timestamps per cold run), M9 recovery (5), M10 synthetic rollover, M11 CPU and working set every 10s over 60 minutes. Confirm exact M definitions in B08 rather than replacing them. Cold <90s and independent SNR/context <2s are coordinator-proposed engineering benchmarks, not owner hard gates. No lease changes to meet targets. B08 acceptance still outstanding and requires final integrated Windows candidate and existing separate authorizations for actual provider practice and chart mutation. Synthetic stage profiling does not satisfy it.

## 14. Correctness regression matrix

Use full accepted reference as oracle on identical valid completed and provisional inputs/cutoff; exact nonnumeric fields/order/status/provenance/drawing geometry and price to tick; ATR/SNR/change/slope abs <=1e-9, exact direction labels incl equality and near-threshold. Cross-provider B08 separate: matched exact contract/boundaries/OHLC; ATR relative <=0.05%, SNR/change/slope abs <=0.001; six samples historical, not universal parity. No tolerance on safety/availability. Compare every cutoff, not only final snapshot.

| ID | Fixture / assertion | Existing regression seam |
|---|---|---|
| R01 | append/unchanged prefix, six TF completed buckets exact and history/known times match | test_signed_snr, test_snr_remediation, test_live_contracts |
| R02 | ATR SMA14/RMA recurrence, 14/15/16/18 bars, zero ATR, slope, threshold ±1.25, near band; no preview leak | test_signed_snr, test_snr_remediation |
| R03 | strict seed native mismatch, shared omissions, overlap, expected trailing bar missing, fallback, disabled optional exception | test_snr_remediation, test_live_projectx |
| R04 | four window pairs, missing one, developing→final, stable IDs, structural selection and alias exclusion; seed not contextual | test_independent_chart_levels, test_contextual_publication, test_contextual_runtime |
| R05 | structural right-side confirmation, FVG/IFVG lifecycle, liquidity and DOL ties, exact canonical selected IDs and receipt-time ordering | test_live_first_analysis and affected component tests; C01/C02 approved reference cases |
| R06 | reversal/continuation deterministic ordered evidence and expiry, no duplicated actionable transitions on replay/refresh | test_live_setup_state, test_live_first_analysis, C02/C04/C05 cases |
| R07 | historical correction, repair, conflicting response, prefix truncation, restart/generation and exact rollover | test_live_projectx, test_rollover, test_live_first_runtime, test_snr_remediation |
| R08 | session/calendar/DST/holiday/shortened session, expected gaps and no unapproved omissions | CAL01–CAL12 B02/B08; reuse their fixtures, no duplicate implementation |
| R09 | original provider/completed/lease deadlines, unchanged prefix & seeded minute-boundary, updating, API expiry | test_a07_combined_runtime, test_contextual_runtime, test_live_first_runtime |
| R10 | adversarial worker supersession, out-of-order result, cancellation/shutdown/reconnect, atomic snapshot+sidecar, no stale publish | future focused tests plus existing runtime tests |
| R11 | no seed in published candles or recording; canonical recording compatibility; no live recorder or unauthorized transport | test_a07_combined_runtime, test_live_contracts, session storage/replay, A06 security |
| R12 | UI/consumer rejects stale/mismatched envelope and preserves IDs/ownership; no expired mutations | dashboard contextual browser and B06/P03–P05 owned tests |
| R13 | memory bounded, no unbounded pending queue or duplicate processing; preserve history consumers | future sustained synthetic fixture and workspace/replay regressions |

Do not weaken or remove tests to gain speed. Mutation checks from PR43 prove two combined tests detect renewal and missing minute rule per agent report; independently rerun later. Future implementation should preserve negative tests and measure reference/optimized comparisons at all sizes.

## 15. Prioritized optimization backlog

Benefits qualitative, confidence based on source, not claimed speedup. Files/lines in §3–4, test IDs §14. Source checkpoint 39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b for every row; historical evidence H=A05 doc 208–226. Owner assignments are not competing C03 edits.

| ID/rank | Current -> proposed | Files/functions | Benefit/confidence | Complexity / correctness risk | Dependency, tests, milestone |
|---|---|---|---|---|---|
| PERF-01 | no fine stage breakdown -> stage/lock/queue/CPU/RSS profile and reference fixture | app.worker/pump, runtime.consume, analysis.update/legacy_features | identifies actual engine hotspots, high | low / low with sanitized synthetic metrics | A07 accepted; R01–R13; MVP2 first, MVP1 B08 timing only |
| PERF-02 | context after legacy pipeline -> independent eligible context + atomic compatible snapshot | runtime.consume/contextual_display, publication | responsiveness, high existence/H; benefit unmeasured | medium / high | **B02 owns**, B01/B06, R04/R09/R10/R12; MVP1 if needed |
| PERF-03 | full legacy recomputation on changed preview -> reuse pure completed features by immutable revision, evaluate time/preview gates separately | analysis.update, legacy_features, market_state | high likely warm path, H | medium / high | C01/C02/C04/C05, R05/R06/R09; MVP2 |
| PERF-04 | per-row full DOL materialization/PD lifecycle -> profile and optimize highest-cost stage, incremental registry/candidate state with oracle | dol._registry_candidate_snapshots, liquidity_registry.build_liquidity_registry, pd_arrays.build_pd_array_lifecycle, structure.enrich_structure_features | potentially high, medium timing confidence | high / high | C01/C02, PERF-01/03, R05/R06; MVP2 |
| PERF-05 | synchronous seed before hub -> evaluate staged startup & reuse validated seed computations | live_projectx._history/_seed/_connect/build_snr_seed, app.pump | high startup relevance H40s, no estimated savings | medium/high / high | B02/A05/B08, R03/R07/R08/R09; MVP1 only via affected owner if acceptance blocked, otherwise MVP2 |
| PERF-06 | five full prefix groups and all SNR replay -> incremental aggregates and ATR state with reference | runtime.aggregate/seed_inputs/runtime_snr, signed_snr.calculate_signed_snr | medium likely, H0.82s SNR not full aggregation | medium / high | B02 calendar, R01–R03/R07–R09; MVP2 |
| PERF-07 | duplicate completed sorting/validation under lock -> single immutable validated view, preserve boundary checks; validated prefix identity reuse | CandleStore.completed/health, ConnectionManager.view, runtime.consume, analysis.update | medium plausible, high existence | medium / medium-high | A07/B02, R01/R03/R07/R09/R10; MVP2 |
| PERF-08 | repeated catch-up prefix work -> dependency-aware ordered ingestion with bounded presentation coalescing | runtime.consume, app.worker | recovery latency, medium | medium/high / high | C05/C04, R06/R07/R09/R10/R13; MVP2 |
| PERF-09 | growing _history and copies -> audit consumers; bound transient history only if reference contracts permit; immutable envelope minimize copy lock | analysis._history, Publication.set/get, app.state | sustained memory and lock, medium | medium / high | storage/replay/workspace, R10–R13; MVP2 |
| PERF-10 | JSON full poll/render -> profile then avoid redundant rendering without extending freshness (still recheck every response) | app.state, dashboard.main.tsx | unknown, low | low/medium / medium | B01/B06, R09/R12; MVP2 if measured |
| PERF-11 | CPU processes / new concurrent architecture | app/runtime | unknown until profile | high / high | only if PERF-03/04/06 insufficient; R01–R13; defer |
| PERF-12 | skip validation, extend leases, use seed as context, arbitrary shorter seed, persisted provider data, rewrite, paid service | all | unsafe or unsupported | prohibited | reject, not backlog |

MVP1: report current bottleneck to B02/B01/B06; keep manual premarket workflow and independent context as milestone; 11–15s historical analysis may be acceptable for timestamped report if plotting meets owner target and no safety compromise. Do not force full optimization into A07. PERF-01 instrumentation after accepted baseline is first C03 implementation work; no actual changes in preparation. Avoid optimizing small serialization/copy stages before measuring legacy engine.

## 16. Workstream file ownership and CI

| Owner | Boundaries / sequencing |
|---|---|
| A07 | combined integration; pin accepted result before any future code work; no C03 changes on branch |
| B01 | explicit refresh/report, request IDs, dashboard timestamped historical context; coordinate app/dashboard seam |
| B02 | runtime/contextual readiness, signed SNR/calendar and provider source policy; resolve MVP1 context scheduling issue, keep A04 safeguards |
| B06/P04-C | producer provenance, original absolute deadline/transport, TopstepX reconciliation and consumer; coordinate app/state envelope, no extension edit in C03 |
| C01/C02 | decisions, corrected positive/negative strategy reference, canonical selections; own semantic changes to structure, bias, PD, planner |
| C04/C05 | scenario state/discipline, continuous monitoring, cadence and expiry; coordinate analysis.update/runtime.consume before C03 incremental transitions |
| C03 | after accepted baseline and dependency decisions: profile, pure computation reuse, incremental aggregate/SNR/feature optimization on authorized isolated branch; no strategy/clock/transport change |
| B08/B09/D06/D07 | final Windows acceptance and owner scope, release reproducibility/security/calendar maintenance; no substitute from synthetic profile |

CI efficiency per checklist lines 19–25. Focus on changed seams first: tests in R01–R13 applicable to patch, no redundant complete suite at every edit. Workflows present at PR43: verify-signed-snr.yml, verify-live-first-analysis.yml, verify-live-projectx.yml, verify-live-contracts.yml, verify-independent-chart-levels.yml, verify-contextual-publication.yml, verify-live-integration.yml (including contextual browser per A04), verify-live-dashboard.yml, verify-dashboard-workspace.yml; dependency changes also session-storage/market-replay/trading-coach/journal/performance analytics where impacted. A06-security.yml and a06-history-scan.yml requirements unchanged; skipped history scan is not pass. Reconcile shared regression duplicate coverage via existing A06-FU05/A08 proposal, not in C03; Barchart/backtesting and Trading Coach deferred from active scope, shared regressions still matter until coverage inventory accepted. Coach-only checks are not independent milestone gates; preserve distinct shared/overlay, Windows and replay compatibility. At stable checkpoint use dependency-aware integration checks, then consolidated complete applicable regression + distinct Windows/browser/compatibility/security checks at final head; no old CI reuse or workflow/branch protection edits. A07 hosted verification untouched.

## 17. Implementation readiness and uncertainties

Static inspection confirms full strategy recomputation, repeated history processing, context-after-engine order, synchronous seed/startup/lock behavior, existing retained safeguards, and history allocation growth risk. No execution-based profile, new timing, actual benchmark driver, current provider/Windows acceptance or actual chart sync performed; only reproducible specification and static evidence. Current individual hotspot contribution, exact historical timing harness/sample distribution, actual combined throughput and queue/lock/render costs remain unmeasured. Topstep interface context limited to A04/A07 producer findings and repo metadata; PR4 calendar evidence document and CAL01–CAL12 reviewed; original XLSX files not independently reopened; no independent calendar certification. No checkout or test runner used; no proof of performance benefit. Need read actual final B01/B02/B06 contracts before implementing; no guessed calendar/session or strategy policy. A05 signed policy, canonical interface and B08 target are binding.

C03 future implementation readiness within existing checklist: coordinator accepts A07 exact SHA; B02/B01/B06 resolve applicable MVP1 seams without overlapping edits; reproduce baseline using §11–13; C01/C02/C04/C05 clarify relevant feature/state semantics before optimizing them; choose highest measured bottleneck and smallest change; establish same-input oracle and rollback to full calculation; perform focused and dependency-aware tests then final applicable acceptance. No new gates, no separate phase. C03 remains unchecked until implementation, measured equivalence/performance and applicable acceptance. If MVP1 fails latency/currentness, coordinator routes to existing B01/B02/B06/B08, not competing C03 runtime work.

## Coordinator handoff

Task: C03 — Runtime Performance Preparation  
Status: Static investigation and benchmark/optimization specification prepared; implementation unchecked.  
Checkpoint: trade-alerts PR43 candidate 39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b, trade-brain main base bb77ad10d16ece7107ac7f5356721c3f57aed813; documentation-only branch docs/c03-runtime-performance-preparation. Draft PR and document commit recorded in delivery handoff, not self-referential in file.  
Completed: Traced actual runtime, prioritized historical legacy-engine cost, confirmed repeated work, contextual ordering and seed/lock seam; specified incremental state, cache invalidation, benchmarks, regression and ownership.  
Verification: Direct GitHub source/PR metadata and hosted run inspection; historical A05 timings and PR43 local tests agent-reported. No execution, provider, recording, chart, CI rerun or app changes.  
Outstanding: A07 final acceptance, stage profiling/current benchmarks, B01/B02/B06 integration, C01/C02/C04/C05 dependencies and B08 actual acceptance.  
Next action: Coordinator reviews draft; route MVP1 contextual scheduling/deadline needs to current owners, then authorize C03 profiling on accepted checkpoint in existing MVP2 sequence.
