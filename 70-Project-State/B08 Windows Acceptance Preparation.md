---
type: project-state
status: active
created: 2026-12-16
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first, mvp, windows]
---
# B08 - Windows Acceptance Preparation — owner-approved procedure

Prepared and reviewed 2026-12-16. **All eight B08 owner decisions and the preparation deliverable accepted by the coordinator, subject to the two clarifications incorporated here; procedure only. B08 remains unchecked until actual Windows acceptance.** No application or installation changes, ProjectX access, credential changes, chart activation, actual market-data recording, firewall modifications, merges or interference with A07. Existing Master Completion Checklist gates govern execution; no new phase or approval gate is created. This document does not approve live testing or reliance.

## 0. Basis and what was verified

| Item | Observed |
|---|---|
| Repo access | trade-alerts, trade-brain, topstep: all PRIVATE, authenticated `gh` read access confirmed |
| Pins present locally | PR37 `6c89036d`, PR38 `12f9a183`, PR39 `0afd8abf`, PR40 `9e12f920`, PR42 `72fb2897` all resolve as commits after fetch |
| Topstep successor | `05bb8e4c21dbd95f15041f849e347b095ee74309` (P04, PR3), accepted security-hardened successor to PR2 `1976ca0e516a7fd4f97af50905958abb4e7aebb7`; offline scope only |
| Combined A07 SHA | Not evidenced at review; proposed combined branch returned not found. A07 assigned to isolated authenticated local executor; no inference about unpublished work. A07 is the upstream integration baseline, not necessarily the final B08 test target |
| Final MVP1 acceptance checkpoint | `<MVP1_SHA>` = final coordinator-approved trade-alerts MVP1 integration commit incorporating applicable B01–B07 changes, with exact corresponding Topstep/extension refs as applicable. Not necessarily the original A07 SHA; final B08 results must be tied to this checkpoint |
| Scripts reviewed (at PR40) | `scripts/windows/Start-TradeAlerts.ps1`, `Stop-TradeAlerts.ps1`, `Test-TradeAlertsEnvironment.ps1`, `Test-ProjectXConnection.ps1` |
| App surface (at PR40) | `src/live_first_app.py`: `GET /api/health`, `GET /api/state`, `GET /`; flags `--mode synthetic|mock|live`, `--subscription`, `--approved-gaps`, `--rollover-start`, `--practice-only`, `--record-synthetic`, `--port` (default 8765, TrustedHost loopback) |
| Local checkout | Original preparer reported unrelated uncommitted edit to `src/live_first_app.py`; not independently inspected by reviewer. Acceptance must use a separate clean clone/worktree and leave existing checkout untouched |

