---
type: project-state
status: active
created: 2026-12-16
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first, mvp, windows]
---
# B08 - Windows Acceptance Preparation (read-only)

Prepared 2026-12-16. Scope: preparation only. No application change, no installation change, no ProjectX access, no chart activation, no interference with A07.

## 0. Basis and what was verified

| Item | Observed |
|---|---|
| Repo access | trade-alerts, trade-brain, topstep: all PRIVATE, authenticated `gh` read access confirmed |
| Pins present locally | PR37 `6c89036d`, PR38 `12f9a183`, PR39 `0afd8abf`, PR40 `9e12f920`, PR42 `72fb2897` all resolve as commits after fetch |
| Topstep successor | `05bb8e4c` (P04, PR3) - not inspected beyond A06 note |
| Combined A07 SHA | **Does not exist yet.** Every step below runs against `<A07_SHA>` only |
| Scripts reviewed (at PR40) | `scripts/windows/Start-TradeAlerts.ps1`, `Stop-TradeAlerts.ps1`, `Test-TradeAlertsEnvironment.ps1`, `Test-ProjectXConnection.ps1` |
| App surface (at PR40) | `src/live_first_app.py`: `GET /api/health`, `GET /api/state`, `GET /`; flags `--mode synthetic|mock|live`, `--subscription`, `--approved-gaps`, `--rollover-start`, `--practice-only`, `--record-synthetic`, `--port` (default 8765, TrustedHost loopback) |
| Local checkout | `local/integration-2026-12-14` @ `51c0531` has an **uncommitted edit to `src/live_first_app.py`**. Acceptance must NOT use this checkout; use a separate clean clone/worktree and leave it untouched |

Docs read: Master Completion Checklist, MVP Release Milestones, Windows Local Acceptance, A06 Security Remediation, `docs/A05_SNR_OWNER_POLICY.md` @ PR39, `docs/CONTEXTUAL_PUBLICATION_HANDOFF.md` @ PR40, the PR37 Windows checklist previously accepted (2026-12-14).

---

## 1. Windows installation and startup procedure

All commands in PowerShell. `<A07_SHA>` is supplied by the coordinator. Nothing below touches the existing `trade-alerts` checkout.

### 1.1 Clean checkout of the exact SHA
```powershell
$A = Join-Path (Split-Path (Get-Location)) 'trade-alerts-b08'      # new folder, never the existing checkout
git -c core.autocrlf=false -c core.eol=lf clone https://github.com/jenozu/trade-alerts.git $A
cd $A
git config core.autocrlf false; git config core.eol lf
git fetch origin <A07_SHA>
git switch --detach <A07_SHA>
git rev-parse HEAD                                            # must equal <A07_SHA> exactly
git status --porcelain                                        # must be empty
git ls-files --eol | Select-String 'w/crlf' | Measure-Object  # Count must be 0
```
Ancestry gate (must all print nothing / exit 0):
```powershell
foreach ($p in '6c89036d588ed687855ccd410a5e486c4ebafdb4','12f9a183d0bd6485d4fa9e69c7acc7e9343a533d','0afd8abf5f3821d9bc30188ded3216f6a2590318','9e12f920178d48b329b2da3c0483513862dca47d','72fb28978a290a6a6e00ddf96680ca694eb92473') { git merge-base --is-ancestor $p HEAD; "$p ancestor=$($LASTEXITCODE -eq 0)" }
git rev-parse HEAD:.github/workflows/run-trade-experiment.yml   # must equal 380ef46d626e131233794e4c02a27ac4f20bd6e5 (A06 quarantined blob)
```
Also confirm hosted CI for `<A07_SHA>` is green (`gh run list --commit <A07_SHA>`) before starting; local results are recorded separately from hosted.

