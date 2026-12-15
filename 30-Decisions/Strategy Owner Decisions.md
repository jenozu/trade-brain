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