Review basis: original trade-brain main `34de500d11d002274f74cd1865070cd732a584e9`, original PR3 `dd85b86c84c05675827d5c72cf234927346eb5b8`; reconciled with concurrent main `0546bdeb865da575f7fbf4f0c340ea98190d7400` (four new commits, checklist/TopstepX status/Windows acceptance only, no overlapping B08 document). PR3 remains draft, open, unmerged; no merge/rebase performed. B04 formally accepted by coordinator in current main, supported by [official PR1 comment](https://github.com/jenozu/topstep/pull/1#issuecomment-7788867363). Legacy workflow 377647661 independently observed `disabled_manually`; reverify before and after combined publication. Previous private-access/local pin evidence is preparer-reported unless separately noted. No Windows or provider execution performed in this review.

Docs read: Master Completion Checklist, MVP Release Milestones, Windows Local Acceptance, A06 Security Remediation, `docs/A05_SNR_OWNER_POLICY.md` @ PR39, `docs/CONTEXTUAL_PUBLICATION_HANDOFF.md` @ PR40, the PR37 Windows checklist previously accepted (2026-12-14).

---

## 1. Windows installation and startup procedure

All commands in PowerShell. `<MVP1_SHA>` is the final coordinator-approved MVP1 integration checkpoint incorporating applicable B01–B07 changes; the coordinator supplies its exact SHA and corresponding Topstep/extension refs. A07 remains the upstream dependency. Preliminary checks on an earlier accepted checkpoint may be reused as supporting evidence, but do not substitute for actual B08 acceptance at the final checkpoint. Nothing below touches the existing `trade-alerts` checkout.

### 1.1 Clean checkout of the exact SHA
```powershell
$A = Join-Path (Split-Path (Get-Location)) 'trade-alerts-b08'      # new folder, never the existing checkout
git -c core.autocrlf=false -c core.eol=lf clone https://github.com/jenozu/trade-alerts.git $A
cd $A
git config core.autocrlf false; git config core.eol lf
git fetch origin <MVP1_SHA>
git switch --detach <MVP1_SHA>
git rev-parse HEAD                                            # must equal <MVP1_SHA> exactly
git status --porcelain                                        # must be empty
git ls-files --eol | Select-String 'w/crlf' | Measure-Object  # Count must be 0
```
Ancestry gate (every ancestor result must be True; stop if any false):
```powershell
foreach ($p in '6c89036d588ed687855ccd410a5e486c4ebafdb4','12f9a183d0bd6485d4fa9e69c7acc7e9343a533d','0afd8abf5f3821d9bc30188ded3216f6a2590318','9e12f920178d48b329b2da3c0483513862dca47d','72fb28978a290a6a6e00ddf96680ca694eb92473') { git merge-base --is-ancestor $p HEAD; "$p ancestor=$($LASTEXITCODE -eq 0)" }
git rev-parse HEAD:.github/workflows/run-trade-experiment.yml   # must equal 380ef46d626e131233794e4c02a27ac4f20bd6e5 (A06 quarantined blob)
```
Also confirm hosted CI for `<MVP1_SHA>` is green (`gh run list --commit <MVP1_SHA>`) before starting; inspect applicable jobs, not skipped checks. Confirm private visibility and legacy workflow administrative disablement before and after publication; preserve A06 quarantine and hardening. Local results are recorded separately from hosted.

### 1.2 Python environment
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip --version # record exact version; use an approved tested pin if available
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -r requirements-live-integration.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pip freeze > $env:TEMP\b08-freeze.txt   # local evidence; compare to reference if available; sanitize before sharing
```

### 1.3 Node / dashboard
```powershell
cd dashboard
node --version; npm --version
if (Test-Path package-lock.json) { npm ci --no-audit --no-fund } else { npm install --no-audit --no-fund }
npm ls --all --json > $env:TEMP\b08-npm-tree.json # local evidence, sanitize before sharing
npm run build; npx playwright install chromium; cd ..
```
Review exact `<MVP1_SHA>` script behavior before using `-Build`. Record Python/Node/npm/pip/browser versions, dependency trees and sanitized hashes, `pip check` and applicable dependency-integrity/security results. Install tooling only through the existing approved setup; S1 test execution itself is offline. If npm creates an untracked lockfile, preserve it as local evidence outside the tracked source tree and restore the clean checkout without altering tracked files. D4 does not waive an actual security or correctness failure.

### 1.4 Environment configuration (credentials never exposed)
- Synthetic/mock tests use no real credentials. For provider-dependent acceptance only, complete existing A06-FU08: owner securely makes unchanged canonical `PROJECTX_USERNAME` and `PROJECTX_API_KEY` available in the isolated local environment; no secret output, copy to chat/Git, modification or rotation. If `.env` is used, `git check-ignore -q .env` must succeed and `git ls-files .env` must be empty.
- `.\scripts\windows\Test-TradeAlertsEnvironment.ps1` reports only set/blank status; verify effective configuration at `<MVP1_SHA>` and inherited environment without printing values.
- Telegram/Barchart/VPS permanently inactive: `TELEGRAM_ENABLED=false`, token/chat ID not required, `TRADE_ALERTS_RESTART_SERVICES` disabled; do not use legacy `TOPSTEP_*` aliases when canonical credentials are present. No retired services restarted; no historical research or functionality deleted. A06-FU05 governs any separately authorized cleanup.
- Preserve local storage, state, logs and workspace functions for MVP2/MVP3. Verify effective Windows-local `DATA_DIR` usage, explicit workspace paths and permissions against `<MVP1_SHA>`; no retired Linux/VPS paths. Do not assume the variable is unused or remove existing functionality.
- Read-only sim only under S3/S4 authorization. No order/account operations, external transfers or actual provider recording; synthetic workspace data only in explicit isolated approved paths.

### 1.5 Start / health / stop / restart
| Action | Command | Expected |
|---|---|---|
| Start synthetic | `.\scripts\windows\Start-TradeAlerts.ps1 -Mode synthetic -NoBrowser` | `Running: http://127.0.0.1:8765/ mode=synthetic ... read_only=True` |
| Health | `Invoke-RestMethod http://127.0.0.1:8765/api/health` | `read_only=True`, `persistent_recording=False`, `recording_status=disabled` |
| Loopback only | `Get-NetTCPConnection -LocalPort 8765 -State Listen` | LocalAddress `127.0.0.1` only |
| Dashboard | open `http://127.0.0.1:8765/` | page loads, no build-error JSON |
| Stop | `.\scripts\windows\Stop-TradeAlerts.ps1` | `Stopped (PID n)`, port free, no `data\state\live-first-app.pid` |
| Restart | Stop then Start | new PID, health returns within timeout |
| Crash recovery | in isolated synthetic mode only, verify app PID and stop that process, then Start | stale PID file removed automatically, app starts; never terminate unrelated processes |
| Port clash | start while another listener holds 8765 | `START FAILED: port 8765 is already in use` |

Logs: `data\logs\live-first-app.log` / `.err.log` (gitignored). Never attach raw logs from live mode; summarise counts only.

### 1.6 Reproducibility issues and disposition (D4, D6)
| ID | Issue | Disposition |
|---|---|---|
| R1 | Python ranges and transitive dependencies | Tested exact-version hashed dependency lock mandatory before final release (D06/D07); not B08 blocker by itself |
| R2 | No dashboard lockfile at PR40 (A06 SEC-012) | A06-FU01: commit package-lock.json, use npm ci, verify Windows/CI before final release |
| R3 | No .gitattributes at PR40 | Explicit reviewed line-ending rules before final release; until then use clean LF checkout and verify archive compatibility |
| R4/R5 | Toolchain drift | Record exact Python (3.12.x proposed), Node, npm, pip and browser versions; use compatible final MVP1 checkpoint versions; no new phase |
| R6 | Legacy environment template | D6/A06-FU05, verify Windows paths and retired settings without deleting research or features |
| R7 | Health is not market-data readiness | B02/B08 measure independently |
| R8/R9 | Hidden process/log growth and forced stop | B08 record limitations and verify safe stop/restart; consolidate non-blocking operational improvements under D06/D07; storage recovery under existing D01/D05 as applicable |

D4 owner selected release-only for R1–R3. Formal B08 may proceed with exact installed versions, clean isolated checkout, dependency checks, sanitized freeze/tree evidence and documented reproducibility limitation. No security/correctness failure is waived. Do not reopen A06 or obstruct authorized A07 merely for missing lockfiles.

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
| S6 | Authorized practice-chart synchronization | ProjectX + TopstepX practice chart | **Yes - separate**, after applicable B04/B06/B07 safeguards and existing authorization scope are satisfied |
| S7 | Final performance and recovery | ProjectX (+ chart if S6 passed) | **Yes - separate**; owner-controlled network interruption on personal computer during authorized practice only |

D1: S0–S2 may proceed after existing coordinator prerequisites; S3/S4 may share only an explicitly scoped authorization, S5/S6/S7 separately authorized. This procedure approval grants none of those live permissions. No additional approval gates beyond existing security/correctness requirements.

Stop rule: unexpected output, credential/account disclosure, unexpected chart mutation, or writes outside the explicitly allowed local footprint -> stop the affected test safely, preserve sanitized evidence, do not retry blindly. Allowed footprint: ignored local logs/runtime state, approved synthetic-only workspace and isolated sanitized timing/dependency evidence; no real market-data persistence, unapproved transport or tracked modifications.

---

## 3. Synthetic test plan (S0-S2, no approval needed)

Run in the B08 clone with `$env:PYTHONPATH = "$PWD;$PWD\src"` and `$env:GIT_CONFIG_NOSYSTEM = '1'`.

| # | Command | Pass |
|---|---|---|
| T1 | `python -m pytest -q tests/test_live_first_runtime.py tests/test_live_projectx.py tests/test_live_contracts.py tests/test_live_setup_state.py tests/test_live_first_analysis.py tests/test_signed_snr.py tests/test_snr.py tests/test_snr_production.py tests/test_rollover.py` | 0 failed |
| T2 | `python -m pytest -q tests/test_independent_chart_levels.py tests/test_contextual_publication.py` (+ applicable contextual runtime tests added through the final MVP1 checkpoint) | 0 failed |
| T3 | A06 security set: `tests/test_archive_experiment.py tests/test_automation_commands.py tests/test_production_operations.py tests/test_projectx_client.py` | 0 failed |
| T4 | Storage/workspace: `test_dashboard_workspace test_dashboard_practice test_session_storage test_session_storage_integration test_trading_journal` | 0 failed |
| T5 | Full `python -m pytest -q` | 0 failed; record count (PR39 reported 1149 full; final MVP1 count may differ) |
| T6 | `python -m dashboard.export_fixtures`; `cd dashboard; npm run build; npm test` | build ok, Playwright all pass; `git status` still clean afterwards |
| T7 | Synthetic start (1.5) and observe dashboard for 5 min | warmup n/15 progresses, not-ready SNR shown null (never 0), contextual levels independently visible when their exact configured windows have complete coverage, even while SNR warms, no scenario/entry while gate not ready |
| T8 | `Start-TradeAlerts.ps1 -Mode mock` | health ok, feed_diagnostics shows counts/states only |
| T9 | Footprint: after stop, `git status --porcelain` empty; only expected ignored logs/state, explicit synthetic workspace and isolated evidence artifacts; no actual provider records or tracked changes | verified against pre-test inventory |
| T10 | Synthetic failure matrix rows marked "S" in section 7 | per row |

Evidence: command, exit code, pass/fail counts, `<MVP1_SHA>`, Python/Node versions. No screenshots needed except optional dashboard screenshot in synthetic mode.

---

## 4. Authorized provider-testing plan (S3-S4)

**Authorization text the owner gives in chat (template):** "I authorize read-only ProjectX sim market-data access for B08 stages S3-S4 on `<date>` at `<MVP1_SHA>`, no orders/account endpoints, no recording, no chart activation."

Pre-conditions: S0-S2 passed; Globex open (not 17:00-18:00 ET halt, not weekend); no other API stream client open (TopstepX web is fine; other scripts closed); a reviewed `--approved-gaps` file applicable to the requested observation/test dates, exact contract and effective calendar (section 11). Preserve conservative regular-schedule fallback; no unverified holiday permissions. S3 connectivity alone does not imply S4 readiness.

| Step | Command | Pass |
|---|---|---|
| P1 | `.\scripts\windows\Test-ProjectXConnection.ps1 -Subscription sim -RestOnly` | `REST RESULT: PASS`; auth line shows only status |
| P2 | `.\scripts\windows\Test-ProjectXConnection.ps1 -Subscription sim -Seconds 120` | `Summary: REST=0 MarketHub=0` |
| P3 | `Start-TradeAlerts.ps1 -Mode live -Subscription sim -ApprovedGaps <reviewed.json> -RolloverStart <reviewed-exact-contract-rollover.json> -NoBrowser` | health `mode=live read_only=True recording_status=disabled` |
| P4 | Console-only probe (never written to disk): contract id equals independently verified active MNQ contract and reviewed rollover record (H27 only if still exact), symbol MNQ, feed connected+fresh, `completed_age` within applicable original limit | all true |
| P5 | Observe 15 min | sequence advances for valid publications; stale/withheld states counted and investigated, never promoted as fresh; no stale actionable UI or new chart mutation |

Console probe: re-read actual `<MVP1_SHA>` schema before execution. Read health/state in memory; emit only sanitized status, boolean exact-contract match, sequence/counts, readiness booleans, age/lease timing and recording-disabled status. Do not dump raw response, prices, warmup objects, provider logs, account identifiers or secrets. The previous PR40 field names are not a schema guarantee.

Failure handling: auth FAIL -> stop, owner checks key in the provider UI themself; no credential pasted to the agent. MarketHub FAIL with REST PASS -> if no security/correctness issue, one retry within existing authorization after 60 s, then stop and record. Do not change real credentials.

---

## 5. SNR and contextual verification procedure

### 5.1 SNR same-cutoff check (1m, 5m, 15m, 30m, 1h, 4h)

Frozen: signed (close - close[14]) / Wilder ATR(14); strictly > +1.25 bullish and < -1.25 bearish; A05 owner policy D1–D4 remains binding. Zero unexplained historical omissions by default; optional 59-minute ATR-only exception disabled in production manager/CLI; conservative regular schedule, no unverified holiday permissions; longest cross-checked exact-contract suffix -> shorter strict seed -> observed only. Seed cannot supply contextual candles or a seed-only current reading; require eligible completed observed bucket. No cross-contract continuity.

For each of six TFs choose the same completed cutoff UTC in app and TradingView, exact current contract (MNQH2027 only if H27 is still active; never MNQ1!), reference Pine script, matching boundaries and OHLC; forming candle excluded. 4h session aligned at 18, 22, 02, 06, 10, 14 ET with regular final 14–17 ET bucket and verified shortened-session rules; legacy UTC4h compatibility is not a current-calculation fallback. Read values locally without retaining raw provider data or sharing sensitive screenshots. Compare ATR, SNR, change, 3-bar slope and direction.

| Standard | Fields | Criterion (all six TFs) |
|---|---|---|
| Same-input mathematical (offline synthetic or authorized in-memory comparison) | ATR, SNR, change, 3-bar slope | absolute difference ≤ 1e-9 |
| Same-input | Direction | exact |
| TradingView vs ProjectX | Exact contract, open/close boundaries, OHLC | exact |
| TradingView vs ProjectX | ATR | relative difference ≤ 0.05% |
| TradingView vs ProjectX | SNR, change, 3-bar slope | absolute difference ≤ 0.001 |
| TradingView vs ProjectX | Directional label | exact |
| Warmup / provisional | Incomplete or stale input | unavailable/warming, not zero or current; preview separately labeled |

Record sanitized momentum differences/sign-match flags, direction-match flags and any near-threshold disagreement; never adjust frozen thresholds to force a pass. If a metric is unavailable, record not ready, not pass. Same-input and cross-provider checks are distinct standards.

Accepted A05 evidence at [PR39](https://github.com/jenozu/trade-alerts/blob/0afd8abf5f3821d9bc30188ded3216f6a2590318/docs/LIVE_FIRST_SNR_REMEDIATION.md): all six recorded samples passed revised tolerances, including 15m (ATR 0.0083%, SNR 0.000097) and 4h (ATR 0.0265%, SNR 0.00064). Same-input checks passed. This is six reference samples only, not universal TradingView parity or combined Windows acceptance. Do not reopen accepted residuals absent new evidence; repeat all six current-cutoff checks as required by B08. No UTC-bucket fallback or 15m/4h exclusion.

### 5.2 Contextual levels
| Level | Check |
|---|---|
| PDH/PDL | prior RTH or prior full session per configured definition; compare to TV high/low of that window on the exact verified current contract |
| London H/L | window per `sessions` config; completed after window close, developing during it |
| Overnight H/L | 18:00 ET -> configured end; developing until window end |
| Premarket H/L | configured premarket window; developing until 09:30 ET |
| Structural/liquidity | only IDs selected by the same canonical snapshot; no new significance policy; otherwise "unavailable" |
| Developing vs completed | status label matches clock vs window; developing value updates, completed value frozen; canonical drawing IDs stable across updates |
| Independence | when required session windows are complete and valid, eligible context is independently available even with 4h or other TF warming; unavailable windows remain unavailable; strategy scenarios/entries withheld until their own gates pass |
| Missing data | window with gaps -> level "unavailable" with coverage metadata, never fabricated |
| Stale | disconnect feed (section 7) -> context no longer presented as current; stale/expired payloads cannot authorize further drawing mutations. Existing chart drawings may remain visible; do not assume automatic marking or removal on the chart |
| Rollover | levels computed only from the exact contract; no cross-contract window mixing |

Price comparison tolerance: exact to tick (0.25). Compare in memory/local display; persist only match flags, sanitized differences and timing/status, not actual provider prices, candles or raw logs.

---

## 6. Performance measurement plan

Do not change leases, thresholds or validation to meet a target. Owner target: warm analysis + plot <= ~30 s. Other targets are coordinator proposals (startup < 90 s, SNR/context update < 2 s).

### 6.1 Metrics
| ID | Metric | Start | End | Samples |
|---|---|---|---|---|
| M1 | Cold startup | `Start-TradeAlerts.ps1` invoked | `/api/health` 200 | 5 (separate starts) |
| M2 | First validated publication | process start | first non-null `bundle` with fresh feed | 5 |
| M3 | First contextual levels | process start | first eligible fresh context with complete relevant coverage; record individual level readiness | 5 |
| M4 | First completed SNR per TF | process start | each TF ready (6 timestamps per run) | 5 |
| M5 | Warm premarket refresh | refresh click/API call | new timestamped result visible | 30 |
| M6 | Click-to-result | user click | result rendered | 30 |
| M7 | Click-to-plot | user click | drawings applied on practice chart (S6 only) | 20 |
| M8 | Total warm analysis+plot | click | last drawing confirmed | 20 |
| M9 | Disconnect recovery | network restored | fresh publication again | 5 |
| M10 | Rollover | synthetic contract change | exact new contract eligible fresh publication | synthetic regression including mismatch, seed invalidation and ownership; actual future event separately tracked |
| M11 | Resources | - | CPU %, working set every 10 s over 60 min | continuous |

### 6.2 Method
- Timing harness: a read-only PowerShell poller of `/api/health` and `/api/state` every 250 ms that writes **timestamps and status strings only** (no prices) to `%TEMP%\b08-timing-<run>.csv`. M5/M6/M8 need the app to expose a refresh request id and completion timestamp; if B01 doesn't provide them, use manual stopwatch and sanitized timestamps/status only (lower precision, flagged).
- Report attempted/successful counts, p50, nearest-rank p95, max, timeouts, errors, stale/withheld counts and failure rate using all attempts as denominator. For 20 successful timings p95 is 19th sorted value. Do not silently discard failures; incomplete attempts reported separately and prevent an unqualified timing pass if target attainment cannot be established.
- D3: 5 cold starts, 30 warm refreshes, 20 end-to-end plotting attempts. M8 p95 ≤ 30 s target; zero safety failures across every stage, not merely the 20 plotting runs. Startup <90 s and independent SNR/context <2 s are proposed engineering benchmarks, not owner-mandated hard gates. Report latency shortfalls to existing B08/B09 review; no lease extension or safety waiver.
- Separate cold from warm: warm samples begin only after all six TFs ready and at least one full refresh completed.
- Record machine state: other apps open, power plan, CPU model and actual RAM.

### 6.3 Report format
```
Metric | n | p50 | p95 | max | failures | rate | target | result
```

---

## 7. Failure and recovery test matrix

S = synthetic/mock (no approval), L = needs provider authorization, C = needs chart authorization.

| # | Case | How | Expected | Type |
|---|---|---|---|---|
| F1 | Missing credentials | use a synthetic credential-free fixture, no copy of real secrets | Start/Test scripts refuse: "blank... not attempting authentication"; no network call | S |
| F2 | Invalid authentication | synthetic mocked rejection, no real key modification or deliberate live failed login | auth FAIL with sanitized status only; no key/token/username output | S |
| F3 | Provider unavailable | synthetic/mock transport failure; real interruption only F11 | status disconnected, no stale actionable bundle, health remains responsive, validated recovery | S |
| F4 | Missing candles | synthetic gap fixture | affected TF/levels unavailable or seed falls back; nothing fabricated | S |
| F5 | Contract mismatch / rollover | simulate old-to-new contract and stale rollover record; seed invalidation, exact identity and new generation | mismatch fails closed; old seed/context/publication cannot be current; new exact-contract validated history only; no cross-contract mix; drawing ownership and original deadlines preserved | S |
| F6 | Delayed responses | mock latency > lease | `completed_bar_expired`, no stale actionable UI | S |
| F7 | Incomplete SNR init | start live near roll / synthetic short history | TF shows warming/null; independently eligible context available only with complete validated coverage | S + L |
| F8 | Stale contextual data | stop feed in mock | levels marked stale; chart not updated from stale data | S |
| F9 | Out-of-order results | mock reorder sequence/revision | older revision rejected | S |
| F10 | Application restart | Stop/Start mid-session | clean start, no reuse of old bundle as fresh, no duplicate drawings | S + L |
| F11 | Network interruption | owner toggles Wi-Fi/Ethernet on personal computer during separately authorized S7 practice, no open trade relying on connection; about 60 s or sufficient to observe applicable original expiry; no firewall changes | stale suppression, no lease renewal or unsafe drawing mutations; reconnect, verify exact contract, repair/validate gaps, reject old revisions, require fresh validated publication before restoring current status; chart restore only under applicable existing explicit restore rules; measure M9 | L (+ C only if authorized chart scope) |
| F12 | Halt 17:00-18:00 ET | observe | fail closed, recover at 18:00 | L |
| F13 | Drawing sync failure | extension disabled/blocked while app publishes | no partial mutation; user drawings intact; clear error | C |
| F14 | Recovery w/o unsafe mutation | restart app + reload chart | original-ID digest unchanged; only owned drawings changed; historical analysis never re-plots | C |
| F15 | Expired lease | let original producer lease lapse and attempt refresh/apply from the expired payload | reject further mutations from the expired payload (create/update/remove); heartbeat, refresh or replay cannot renew the lease. Existing stale drawings may remain visible and must not be treated as current. Automatic marking/removal is not assumed; record it only if implemented and verified at the pinned checkpoint. Any separate authorized clear/restore follows existing ownership and safety rules | C |
| F16 | Expired/unverified calendar | synthetic expired or contradictory holiday evidence | conservative A05 regular schedule remains; no unverified closure/omission permissions, affected uncertain or incomplete windows withheld; no fabricated bars | S |

---

## 8. Owner-friendly desktop guide

Each step: **Do / Expect / Evidence / Pass / If fail / Authorization**.

1. **Get the SHA.** Do: receive final coordinator-approved `<MVP1_SHA>` incorporating applicable B01–B07 changes, plus corresponding Topstep/extension refs. Expect: exact 40-char SHA, applicable hosted CI green. Evidence: approved checkpoint + CI links. Pass: all applicable checks green. Fail: stop. Auth: no.
2. **Fresh folder.** Do: agent runs 1.1. Expect: HEAD = SHA, clean, 0 CRLF, ancestors true, quarantined blob. Evidence: command output. Fail: stop, report. Auth: no.
3. **Install.** Do: agent runs 1.2-1.3. Expect: no pip/npm errors, `pip check` ok. Evidence: versions + freeze hash. Fail: record package, do not hand-edit requirements. Auth: no.
4. **Environment.** Do: synthetic without real credentials; before authorized provider use, owner securely makes existing unchanged ProjectX credentials available per A06-FU08. Expect set/blank status only, ignored/untracked secure storage. Fail: stop and report, no key modification. Auth: no network at this step.
5. **Synthetic tests.** Do: agent runs section 3. Expect: 0 failed. Evidence: counts. Fail: stop; agent reports, no code change. Auth: no.
6. **Synthetic app.** Do: start synthetic, open dashboard. Expect: warmup bars, independently eligible context visible when coverage complete, no trade signals while gate not ready. Evidence: optional screenshot (synthetic only). Fail: stop/restart once, then report. Auth: no.
7. **Authorize provider.** Do: type the S3-S4 authorization sentence. Auth: **yes**.
8. **Connectivity.** Do: agent runs P1-P2 during Globex. Expect: REST=0 MarketHub=0. Evidence: summary line only. Fail: see 4. Auth: covered by 7.
9. **Live read-only start.** Do: P3-P5. Expect: exact verified active MNQ contract and matching reviewed rollover record, read-only, recording disabled, fresh. Evidence: probe booleans. Fail: stop app, report. Auth: covered by 7.
10. **SNR check.** Do: for each TF, read TradingView exact-current-contract completed candle values at the agent's named cutoff. Expect: section 5.1 rules. Evidence: sanitized pass/fail and differences only, no raw provider data or account panels. Fail: record, do not investigate accepted residuals. Auth: covered by 7.
11. **Context check.** Do: compare eight session levels to TV. Expect: exact to tick, correct status. Evidence: match flags and sanitized differences only. Auth: covered by 7.
12. **Premarket workflow** (needs B01-B03). Do: 09:00 start, 09:15 review, 09:25/09:28 refresh. Expect: timestamped as-of result, cutoff, contract, readiness; old result clearly historical. Evidence: timing CSV. Auth: **yes** (provider, that morning).
13. **Chart sync** (needs B04, B06, B07). Do: follow P03/P04 owner procedure on the practice chart only. Expect: only owned horizontal lines, idempotent refresh, no user drawing loss. Evidence: sanitized drawing counts, ownership/ID digest match and status; screenshots only if synthetic and free of provider prices, account identifiers or other sensitive data. Fail: disable extension, stop app, report. Auth: **yes, separate**.
14. **Performance + recovery.** Do: sections 6-7. Evidence: timing tables. Auth: **yes**.
15. **Stop.** Do: Stop script. Expect: port free, no PID, git clean, only predeclared ignored local runtime/log, synthetic and sanitized evidence artifacts; no actual market-data records. Evidence: output. Auth: no.

Never capture or persist actual provider prices/candles, `.env`, provider dashboard, account IDs, broker panels, tokens or raw live logs.

---

## 9. Proposed acceptance report template

```
# B08 Windows Acceptance Report
Date (America/Toronto): | Agent: | Owner present: yes/no
Final coordinator-approved MVP1 checkpoint: <MVP1_SHA> (applicable B01–B07 changes)
trade-alerts SHA: <MVP1_SHA>   topstep SHA: <...>   extension build: <...>
Hosted CI at SHA: <links>   Local: Windows 11 Pro, 32 GB, Python 3.12.x, Node x
Authorizations: S3/S4 <date/text ref>, S5 <...>, S6 <...>, S7 <...>

## Stage results
| Stage | Result | Evidence ref | Notes |
S0..S7

## Tests
| Suite | passed | failed | skipped |

## SNR (per TF)
| TF | standard | cutoff UTC | contract/boundary/OHLC match | ATR diff | SNR diff | change diff | slope diff | label match | result |

## Context
| Level | status | match to tick | independent of warmup | result |

## Performance
| Metric | n | p50 | p95 | max | failures | rate | target | result |

## Failure matrix
| F# | result | notes |

## Deviations / limitations / owner decisions taken
## Footprint after stop (git status, new files)
## Verdict: PASS / PASS WITH LIMITATIONS / FAIL
(No credentials, account IDs, raw prices, provider candles or raw logs. Sanitized differences and match flags only. Record exact toolchain/dependencies, deferred release-only reproducibility limits and separately tracked real rollover. No PASS WITH LIMITATIONS for unmet safety/correctness gates.)
```

---

## 10. Dependencies on existing checklist tasks

| Dependency | Needed for | Status at review |
|---|---|---|
| A07 combined SHA + applicable hosted CI | upstream integration dependency | not evidenced at original review; local executor assigned; preserve exact PR37/38/39/40/42 ancestry, A06 quarantine, storage, A05 and independent context |
| Final coordinator-approved MVP1 integration checkpoint (`<MVP1_SHA>`) | actual B08 S0–S7 and acceptance evidence | incorporates applicable B01–B07 changes; use exact corresponding Topstep/extension refs. Not necessarily the original A07 SHA |
| B01 timestamped refresh and evidence | S5/M5/M6 | preparation only pending A07; use request IDs/timestamps where present or documented manual measurement |
| B02 independent current context/SNR | S4/S5, M3 | open; preserve freshness, coverage, seed separation; resolve reported stale live publication (169/253 withheld at earlier PR39, not combined evidence) |
| B03 scenario report | S5 | open; no invented strategy decisions |
| B04 P03 desktop | S6 | owner accepted 12/12 at Topstep PR1 f5f2e574d7363b8662174d388388f910038c81ca, 78 original IDs preserved, zero synthetic lines remaining, P03 disabled; official PR1 comment linked in §0; not independently rerun; coordinator formally accepted in main 0546bdeb865da575f7fbf4f0c340ea98190d7400; no repeat absent new evidence |
| B05 P04 offline | S6 | accepted at PR2 1976ca0e516a7fd4f97af50905958abb4e7aebb7; use accepted PR3 security successor 05bb8e4c21dbd95f15041f849e347b095ee74309 |
| B06 approved transport / producer contract | S6/M7/M8 | open; original absolute producer lease, trustworthy provenance, exact schema, approved minimum local transport and explicit scope; no lease renewal or unattended mutation |
| B07 integrated safety | S6/S7, F13–F15 | open; preserve original IDs, ownership, expiry and recovery |
| B09 / D06 / D07 | review, final audit and release | existing review gates; D4 reproducibility mandatory before final release; real rollover and calendar maintenance tracked in D07, not additional phase |

Preliminary S0–S2 and synthetic checks may run on the accepted A07 baseline under existing prerequisites; actual B08 S0–S7 and acceptance evidence must use the final coordinator-approved `<MVP1_SHA>` incorporating applicable B01–B07 changes. Earlier accepted evidence may support the review but cannot substitute for final-checkpoint acceptance. S3/S4 and their current-cutoff checks require existing provider authorization and applicable data/calendar readiness. S5 requires B01–B03, S6/S7 chart checks require applicable B04/B06/B07 safeguards and scoped authorization. Historical reports never become current plot inputs. B08 remains unchecked until actual acceptance; no merge/release/live trading reliance.

## 11. Remaining execution blockers and eight owner decisions

- A07 exact combined checkpoint and execution evidence were outstanding at original review; applicable B01–B03 and B06/B07 changes must be incorporated in the final coordinator-approved MVP1 acceptance checkpoint. B04 accepted in official evidence and reviewed main; no repeat absent new evidence.
- Calendar: inspected accepted A05 config live_approved_closures.2026-12-14_to_2026-12-23.json, eight regular closure intervals, final ends Dec 23 2026 18:00 ET. This is not an artificial deadline for project completion. Before affected provider-dependent checks, verify applicable official CME MNQ schedule within B02/B08; use existing A05 evidence and conservative fallback, no unverified holiday permissions. The separate Thanksgiving candidate intervals in live_seed_closures.MNQH27.json grant zero permissions. Any genuinely new closure permission must follow existing A05 evidence/owner policy; procedure approval alone does not activate one.
- Stale current publication and trustworthy producer deadline/provenance must be resolved in existing B02/B06/B07 work, not by extending leases.
- Actual next rollover cannot be certified by synthetic tests; track the future real event in existing D07 calendar/rollover maintenance and applicable B02/B07/B08 evidence. Not an MVP1 completion blocker solely because the event has not occurred.
- R1–R3 deferred to final release under D4, consolidated into A06-FU01 and D06/D07. No new phases.

### Owner decision register — 2026-12-16 (8/8 approved)

| ID | Approved disposition |
|---|---|
| D1 | S0–S2 after existing prerequisites; S3/S4 explicitly shared only if scope says so; S5, S6, S7 separate. Procedure approval only. |
| D2 | All six TFs, exact identity/boundaries/OHLC/labels; same-input ≤1e-9 absolute; cross-provider ATR ≤0.05% relative, SNR/change/3-bar slope ≤0.001 absolute. Preserve six-sample scope and A05 policy. |
| D3 | 5 cold, 30 warm, 20 plotting; warm end-to-end p95 ≤30s target; report p50/p95/max, attempts, successes and all failures; zero safety failures; no lease weakening. |
| D4 | Release-only: Python lock, npm lockfile and .gitattributes mandatory before final release, not formal B08. Exact installed versions, dependency checks, clean checkout and documented limitations still required for B08. |
| D5 | Narrow official CME MNQ trading hours, holiday closures, shortened sessions and DST verification; reuse A05, no reopened accepted investigations or new development phase. Track within B02/B08, maintain in D07. |
| D6 | Retire unused Telegram/Barchart/VPS services; preserve ProjectX credentials unchanged and secure, local storage and functionality needed for MVP2/MVP3; retain historical research and checklist-required functionality. No deletions. Use A06-FU05/FU08 and existing tasks. |
| D7 | Synthetic rollover sufficient for MVP1 provided exact contract identity, stale-data rejection, historical seed invalidation and drawing ownership are verified; actual rollover separately tracked in existing checklist, no scope expansion. |
| D8 | Owner-controlled Wi-Fi/Ethernet interruption on personal computer during authorized practice; verify stale suppression, reconnect, gap recovery and fresh publication before restoring current status; no firewall modifications. |

D5 execution scope: official [CME trading hours](https://www.cmegroup.com/trading-hours) and applicable equity-index/MNQ product holiday notices, [MNQ specifications](https://www.cmegroup.com/markets/equities/nasdaq/micro-e-mini-nasdaq-100/specs); record official source/date, product and exact UTC intervals from ET/DST, shortened session boundaries, contradictions/expiry and applicable synthetic regression results. Reuse accepted A05 regular-session and 4h findings. No new holiday permissions without the existing A05 evidence and authorization; uncertainty withholds affected results. This review did not retrieve new CME schedule evidence or implement a calendar.

Final owner instruction: consolidate remaining non-blocking improvements into existing checklist tasks; no additional approval gates unless genuine security/correctness issue; preserve all security, correctness, data freshness, research and checklist-required functionality. No code implementation or actual testing authorized.

## Coordinator handoff (copyable)

B08 - Windows Acceptance Review and Owner Decisions: all eight owner decisions approved 2026-12-16; preparation deliverable accepted by coordinator with both final documentation clarifications incorporated in existing draft trade-brain PR3, no merge. D1 separate existing authorization scopes; D2 all six SNR TFs graded under accepted criteria; D3 5/30/20 and warm p95 ≤30s; D4 locks/line endings before final release only; D5 narrowly scoped official CME MNQ calendar verification using A05; D6 retired services inactive, ProjectX/local storage/MVP2/MVP3/research preserved; D7 synthetic rollover with seed invalidation, identity, stale and ownership safeguards, real rollover separately tracked; D8 owner-controlled practice interruption, fresh validated recovery, no firewall changes. No extra phases/gates. Existing A07/B01–B03/B06/B07 and scoped authorizations govern execution; actual B08 uses final coordinator-approved MVP1 integration checkpoint incorporating applicable B01–B07 changes, not necessarily original A07. Expired drawing payloads cannot authorize further mutations; existing stale drawings may remain, and automatic removal/marking is not claimed unless implemented and verified. B04 formally accepted at pinned PR1 and reconciled with current main; B05 offline accepted with security successor. Calendar verification and actual Windows acceptance not performed. B08 remains unchecked. No code, installation, credential, provider, chart, recording, firewall, main or other agent branch changes. See PR3 for final commit SHA and independent readback/diff verification in review handoff.

See [[Master Completion Checklist]], [[Windows Local Acceptance]], [[MVP Release Milestones]], [[A06 Security Remediation]].
