# C02 private checkpoint 1.0.0
Status: partial offline validation; not implementation acceptance.
Source: attached consolidated C01 register, all 29 rows; original playbook and NotebookLM excerpts cross-checked. Remote pinned specifications and H1–H3 not independently verified. C01 takes precedence over older conflicting strategy text.

## Blockers
- D02/D05/D14/D15/D28: protected swing selection, range anchors, stop buffer.
- D04/D06: significance, age, overlap, delayed reclaim and clusters.
- D07–D10: multi-candle linkage, OB/IFVG eligibility and reuse, broken-level failure.
- D09/D13/D28: executable geometry, distance, expiry, rearm.
- D16/D17: target merge/offset/ties, minimum room/R, obstacle bypass.
- D18/D20: calendar completeness, shortened/partial/off-session and observation-start choices; reference parity.
- D29: contextual zone construction and age.
- C03–C05: freshness budget, full event ordering, calendar coverage, benchmarks/parity.
- MVP3 D21–D24: management allocations/precedence, excursion envelope/giveback, simulation assumptions, journal schema.
- D25–D27: external transport/chart/provider/retention/shadow access deferred; final SLO unresolved.

## Isolated implementation sequence (proposed, not assigned runtime paths)
1. c02/primitives: extend independent arithmetic, pivot and causal fixture coverage; no production wiring.
2. c02/events: typed immutable evidence, exact contract identity, completed candle and known/receipt timestamps; test future suffix and cross-contract rejection.
3. c02/context: consume validated B01/B02 context; test missing versus empty, calendar and provenance. Do not modify B02/B03/B06.
4. c02/lifecycle: test independent scenario identity, revisions, stale suppression; C04 owns READY integration.
5. c02/risk_reporting: consume named stop/zone/range inputs; no invented anchors or thresholds.
6. Coordinator review against pinned specifications; only after residual disposition consider integration. Entry remains disabled.

## Limitations
70 synthetic fixtures pass. Prices in primitives are integer quarter-point ticks; SNR/ATR and median are supplied inputs, not calculated from candles. Pivot ties are treated strictly in the prototype only; tie semantics are not owner-approved. Sequence fixtures test ordering and supplied linkage, not detection or actual event identity. Excursion tests use supplied extrema, not holding interval reconstruction. No complete contract, calendar, lifecycle, target, journal, benchmark or drawing implementation. READY and transport are unconditional offline interlocks, not tests of production state machines. No live access, publication, merge, runtime edits or orders. Remaining independently eligible coverage is open; this is not C02 closure.

Run: python validate.py (Python 3.9+ with IANA timezone data). JSON null denotes unavailable. Expected outputs are authored synthetic oracles, not market observations.
