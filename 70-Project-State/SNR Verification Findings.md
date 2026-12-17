---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first]
---
# SNR Verification Findings

**Current A07 baseline (2026-12-16):** [Trade Alerts draft PR43](https://github.com/jenozu/trade-alerts/pull/43), `integration/live-first-mvp1-combined` @ `39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b`. Accepted synthetic/mock foundation, not merged, not live/Windows release acceptance. All 15 applicable hosted workflows passed; see [[Master Completion Checklist]] for exact evidence. New MVP1 application work starts at this SHA unless the coordinator accepts a successor. Do not branch from old main or isolated component heads.

A02 and A05 are accepted at bounded numerical/synthetic scope. PR39 @ 0afd8abf5f3821d9bc30188ded3216f6a2590318: six original reference samples accepted under revised criteria, same-input mathematics verified, five hosted workflows green. A07 includes this exact ancestor and seeded minute-boundary recomputation. Preserve signed (Close - Close[14]) / ATR(14), Wilder smoothing period 14; bullish strictly > +1.25, bearish strictly < -1.25; 1m/5m/15m/30m/1h/4h. Do not infer unrestricted provider parity. B08 accepted preparation requires exact contract/boundaries/OHLC/labels, same-input absolute <=1e-9, cross-provider ATR relative <=0.05%, SNR/change/slope absolute <=0.001. Earlier provisional criteria/results below are historical.

A05 D1–D4: validated same-contract suffix then observed fallback; seed cannot supply observed context or current evidence alone; no unexplained omission, optional 59-minute ATR-only exception disabled; conservative fallback until exact-contract calendar authorization. B02 calendar evidence accepted, implementation/permissions outstanding. Actual final-candidate comparisons remain B08.

## Historical record — superseded where inconsistent (preserved)

The material below records earlier observations or assignments. Do not use it to select the current baseline, task status or operating instructions; the current section and [[Master Completion Checklist]] control.

As of 2026-12-15. Formula recovered and synthetic implementation verified at combined PR37; live numerical evidence is user/Claude-reported, not independently rerun by this documentation agent. User installed recovered Pine v6 diagnostic on exact MNQH2027; Claude compared native ProjectX same-contract samples read-only.

| TF | Reported SNR agreement |
|---|---|
| 1m | effectively exact |
| 5m | accepted, ~9.5e-7 absolute difference |
| 15m | outside tolerance, ~9.7e-5 |
| 30m | effectively exact |
| 1h | effectively exact |
| 4h | outside tolerance, ~6.4e-4 |

All comparable directional classifications reportedly matched. Not six-timeframe numeric parity. Sample count, exact sample timestamps and full private diagnostic exports not independently available here; no licensed data copied.

## Provisional acceptance criteria used in the investigation
Coordinator-confirmed on 2026-12-15; these are the provisional comparison criteria used for the reported six-timeframe investigation, not a new general release standard or independently rerun result.

| Quantity | Required agreement |
|---|---|
| Exact MNQ contract, candle timestamps and prices (OHLC) | Exact match |
| Wilder ATR | Absolute difference at most 1e-4 |
| SNR, change, three-bar slope | Absolute difference at most 1e-5 for each |
| Directional classification | Exact label match, independent of numeric tolerance |

A small numerical error does not excuse a direction mismatch. For near-threshold samples, Pine comparison operators round float operands to nine fractional digits, whereas the current Python classifier compares strictly without this quantization. See [[Original Signed SNR]] and the [official Pine documentation](https://www.tradingview.com/pine-script-docs/language/type-system/#float). Include explicit boundary checks when comparing the next remediation checkpoint. The six-timeframe results table reports SNR differences only; no unreported ATR, change or slope results are inferred.

## Approved remediation direction and outstanding verification
The coordinating agent confirmed on 2026-12-15 that the original signed formula, thresholds and the following two correction priorities are already approved; these are implementation and verification tasks, not policy selections awaiting owner approval. Full parity, publication and acceptance evidence remain outstanding.
1. CME session-aligned 4h candles including shortened final session candles; update validation and tests. [Runtime at PR38](https://github.com/jenozu/trade-alerts/blob/12f9a183d0bd6485d4fa9e69c7acc7e9343a533d/src/live_first_runtime.py) still explicitly uses legacy UTC full buckets. No verified production fix.
2. Same-contract historical ATR initialization before rollover, with approved observation start, integrity and gaps preserved. Do not stitch other contracts, forward-fill or broaden closure rules. No published remediation ref identified in observed branch search; local-only status unconfirmed.
3. Compare identical exact-contract timestamps/OHLC, session boundaries and warmup, completed values, TR/ATR/SNR/change/slope at recorded precision using the provisional criteria above, and exact directional labels. Re-run after corrections; include threshold boundaries, shortened session, DST, gaps, rollover, trailing incompleteness and reconnect. Formula unchanged.

Status: Implemented; Synthetic verification passed (PR37 signed SNR workflow [49448997843](https://github.com/jenozu/trade-alerts/actions/runs/49448997843)); reported partial live agreement; Blocked for complete parity. See [[Original Signed SNR]], [[Known Issues]], [[Repository and Branch Registry]].
