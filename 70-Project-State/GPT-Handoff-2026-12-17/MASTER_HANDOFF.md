# MNQ Live First Trading Assistant: master handoff to the GPT coordinator

Written 2026-12-17 by the Claude master coordinator. Development has stopped. No agent is running.
This document is sanitized for a public repository: `$Root` means the local Trading folder
(for example `C:\Users\<you>\Projects\Trading`). Everything here is synthetic or mock evidence.

## 1. Standing rules (unchanged, binding)

- Synthetic and mock work on isolated branches only. No ProjectX connection, no credentials, no chart
  mutation, no browser-extension installation or installed-permission change, no live transport or
  listener, no real market-data recording, no trading, no deployment, no PR merge, no force-push,
  no change to `main`, no enabling of workflow 377647661 (legacy VPS "Run trade experiment"; it must
  stay `disabled_manually`).
- Source of truth is GitHub plus exact commit SHAs. A passing synthetic workflow is not live or
  desktop acceptance. Never count an unexecuted test as passed. Never weaken a test, extend an
  expiry, or activate calendar closure exceptions.
- Barchart, standalone historical backtesting and the Trading Coach are deferred. Do not delete them.
- Use `python -m pip`, never `pip.exe` (Windows Smart App Control blocks it).
- Owner decision 2026-12-17: the three repositories stay **public**; the exposure was accepted
  (private Actions allowance exhausted). Do not raise it again. Still never commit secrets.