### 1.2 Python environment
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip==<pinned>
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -r requirements-live-integration.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pip freeze > $env:TEMP\b08-freeze.txt   # evidence; compare to the reference freeze
```

### 1.3 Node / dashboard
```powershell
cd dashboard; npm install --no-audit --no-fund; npm run build; npx playwright install chromium; cd ..
```
(`Start-TradeAlerts.ps1 -Build` does the same install+build if `node_modules` is missing.)

### 1.4 Environment configuration (credentials never exposed)
- Copy `.env` from the existing secure location into the new folder root (do not re-type, do not paste into chat, do not print).
- `git check-ignore -q .env` must succeed and `git ls-files .env` must be empty.
- `.\scripts\windows\Test-TradeAlertsEnvironment.ps1` prints only set/blank per variable.
- Leave `TELEGRAM_*` blank/false and `TOPSTEP_*` blank (retired / alias). `DATA_DIR` defaults to a Linux VPS path in `.env.example` - confirm the app does not need it locally (owner decision D6 below).

### 1.5 Start / health / stop / restart
| Action | Command | Expected |
|---|---|---|
| Start synthetic | `.\scripts\windows\Start-TradeAlerts.ps1 -Mode synthetic -NoBrowser` | `Running: http://127.0.0.1:8765/ mode=synthetic ... read_only=True` |
| Health | `Invoke-RestMethod http://127.0.0.1:8765/api/health` | `read_only=True`, `persistent_recording=False`, `recording_status=disabled` |
| Loopback only | `Get-NetTCPConnection -LocalPort 8765 -State Listen` | LocalAddress `127.0.0.1` only |
| Dashboard | open `http://127.0.0.1:8765/` | page loads, no build-error JSON |
| Stop | `.\scripts\windows\Stop-TradeAlerts.ps1` | `Stopped (PID n)`, port free, no `data\state\live-first-app.pid` |
| Restart | Stop then Start | new PID, health returns within timeout |
| Crash recovery | kill PID manually, then Start | stale PID file removed automatically, app starts |
| Port clash | start while another listener holds 8765 | `START FAILED: port 8765 is already in use` |

Logs: `data\logs\live-first-app.log` / `.err.log` (gitignored). Never attach raw logs from live mode; summarise counts only.

### 1.6 Reproducibility issues found (document only; not fixed)
| ID | Issue | Impact | Proposed change (needs authorization) |
|---|---|---|---|
| R1 | `requirements.txt` uses ranges (`pandas>=2.2,<3`, `numpy`, `pyarrow>=15,<24`, `pytest`); `websocket-client>=1.8,<2` | Two installs on different days can differ | Add a hashed lock (`pip-compile --generate-hashes`) or a committed reference `pip freeze` for Windows py3.12 |
| R2 | No `dashboard/package-lock.json` (A06 SEC-012, deferred) | `npm install` resolves transitive deps freshly | Commit lockfile and use `npm ci` |
| R3 | No `.gitattributes` | CRLF can break archive hash checks if a user's global autocrlf=true | Add `* text=auto eol=lf`; until then clone with the `-c` flags above |
| R4 | Python version not pinned in scripts (env check only requires >=3.11) | 3.11 vs 3.12 drift | Require 3.12.x in acceptance; record exact version |
| R5 | Node version unpinned (script says 22+) | build drift | Record `node --version`; propose `.nvmrc`/`engines` |
| R6 | `.env.example` still contains VPS `DATA_DIR`, Telegram, `TRADE_ALERTS_RESTART_SERVICES` | Confusing; retired scope | Docs cleanup after A07 |
| R7 | Start script health wait only proves `/api/health` answers, not market-data readiness | "Started" != ready | Acceptance measures readiness separately (section 6) |
| R8 | Start script launches with `-WindowStyle Hidden`; no log rotation | Long runs grow logs | Note only |
| R9 | `Stop-TradeAlerts.ps1` uses `Stop-Process -Force` (no graceful shutdown) | Lifespan cleanup may not run | Acceptable since state is in-memory; record if workspace/recording ever enabled |

---

## 2. Exact verification checklist (stage gates)

| Stage | Name | Network/provider | Owner approval required? |
|---|---|---|---|
| S0 | Pre-flight: SHA, ancestry, hosted CI, quarantined workflow, clean tree | GitHub read only | No |
| S1 | Offline synthetic verification (tests + fixtures + Playwright) | None | No |
| S2 | Local application startup (synthetic, mock) | Loopback only | No |
| S3 | Read-only ProjectX connectivity (`Test-ProjectXConnection.ps1`) | ProjectX REST + MarketHub, sim subscription | **Yes - separate written authorization** |
| S4 | Market-data readiness (live mode, read-only, sim) | ProjectX | **Yes** (can share S3 authorization only if it says so explicitly) |
| S5 | Premarket workflow acceptance (B01-B03 features) | ProjectX | **Yes**; also needs B01-B03 implemented |
| S6 | Authorized practice-chart synchronization | ProjectX + TopstepX practice chart | **Yes - separate**, after B04 + B06 accepted |
| S7 | Final performance and recovery | ProjectX (+ chart if S6 passed) | **Yes** |

