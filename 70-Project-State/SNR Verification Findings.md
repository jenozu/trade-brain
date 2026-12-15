---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-15
confidence: observed
tags: [mnq, live-first]
---
# SNR Verification Findings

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
