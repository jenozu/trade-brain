---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first]
---
# Windows Local Acceptance

**Current A07 baseline (2026-12-16):** [Trade Alerts draft PR43](https://github.com/jenozu/trade-alerts/pull/43), `integration/live-first-mvp1-combined` @ `39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b`. Accepted synthetic/mock foundation, not merged, not live/Windows release acceptance. All 15 applicable hosted workflows passed; see [[Master Completion Checklist]] for exact evidence. New MVP1 application work starts at this SHA unless the coordinator accepts a successor. Do not branch from old main or isolated component heads.

[Accepted B08 procedure (PR3)](https://github.com/jenozu/trade-brain/blob/47f1f558bbca379e64410be3bcb7d6250726d0d8/70-Project-State/B08%20Windows%20Acceptance%20Preparation.md) is authoritative; all eight approved decisions and clarifications remain binding. Actual B08 must use final approved MVP1 checkpoint with applicable B01–B07, not A07. Five cold starts, thirty warm refreshes, twenty plotting attempts; warm end-to-end p95 <=30 seconds target, zero safety failures. Startup <90s and SNR/context <2s proposed benchmarks only. D1 separate test scopes; D2 exact SNR comparisons; D3 measurements; D4 Python/npm locks and explicit line endings before final release; D5 calendar/shortened sessions/DST; D6 retire legacy services; D7 synthetic rollover; D8 owner-controlled network interruption, no firewall changes. No real recording without authorization. Expired payload cannot authorize chart mutation; no assumed automatic stale-line removal. A07 agent-reported CRLF workaround GIT_CONFIG_NOSYSTEM=1 does not replace reproducibility work. P03 accepted separately; P04 actual transport and B07 safety remain unaccepted.

## Historical record — superseded where inconsistent (preserved)

The material below records earlier observations or assignments. Do not use it to select the current baseline, task status or operating instructions; the current section and [[Master Completion Checklist]] control.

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