- Browser checks in the Topstep repo once loaded the real topstepx.com (anonymous, headless, no login,
  no chart action; cause: cached Playwright 1.51.1 did not match the tests' `http**/*` intercept).
  Run them only with every non-local network request blocked and a canary request that must fail.

## 2. Repositories and key refs

| Repo | Role |
|---|---|
| github.com/jenozu/trade-alerts | Python runtime, dashboard, producer |
| github.com/jenozu/topstep | Chrome extension, drawing lifecycle and manual Sync consumer |
| github.com/jenozu/trade-brain | Specs, checklist, handoffs (`70-Project-State/`) |

Authoritative documents: Trade Brain `70-Project-State/Master Completion Checklist.md`, "B06 Owner
Design Decisions and Implementation Handoff", and the B07 assets in PR11
`70-Project-State/B07-P05/` (54 scenarios, `verify-trace.cjs`).

## 3. Progress

- **Formally accepted: 11 of 31 non-deferred tasks** (A01-A08, B01, B04, B05). Nothing was
  formally accepted this session. Do not change the count without the checklist's acceptance rules.
- Open MVP1 work: B02, B03, B06, B07, B08, B09 (and optional B10). C and D phases wait.
- Verified-but-unaccepted candidates exist for B02, B03 and B06. B07 has not executed any scenario.

## 4. Workstream status (details in WORKSTREAM_REGISTRY.json)

**B02 independent runtime** (trade-alerts PR52 head `244baec15447b6602c9ae3a2fc1748c0ee4a99b9`, supersedes PR48).
- Independent verifier: ACCEPT-WITH-LIMITS for the isolated synthetic checkpoint. Local full suite
  1339 passed / 1 skipped; hosted full 1340 passed; focused 72; C03 equivalence 73/73; dashboard
  build and 6/6 loopback browser checks. Lease (original absolute, min semantics), atomic
  publication, calendar safeguards (cme_calendar unwired, zero approvals), exact rational SNR oracle
  for six frames all verified. Six-sample TradingView parity could not be re-run (private data).
- Hosted CI at PR52: signed-SNR failed on `windows-provenance` only; journal/performance regression
  jobs printed 1340 passed then hit the 20-minute job limit; Barchart (legacy) hit its 15-minute limit.
  These are CI timeouts, not test failures. Earlier "failures" were GitHub billing blocks (0 steps).
- Windows provenance cause: `src/structure.py` hashed from CRLF-converted bytes; repo has no
  `.gitattributes`. Test-fixture defect, not product. Local fix `0ba4b3d` (two test files). Fail-before
  5 failed/51 passed on a CRLF clone, pass-after 56 passed. Needs independent review and hosted CI.
- Product defects found: **D-1** fresh context starved while a doomed preview-only strategy job runs;
  **D-2** engine, epoch and session id reset after a quiet minute boundary. WIP fix `cb2be18`
  (recovery branch, UNVERIFIED): D-1 test passes (18 passed in `test_b02_context_first.py`);
  D-2 test written but its pass-after run was killed by the stop order. Focused set (expect 74),
  CRLF provenance group and full suite were not run. Needs review.
- Performance (synthetic, 5,084 bars, clean run): cold context-ready p50 1.13 s; warm 1.75 s
  (p95 2.05 s); warm strategy worker 16.2 s p50 against a 20 s lease (1-4 s margin: a C03 matter).

**B03 premarket scenario report/dashboard** (PR51 `9c9461bc480c0f33e14a016b1743f1630c3ce7ba`, on PR49 `2145f4443e00a0d5dce6ffbdc96d8cf81120fd9b`, both built on the superseded B02 a807983).
- Not accepted. Local `f84d850`: preview fixtures fixed (candles were marked complete before they
  closed), omitted structural category now renders UNAVAILABLE not "none", README fixed. Focused 77/77,
  related 110/110, build pass, preview Playwright 6/6. One preview assertion changed
  (none to unavailable) with a new test covering an explicit empty selection.
- Trial merge onto B02 PR52 had no textual conflicts (recovery WIP `cc97735`, unverified).
- Open: evaluated-marker contract with B02 (`structural_evaluated`), misleading "strategy pending"
  wording during warmup, component not wired into `PremarketPanel`, no real-runtime browser check,
  full Python suite not run on the trial merge.

**B06-A authenticated producer** (trade-alerts PR50 `e2e7649a03d24c2d1f84483f26bcce235c781206`).
- Verified in isolation (Python 15/15, Node verify passed) but had ten contract mismatches with the
  consumers (M1-M10). Contract version 2 branch `e8d8a26` resolves them (see B06_CONTRACT.md).
  Producer 26/26 locally. Runtime attachment to B02 is NOT done (seams S1-S9 documented in
  `evidence/b06a/REPORT.md`; waits for accepted B02).

**B06-B drawing lifecycle** (topstep PR6 `eb09f0c7cefde2ea9be52b80b6bfae5003f43ce2`): HOLD (reproduced SR-01, SR-02, SR-04 despite 134/134 tests).
- Fix chain to `c1639d6` (independent review ACCEPT-WITH-LIMITS, local 169/169). Open: SR-03,
  restart with moved developing level stays blocked even after Clear, store is not atomic across
  controller instances (blocking for real extension storage).

**B06-C manual Sync interface** (topstep PR7 `78dc0bf27d1ec0fe745cf727d32b31cdc0bfcd47`): fixed to `067ee81` (independent review ACCEPT-WITH-LIMITS, local 150/150).
- Open: idle popup shows fresh after expiry until re-render; re-pair A to B to A watermark
  (handled in integration); hung apply (handled in integration).

**B06 integration** (topstep `10608353fdf1d9b48dd64af859c7164e2db49288`, trade-alerts `e8d8a266d093abe76b4a20da5f263b404dd74edb`).
- Merge of B06-C onto B06-B plus contract v2 and the lifecycle recheck guard. Independent review of
  the predecessor (`a224952` / `7d6c7b1`): ACCEPT-WITH-LIMITS. The final delta (F1 readiness
  consistency, F2 new-cutoff evidence, mutant tests) was **not independently reviewed**. Local
  Topstep 226/226, producer 26/26.
- **Hosted CI on recovery/b06-integration-1060835 FAILED 2 tests** on Linux (CI pins Node 22):
  `tests/b06-integration.test.js` "a hung lifecycle.apply times out..." (line 246) and "a timeout
  during a hung recheck mid-apply stops all later mutations". They passed locally on Windows with
  Node 26. Likely timer/Node-version sensitivity. **Unresolved. First task for the next coordinator.**
- The other three Topstep recovery branches passed hosted CI (b06b-fix, b06c-fix2, b07-binding).

**B07 integrated chart safety** (Trade Brain PR11 `d0ed49af16b4f651b5986b01dddebb6463dfb469`).
- Adapter infrastructure started (WIP `448d624`, new files under `tests/b07/` in topstep: producer
  bridge over stdio, network guard, instrumented fake chart, publication builder, oracle copies).
  `rig.js`, scenario files, runner and browser checks were NOT written. **0 of 54 scenarios executed.**
  Baselines passed (producer 26/26, Topstep 226/226). The 54/54 oracle and 16/16 corruption checks
  in PR11 are oracle sanity only.
- Predicted classes (from reading, unconfirmed): NOT-APPLICABLE P05 and P08; OWNER-DECISION F07-F09
  (O5), P01 (O7); NOT-EXECUTABLE A11 redirect/MAIN-world, T06 real suspend/resume, T12 practice
  attestation (controller hard-codes `practiceConfirmed:true`).

**Preserved, untouched:** C03 PR46 `dbf34f5` (14+ hosted workflows green; benchmark preparation),
D01-D03 PR45 `e43d910` (hosted green; open findings F-013, F-015, F-016, F-017, F-024, F-003),
C01 Trade Brain PR5 (awaits owner decisions D01/D02/D03/D19).
**Not started:** B08/B09 preparation (existing prep: Trade Brain PR3 and
`$Root\B08_WINDOWS_ACCEPTANCE_PREP_2026-12-16.md`), Phase 4 offline testing.

## 5. Owner decisions still open

1. B02: accept D-2 behaviour fix? Optional rule: skip submitting a direct full job when remaining
   lease is shorter than expected strategy duration. CI job time limits (raise or split).
2. O5 panel recovery path after a partial apply (`pending` journal); the panel has no Restore.
3. O7 may `full_analysis_ready` be revision 0 (B02 publishes it; enforcing would break about 80 fixtures).
4. SR-03 renamed final pair accepted (needs signed ID inputs or trusting the producer).
5. After restart a moved developing level blocks sync even after Clear.
6. Production values for synthetic limits (response window 1 s, 16/s, 320/s, 120, 4096, lifecycle
   timeout 10 s, session 300 s).
7. Minimum extension permission proposal review; P04-C transport authorization; any real chart,
   provider or practice acceptance (B08).
8. C01 policy items D01/D02/D03/D19; D01-D03 findings F-013/F-015/F-016/F-017/F-024.
9. Whether to update the open PR branches (PR48/49/50/51/52, topstep PR4-7) from the recovery
   branches; nothing was pushed to them.

## 6. Where the work lives

Recovery branches pushed (new refs only, nothing overwritten, nothing merged):

| Repo | Branch | SHA |
|---|---|---|
| trade-alerts | recovery/b02-provenance-fix-0ba4b3d | 0ba4b3deeddb0e98e46311f2e0083156b7205373 |
| trade-alerts | recovery/b02-d1-d2-WIP-unverified-cb2be18 | cb2be18603bcef489a158db2480ea1fc017eb071 |
| trade-alerts | recovery/b03-verify-f84d850 | f84d85034c4455786df67542aaf5397e87f5ce10 |
| trade-alerts | recovery/b03-recon-trial-WIP-unverified-cc97735 | cc97735ca7ad46be58f25ec7db5b3349f6b00ee6 |
| trade-alerts | recovery/b06a-contract-e8d8a26 | e8d8a266d093abe76b4a20da5f263b404dd74edb |
| topstep | recovery/b06b-fix-c1639d6 | c1639d631cf8607818aa1b0d01c4cbf48a534726 |
| topstep | recovery/b06c-fix2-067ee81 | 067ee81faa0dbadbdab007f829851f191ae3df0a |
| topstep | recovery/b06-integration-1060835 | 10608353fdf1d9b48dd64af859c7164e2db49288 |
| topstep | recovery/b07-binding-WIP-unverified-448d624 | 448d624ccf44d342190be808dd30ec85374422c6 |

Pushes triggered only the Topstep "Synthetic drawing checkpoint" workflow (4 runs: 3 passed, the
integration branch failed as above). Trade Alerts workflows did not trigger on `recovery/*`.
All branches were secret-scanned (`scripts/scan_secrets.py`): zero findings, no file over 5 MB.
Local worktrees still exist under `$Root\coord-wt\` (branches `coord/*`); the main checkout
`$Root\trade-alerts` holds an uncommitted owner edit to `src/live_first_app.py`: do not touch it.

## 7. Process notes for the next coordinator

- Independent review matters: the verifier-fix-reviewer chain found real defects that green test
  suites missed (B06-B 134/134 and B06-C 141/141 passed while reproducible safety defects existed).
- Do not trust "Windows passes locally": CI is Linux, Node 22; the integration failure is exactly
  that gap. Windows CI uses `core.autocrlf=true`; the repo has no `.gitattributes`.
- GitHub billing: private allowance ran out; public repos run on free minutes. Check a failed job
  has steps before reading it as a test failure.
- Rate limits (5-hour) interrupted agents once; their work was saved and resumed cleanly.


## 8. Published handoff

Trade Brain branch `handoff/gpt-coordinator-2026-12-17` @ 9846a5e34e66092c37ec5ec213eeac4e35c470aa, folder `70-Project-State/GPT-Handoff-2026-12-17/`:
https://github.com/jenozu/trade-brain/tree/handoff/gpt-coordinator-2026-12-17/70-Project-State/GPT-Handoff-2026-12-17

## 9. Final state at shutdown

- All subagents have finished. No background test, search or server process of theirs was left running.
  One orphaned root-level `find` for a probe file, started by the B02 verification agent, was found
  after the handoff and terminated. Keep file searches inside project folders and worktrees.
- Every coordinator worktree has zero uncommitted files. The only uncommitted change is the owner's
  `src/live_first_app.py` in the main trade-alerts checkout (not ours; leave it).
- Outstanding subagent work (stopped or never started; nothing will continue by itself):

| Origin | Outstanding |
|---|---|
| B02 fix (`cb2be18`) | D-2 pass-after run, focused set (expect 74), CRLF provenance group, full suite, independent review |
| B02 verification (`0ba4b3d`) | independent review and hosted CI of the provenance fix |
| B03 (`f84d850`) | independent review; reconciliation after accepted B02; evaluated marker; PremarketPanel wiring |
| B06 integration (`1060835`, `e8d8a26`) | two failing hosted timeout tests; independent review of the final delta |
| B07 (`448d624`) | `lib/rig.js`, scenario files, `run.js`, browser checks; 0 of 54 executed |
| B08 / B09 | not started |

- Left on disk, harmless: virtual environments and `node_modules` inside `$Root/coord-wt/`, a partial
  Playwright `chromium-1208` download in the user's `ms-playwright` cache (may hold a stale `__dirlock`),
  and older temporary worktrees from earlier sessions listed by `git worktree list`.
