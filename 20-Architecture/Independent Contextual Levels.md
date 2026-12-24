---
type: architecture
status: active
created: 2026-12-15
updated: 2026-12-15
confidence: observed
tags: [mnq, live-first]
---
# Independent Contextual Levels

> Current status (2026-12-16): A03/A04 and combined A07 accepted synthetically at PR43 39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b. Runtime sidecar wiring is implemented, not blocked; actual B02 freshness/calendar, B06 transport and B08 final Windows acceptance remain outstanding. Prior PR38 evidence below is historical. See [[Current System State]] and [[Master Completion Checklist]].

Approved baseline verified in [sessions config](https://github.com/jenozu/trade-alerts/blob/12f9a183d0bd6485d4fa9e69c7acc7e9343a533d/config/sessions.yaml). Fixed America/New_York local intervals, half-open, converted independently to UTC for DST (London is fixed ET, not UK local). Globex trading date rolls 18:00 ET.

| Pair | Window ET | Final / availability |
|---|---|---|
| PDH/PDL | prior RTH 09:30–16:00 | available next Globex open 18:00 |
| London | 02:00–05:00 | 05:00 |
| Overnight | prior evening 18:00–09:30 | 09:30 |
| Premarket | 04:00–09:30 | 09:30 |

Developing extrema use only known completed received 1m prefix; final only when entire expected window is covered. Missing minutes affect only intersecting windows; no silent previous-date substitute, fabricated bars or forward-fill. Reject duplicate, malformed, off-grid, wrong contract/rollover/session; late receipts visible only at later cutoff. Stale or unverified feed means stale context, no active export. Approved full closures only; shortened/partial closure policy unresolved. No off-session carry by default. Asia 20:00–00:00 is legacy secondary context, not one of eight independent lines.

[Calculator](https://github.com/jenozu/trade-alerts/blob/12f9a183d0bd6485d4fa9e69c7acc7e9343a533d/src/independent_chart_levels.py) validates known existing selected canonical structural S/R and liquidity only; no automatic significance/rank rule. Null means unavailable, empty means explicitly evaluated none. Stable canonical drawing IDs survive development/finalization/price updates; replacement of owned set, no stale union. No action/entry scenario generated.

[Publication adapter](https://github.com/jenozu/trade-alerts/blob/12f9a183d0bd6485d4fa9e69c7acc7e9343a533d/src/contextual_publication.py) accepts same-cutoff validated snapshot and exact full completed prefix plus independent actual provider feed at that cutoff. Strategy-gated snapshot feed may be disconnected during SNR warmup; never promote it to fresh artificially. Display-only sidecar `display.contextual_levels` must publish atomically with snapshot/candles and existing lease, not enter canonical recording bundle. If no same-cutoff snapshot, sidecar absent. Dashboard fixture can display eight lines during 4h warmup, rows/coverage even off-screen, stale context while updating; action/export gated separately. Runtime wiring absent in inspected runtime; no Topstep export integration yet.

[Module handoff](https://github.com/jenozu/trade-alerts/blob/12f9a183d0bd6485d4fa9e69c7acc7e9343a533d/docs/INDEPENDENT_CHART_LEVELS_HANDOFF.md); [publication handoff](https://github.com/jenozu/trade-alerts/blob/12f9a183d0bd6485d4fa9e69c7acc7e9343a533d/docs/CONTEXTUAL_PUBLICATION_HANDOFF.md); [tests](https://github.com/jenozu/trade-alerts/blob/12f9a183d0bd6485d4fa9e69c7acc7e9343a533d/tests/test_contextual_publication.py). PR38 five workflows success, synthetic only. Implemented + Synthetic verification passed; runtime and P04 integration Blocked. Owner decisions: independent significant level producer/selection, age, lifecycle, timeframe and ranking; holidays/shortened sessions, empty-minute handling, off-session display. See [[Strategy Owner Decisions]].