Stop rule for every stage: any unexpected output, any credential/account identifier on screen, any chart mutation not expected, any write outside `data\logs` -> STOP, Stop-TradeAlerts, record, do not retry blindly.

---

## 3. Synthetic test plan (S0-S2, no approval needed)

Run in the B08 clone with `$env:PYTHONPATH = "$PWD;$PWD\src"` and `$env:GIT_CONFIG_NOSYSTEM = '1'`.

| # | Command | Pass |
|---|---|---|
| T1 | `python -m pytest -q tests/test_live_first_runtime.py tests/test_live_projectx.py tests/test_live_contracts.py tests/test_live_setup_state.py tests/test_live_first_analysis.py tests/test_signed_snr.py tests/test_snr.py tests/test_snr_production.py tests/test_rollover.py` | 0 failed |
| T2 | `python -m pytest -q tests/test_independent_chart_levels.py tests/test_contextual_publication.py` (+ any A07-added contextual runtime tests) | 0 failed |
| T3 | A06 security set: `tests/test_archive_experiment.py tests/test_automation_commands.py tests/test_production_operations.py tests/test_projectx_client.py` | 0 failed |
| T4 | Storage/workspace: `test_dashboard_workspace test_dashboard_practice test_session_storage test_session_storage_integration test_trading_journal` | 0 failed |
| T5 | Full `python -m pytest -q` | 0 failed; record count (PR39 reported 1149 full; A07 count will differ) |
| T6 | `python -m dashboard.export_fixtures`; `cd dashboard; npm run build; npm test` | build ok, Playwright all pass; `git status` still clean afterwards |
| T7 | Synthetic start (1.5) and observe dashboard for 5 min | warmup n/15 progresses, not-ready SNR shown null (never 0), contextual levels visible while any SNR warming, no scenario/entry while gate not ready |
| T8 | `Start-TradeAlerts.ps1 -Mode mock` | health ok, feed_diagnostics shows counts/states only |
| T9 | Footprint: after stop, `git status --porcelain` empty; only new files are `data\logs\live-first-app*.log` | exact |
| T10 | Synthetic failure matrix rows marked "S" in section 7 | per row |

Evidence: command, exit code, pass/fail counts, `<A07_SHA>`, Python/Node versions. No screenshots needed except optional dashboard screenshot in synthetic mode.

---

## 4. Authorized provider-testing plan (S3-S4)

**Authorization text the owner gives in chat (template):** "I authorize read-only ProjectX sim market-data access for B08 stages S3-S4 on `<date>` at `<A07_SHA>`, no orders/account endpoints, no recording, no chart activation."

Pre-conditions: S0-S2 passed; Globex open (not 17:00-18:00 ET halt, not weekend); no other API stream client open (TopstepX web is fine; other scripts closed); a reviewed `--approved-gaps` file covering the test dates (see blocker B-3).

| Step | Command | Pass |
|---|---|---|
| P1 | `.\scripts\windows\Test-ProjectXConnection.ps1 -Subscription sim -RestOnly` | `REST RESULT: PASS`; auth line shows only status |
| P2 | `.\scripts\windows\Test-ProjectXConnection.ps1 -Subscription sim -Seconds 120` | `Summary: REST=0 MarketHub=0` |
| P3 | `Start-TradeAlerts.ps1 -Mode live -Subscription sim -ApprovedGaps <reviewed.json> -RolloverStart config\live_rollover_start.MNQH27.json -NoBrowser` | health `mode=live read_only=True recording_status=disabled` |
| P4 | Console-only probe (never written to disk): contract id `CON.F.US.MNQ.H27`, symbol MNQ, feed connected+fresh, `completed_age` <= max | all true |
| P5 | Observe 15 min | sequence advances, never `completed_bar_expired`/`trade_stream_stale` while connected, no blank bundle after first publication |

Console probe (prints booleans/counts only):
```powershell
function Get-TAProbe { $h=Invoke-RestMethod http://127.0.0.1:8765/api/health; $s=Invoke-RestMethod http://127.0.0.1:8765/api/state; $b=$s.bundle
 [pscustomobject]@{status=$s.status; read_only=$h.read_only; rec=$h.recording_status; contract=$b.snapshot.contract_id; seq=$b.sequence; feed=$b.snapshot.feed.status; warm=($b.display.warmup | ConvertTo-Json -Compress -Depth 3)} }
```
(Field names to be re-confirmed against `<A07_SHA>`; do not print prices.)

