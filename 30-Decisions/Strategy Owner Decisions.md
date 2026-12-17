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
