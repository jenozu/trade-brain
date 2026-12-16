---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first]
---
# Windows Local Acceptance

Windows 11 Pro, 32 GB RAM; local Python 3.12.10 venv, Node/npm and Git reported by implementation agent. No VPS. Loopback dashboard 127.0.0.1:8765; use repository scripts and current branch README. Never publish secrets, actual provider candles, screenshots, local identifying paths, journals or logs.

[Windows integration record](https://github.com/jenozu/trade-alerts/blob/6c89036d588ed687855ccd410a5e486c4ebafdb4/docs/LOCAL_WINDOWS_INTEGRATION.md) is historical local-only checkpoint (2026-12-14), [PR36](https://github.com/jenozu/trade-alerts/pull/36) later publication. Reported full pytest 1002 passed with GIT_CONFIG_NOSYSTEM=1, local integration 1044 passed; dashboard build/tsc, Playwright 10/10. CRLF hash failures matter; use documented LF settings, do not weaken archive verification. Hosted PR36 exact head 1d59df3f5635d091669bb97f4d2d6b0c996bf195: [integrated application failure](https://github.com/jenozu/trade-alerts/actions/runs/49443001990), [dashboard success](https://github.com/jenozu/trade-alerts/actions/runs/49443002048). Do not conflate local and hosted.

Reported 15-minute sim MNQH27 live observation: 176 samples, connected/fresh throughout, no blank bundle, 4h warmup gate 5/15; analysis median 555ms/p95 703ms, API median 36ms. Not independently rerun; not evidence of full analysis or recovery. REST completed authoritative; preview partial/late print comparison fix not a change to completed candles. [Rollover note](https://github.com/jenozu/trade-alerts/blob/6c89036d588ed687855ccd410a5e486c4ebafdb4/docs/LIVE_ROLLOVER_STARTUP.md).

## B04 / P03 desktop acceptance — 2026-12-16

Accepted separately from combined Windows application acceptance at Topstep PR1 f5f2e574d7363b8662174d388388f910038c81ca, extension v0.3.1. [Official desktop evidence](https://github.com/jenozu/topstep/pull/1#issuecomment-7788867363) records 12/12 scoped checks and explicit owner approval; coordinator confirmed exact head and [hosted CI](https://github.com/jenozu/topstep/actions/runs/49725785109). All 78 original IDs preserved, zero synthetic drawings remain, P03 disabled. Owner-attested single MNQH27 practice chart only, bounded network observations, no actual provider or funded-account acceptance. See [[TopstepX Integration Status]] for scope and limitations. Do not repeat P03 without new evidence; actual chart synchronization remains gated by B06/B07. Combined B08 acceptance still outstanding.

## Remaining acceptance at exact combined head
- Clean LF checkout; check SHA, dependencies, start/stop/diagnostic PowerShell scripts; synthetic/mocked tests then authorized read-only local live separately.
- Verify loopback only, exact contract, feed health, partial quote/batched trades, warmup/available context, canonical publication, no stale actionable UI, no real recording. Check actual latest CI first.
- Simulate restart/reconnect, gaps and backfill, rollover, expired calendar, recovery without overwriting prior records; measure responsiveness/payload/CPU/memory during open and failure, lease not extended by updating.
- Repeat TradingView parity after 4h and ATR fixes. Verify contextual sidecar and chart publication after runtime integration. Use the accepted P03 checkpoint as dependency evidence; actual synchronization requires separately authorized B06/B07 practice testing. Record pass/fail, code SHA, date and sanitized metrics; no credentials, raw prices or account access.

Status: local and controlled feed observations reported for PR36/local branch; PR37/38 hosted synthetic verification passed; combined Windows/live acceptance outstanding. [[Known Issues]].