Failure handling: auth FAIL -> stop, owner checks key in the provider UI themself; no credential pasted to the agent. MarketHub FAIL with REST PASS -> retry once after 60 s, then stop and record.

---

## 5. SNR and contextual verification procedure

### 5.1 SNR same-cutoff check (1m, 5m, 15m, 30m, 1h, 4h)

Frozen definitions (do not change during acceptance): signed `close - close[14]` over Wilder ATR(14); thresholds strictly `> +1.25` / `< -1.25`; six timeframes; A05 D1-D4 policy; 59-minute ATR-only exception **disabled**; conservative calendar fallback, no unverified holiday permissions; seed = longest cross-checked same-contract suffix -> shorter strict seed -> observed only; no cross-contract continuity.

Procedure per timeframe:
1. Choose one cutoff = close time of the most recent **completed** candle on that timeframe (UTC). Same cutoff for app and TradingView.
2. TradingView (owner): chart `MNQH2027` (exact contract, not continuous `MNQ1!`), the repo's `docs/signed_snr_reference.pine`, exchange timezone, same timeframe. Read the values of the completed candle (not the forming one). Screenshot showing only the indicator pane and candle time is fine; crop out account/broker panels.
3. App: read the same candle's open time, close time, ATR, signed SNR, label, momentum from the dashboard (or console probe), console only.
4. Record in the table below.

| Check | Rule |
|---|---|
| Contract | app `CON.F.US.MNQ.H27` == TV `MNQH2027` |
| Candle boundary | open/close identical; 4h anchored to 18:00 ET session with truncated final 14:00-17:00 ET bar (if A07 includes session-aligned 4h; else record as known UTC-bucket difference) |
| Completed cutoff | compared candle is completed in both; provisional candle never used |
| ATR | 1m/5m/30m/1h: rel. diff <= previously accepted level (5m accepted at ~1.3e-5 abs ATR). 15m/4h: record residual; previously UNVERIFIED, not a failure unless materially larger than the accepted report (15m ~5.5e-3 ATR, 4h ~9.2e-2) |
| Signed SNR | same sign; abs diff <= 1e-3 for 1m/5m/30m/1h; 15m/4h record |
| Label | identical directional label; any label disagreement near +/-1.25 is recorded with both values, not "fixed" |
| Momentum | identical change/slope sign and value within same tolerances |
| Warmup | not-ready -> null/"warming", never 0; fallback source (seed/observed) displayed |

Do **not** reopen previously accepted residuals without new evidence (e.g. a label flip, sign disagreement, or a residual materially larger than the accepted report).

### 5.2 Contextual levels
| Level | Check |
|---|---|
| PDH/PDL | prior RTH or prior full session per configured definition; compare to TV high/low of that window on MNQH2027 |
| London H/L | window per `sessions` config; completed after window close, developing during it |
| Overnight H/L | 18:00 ET -> configured end; developing until window end |
| Premarket H/L | configured premarket window; developing until 09:30 ET |
| Structural/liquidity | only IDs selected by the same canonical snapshot; no new significance policy; otherwise "unavailable" |
| Developing vs completed | status label matches clock vs window; developing value updates, completed value frozen; canonical drawing IDs stable across updates |
| Independence | with 4h (or any TF) still warming, all eight session levels are present and fresh; strategy scenarios/entries suppressed |
| Missing data | window with gaps -> level "unavailable" with coverage metadata, never fabricated |
| Stale | disconnect feed (section 7) -> levels marked stale, not removed silently, no new chart mutations |
| Rollover | levels computed only from the exact contract; no cross-contract window mixing |

Price comparison tolerance: exact to tick (0.25). Record values only in the local acceptance record, not in Git or chat screenshots.

---

## 6. Performance measurement plan

Do not change leases, thresholds or validation to meet a target. Owner target: warm analysis + plot <= ~30 s. Other targets are coordinator proposals (startup < 90 s, SNR/context update < 2 s).

