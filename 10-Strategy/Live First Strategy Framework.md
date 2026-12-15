---
type: strategy
status: active
created: 2026-12-15
updated: 2026-12-15
confidence: observed
tags: [mnq, live-first]
---
# Live First Strategy Framework

Durable original intent reconciled with v1.3; not a new automated strategy policy or proof of edge. See [[Original Strategy Sources]] and [[Strategy Owner Decisions]] for conflicts.

## Context vs trigger
Daily/4h/1h external structure and draw on liquidity, 30m/15m intraday context, 5m/1m execution are the companion framework; exact precedence pending D02. Separate structural thesis, lower-timeframe momentum, relevant location and confirmation. CHoCH on a smaller timeframe can be retracement; do not flip session bias automatically. Evaluate respected/disrespected PD arrays and protected versus weak swings. Liquidity (external/internal highs/lows, equal levels, imbalance/equilibrium) is a possible objective, not certainty or reversal evidence. A wick poke without follow-through is a possible sweep; displacement/decisive completed close and follow-through support BOS/MSS, not mere touch. Pivots only known after right-side confirmation.

## Two current product setup families
- Rejection/reversal: meaningful level reached → sweep/reclaim → opposite displacement → qualifying MSS → matching retest holds → eligible entry. Historical stricter rule: retest FVG/OB created by validating displacement; IFVG/change in state of delivery emphasized in NotebookLM notes. D05–10 resolve exact reclaim, BOS/MSS, displacement, retest identity, timing and lifecycle. No retest, no entry.
- Breakout/continuation: level reached → decisive displacement break → acceptance → retest holds → distinct subsequent micro BOS → eligible entry. No generic continuation flag substitutes for micro BOS. A failed breakout may warrant a different thesis only after independent qualification, not automatic flip.
- VWAP/cloud and opening-range reactions historically described as additional setups; keep as contextual variants unless owner approves a separate family. EMAs, volume, RSI, SMT, candle patterns are historical confluence candidates, not independent triggers.

## Location, invalidation, targets
Use named causal dealing ranges for premium/discount; original strict entry-zone long discount/short premium and avoid no-man's-land; exact range, straddling EQ and mandatory gate pending D28. Historical FVG: three candle wick gap between first/third, displacement; inverse gap when opposing imbalance invalidated and potentially respected on retest; OB last opposing candle or block before strong move. Old chat prototype code used inconsistent middle-candle detection; do not turn that into an approved algorithm. D10/D29 require explicit bounds, displacement link, mitigation/invalidation, lifecycle and HTF supply/demand selection. No lookahead.
Structural stop beyond protected pivot/invalidating wick/zone; report excessive risk, never move inward to fit. Historical 20–25 preferred / strict 25 cap vs 35 legacy gate and reviewable 45 guideline unresolved. Meaningful nearest directional structural obstacles and objectives, up to four, not fixed 25/50/75/100 or mandatory four. Historical 50-point aspiration and optional runner are not guarantees. Partial/BE management preferences (banked +1R or second BOS vs TP1/halfway) conflict; manual only, no fill inferred from touch. Risk capacity, size, fees/slippage and account limits separate; no automatic orders.
Session baseline [[Independent Contextual Levels]]; legacy new entries 09:30–10:30 ET vs companion 09:25–11:00 and proposed observation through 11:30 (D01). Confluence 0–100 ranks evidence only, not calibrated probability. No forced preferred or alternate. WAIT/NO ANALYSIS if insufficient, stale or unconfirmed. Original signed SNR is momentum context, not entry/exit by itself.

Historical notes [[Market Structure]], [[Premarket Breakout]], [[Risk Management]] describe September research implementation; consult audit [original strategy reconciliation](https://github.com/jenozu/trade-alerts/blob/3f31489a64632961821602c8b4c231096d5f0b1c/docs/audit/ORIGINAL_STRATEGY_RECONCILIATION.md) before any production rule change.
