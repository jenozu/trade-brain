---
type: decision
status: active
created: 2026-12-11
updated: 2026-12-11
confidence: observed
tags: [mnq, nq, live-first]
---
# MNQ primary instrument

The user clarified on 2026-12-11 that they trade Micro E-mini Nasdaq-100 futures (MNQ), not E-mini Nasdaq-100 futures (NQ). This supersedes earlier Live First NQ-only requirements, including the Phase 0 proposal to change the existing MNQ default to NQ.

## Active requirements
- Default live instrument, contract discovery, historical warmup, MarketHub subscription, chart, signed SNR, scenario analysis, structural levels, replay, journal and reviews to MNQ.
- Resolve the exact active MNQ contract; do not select NQ by substring, use NQ candles as MNQ candles, or mix contracts during rollover.
- MNQ tick size is 0.25 index points; contract multiplier is USD 2 per point (USD 0.50 per tick). NQ is USD 20 per point (USD 5 per tick). Verify provider contract metadata and exchange specifications before using these values for financial calculations. P&L, risk and fees must use actual instrument, quantity and executions.
- NQ and MNQ track the same index but have separate order books and may differ in OHLCV, liquidity, SNR and fills. NQ may be an explicitly labeled optional contextual reference in future, not an implicit substitute.
- Existing backtesting defaults, archived datasets, code, test contracts, and research results must remain unchanged until provenance is audited. The user suspects previous backtesting may have used NQ; this is not verified. Inventory instrument/contract IDs, data sources, multipliers and configuration for each relevant historical run before interpreting it. Do not relabel results or assume they transfer unchanged.
- Current priority is local MNQ ProjectX connectivity and live analysis; no historical experiment reruns authorized.
- Keep repository names and historical NQ terminology unchanged where they describe actual prior work. Update active requirements and future fixtures to MNQ.

See [Live First master specification](../20-Architecture/LIVE_FIRST_SPEC.md).