### 6.1 Metrics
| ID | Metric | Start | End | Samples |
|---|---|---|---|---|
| M1 | Cold startup | `Start-TradeAlerts.ps1` invoked | `/api/health` 200 | 5 (separate starts) |
| M2 | First validated publication | process start | first non-null `bundle` with fresh feed | 5 |
| M3 | First contextual levels | process start | sidecar with 8 levels, not stale | 5 |
| M4 | First completed SNR per TF | process start | each TF ready (6 timestamps per run) | 5 |
| M5 | Warm premarket refresh | refresh click/API call | new timestamped result visible | 30 |
| M6 | Click-to-result | user click | result rendered | 30 |
| M7 | Click-to-plot | user click | drawings applied on practice chart (S6 only) | 20 |
| M8 | Total warm analysis+plot | click | last drawing confirmed | 20 |
| M9 | Disconnect recovery | network restored | fresh publication again | 5 |
| M10 | Rollover | rollover start record applied | exact new contract publishing | 1-2 (synthetic + scheduled real event) |
| M11 | Resources | - | CPU %, working set every 10 s over 60 min | continuous |

### 6.2 Method
- Timing harness: a read-only PowerShell poller of `/api/health` and `/api/state` every 250 ms that writes **timestamps and status strings only** (no prices) to `%TEMP%\b08-timing-<run>.csv`. M5/M6/M8 need the app to expose a refresh request id and completion timestamp; if B01 doesn't provide them, use manual stopwatch + screen recording without sensitive content (lower precision, flagged).
- Report p50, p95, max, n, failures (timeouts, errors, stale/withheld counts) and failure rate = failures/n. p95 with n=20 is the 19th value; state that.
- Pass: M8 p95 <= 30 s and failure rate 0/20 for safety failures (wrong contract, stale promoted, unsafe mutation). Latency failures reported; owner decides.
- Separate cold from warm: warm samples begin only after all six TFs ready and at least one full refresh completed.
- Record machine state: other apps open, power plan, CPU model, RAM 32 GB.

### 6.3 Report format
```
Metric | n | p50 | p95 | max | failures | rate | target | result
```

---

## 7. Failure and recovery test matrix

S = synthetic/mock (no approval), L = needs provider authorization, C = needs chart authorization.

| # | Case | How | Expected | Type |
|---|---|---|---|---|
| F1 | Missing credentials | blank `PROJECTX_*` in a test copy of `.env` | Start/Test scripts refuse: "blank... not attempting authentication"; no network call | S |
| F2 | Invalid authentication | owner-provided deliberately wrong key in throw-away `.env` copy | auth FAIL showing exception type only, no key/token/username in output or log | L |
| F3 | Provider unavailable | block outbound to provider with Windows Firewall rule (owner creates) or mock | status disconnected, no bundle, health still up, recovers when rule removed | S (mock) + L |
| F4 | Missing candles | synthetic gap fixture | affected TF/levels unavailable or seed falls back; nothing fabricated | S |
| F5 | Contract mismatch | mock wrong contract id | publication refused | S |
| F6 | Delayed responses | mock latency > lease | `completed_bar_expired`, no stale actionable UI | S |
| F7 | Incomplete SNR init | start live near roll / synthetic short history | TF shows warming/null; context still available | S + L |
| F8 | Stale contextual data | stop feed in mock | levels marked stale; chart not updated from stale data | S |
| F9 | Out-of-order results | mock reorder sequence/revision | older revision rejected | S |
| F10 | Application restart | Stop/Start mid-session | clean start, no reuse of old bundle as fresh, no duplicate drawings | S + L |
| F11 | Network interruption | owner toggles Wi-Fi/Ethernet 60 s | fail closed during, recover after (M9) | L |
| F12 | Halt 17:00-18:00 ET | observe | fail closed, recover at 18:00 | L |
| F13 | Drawing sync failure | extension disabled/blocked while app publishes | no partial mutation; user drawings intact; clear error | C |
| F14 | Recovery w/o unsafe mutation | restart app + reload chart | original-ID digest unchanged; only owned drawings changed; historical analysis never re-plots | C |
| F15 | Expired lease | let lease lapse | drawings marked/removed per P03 expiry, not renewed by heartbeat/refresh | C |
| F16 | Expired approved-gaps calendar | use calendar ending before now | live start refuses / fails closed | S |

---

## 8. Owner-friendly desktop guide

Each step: **Do / Expect / Evidence / Pass / If fail / Authorization**.

