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

All comparable directional classifications reportedly matched. Not six-timeframe numeric parity. Sample count, exact tolerance, timestamps and full private diagnostic exports not independently available here; no licensed data copied.

## Remediation gates
1. CME session-aligned 4h candles including shortened final session candles; update validation and tests. [Runtime at PR38](https://github.com/jenozu/trade-alerts/blob/12f9a183d0bd6485d4fa9e69c7acc7e9343a533d/src/live_first_runtime.py) still explicitly uses legacy UTC full buckets. No verified production fix.
2. Same-contract historical ATR initialization before rollover, with approved observation start, integrity and gaps preserved. Do not stitch other contracts, forward-fill or broaden closure rules. No published remediation ref identified in observed branch search; local-only status unconfirmed.
3. Compare identical exact-contract timestamps/OHLC, session boundaries and warmup, completed values, TR/ATR/SNR at recorded precision, explicit tolerance and directional labels. Re-run after corrections; include threshold boundaries, shortened session, DST, gaps, rollover, trailing incompleteness and reconnect. Formula unchanged.

Status: Implemented; Synthetic verification passed (PR37 signed SNR workflow [49448997843](https://github.com/jenozu/trade-alerts/actions/runs/49448997843)); reported partial live agreement; Blocked for complete parity. See [[Original Signed SNR]], [[Known Issues]], [[Repository and Branch Registry]].
