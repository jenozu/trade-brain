---
type: decision
status: active
created: 2026-12-15
updated: 2026-12-15
confidence: observed
tags: [mnq, live-first]
---
# Strategy Owner Decisions

The 29 original D-items are retained in [audit owner worksheet](https://github.com/jenozu/trade-alerts/blob/3f31489a64632961821602c8b4c231096d5f0b1c/docs/audit/STRATEGY_OWNER_DECISIONS.md); remaining proposals require explicit approval unless superseded by a recorded decision. This index does not approve other recommendations.

## Already approved — do not reopen
Coordinator confirmation 2026-12-15: original signed (Close - Close[14]) / Wilder ATR(14), strict ±1.25 directional thresholds and six timeframes; CME session-aligned 4h candles including shortened final session candles and compatible validation; same-contract pre-roll historical ATR initialization preserving data-integrity safeguards. The baseline session definitions are also confirmed. These approved SNR remediation priorities resolve the direction of the relevant portions of D19/D20; publication, numerical parity and acceptance evidence are still outstanding, not owner selection of the formula or correction direction. See [[Original Signed SNR]] and [[SNR Verification Findings]].

## Owner priority clarification — 2026-12-15

The owner accepts premarket analysis taking roughly 11–15 seconds and wants analysis results and plotting under 30 seconds where possible. MVP1 is timestamped premarket preparation for manual trading; continuous entry-state monitoring and notifications may be deferred to MVP2, and review/recording/replay/journal/analytics/coach to MVP3. See [[MVP Release Milestones]]. This is a release-priority decision, not a change to strategy, market data freshness, approval scope or entry window. Proposed targets other than the expressed under-30s goal require verification; no approval of the Thanksgiving closure file or bounded historical gap policy is implied. Historical views cannot be exported as current or used to reauthorize stale chart mutations. Existing audit decisions remain unresolved unless explicitly approved.

## Remaining owner decisions (including unresolved portions of D19/D20)

| IDs | Decisions required |
|---|---|
| D01–03 | Entry vs observation window (09:30–10:30 legacy; 09:25–11:00 companion; 11:30 observation proposed), HTF hierarchy, two families vs extra VWAP/ORB |
| D04–07 | Meaningful level precedence, swing widths/close buffer, sweep/reclaim/expiry, displacement and volume definitions |
| D08–10 | Ordered reversal and continuation confirmation, distinct micro BOS, displacement-created FVG/OB linkage, IFVG/OB lifecycle and retest |
| D11–14 | Stable scenario identity/rank, confluence vs vetoes, states/expiry, stop touches vs thesis invalidation |
| D15–17 | Stop cap 25 vs legacy 35 vs 45 guideline; buffer/zone-edge risk; zero–four structural targets, room/R and obstacle handling |
| D18–20 (unresolved portions) | Session/calendar/OR choices beyond confirmed baseline, strategy role of alignment/slope and any remaining observation-start/calendar policy; approved SNR correction direction is not pending. Parity is a verification gate, not a policy choice. |
| D21–24 | Manual BE/partial/runner management, excursion horizon, practice assumptions, journal/CSV matching |
| D25–27 | Chart scope/visibility, delivery/AI permission, latency and shadow acceptance thresholds |
| D28–29 | Strict internal entry-zone location vs confluence, no-man's-land, HTF supply/demand and OB qualification |

Additional PR38 decisions: independent significance producer/selection threshold, swing timeframe/age/lifecycle and ranking; partial/shortened session extrema, full approved closure calendar and expiry; empty-minute omission authority; off-session display. P04: validate context-only projection, explicit local import/refresh and scoped approval before automatic delivery. P02 legacy A/B and dedicated mock-browser checks resolve or explicitly defer. Retention permission separate; actual recording disabled. Never interpret implementation or synthetic pass as approval.

Owner/coordinator records answer, rationale, scope, affected requirements, evidence, decision date, implementation ref and acceptance fixture; retain historical alternative and explicit defer/reject. No unauthorized changes to legacy strategy/backtests. See [[Live First Strategy Framework]], [[Known Issues]], [[Live First Development Roadmap]].


## C01 working register — 2026-12-16 (draft, not policy approval)

Baseline: Trade Brain main `bb77ad10d16ece7107ac7f5356721c3f57aed813`. Audit PR35 exact head `3f31489a64632961821602c8b4c231096d5f0b1c` (audit accepted; its 29 proposals were not accepted as policy). [Worksheet](https://github.com/jenozu/trade-alerts/blob/3f31489a64632961821602c8b4c231096d5f0b1c/docs/audit/STRATEGY_OWNER_DECISIONS.md) | [Original reconciliation](https://github.com/jenozu/trade-alerts/blob/3f31489a64632961821602c8b4c231096d5f0b1c/docs/audit/ORIGINAL_STRATEGY_RECONCILIATION.md) | [Findings](https://github.com/jenozu/trade-alerts/blob/3f31489a64632961821602c8b4c231096d5f0b1c/docs/audit/FINDINGS_REGISTER.md). No application changes; A07 independent. Do not merge this draft or mark C01 complete until owner/coordinator approval.

### Evidence and authority

Explicit owner instructions and accepted decisions override older companion suggestions, educational explanations and legacy configuration. Current proposed product specification and audit supply requirements and questions, not new owner approvals. Read the attached trade strat (1).txt lines 1–153, notebooklm trade strat.txt lines 1–160, trade alert json.txt lines 1–47; searched both attached chat histories for relevant owner statements and SNR. The long transcripts were not exhaustively read line by line; prior audit documented them as duplicates. The recovered Library PRD/rules/SMC outline are represented by the pinned audit crosswalk, not independently reread in this pass. Companion [strategy](https://github.com/jenozu/trading/blob/a660e24198c2fd5a2783b40f5d5af66cb31732fa/docs/strategy.md) and [workflow](https://github.com/jenozu/trading/blob/a660e24198c2fd5a2783b40f5d5af66cb31732fa/docs/daily-workflow.md) reviewed. No raw private chat, actual prices, screenshots, credentials or provider data copied.

Direct historical owner preference in chat: 1m/5m entries; 15m/1h stronger trends and draws. Original playbook uses 1h/30m context and 5m/2–3m/1m execution; educational material gives Daily/4h external context, alignment and internal liquidity. Preserve these distinct roles rather than collapsing bias into momentum. The original signed Pine threshold change to ±1.25 is explicit and accepted. Historical ±1.4 composite prose and inconsistent FVG prototype code are not approved replacements. All examples below are fabricated, not current market analysis or recommendations.

### Decision register (29/29 tracked)

Status vocabulary: PARTIAL = some established constraints; residual owner decision open; OPEN = owner policy still required; DEFERRED SCOPE = no current authorization, future activation requires separate approval. No new owner approval obtained in this initial checkpoint. Acceptance fixtures are proposals, not tests run. Existing accepted constraints remain binding.

| ID | Status / evidence already established | Genuine remaining owner question | Proposed acceptance oracle (+ / −) |
|---|---|---|---|
| D01 | PARTIAL: explicit manual 09:30–10:30 ET entry window; premarket analysis independent | Observation cadence/end and handling plans outside entry window; no reopening entry window | + 09:30 valid cutoff in window; − 09:29:59/10:30 no new-entry eligibility; observation separate |
| D02 | PARTIAL: direct owner 1m/5m execution, 15m/1h stronger trends; CHoCH alone no HTF flip | Exact 4h/1h/15m precedence, conflicting context/countertrend and missing context | + 4h/1h bullish with bearish 15m retracement described; − 1m CHoCH never flips 4h |
| D03 | OPEN: v1.3 specifies two families; original playbook also describes VWAP/cloud and ORB | Two families only or standalone extra families; supporting indicators | + OR break qualifies if full continuation sequence; − VWAP touch alone never valid |
| D04 | OPEN: mapped session/external and meaningful structural levels, no-man’s-land concept | Significance, precedence, age, range selection, overlaps and proximity; independent level producer | + confirmed PMH and meaningful swing retain provenance; − minor/duplicate swing not auto-promoted |
| D05 | PARTIAL: causal confirmed pivots, close-based structure, historical 0.25 buffer | Pivot widths by TF, margin, protected swing and MSS/CHoCH qualification | + closed break of previously known pivot; − wick-only, future pivot |
| D06 | OPEN: sweep versus displacement; known level and reclaim | Excursion/tick margin, same vs later close reclaim, equal-level tolerance, expiry | + breach and reclaim known high; − touch-only or sustained accepted break |
| D07 | OPEN: decisive body/close and follow-through; volume historical confluence | Quantitative body/range/ATR, close location, volume baseline/mandatory role | + qualifying completed displacement; − weak poke, unknown mandatory input |
| D08 | PARTIAL: v1.3 reversal sequence; original sweep/MSS/retest | CHoCH vs MSS vs separate BOS, displacement-linked zone and causal sequencing | + mirrored sweep→displacement→MSS→linked retest; − wrong zone/no retest |
| D09 | PARTIAL: v1.3 and companion require distinct post-hold micro BOS | Acceptance duration, retest tolerance, micro pivot and expiry | + break→accept→hold→new micro BOS; − hold alone or reused break |
| D10 | OPEN: first/third wick gap concept, historical last opposing candle; prototype inconsistent | FVG/IFVG/OB bounds, linkage, mitigation, invalidation and eligible retest objects | + linked current object; − old invalidated/same-price unrelated object |
| D11 | PARTIAL: no forced alternate or automatic flip; stable identity required | Semantic ID/revision boundary, ranking/tie and eligibility | + repeated cutoff/rank swap retains ID; − arbitrary new ID or auto-flip |
| D12 | PARTIAL: confluence not probability; score cannot substitute mandatory evidence | Weights, overlap, vetoes, news, legacy unsigned quality role | + explain evidence and blockers separately; − high score bypasses MSS |
| D13 | PARTIAL: freshness and completed evidence; C04 READY only valid current ENTRY_VALID | State mapping, entry-distance tolerance, expiry, rearm and historical display | + all current gates qualify; − stale/expired/chasing or prior READY |
| D14 | PARTIAL: candidate-specific invalidation; no inferred fill | Wick/close rules, retest failure, DOL change and rearm | + stop-touch observation distinct from structural close invalidation; − unrelated event invalidates |
| D15 | OPEN: structural stop; historical 20–25/strict 25 vs legacy 35 and v1.3 reviewable 45 | Cap/warning, structural buffer, worst-edge risk, fees/slippage | + truthful outward tick stop at cap; − squeeze stop inward to pass |
| D16 | PARTIAL: zero to four genuine directional objectives; no forced four/fixed spacing | Target precedence, edges, overlapping zones, zero-target eligibility | + primary-only and valid one/four cases; − fabricated filler or behind entry |
| D17 | OPEN: room and opposing barriers matter | Minimum room/R, nearest barrier policy, hard gate vs warning | + adequate nearest-objective room; − far target conceals closer wall |
| D18 | PARTIAL: approved fixed ET half-open sessions and prior RTH PDH/PDL; A05 conservative calendar fallback | OR 5/15m, shortened/partial sessions and off-session display if needed; no unverified closure | + London final 05:00, PM/ON final 09:30 with coverage; − missing/unknown closure never final |
| D19 | PARTIAL: signed formula, strict thresholds, six TFs, completed vs provisional approved; no SNR-only action | Whether alignment/slope is descriptive or additional eligibility gate, precise alignment convention; no threshold change | + ±1.25 neutral, aligned/weak/mixed disclosed; − SNR alone or provisional confirms entry |
| D20 | PARTIAL: A05 accepted same-contract suffix then observed-history fallback, zero unexplained omissions, disabled optional historical-only exception; session-aligned 4h | Only any residual display/observation-start policy not covered by A05 (coordinate with D01); engineering verification not new strategy choice | + valid same-contract seed separated from current candles; − gap/stitch/seed-only current reading |
| D21 | OPEN: manual observations, no inferred execution or order changes | Banked +1R vs TP1/halfway/second BOS, scenario-specific partial/BE/runner guidance | + explicit actual fill and planned milestone recorded; − price touch implies partial taken |
| D22 | OPEN: excursions require actual interval/quantity and known data | Horizon, giveback and ambiguous-candle model | + hand oracle per leg/exit; − unknown interval converted into realized P&L |
| D23 | OPEN: practice distinct from actual; backtesting deferred | Practice/replay fill/timing/cost assumptions only; historical OHLC backtest-specific work deferred | + order eligible after receipt; − unseen/backdated fill |
| D24 | PARTIAL: journal evidence, no inferred behavior; existing FIFO candidate | Grouping/tags/plan catalog and sanitized import semantics | + exact execution IDs and explicit association; − ambiguous auto-match |
| D25 | PARTIAL: drawing ownership and approved scoped P03/P04 offline acceptance; no actual transport authorization | Compact chart layers, daily/zone visibility, current versus historical drawing scope | + current layers preserve user drawings; − stale historical report drives active chart |
| D26 | DEFERRED SCOPE: local-only default, Telegram/external AI/retention separate consent | Future optional scope only; no activation required by C01 | + local mock dedup; − unsolicited external transfer |
| D27 | PARTIAL: owner premarket ~11–15s acceptable, under 30s goal; no stale action | MVP2 performance/freshness SLO and shadow sample, not profitability | + measured receipt-to-display and fail closed; − stale action despite fast average |
| D28 | OPEN: long discount/short premium and no chasing supported by historical sources | Internal anchors, whole vs partial zone, EQ and family/countertrend exceptions | + long zone wholly discount if approved; − straddling/wrong/unknown range per approved policy |
| D29 | OPEN: HTF supply/demand context distinct from LTF entry object | Causal map, source TF, bounds, lifecycle/overlap, mandatory contact or confluence | + separate 1h context and linked 5m entry; − generic S/R relabeled OB |

### Batch 1 — Context, trading window, setup scope and SNR (awaiting explicit approval)

- D01: entry window preserved as [09:30,10:30) ET. Propose premarket warmup before 07:00 where feasible, 5-minute refresh until 09:00 then completed 1m updates, timestamped 09:00/09:25/09:28 views if available; observe through 11:30 ET without new-entry eligibility after 10:30. If a manual trade remains open, only show read-only invalidation/target context; no inferred position. Example: 09:28 plan, 10:15 eligible if other gates pass, 10:45 observation only. Owner may choose 10:30 or 11:00 end instead. No assumption about recording rights.
- D02: propose Daily/4h external structural map, 1h main intraday directional thesis, 30m/15m intraday structure/DOL refinement (15m particularly important per owner), 5m/1m execution. Preserve distinct directional context and local retracement labels. When higher frames conflict, don't force one directional bias; show conditional scenarios and require independent structure at meaningful location. A bearish 15m CHoCH inside a bullish 1h trend is not automatically a confirmed HTF reversal. Ask whether independently confirmed countertrend reversal can qualify at significant location or must remain observation only; do not equate it with a trend-aligned setup. Exact missing-context/zone gates remain D04/D28/D29.
- D03: propose only reversal/rejection and breakout/continuation as entry families. VWAP/cloud/ORB are locations or variants only if they satisfy an approved family's full chain; EMA/RSI/SMT/candlestick/volume supporting evidence pending D07/D12. Example: OR breakout without hold+micro BOS not eligible; VWAP bounce without either qualifying family remains watch/wait.
- D19: keep original formula and thresholds, no ±1.4 composite or extra strength gate. Propose descriptive SNR alignment by 1m/5m/15m and 30m/1h/4h using each completed reading's strict classification; report unanimous directional alignment only if every group member is same non-neutral direction, all neutral as neutral, other combinations mixed, missing explicit. Retain current engineering change = current−prior; slope = (current−three bars ago)/3 per timeframe, not in original Pine. Mixed/neutral or opposite SNR is contextual warning, not automatic veto of otherwise independently qualified structural evidence unless owner expressly chooses a momentum gate. Example: +2.1/+1.6/+0.4 is mixed; +4.0 alone without retest remains WAIT. Opposite momentum example is not a real trade recommendation. Numerical reference acceptance remains at recorded A05 scope.

### Existing A05 policy and scope separation

[Accepted A05 policy](https://github.com/jenozu/trade-alerts/blob/0afd8abf5f3821d9bc30188ded3216f6a2590318/docs/A05_SNR_OWNER_POLICY.md) and Master Completion Checklist acceptance 2026-12-16 govern D18/D20 where applicable. A05 D1–D4 are different identifiers from strategy D01–D04. Preserve longest validated same-contract suffix and observed fallback; no seed-only current values/context, unverified closures or unexplained omissions; bounded 59-minute ATR-only exception disabled and separately authorized. No new seed decision required. B08 premarket performance/Windows acceptance scope is not a universal MVP2 latency or strategy approval.

### Downstream guidance (not implementation authorization)

C02: after approval, convert each policy to named versioned rules, causal event and object IDs, exact zone/stop/target provenance, positive mirrored and negative fixtures with independent oracle and future-suffix invariance. Track F-002–004, F-008–011 and audit R-LOC/ORIGIN/HTF/MANDATORY/TARGET/RECLAIM/MGMT. No forced targets, early entry or historical policy mutation. C03: profile independently of strategy assumptions; preserve independent contextual readiness, lease and atomic publication; D27 later. C04: enforce READY only for valid current ENTRY_VALID with approved family, direction, scenario identity and freshness; distinguish watch/wait and stop touch; no stale or missing-state default ready. C05: exact contract, completed/provisional separation, ordered same-cutoff evidence and state changes; no duplicate confirmation, no unapproved transport, no future bars. These are handoff constraints; no application code/tests changed or live use authorized.

Next: obtain explicit owner responses for batch 1, append dated decision wording, example oracle, scope and unresolved subparts. Then batch D04/D05/D06/D28/D29 (level/location/structure), followed by D07–10 (confirmation), risk/state/targets and remaining reporting decisions. Sequence may be adjusted based on dependencies. No decision promoted merely because a developer proposed it. C01 stays open.


---

# C01 — Consolidated owner decision register
2026-12-17 ET | Documentation only | Review complete with residual blockers; not implementation acceptance.

Authority: explicit owner approvals D01–D13, D19, D28–29; standing authorization 2026-12-17 for D14 onward, limited to consistent design decisions. No changes to risk limits, sizing, window, sensitive access or execution. Baseline draft PR5 head 72f2e81de6cbd565d84e5f54246bfa6686cb926b. Public publication authorized by owner directive and Master Completion Checklist commit 8b2eaa7050058a48430306efd4aa38d4f5e94ba0. Sources: pinned audit worksheet and reconciliation at trade-alerts 3f31489a64632961821602c8b4c231096d5f0b1c; Trade Brain register at draft head; attached trade strat (1).txt (risk template and explicit 25-point max), NotebookLM strategy; prior conversation approvals. Recovered H1–H3 represented by audit, not independently reread. Tests below are proposed acceptance oracles, not executed.

## Explicitly approved policies
|ID|Policy and rationale|Deterministic acceptance oracle / residual|
|---|---|---|
|D01|Manual entry [09:30,10:30) ET; warmup before 07:00 where feasible; 5-min refresh until 09:00 then completed 1m; timestamped 09:00/25/28 if available; observe through 11:30. Separate preparation from execution.|09:30 passes time gate; 10:30 fails; no inferred position.|
|D02|Daily/4h external; 1h thesis; 30m/15m refinement; 5m/1m execution. Conflicts no forced bias; countertrend entry disabled.|1m CHoCH cannot flip HTF; missing context blocks; protected structure residual.|
|D03|Only reversal and continuation; VWAP/cloud/ORB locations or variants.|VWAP touch alone WAIT; continuation requires post-hold micro BOS.|
|D04|Causal meaningful liquidity hierarchy, provenance and overlap dedup; no minor pivot auto-promotion.|Known PMH retained; unknown or duplicate not promoted. Exact significance/age/range anchors unresolved.|
|D05|Internal 2L/2R, external 5L/5R; completed close strictly beyond 0.25-point buffer; distinguish BOS/CHoCH/MSS.|Close at buffer fails; future pivot unavailable; protected swing selection unresolved.|
|D06|Known level, same-candle penetration >=1 tick and strict reclaim; equal-level candidate tolerance 2 ticks; recent context 10 detection-TF candles, not entry TTL.|Touch fails; delayed reclaim separate; delayed qualification/cluster rules unresolved.|
|D07|Completed directional 1m/5m body >=0.80 Wilder ATR14 and >=1.80 median prior 20 bodies; close location >=.75 bull or <=.25 bear. RVOL supportive: prior20 mean, TOD prior20 sessions min5, elevated >=1.50.|Equality passes; doji/zero range fail; missing mandatory baseline unavailable; missing volume not veto. Multi-candle linkage deferred.|
|D08|Meaningful location -> sweep -> opposing displacement-qualified MSS -> linked zone -> subsequent hold; displacement and MSS may coincide after sweep; no extra BOS required.|Wrong zone or same creation/retest candle fails; mirrored sequence.|
|D09|Displacement break -> separate subsequent close strictly beyond level -> retest hold -> distinct post-hold micro BOS through confirmed 2L/2R pullback pivot with strict .25 buffer. Broken-level reach and close on accepted side.|No acceptance reuse, no original break reuse; no near-miss tolerance; expiry residual.|
|D10|FVG first/third wick gap >=1 tick, known at third close, middle candle validating displacement-break. Positive penetration and strict close on correct side of far boundary; equality neither hold nor inversion. Full mitigation distinct from invalidation; first full mitigation may hold, later not fresh. Strict close through creates distinct linked IFVG. Retest within 20 subsequent completed source-TF candles inclusive. Linked FVG initial entry; broken-level continuation allowed; IFVG/OB entry deferred.|Same-price new ID; candle21 fails; wick alone no inversion; no unrelated gap. Reuse/OB/IFVG residual.|
|D11|Stable contract/session/direction/family/source identity and explicit revision; rank independent evidence, no forced alternate or automatic flip; ties no preference; countertrend observation.|Rank swap retains ID; zone replacement revision with fresh evidence.|
|D12|Mandatory independent gates; descriptive confluence; no score/weights/probability; unsigned legacy isolated; news informational and unknown explicit.|High SNR cannot bypass MSS; optional missing volume not veto; overlap no inflated credit.|
|D13|WATCH/WAIT/ENTRY_VALID/MISSED/EXPIRED/INVALIDATED; NO_ANALYSIS availability; READY only current ENTRY_VALID. Preserve historical evidence; no chase, stale suppresses, independent requalification.|Stale prior READY suppressed; recovery reevaluates; no automatic rearm. Exact executable geometry/distance/TTL unresolved.|
|D19|Signed (C[t]-C[t-14])/Wilder ATR14; strict >1.25/<-1.25, equality neutral; 1m/5m/15m/30m/1h/4h; descriptive change and slope (t minus t-3)/3; groups 1/5/15 and 30/60/240 unanimous same nonneutral only aligned, all neutral neutral, mixed otherwise, missing explicit.|Provisional not confirmation; no SNR-only action; TradingView parity separate.|
|D28|Whole long zone strictly below internal EQ, short above, within causal named range; EQ midpoint, no tolerance; unknown range or outside approved retest distance WAIT; both families.|Touch/straddle/wrong side fail; anchors and distance residual.|
|D29|Mandatory HTF contextual zone/obstacle assessment; direct contact supportive; distinct HTF/LTF objects, causal provenance, missing vs empty.|No fabricated OB or duplicate overlap; exact construction/age residual.|

## Standing-authorized decisions (remaining IDs)
|ID|Selected policy and rationale|Implementation requirements and proposed acceptance tests|
|---|---|---|
|D14|A: Separate stop interaction, entry failure, thesis invalidation and HTF change. Conservative eligibility without false structural flips.|Long low <= stop / short high >= stop disables original entry; no inferred fill. D10 strict close invalidates linked FVG; D05 strict buffered close against named protected swing invalidates thesis. Equality at buffer fails. Wick-only not structural break; unrelated level no invalidation; same-bar stop/target order unknown; DOL change contextual. Broken-level failure and protected selection unresolved.|
|D15|Preserve original strict 25-point execution cap (attached playbook explicitly states it), normal 20–25 template. 35/45 not approved. Structural stop beyond causal invalidating swing/manipulation wick, never squeeze inward. No sizing change.|Round outward to tick; worst edge long upper entry bound minus stop, short stop minus lower entry bound. 25 passes cap only; 25.25 fails; display over-cap hypothesis as ineligible. Gross MNQ USD = points × 2 × user-supplied quantity; fees/slippage separate unknown. Exact buffer and protected reference selection deferred; no eligible risk result if missing.|
|D16|Zero–four genuine forward structural objectives, internal then external where supported; nearest obstacle explicit. No fixed spacing or forced slots; zero objectives non-actionable. Preserves original structural target logic.|Typed zone bounds, source TF, known time, direction and named range; price order, nearest edge for conservative room; overlapping objects retain provenance, no duplicate target credit. Zero/one/four and mirrored tests; behind-entry or invalidated zone rejected. Exact merge tolerance, execution offset and priority ties deferred.|
|D17|Report conservative room and R to nearest obstacle and each viable objective; retain original ~2R/50-point template as context, not new hard threshold. No hiding nearest wall with distant target.|Long nearest edge minus worst entry; mirror short; divide by positive worst-edge stop risk. Example 20022 entry, 20002 stop, 20035 obstacle =13 pts/.65R; farther 20062 =40 pts/2R. Unknown obstacle/risk blocks eligibility assessment. Exact minimum R/room and barrier bypass policy unresolved; no new threshold.|
|D18|Preserve confirmed fixed ET half-open sessions and A05 calendar safeguards; UTC internally. OR variants contextual, not standalone entries.|Globex 18–17, RTH 09:30–16, PM 04–09:30, ON 18–09:30, London 02–05, Asia 20–00 internal reference; previous RTH PDH/PDL. Final only with complete coverage; DST/rollover/missing minute/unknown closure tests. OR5/15/30 historical variants not selected as mandatory; shortened/partial/off-session policy deferred.|
|D20|Preserve A05 same-contract validated suffix then observed fallback, exchange-aligned 4h and shortened final bar, no unexplained omissions or seed-only current values. No new observation-start exception.|Wrong contract/gap/stitch rejected; completed vs provisional; reference timestamp parity; disabled 59-minute exception remains disabled. Residual calendar/observation-start choices and actual parity verification open.|
|D21|Read-only management context. Original +1R partial, TP1/halfway, second BOS and BE are plan-specific observations, not universal automatic actions; no sizing/allocation change.|Separate planned milestone, market touch, actual fill and actual stop change. No fill evidence means unknown. 1-contract no forced partial; no automatic BE; exact trigger precedence, cost-adjusted BE, allocations deferred.|
|D22|Separate per-leg excursion and post-exit hindsight. Adopt audit proposed configurable 15-minute review horizon from final verified exit, truncated at session end/gap/rollover; reporting only, not risk change.|Long MFE=max(0, high-entry), MAE=max(0,entry-low), mirror short, only known holding interval; quantity-aware gross mark-to-market on synchronized observations, not sum of independent extrema. Ambiguous boundary candles bounded/unknown. Partial exit, scaling, gap, mirrored and horizon tests. Exact giveback/portfolio envelope model deferred.|
|D23|Recorded receipt playback separate from opt-in historical simulation; no backdated/unseen fills. Conservative unknown ambiguous OHLC ordering.|Order submission must precede eligible observation; late receipt cannot fill earlier; same-bar both touched unknown; attempts/version separate; fees/slippage/penetration defaults unresolved; historical backtest deferred.|
|D24|Manual evidence-linked journal, exact execution IDs/contract/timezone, explicit setup association; preserve existing FIFO candidate only for separately validated reporting; no ambiguous auto-match or outcome-based discipline judgment.|Duplicate execution idempotent, correction audit trail, ambiguous same-time fills require association, unknown fees explicit. Genuine sanitized CSV schema, grouping/tags/plan catalog deferred.|
|D25|Compact current preferred/alternative layers, source TF/lifecycle, hide stale/invalidated by default with audit access; preserve manual drawings and stable ownership. Context-only offline scope.|Toggle changes visibility not analysis; refresh/TF preserves user drawings; stale snapshot cannot activate current drawings. Daily data only approved session definition; actual chart delivery/activation deferred.|
|D26|Local deterministic default; Telegram/external AI/recording/retention OFF pending separate consent. No transport activation.|Mock dedup by scenario/event/revision, stale suppression; no network transmission by default; no secret/account data.|
|D27|Preserve premarket ~11–15s acceptable, under30s goal; adopt audit proposed synthetic benchmark 60–120 min, p95 analysis <5s/report <2s as provisional engineering targets, not verified SLO or freshness authority. 20 shadow sessions proposed only after authorization.|Measure receipt-to-display, queue and freshness independently; stale never READY even if fast average; synthetic report counts missing/false confirmations; no profitability claim. Exact freshness budget, final SLO and live shadow access unresolved.|

## Residual register and handoff
All 29 IDs reviewed; policy direction selected or explicitly deferred. Not 29 fully resolved algorithms. C02 blockers: protected swing and dealing range anchors; meaningful level significance/age/overlap; delayed reclaim and cluster semantics; multi-candle linkage; OB/IFVG eligibility; executable entry geometry, distance, expiry and rearm; exact stop buffer; minimum room/R and obstacle bypass; target merge/offset. C03/C04/C05: freshness budget, state/event ordering, calendar coverage, benchmark and parity. MVP3: management trigger/allocations, excursion envelope/giveback, simulation assumptions, journal schema. Optional transport/provider/chart/retention and shadow access require separate authorization. Do not invent defaults or declare ENTRY_VALID when mandatory policy/input unavailable.

Coordinator: B03 informational scenario reporting can use independent validated context and explicit blockers. C02 produce versioned rule IDs, independent mirrored/boundary/negative/future-suffix fixtures; do not activate unresolved gates. C03 profile; C04 READY only current ENTRY_VALID; C05 exact contract, causal ordered evidence. No code changes, tests run, provider access, orders, chart activation or merge. Prior privacy restriction superseded; this register is published on the existing draft branch. Preserve existing draft and history. Owner review pass complete; C01 formal closure pending coordinator acceptance and residual disposition. No change to position sizing or trading window.


## Normative checkpoint C01-policy-v1.0 — 2026-12-18

This section and the consolidated 2026-12-17 register govern C02. Earlier working-register OPEN/PARTIAL labels, approval requests and alternatives are historical, not current instructions. Explicit owner decisions and later canonical coordinator decisions prevail. Standing authorization is limited to consistent design; it is not implementation acceptance. Source reconciliation: pinned audit H1–H3 crosswalk above (not independent raw-source reread), prior explicit approvals and A05 policy. No new trading parameters selected.

|ID|Policy disposition|Implementation disposition|
|---|---|---|
|D01|Approved|Time gate and cadence specified; actual freshness separate|
|D02|Approved|Hierarchy specified; protected structure and conflict detection unresolved|
|D03|Approved|Two families only; extra families deferred|
|D04|Approved direction|Significance, age, overlap and range anchors unresolved|
|D05|Approved numeric core|Pivot/buffer testable; protected swing and MSS semantics unresolved|
|D06|Approved numeric core|Immediate sweep testable; delayed reclaim/cluster semantics unresolved|
|D07|Approved numeric core|Single candle testable; multi-candle linkage deferred|
|D08|Approved sequence|Full reversal blocked by unresolved anchors/entry geometry|
|D09|Approved sequence|Full continuation blocked by expiry/entry geometry and failure rules|
|D10|Approved FVG baseline|Ordinary context FVG need not displacement; entry FVG must link middle candle; actual intersection required; OB/IFVG entry deferred|
|D11|Approved identity/ranking direction|Tie/incomparability no preference; exact comparable-stage ranking unresolved|
|D12|Approved|Mandatory checklist; optional indicators only if validated; scores deferred|
|D13|Approved lifecycle|READY alias only; TTL/distance/rearm unresolved|
|D14|Standing-authorized|Stop touch distinct; protected selection and continuation failure unresolved|
|D15|Standing-authorized preservation|25-point cap testable; exact structural buffer unresolved|
|D16|Standing-authorized direction|Zero–four objectives; merge/offset/priority unresolved|
|D17|Standing-authorized reporting|Conservative room/R calculation; minimum and bypass unresolved|
|D18|Standing-authorized preservation|Confirmed sessions; OR/partial/off-session residual|
|D19|Approved|Signed formula/classification; parity independent|
|D20|Standing-authorized preservation|A05 governs; parity/calendar verification independent|
|D21|Standing-authorized read-only|MVP3 trigger/allocation deferred|
|D22|Standing-authorized reporting|15-minute configurable review only; MVP3 envelope unresolved|
|D23|Standing-authorized separation|MVP3 simulation assumptions deferred|
|D24|Standing-authorized evidence policy|MVP3 schema/grouping deferred|
|D25|Standing-authorized presentation|Later B06 explicit Clear governs existing expired drawings; hide stale report layers does not clear installed drawings|
|D26|Standing-authorized default|External delivery/AI/recording deferred; later B06 design approval not activation|
|D27|Standing-authorized engineering proposal|Provisional benchmark targets not accepted SLO; freshness/shadow permission unresolved|
|D28|Approved strict location|Whole-zone midpoint predicate testable; causal anchors unresolved|
|D29|Approved contextual requirement|HTF map/obstacles mandatory; direct contact supportive; zone construction/age unresolved|

### Residual decision queue (recommendations, not approvals)

|Residual / IDs|Recommended disposition|Dependency / safe behavior|
|---|---|---|
|R1 D04/05/28/29 significance, protected swing, range anchors|Use candidate-linked previously confirmed structural references and typed provenance; require original evidence for exact selection/age/overlap.|C02 independent primitives now; no invented producer or full eligibility.|
|R2 D06–10 delayed reclaim, cluster, multi-candle, OB/IFVG|Keep immediate sweep and single-candle linked FVG baseline; defer extensions until separate evidence.|C02 baseline fixtures; do not substitute generic zone.|
|R3 D09/13/14 entry geometry, expiry, rearm, failed continuation|Keep confirmation separate from executable price; require independent new evidence after missed/expired/invalidated; no numerical chase or TTL default.|C02 lifecycle tests now; full eligibility blocked.|
|R4 D15–17 stop buffer, target merge/offset, minimum room/R, obstacle bypass|Keep strict 25 cap and conservative worst-edge calculations; do not infer universal 2R or stop buffer from examples.|Owner decision only when source evidence insufficient; no ENTRY_VALID.|
|R5 D18/20/27 calendar, freshness, performance|Reuse A05 and B02/B08 reviewed evidence; no unverified closures, gap exceptions or lease extension. Benchmark targets remain proposals.|B02/B08/C03 owners; no duplicate work.|
|R6 D21–24 management/replay/journal|Read-only evidence separation; defer exact management triggers, costs, grouping and simulation until MVP3.|No orders, inferred fills or recording.|
|R7 D25–27 delivery/shadow|Follow later B06 design and separate activation gates; no external transfer or shadow by default.|B06/B07/C04 owners; no activation.|

### C02 contract and acceptance recommendation

Recommend scoped C01 policy acceptance, not closure of all residual algorithms. Pin this register by immutable commit and version; any semantic change requires a new version with decision provenance. C02 may implement independently eligible pure predicates and causal synthetic oracles under assigned ownership, including strict thresholds/equality, mirrored paths, missing inputs, exact identity, event ordering and future-suffix invariance. Positive end-to-end entry fixtures must not assert live eligibility while mandatory definitions remain unresolved; use explicit synthetic supplied references and label conditional predicate results. D10 retest 20th inclusive, D06 10-bar context not TTL; D05 strict beyond buffer; D28 entire zone strict side. No numerical parity or profitability claim. B03 informational reporting can proceed independently; MVP1 integration remains critical path. No application changes, merge or activation.