1. **Get the SHA.** Do: receive `<A07_SHA>` from coordinator. Expect: 40-char SHA, hosted CI green. Evidence: SHA + CI links. Pass: all green. Fail: stop. Auth: no.
2. **Fresh folder.** Do: agent runs 1.1. Expect: HEAD = SHA, clean, 0 CRLF, ancestors true, quarantined blob. Evidence: command output. Fail: stop, report. Auth: no.
3. **Install.** Do: agent runs 1.2-1.3. Expect: no pip/npm errors, `pip check` ok. Evidence: versions + freeze hash. Fail: record package, do not hand-edit requirements. Auth: no.
4. **Credentials.** Do: *you* copy `.env` into the new folder. Expect: environment check shows "set (value hidden)". Evidence: that output only. Fail: fix `.env` yourself. Auth: no (no network).
5. **Synthetic tests.** Do: agent runs section 3. Expect: 0 failed. Evidence: counts. Fail: stop; agent reports, no code change. Auth: no.
6. **Synthetic app.** Do: start synthetic, open dashboard. Expect: warmup bars, context levels visible early, no trade signals. Evidence: optional screenshot (synthetic only). Fail: stop/restart once, then report. Auth: no.
7. **Authorize provider.** Do: type the S3-S4 authorization sentence. Auth: **yes**.
8. **Connectivity.** Do: agent runs P1-P2 during Globex. Expect: REST=0 MarketHub=0. Evidence: summary line only. Fail: see 4. Auth: covered by 7.
9. **Live read-only start.** Do: P3-P5. Expect: MNQH27, read-only, recording disabled, fresh. Evidence: probe booleans. Fail: stop app, report. Auth: covered by 7.
10. **SNR check.** Do: for each TF, read TradingView MNQH2027 completed candle values at the agent's named cutoff. Expect: section 5.1 rules. Evidence: indicator-pane crop, no account panels. Fail: record, do not investigate accepted residuals. Auth: covered by 7.
11. **Context check.** Do: compare eight session levels to TV. Expect: exact to tick, correct status. Evidence: values in local record only. Auth: covered by 7.
12. **Premarket workflow** (needs B01-B03). Do: 09:00 start, 09:15 review, 09:25/09:28 refresh. Expect: timestamped as-of result, cutoff, contract, readiness; old result clearly historical. Evidence: timing CSV. Auth: **yes** (provider, that morning).
13. **Chart sync** (needs B04, B06, B07). Do: follow P03/P04 owner procedure on the practice chart only. Expect: only owned horizontal lines, idempotent refresh, no user drawing loss. Evidence: practice chart screenshot without account id. Fail: disable extension, stop app, report. Auth: **yes, separate**.
14. **Performance + recovery.** Do: sections 6-7. Evidence: timing tables. Auth: **yes**.
15. **Stop.** Do: Stop script. Expect: port free, no PID, git clean, only log files new. Evidence: output. Auth: no.

Never screenshot: `.env`, provider dashboard, account ids, broker panels, token/log contents from live mode.

---

## 9. Proposed acceptance report template

```
# B08 Windows Acceptance Report
Date (America/Toronto): | Agent: | Owner present: yes/no
trade-alerts SHA: <A07_SHA>   topstep SHA: <...>   extension build: <...>
Hosted CI at SHA: <links>   Local: Windows 11 Pro, 32 GB, Python 3.12.x, Node x
Authorizations: S3/S4 <date/text ref>, S5 <...>, S6 <...>

## Stage results
| Stage | Result | Evidence ref | Notes |
S0..S7

## Tests
| Suite | passed | failed | skipped |

## SNR (per TF)
| TF | cutoff UTC | contract match | boundary match | ATR diff | SNR diff | label match | momentum match | result |

## Context
| Level | status | match to tick | independent of warmup | result |

## Performance
| Metric | n | p50 | p95 | max | failures | rate | target | result |

## Failure matrix
| F# | result | notes |

## Deviations / limitations / owner decisions taken
## Footprint after stop (git status, new files)
## Verdict: PASS / PASS WITH LIMITATIONS / FAIL
(No credentials, account ids, raw prices beyond the SNR/level comparison values, raw logs or provider candles.)
```

---

## 10. Dependencies on A07 and B01-B07

