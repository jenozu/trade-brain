---
type: project-state
status: proposal
created: 2026-12-16
updated: 2026-12-16
tags: [ci, security, live-first]
---
# A08 CI Rationalization

Proposal only, within existing A08/A06-FU02/FU05 (and reproducibility FU01). No workflow, status check, repository setting or application changes authorized by this note. Not a B01 blocker. Baseline: [accepted PR43](https://github.com/jenozu/trade-alerts/pull/43) @ 39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b. Read [[A06 Security Remediation]] and [[Master Completion Checklist]]. Supplementary [Master Harness design brief](https://github.com/jenozu/master-harness/blob/main/reference/trading-coordination/CI%20Efficiency%20Implementation%20Brief.md), not authority to alter that repository.

## Evidence and current workflow inventory

All 18 workflow definitions read at the exact accepted ref; 15 applicable successful runs (23 jobs), independently re-queried by A08. The automatic history scan 49952665157 was skipped; manual dispatch 49952703928 passed. ProjectX and market replay dedicated workflows had no applicable run in the queried A07 pull_request event set; neither is recorded as passing independently at that SHA. Their shared code/tests remain covered by applicable regression; future applicability must be evaluated. Disabled VPS workflow never executes as a verification gate.

Measured job durations below are rounded elapsed execution durations from GitHub job started_at/completed_at, not billed minutes (no runner rounding/multiplier/queue inference). Sum of 23 job durations ~153.1 runner-execution minutes; longest individual job 21.0 minutes (coach Linux), not total PR wall-clock time. Raw exact-head run metadata confirms the 14 successful PR runs started 2026-12-17 01:40:30 UTC; last successful update 02:01:32 UTC, approximately 21m02s elapsed for this verification batch (December 16 ET). Manual scan started 01:40:46 and finished 01:41:04 UTC. Billed runner consumption not obtained; job-minute sum is not billed time. Full-suite command count is lexical inspection of workflow definitions (not proof each command executed), 11 among applicable runs, 13 across inventory, and 6 npm build commands in applicable definitions; verify environment equivalence before consolidation. Coordinator accepted 1271 full Python tests, 148 security incl Linux symlink, 14 fixture browser, 108 dashboard-focused, 24 integrated focused, 154 overlay focused and 1273 full overlay; overlapping counts, not additive. A08 rechecked metadata, not reran or independently reread all test logs.

Branch protection GET returned 403 (integration cannot inspect); rulesets GET returned 403 (plan restriction). Required check settings unknown; owner must verify before migration, not make repo public. All definitions have explicit contents: read and immutable pins/nonpersistent checkout per accepted A07 security review. No explicit dependency cache in the inspected definitions unless noted below; installs repeated per job. No cross-workflow needs; retain internal job guards and exact triggers during migration validation.

| Workflow file | Jobs | Full pytest commands | Builds | Accepted run / job elapsed min | Cache |
|---|---|---:|---:|---|---|
| [a06-history-scan.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/a06-history-scan.yml) | scan | 0 | 0 | [49952703928](https://github.com/jenozu/trade-alerts/actions/runs/49952703928) — scan 0.2 | none explicit |
| [a06-security.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/a06-security.yml) | synthetic | 0 | 0 | [49952665101](https://github.com/jenozu/trade-alerts/actions/runs/49952665101) — synthetic 0.4 | none explicit |
| [run-trade-experiment.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/run-trade-experiment.yml) | containment | 0 | 0 | disabled_manually | none explicit |
| [verify-barchart-repairs.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-barchart-repairs.yml) | pytest | 1 | 0 | [49952665105](https://github.com/jenozu/trade-alerts/actions/runs/49952665105) — pytest 9.2 | none explicit |
| [verify-contextual-publication.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-contextual-publication.yml) | synthetic | 0 | 1 | [49952665307](https://github.com/jenozu/trade-alerts/actions/runs/49952665307) — synthetic 1.7 | none explicit |
| [verify-dashboard-workspace.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-dashboard-workspace.yml) | linux, windows | 1 | 2 | [49952664962](https://github.com/jenozu/trade-alerts/actions/runs/49952664962) — Linux 16.2; Windows 1.8 | none explicit |
| [verify-independent-chart-levels.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-independent-chart-levels.yml) | synthetic | 0 | 0 | [49952665341](https://github.com/jenozu/trade-alerts/actions/runs/49952665341) — synthetic 0.2 | none explicit |
| [verify-live-contracts.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-live-contracts.yml) | pytest | 1 | 0 | [49952664948](https://github.com/jenozu/trade-alerts/actions/runs/49952664948) — pytest 13.7 | none explicit |
| [verify-live-dashboard.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-live-dashboard.yml) | fixture-ui | 0 | 1 | [49952664964](https://github.com/jenozu/trade-alerts/actions/runs/49952664964) — fixture-ui 1.2 | none explicit |
| [verify-live-first-analysis.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-live-first-analysis.yml) | synthetic-and-regression | 1 | 0 | [49952665251](https://github.com/jenozu/trade-alerts/actions/runs/49952665251) — synthetic-and-regression 8.5 | none explicit |
| [verify-live-integration.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-live-integration.yml) | integration, contextual-runtime | 1 | 2 | [49952665215](https://github.com/jenozu/trade-alerts/actions/runs/49952665215) — integration 19.5; contextual-runtime 1.9 | none explicit |
| [verify-live-projectx.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-live-projectx.yml) | pytest | 1 | 0 | no applicable A07 run observed | none explicit |
| [verify-market-replay.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-market-replay.yml) | regression, windows-replay, pinned-application | 1 | 0 | no applicable A07 run observed | none explicit |
| [verify-performance-analytics.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-performance-analytics.yml) | regression, windows | 1 | 0 | [49952665133](https://github.com/jenozu/trade-alerts/actions/runs/49952665133) — regression 14.4; Windows 1.2 | none explicit |
| [verify-session-storage.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-session-storage.yml) | regression, windows-storage, pinned-application | 1 | 0 | [49952665091](https://github.com/jenozu/trade-alerts/actions/runs/49952665091) — regression 13.9; Windows 1.1; pinned 4.3 | none explicit |
| [verify-signed-snr.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-signed-snr.yml) | pytest | 1 | 0 | [49952665098](https://github.com/jenozu/trade-alerts/actions/runs/49952665098) — pytest 7.3 | none explicit |
| [verify-trading-coach.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-trading-coach.yml) | regression, windows | 2 | 0 | [49952664844](https://github.com/jenozu/trade-alerts/actions/runs/49952664844) — regression 21.0; Windows 1.7 | none explicit |
| [verify-trading-journal.yml](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/.github/workflows/verify-trading-journal.yml) | regression, windows-journal, pinned-application | 1 | 0 | [49952664974](https://github.com/jenozu/trade-alerts/actions/runs/49952664974) — regression 8.0; Windows 1.2; pinned 4.5 | none explicit |

## Verified redundancies and distinct coverage

The unoverlaid full repository commands in Barchart, contracts, signed SNR, analysis, storage, journal, analytics, workspace, integrated app and the initial coach job target the same repository tree but not necessarily identical environments (Ubuntu latest/22.04, pinned versus unpinned Playwright, differing env variables and dependencies). Treat as consolidation candidates, not proven equivalent executions. Dedicated ProjectX and replay also define full suites. Full regression already includes shared focused tests, but fast feedback has value at tiers 1/2. Repeated npm builds/browser installs (workspace, integrated app, contextual and dashboard) can be shared only when build inputs/OS/Node/browser compatible and artifact integrity verified. Repeated Windows tests may be unioned without removing any test or platform case. No measured future savings claimed; the baseline shows material opportunity. Retain a single full suite for each actually required environment/configuration after proving equivalence and validate collected test IDs, dependencies, env, marks, outcomes and build/browser semantics. Do not sum test counts.

Coach Linux is **not two identical full regressions**: the first runs current tree; then pinned replay 6b313660862ed99d1d276ccbcb70cb23a11ddc25 and analytics 78a1ad63a0a6de3715b66e1d2fcd7e1d3280e2e3 overlays copy src/blind_practice.py, src/market_replay.py, examples/live_first_market_replay.py and tests/test_replay_analytics_combined.py. Do not copy the pre-A05 tests/test_market_replay.py, whose 4h fixture was corrected for CME alignment. Second pass exercises distinct combined configuration (1273 vs 1271 full counts); Windows also executes focused base and overlay. Preserve shared replay/analytics/storage/runtime overlay compatibility; isolate genuinely coach-only coverage (optional manual after review), not the shared behavior. Retain distinct pinned recorder/application overlays in storage/journal/replay, with exact pin IDs and copied files in the inventory below. Preserve Linux symlink/archive/redaction tests, history-scan guard and manual dispatch when necessary, Windows compatibility, real loopback backend/restart and fixture browser tests, example/contract checks, no-provider synthetic scope, artifact screening. No automatic stale lease renewal or history rewrite.

## Proposed design

Three tiers: (1) local/hosted development focused component and fast static checks; (2) stable integration dependency-aware component/cross-component tests; (3) coordinator-triggered full applicable exact-final-candidate acceptance. One stable always-evaluated aggregate job validates a manifest of expected checks and candidate SHA, tier, dependency pins, check results and reason for every not-applicable item. Missing, failed, cancelled, unexpected skipped, stale SHA or missing shard fail closed. A dev/integration pass is not acceptance. Keep required history/security scanning independent of development cancellation; never count skipped as passed. Keep legacy quarantine untouched.

Future proposed files (not created): .github/workflows/verify-development.yml, .github/workflows/verify-integration.yml, .github/workflows/verify-acceptance.yml, scripts/ci/plan_verification.py, scripts/ci/check_verification_results.py, config/ci-impact-map.json, tests/test_ci_verification_plan.py, tests/test_ci_verification_results.py, docs/CI_VERIFICATION.md. Existing files to reconcile only after explicit approval: .github/workflows/a06-history-scan.yml, .github/workflows/a06-security.yml, .github/workflows/verify-barchart-repairs.yml, .github/workflows/verify-contextual-publication.yml, .github/workflows/verify-dashboard-workspace.yml, .github/workflows/verify-independent-chart-levels.yml, .github/workflows/verify-live-contracts.yml, .github/workflows/verify-live-dashboard.yml, .github/workflows/verify-live-first-analysis.yml, .github/workflows/verify-live-integration.yml, .github/workflows/verify-live-projectx.yml, .github/workflows/verify-market-replay.yml, .github/workflows/verify-performance-analytics.yml, .github/workflows/verify-session-storage.yml, .github/workflows/verify-signed-snr.yml, .github/workflows/verify-trading-coach.yml, .github/workflows/verify-trading-journal.yml; tests/test_a07_workflow_security.py may need additive coverage of new guards, never weaken existing assertions. requirements.txt, requirements-live-integration.txt, requirements-live-projectx.txt, dashboard/package.json and future reviewed lockfiles are cache/invalidation inputs, not gratuitous dependency upgrades. Keep .github/workflows/run-trade-experiment.yml exact quarantine blob and workflow disabled. Owner handles required-check settings after audit; no agent administrative mutation.

Acceptance job groups: Linux baseline full regression once per verified required environment, focused security + manual history scan on applicable exact SHA; pinned compatibility matrix for storage/journal/replay/analytics and necessary coach shared compatibility; Windows focused union preserving all cases; dashboard type/build/fixture tests and actual backend/browser/restart checks with trusted same-SHA build outputs only. Retain separate test reports and required artifact screening. For a required history scan with guard skip, request authorized exact-SHA dispatch and fail aggregate until evidence verified; do not let a skip satisfy gate. Keep legacy Barchart/backtest and coach-only focused/example suites optional/manual only after shared dependency/coverage review; baseline full suite continues to run unchanged until coordinator approves explicit isolation. Shared security/compatibility remains mandatory; no provider use.

Impact plan: compare latest candidate to previous candidate for fast development and merge-base/cumulative PR diff for acceptance. Paths map to component + reverse dependencies: dashboard/** -> TS/type/build/fixture + backend contracts/actual browser when shared; SNR/session/calendar/context -> contracts/runtime/dashboard/drawing readiness; ProjectX -> ingestion/contracts/runtime/freshness; storage -> replay/journal/analytics/coach compatibility; journal -> analytics/review; analytics -> review; strategy -> planner/runtime/scenarios/discipline; extension producer schema -> both repositories' contract fixtures and approved B06 tests. Docs-only -> documentation/link checks and security applicability, not app acceptance. Shared contracts/runtime/CI/dependency/fixture/security, unknown path, rename/delete, changed base or missing diff -> conservative broad verification. Include manual full override; no self-approved exceptions. Use native GitHub checks/status rather than continuous AI polling.

Caches: key by runner OS, Python/Node version, dependency manifest/lock hashes, explicit compatibility configuration. Cache dependency downloads only; no tokens, provider data or raw logs. npm ci only after lockfile acceptance; no lockfile currently. Same-candidate build artifacts require SHA, inputs, checksums, schema and trusted producer; never consume untrusted PR artifacts in privileged context. Shard only after baseline timing and prove full collected test partition coverage. Cancel superseded tier-1 development runs only with separate concurrency group (repo/PR/tier), protect final acceptance/history/security. Keep explicit status reporting; no broad path exclusions or whole-workflow pending-required-check trap.

Migration: (1) verify required checks with owner and inventory exact test IDs/overlays/dependencies, record full before measurements including actual wall and billed runner minutes if available; (2) add dry-run impact planner, conservative defaults, no changes to existing execution; (3) test planner/aggregate against current CI and compare broad runs with selected tests; (4) adopt focused dev/integration on approved branch, leave old required checks intact; (5) consolidate equivalent baseline/OS/config only after test collection and mutation/negative equivalence verified, add distinct compatibility matrix; (6) owner approves migration of required checks and optional legacy gates, validate final exact-SHA acceptance; (7) measure before/after and document rollback. No separate formal phase or B01 dependency.

Validation matrix: docs-only, dashboard-only, isolated component, shared schema/runtime, security, dependency/CI, unknown path, renamed/deleted, changed base and missing diff, large cumulative PR + narrow fix, stale/incorrect SHA, changed overlay pin, missing/cancelled/skipped/failed required job, justified N/A, guard-skipped history scan and manual success, cache hit/invalidation, untrusted artifact reject, superseded dev cancellation vs protected acceptance, distinct Windows/pinned overlay and browser/restart preservation, no provider/secrets/privileged triggers, deferred module shared regression failure, manual full override. Validate aggregate always runs even when no test job selected. Report measured execution count/runner time/wall separately, no percentage promise.

Rollback: retain pinned existing workflow definitions and required check names during shadow run; if coverage/status differs, revert only authorized CI migration commits, restore broad checks through owner-approved settings if changed, rerun applicable final candidate at exact SHA; no history rewrite or quarantine removal. Coordinator approval required.

## Detailed source-derived inventory (commands and trigger filters)

The following extracts are from the pinned workflow YAML; links above are authoritative for full definitions, job guards, shell blocks and artifacts. Absence of timeout means GitHub default, not an approved target. Full pytest counts use the explicit command lines. This is a documentation inventory, not executable CI.

### a06-history-scan.yml

Trigger/path configuration:

```yaml
on:
  pull_request:
    paths:
      - '.github/workflows/a06-history-scan.yml'
  workflow_dispatch:
```

Job, setup and command excerpts:

```yaml
name: A06 redacted historical secret scan
    if: github.event_name == 'workflow_dispatch' || startsWith(github.head_ref, 'security/a06-')
    runs-on: ubuntu-24.04
    timeout-minutes: 20
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - name: Obtain checksum-pinned Gitleaks
        shell: bash
        run: |
      - name: Scan fetched reachable Git history; counts only
        shell: bash
        run: |
```

### a06-security.yml

Trigger/path configuration:

```yaml
on:
  pull_request:
    paths:
      - 'scripts/automation/**'
      - 'tests/test_automation_commands.py'
      - 'src/projectx_client.py'
      - 'src/production_logging.py'
      - 'src/telegram_transport.py'
      - 'scripts/archive_experiment.py'
      - 'tests/test_archive_experiment.py'
      - 'tests/test_production_operations.py'
      - 'tests/test_projectx_client.py'
      - 'tests/test_a07_workflow_security.py'
      - '.github/workflows/**'
      - '.gitignore'
      - 'docs/A06_SECURITY.md'
```

Job, setup and command excerpts:

```yaml
name: A06 synthetic security regression
      - 'scripts/automation/**'
      - 'scripts/archive_experiment.py'
    runs-on: ubuntu-24.04
    timeout-minutes: 15
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt
      - run: python -m pytest -q tests/test_automation_commands.py tests/test_projectx_client.py tests/test_archive_experiment.py tests/test_production_operations.py tests/test_a07_workflow_security.py
```

### run-trade-experiment.yml

Trigger/path configuration:

```yaml
on:
  workflow_dispatch:
```

Job, setup and command excerpts:

```yaml
name: Run trade experiment
    runs-on: ubuntu-latest
    timeout-minutes: 2
      - name: Fail closed without VPS access
        run: |
```

### verify-barchart-repairs.yml

Trigger/path configuration:

```yaml
on:
  pull_request:
    paths:
      - 'tools/barchart/download_history_repairs.py'
      - 'tests/test_barchart_history_repairs.py'
      - 'docs/barchart_history_repairs.md'
      - '.github/workflows/verify-barchart-repairs.yml'
  workflow_dispatch:
```

Job, setup and command excerpts:

```yaml
name: Verify Barchart repairs
  pytest:
    runs-on: ubuntu-latest
    timeout-minutes: 15
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright
      - name: Focused downloader regressions
        run: python -m pytest -q tests/test_barchart_history_repairs.py
      - name: Full repository regression suite
        run: python -m pytest -q
```

### verify-contextual-publication.yml

Trigger/path configuration:

```yaml
on:
  pull_request:
    paths:
      - 'src/contextual_publication.py'
      - 'src/independent_chart_levels.py'
      - 'tests/test_contextual_publication.py'
      - 'dashboard/**'
      - '.github/workflows/verify-contextual-publication.yml'
```

Job, setup and command excerpts:

```yaml
name: Verify independent contextual publication
    runs-on: ubuntu-24.04
    timeout-minutes: 15
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - uses: actions/setup-node@49933ea5288caeca8642d1e84afbd3f7d6820020 # v4
          node-version: '22'
      - run: python -m pip install pytest pyyaml
      - run: python -m pytest -q tests/test_independent_chart_levels.py tests/test_contextual_publication.py tests/test_live_contracts.py
      - run: python -m dashboard.export_fixtures
      - run: npm install --no-audit --no-fund
        working-directory: dashboard
      - run: npm run build
        working-directory: dashboard
      - run: npx playwright install --with-deps chromium
        working-directory: dashboard
      - run: npm test
        working-directory: dashboard
```

### verify-dashboard-workspace.yml

Trigger/path configuration:

```yaml
on:
  pull_request:
    paths:
      - 'src/dashboard_workspace.py'
      - 'src/dashboard_projections.py'
      - 'src/dashboard_practice.py'
      - 'tests/test_dashboard_practice.py'
      - 'src/live_first_app.py'
      - 'dashboard/**'
      - 'tests/test_dashboard_workspace.py'
      - 'scripts/check_dashboard_workspace_browser.py'
      - 'scripts/check_dashboard_practice_browser.py'
      - '.github/workflows/verify-dashboard-workspace.yml'
```

Job, setup and command excerpts:

```yaml
name: Verify Dashboard Feature Integration
      - 'scripts/check_dashboard_workspace_browser.py'
      - 'scripts/check_dashboard_practice_browser.py'
    runs-on: ubuntu-22.04
    timeout-minutes: 35
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - uses: actions/setup-node@49933ea5288caeca8642d1e84afbd3f7d6820020 # v4
          node-version: '22'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright==1.51.0
      - name: Focused API and cross-component verification
        run: python -m pytest -q tests/test_dashboard_workspace.py tests/test_dashboard_practice.py tests/test_session_storage.py tests/test_trading_journal.py tests/test_performance_analytics.py tests/test_market_replay.py tests/test_trading_coach.py tests/test_coach_replay.py --junitxml=dashboard-focused.xml
      - name: Full Python regression
        run: python -m pytest -q --junitxml=dashboard-full.xml
      - run: python -m dashboard.export_fixtures
      - name: TypeScript, production build and existing browser tests
        working-directory: dashboard
        run: npm install && npm run build && npx playwright install --with-deps chromium && npm test
      - run: python -m playwright install chromium
      - name: Real backend browser and restart
        shell: bash
        run: |
          python scripts/check_dashboard_workspace_browser.py
          python scripts/check_dashboard_workspace_browser.py --restart
          python scripts/check_dashboard_practice_browser.py
          python scripts/check_dashboard_practice_browser.py --restart
      - uses: actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02 # v4
        if: always()
          name: dashboard-feature-integration-evidence
          path: |
    runs-on: windows-2022
    timeout-minutes: 25
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - uses: actions/setup-node@49933ea5288caeca8642d1e84afbd3f7d6820020 # v4
          node-version: '22'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt
      - run: python -m pytest -q tests/test_dashboard_workspace.py tests/test_dashboard_practice.py tests/test_session_storage.py tests/test_trading_journal.py tests/test_market_replay.py
      - run: python -m dashboard.export_fixtures
      - run: npm install && npm run build
        working-directory: dashboard
```

### verify-independent-chart-levels.yml

Trigger/path configuration:

```yaml
on:
  pull_request:
    paths:
      - 'src/independent_chart_levels.py'
      - 'tests/test_independent_chart_levels.py'
      - '.github/workflows/verify-independent-chart-levels.yml'
```

Job, setup and command excerpts:

```yaml
name: Verify independent chart levels
    runs-on: ubuntu-22.04
    timeout-minutes: 5
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install pytest pyyaml
      - run: python -m pytest -q tests/test_independent_chart_levels.py
```

### verify-live-contracts.yml

Trigger/path configuration:

```yaml
on:
  push:
    branches:
      - feat/live-first-data-contracts
    paths:
      - 'src/live_contracts.py'
      - 'schemas/live_first/**'
      - 'tests/fixtures/live_first/**'
      - 'tests/test_live_contracts.py'
      - '.github/workflows/verify-live-contracts.yml'
  pull_request:
    paths:
      - 'src/live_contracts.py'
      - 'schemas/live_first/**'
      - 'tests/fixtures/live_first/**'
      - 'tests/test_live_contracts.py'
      - '.github/workflows/verify-live-contracts.yml'
  workflow_dispatch:
```

Job, setup and command excerpts:

```yaml
name: Verify Live First data contracts
  pytest:
    runs-on: ubuntu-latest
    timeout-minutes: 15
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright
      - name: Focused Live First contracts
        run: python -m pytest -q tests/test_live_contracts.py
      - name: Full repository regression suite
        run: python -m pytest -q
```

### verify-live-dashboard.yml

Trigger/path configuration:

```yaml
on:
  push:
    branches: [feat/live-first-dashboard]
  pull_request:
    paths: ['dashboard/**', '.github/workflows/verify-live-dashboard.yml']
  workflow_dispatch:
```

Job, setup and command excerpts:

```yaml
name: Verify Live Dashboard
    runs-on: ubuntu-24.04
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - uses: actions/setup-node@49933ea5288caeca8642d1e84afbd3f7d6820020 # v4
          node-version: '22'
      - run: python -m pip install pyyaml
      - run: python -m dashboard.export_fixtures
      - run: npm install --no-audit --no-fund
        working-directory: dashboard
      - run: npm run build
        working-directory: dashboard
      - run: npx playwright install --with-deps chromium
        working-directory: dashboard
      - run: npm test
        working-directory: dashboard
      - uses: actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02 # v4
        if: always()
          name: dashboard-screenshots
          path: dashboard/screenshots/
```

### verify-live-first-analysis.yml

Trigger/path configuration:

```yaml
on:
  push:
    branches: [feat/live-first-analysis-engine]
  pull_request:
    paths:
      - src/live_first_analysis.py
      - tests/test_live_first_analysis.py
      - .github/workflows/verify-live-first-analysis.yml
  workflow_dispatch:
```

Job, setup and command excerpts:

```yaml
name: Verify Live First analysis engine
    runs-on: ubuntu-latest
    timeout-minutes: 30
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: pip install -r requirements.txt -r requirements-live-integration.txt playwright
      - name: Focused synthetic engine verification
        run: |
          LIVE_FIRST_EXAMPLE_DIR=analysis-evidence python -m pytest -q tests/test_live_first_analysis.py --junitxml=analysis-evidence/focused.xml
      - name: Legacy and full regression suite
        if: always()
        run: |
          python -m pytest -q --junitxml=analysis-evidence/regression.xml
      - name: Upload engine-generated snapshots and test reports
        if: always()
        uses: actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02 # v4
          name: live-first-analysis-evidence
          path: analysis-evidence/
```

### verify-live-integration.yml

Trigger/path configuration:

```yaml
on:
  pull_request:
    paths:
      - 'src/live_first_runtime.py'
      - 'src/contextual_runtime.py'
      - 'tests/test_contextual_runtime.py'
      - 'scripts/check_contextual_runtime_browser.py'
      - 'src/live_first_sources.py'
      - 'src/live_first_app.py'
      - 'dashboard/**'
      - 'tests/test_live_first_runtime.py'
      - 'tests/test_a07_combined_runtime.py'
      - '.github/workflows/verify-live-integration.yml'
```

Job, setup and command excerpts:

```yaml
name: Verify Live First integrated application
      - 'scripts/check_contextual_runtime_browser.py'
    runs-on: ubuntu-22.04
    timeout-minutes: 35
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - uses: actions/setup-node@49933ea5288caeca8642d1e84afbd3f7d6820020 # v4
          node-version: '22'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright
      - name: Focused integrated runtime and resource measurements
        run: /usr/bin/time -v python -m pytest -q -s tests/test_live_first_runtime.py tests/test_contextual_runtime.py tests/test_a07_combined_runtime.py --junitxml=integration-tests.xml
      - name: Full regression suite
        run: python -m pytest -q --junitxml=integration-full.xml
      - run: python -m dashboard.export_fixtures
      - run: npm install && npm run build && npx playwright install --with-deps chromium && npm test
        working-directory: dashboard
      - name: Actual local backend and dashboard
        run: |
          python -m playwright install chromium
          python scripts/check_live_integration_browser.py
      - uses: actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02 # v4
        if: always()
          name: live-first-integration-evidence
          path: |
    runs-on: ubuntu-22.04
    timeout-minutes: 15
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - uses: actions/setup-node@49933ea5288caeca8642d1e84afbd3f7d6820020 # v4
          node-version: '22'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright
      - name: Focused contextual runtime and timing
        run: python -m pytest -q -s tests/test_contextual_runtime.py --junitxml=contextual-runtime-tests.xml
      - run: npm install && npm run build
        working-directory: dashboard
      - run: python -m playwright install --with-deps chromium
      - name: Actual contextual loopback backend and browser
        run: python scripts/check_contextual_runtime_browser.py
      - uses: actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02 # v4
        if: always()
          name: contextual-runtime-evidence
          path: |
```

### verify-live-projectx.yml

Trigger/path configuration:

```yaml
on:
  push:
    branches: [feat/live-first-projectx-market-data]
  pull_request:
    branches: [feat/live-first-data-contracts]
    paths:
      - 'src/live_projectx.py'
      - 'tests/test_live_projectx.py'
      - 'scripts/projectx_live_diagnostic.py'
      - 'requirements-live-projectx.txt'
      - '.github/workflows/verify-live-projectx.yml'
  workflow_dispatch:
```

Job, setup and command excerpts:

```yaml
name: Verify Live First ProjectX market data
      - 'scripts/projectx_live_diagnostic.py'
  pytest:
    runs-on: ubuntu-latest
    timeout-minutes: 15
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright
      - name: Mocked market data tests
        run: python -m pytest -q tests/test_live_projectx.py --junitxml=projectx-focused.xml
      - name: Full repository regression
        if: always()
        run: python -m pytest -q --junitxml=projectx-regression.xml
      - uses: actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02 # v4
        if: always()
          name: projectx-test-evidence
          path: projectx-*.xml
```

### verify-market-replay.yml

Trigger/path configuration:

```yaml
on:
  pull_request:
    branches: ['feat/live-first-trading-journal']
  push:
    branches: ['feat/live-first-market-replay']
  workflow_dispatch:
```

Job, setup and command excerpts:

```yaml
name: Verify Live First market replay
    runs-on: ubuntu-22.04
    timeout-minutes: 20
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright
      - name: Replay, journal, storage and shared contracts
        run: python -m pytest -q tests/test_market_replay.py tests/test_trading_journal.py tests/test_session_storage.py tests/test_live_contracts.py
      - name: Synthetic dashboard example
        run: python -m examples.live_first_market_replay
      - name: Full repository regression
        if: always()
        run: python -m pytest -q
    runs-on: windows-2022
    timeout-minutes: 15
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt
      - run: python -m pytest -q tests/test_market_replay.py tests/test_trading_journal.py tests/test_session_storage.py
      - run: python -m examples.live_first_market_replay
    runs-on: ubuntu-22.04
    timeout-minutes: 25
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
          path: journal
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
          ref: bd8106d8f66fdf4e1c55dc86564662b2a88f9bbf
          path: integration
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - name: Overlay replay, journal and recorder
        run: |
          cp journal/src/session_storage.py journal/src/session_storage_v1.sql journal/src/trading_journal.py journal/src/journal_csv.py journal/src/market_replay.py journal/src/blind_practice.py integration/src/
          cp journal/tests/test_session_storage*.py journal/tests/test_trading_journal.py journal/tests/test_market_replay.py integration/tests/
          cp journal/examples/live_first_market_replay.py integration/examples/
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright
        working-directory: integration
      - name: Pinned compatibility
        run: python -m pytest -q tests/test_market_replay.py tests/test_trading_journal.py tests/test_session_storage_integration.py tests/test_live_first_runtime.py
        working-directory: integration
```

### verify-performance-analytics.yml

Trigger/path configuration:

```yaml
on:
  pull_request:
    paths:
      - 'src/performance_analytics.py'
      - 'tests/test_performance_analytics.py'
      - 'examples/live_first_performance_analytics.py'
      - '.github/workflows/verify-performance-analytics.yml'
  workflow_dispatch:
```

Job, setup and command excerpts:

```yaml
name: Verify Live First performance analytics
    runs-on: ubuntu-22.04
    timeout-minutes: 20
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright
      - name: Focused analytics
        run: python -m pytest -q tests/test_performance_analytics.py
      - name: Journal and storage compatibility
        run: python -m pytest -q tests/test_performance_analytics.py tests/test_trading_journal.py tests/test_session_storage.py tests/test_live_contracts.py
      - name: Synthetic example
        run: python -m examples.live_first_performance_analytics
      - name: Full repository regression
        if: always()
        run: python -m pytest -q
    runs-on: windows-2022
    timeout-minutes: 15
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt
      - run: python -m pytest -q tests/test_performance_analytics.py tests/test_trading_journal.py tests/test_session_storage.py
      - run: python -m examples.live_first_performance_analytics
```

### verify-session-storage.yml

Trigger/path configuration:

```yaml
on:
  pull_request:
    paths:
      - 'src/session_storage*'
      - 'tests/test_session_storage*.py'
      - 'src/live_contracts.py'
      - '.github/workflows/verify-session-storage.yml'
  workflow_dispatch:
```

Job, setup and command excerpts:

```yaml
name: Verify Live First session storage
    runs-on: ubuntu-22.04
    timeout-minutes: 20
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright
      - name: Focused storage and contract tests
        run: python -m pytest -q tests/test_session_storage.py tests/test_live_contracts.py
      - name: Full main-based repository regression
        if: always()
        run: python -m pytest -q
    runs-on: windows-2022
    timeout-minutes: 15
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt
      - run: python -m pytest -q tests/test_session_storage.py
    runs-on: ubuntu-22.04
    timeout-minutes: 25
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
          path: storage
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
          ref: bd8106d8f66fdf4e1c55dc86564662b2a88f9bbf
          path: integration
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - name: Overlay only recording files in disposable CI checkout
        run: |
          cp storage/src/session_storage.py storage/src/session_storage_v1.sql integration/src/
          cp storage/tests/test_session_storage*.py integration/tests/
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright
        working-directory: integration
      - name: Pinned application and recorder compatibility
        run: python -m pytest -q tests/test_session_storage_integration.py tests/test_live_first_runtime.py
        working-directory: integration
```

### verify-signed-snr.yml

Trigger/path configuration:

```yaml
on:
  push:
    branches:
      - feat/live-first-signed-snr
    paths:
      - 'src/signed_snr.py'
      - 'tests/test_signed_snr.py'
      - '.github/workflows/verify-signed-snr.yml'
  pull_request:
    paths:
      - 'src/signed_snr.py'
      - 'src/live_contracts.py'
      - 'src/live_first_runtime.py'
      - 'src/live_projectx.py'
      - 'tests/test_signed_snr.py'
      - 'tests/test_snr_remediation.py'
      - '.github/workflows/verify-signed-snr.yml'
  workflow_dispatch:
```

Job, setup and command excerpts:

```yaml
name: Verify signed Live First SNR
  pytest:
    runs-on: ubuntu-latest
    timeout-minutes: 15
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright
      - name: Focused signed SNR
        run: python -m pytest -q tests/test_signed_snr.py
      - name: Focused SNR remediation (session-aligned 4h, same-contract seed)
        run: python -m pytest -q tests/test_snr_remediation.py
      - name: Contract and legacy SNR regressions
        run: python -m pytest -q tests/test_live_contracts.py tests/test_snr.py tests/test_snr_production.py
      - name: Full regression suite
        run: python -m pytest -q
```

### verify-trading-coach.yml

Trigger/path configuration:

```yaml
on:
  pull_request:
    paths:
      - 'src/trading_coach.py'
      - 'src/coach_*.py'
      - 'tests/test_coach_replay.py'
      - 'docs/LIVE_FIRST_TRADING_COACH_HANDOFF.md'
      - 'docs/LIVE_FIRST_TRADING_COACH_TRACEABILITY.md'
      - 'tests/test_trading_coach.py'
      - '.github/workflows/verify-trading-coach.yml'
  workflow_dispatch:
```

Job, setup and command excerpts:

```yaml
name: Verify Live First trading coach
    runs-on: ubuntu-22.04
    timeout-minutes: 40  # two full combined-suite passes (~10 min each) plus install
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright
      - run: python -m pytest -q tests/test_trading_coach.py
      - run: python -m pytest -q tests/test_performance_analytics.py tests/test_trading_journal.py tests/test_session_storage.py tests/test_live_contracts.py
      - run: python -m examples.live_first_trading_coach
      - name: Standalone regression without replay
        run: python -m pytest -q
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
          ref: 6b313660862ed99d1d276ccbcb70cb23a11ddc25
          path: _overlay_replay
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
          ref: 78a1ad63a0a6de3715b66e1d2fcd7e1d3280e2e3
          path: _overlay_analytics
      - name: Overlay verified replay source (CI only)
        shell: bash
        run: |
          cp _overlay_analytics/tests/test_replay_analytics_combined.py tests/test_replay_analytics_combined.py
      - name: Combined focused compatibility
        run: python -m pytest -q tests/test_trading_coach.py tests/test_coach_replay.py tests/test_market_replay.py tests/test_replay_analytics_combined.py tests/test_performance_analytics.py tests/test_trading_journal.py tests/test_session_storage.py tests/test_live_contracts.py
      - name: Full combined repository regression
        run: python -m pytest -q
    runs-on: windows-2022
    timeout-minutes: 15
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt
      - run: python -m pytest -q tests/test_trading_coach.py tests/test_performance_analytics.py tests/test_trading_journal.py tests/test_session_storage.py
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
          ref: 6b313660862ed99d1d276ccbcb70cb23a11ddc25
          path: _overlay_replay
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
          ref: 78a1ad63a0a6de3715b66e1d2fcd7e1d3280e2e3
          path: _overlay_analytics
      - name: Overlay verified replay source (CI only)
        shell: bash
        run: |
          cp _overlay_analytics/tests/test_replay_analytics_combined.py tests/test_replay_analytics_combined.py
      - run: python -m pytest -q tests/test_trading_coach.py tests/test_coach_replay.py tests/test_market_replay.py tests/test_replay_analytics_combined.py tests/test_performance_analytics.py tests/test_trading_journal.py tests/test_session_storage.py
```

### verify-trading-journal.yml

Trigger/path configuration:

```yaml
on:
  pull_request:
    paths:
      - 'src/trading_journal.py'
      - 'src/journal_csv.py'
      - 'tests/test_trading_journal.py'
      - 'examples/live_first_trading_journal.py'
      - '.github/workflows/verify-trading-journal.yml'
  workflow_dispatch:
```

Job, setup and command excerpts:

```yaml
name: Verify Live First trading journal
    runs-on: ubuntu-22.04
    timeout-minutes: 20
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright
      - name: Journal, storage and shared contracts
        run: python -m pytest -q tests/test_trading_journal.py tests/test_session_storage.py tests/test_live_contracts.py
      - name: Synthetic dashboard example
        run: python -m examples.live_first_trading_journal
      - name: Full repository regression
        if: always()
        run: python -m pytest -q
    runs-on: windows-2022
    timeout-minutes: 15
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt
      - run: python -m pytest -q tests/test_trading_journal.py tests/test_session_storage.py
      - run: python -m examples.live_first_trading_journal
    runs-on: ubuntu-22.04
    timeout-minutes: 25
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
          path: journal
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
          persist-credentials: false
          ref: bd8106d8f66fdf4e1c55dc86564662b2a88f9bbf
          path: integration
      - uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065 # v5
          python-version: '3.12'
      - name: Overlay only journal and recorder
        run: |
          cp journal/src/session_storage.py journal/src/session_storage_v1.sql journal/src/trading_journal.py journal/src/journal_csv.py integration/src/
          cp journal/tests/test_session_storage*.py journal/tests/test_trading_journal.py integration/tests/
      - run: python -m pip install -r requirements.txt -r requirements-live-integration.txt playwright
        working-directory: integration
      - name: Pinned compatibility
        run: python -m pytest -q tests/test_trading_journal.py tests/test_session_storage_integration.py tests/test_live_first_runtime.py
        working-directory: integration
```