| Dependency | Needed for | Status |
|---|---|---|
| A07 combined SHA + green hosted CI | everything | not yet published |
| A07 keeps PR40 independent context + PR39 seed/A05 policy + PR42 security | S1, 5.1, 5.2 | must verify |
| A07 field names for warmup/context/sidecar | probe, 5.x | re-read at SHA |
| B01 timestamped premarket refresh path + request id/completion timestamp | S5, M5/M6 | not started (gated on A07) |
| B02 independent SNR/context publication during warmup, fixes stale live publication (169/253 polls withheld at PR39) | S4/S5, M3 | open |
| B03 premarket scenario report | S5 | open |
| B04 P03 desktop acceptance | S6 | open (owner) |
| B05 P04 offline | S6 | accepted (topstep `05bb8e4c` successor) |
| B06 transport + authorization scope; original absolute lease deadline in producer | S6, M7/M8 | open |
| B07 P05 integrated safety | S6/S7, F13-F15 | open |

What can run immediately after A07, before B01-B07: S0-S4 and the SNR/context checks (5.1/5.2) plus F1-F12, F16. S5 needs B01-B03; S6, M7/M8, F13-F15 need B04/B06/B07.

---

## 11. Outstanding blockers and owner decisions

Blockers:
- **B-1** No A07 SHA yet.
- **B-2** Premarket refresh path (B01) and its timing hooks don't exist; M5/M6/M8 cannot be measured precisely without them.
- **B-3** Live mode requires `--approved-gaps`; the known reviewed file covers 2026-12-14 to 2026-12-23. Christmas/New Year sessions need a new reviewed file, and under A05 D1 unverified holiday closures cannot be activated -> live acceptance on/after 2026-12-24 is blocked until resolved.
- **B-4** Stale live publication (reported 169/253 polls withheld at PR39) must be resolved in B02/A07, not by lease extension.
- **B-5** Chart stages blocked by B04/B06/B07.
- **B-6** Rollover: `config/live_rollover_start.MNQH27.json` is the only reviewed record; the next roll (H27->M27, March 2027) can't be tested live now -> rollover acceptance is synthetic only for MVP1 unless owner decides otherwise.

Owner decisions requested:
- **D1** Accept the stage/authorization split in section 2 (S3+S4 one authorization; S5, S6, S7 separate)?
- **D2** Accept SNR tolerances in 5.1 (1e-3 SNR abs for 1m/5m/30m/1h; 15m/4h recorded, not graded) or specify others.
- **D3** Sample counts in 6.1 (5 cold, 30 warm, 20 plot) acceptable?
- **D4** Are R1/R2/R3 (Python lock, npm lockfile, `.gitattributes`) required before B08, or recorded as limitations?
- **D5** How to handle holiday-period sessions (B-3): test only before 2026-12-24, or authorize a calendar review task?
- **D6** Confirm `DATA_DIR`/Telegram entries in `.env` are irrelevant locally (retired scope).
- **D7** Rollover acceptance synthetic-only for MVP1 (B-6)?
- **D8** May the agent create a temporary Windows Firewall rule for F3/F11, or will you toggle the network yourself?

---

## Coordinator handoff (copyable)

B08 - Windows Acceptance Preparation: read-only package prepared 2026-12-16. Verified private access to all three repos and presence of PR37/38/39/40/42 pins; no A07 SHA exists yet. Reviewed Windows scripts at PR40 (start/stop/env/connectivity), app endpoints, A05 policy and PR40 contextual handoff. Deliverables: install/startup procedure, S0-S7 staged checklist with approval gates, synthetic plan, provider plan, SNR (frozen formula, A05 D1-D4, 59-min exception disabled, accepted residuals not reopened) and contextual procedures, p50/p95 performance plan, 16-row failure matrix, owner guide, report template. Reproducibility gaps: unpinned Python ranges, no npm lockfile (SEC-012), no `.gitattributes`. Blockers: A07 SHA; B01 refresh/timing hooks; approved-gaps calendar ends 2026-12-23 with holiday closures unverifiable under A05 D1; stale publication (B02); chart stages need B04/B06/B07. Owner decisions D1-D8 open. No code, install, provider or chart changes made. Local trade-alerts checkout has an unrelated uncommitted edit to `src/live_first_app.py`; acceptance must use a separate clean clone.

See [[Master Completion Checklist]], [[Windows Local Acceptance]], [[MVP Release Milestones]], [[A06 Security Remediation]].
