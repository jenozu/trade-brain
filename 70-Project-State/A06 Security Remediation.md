# A06 security remediation — final owner acceptance and coordinator handoff

**A08 reconciliation (2026-12-16):** A06 formally accepted; A07 accepted subsequently at 39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b. Coordinator verified 20-file inventory, 14 unchanged, six workflow changes for dependencies/expanded guard; use latest checklist for current evidence over original handoff. A08 independently rechecked private visibility, workflow 377647661 state disabled_manually and exact PR43 blob 380ef46d626e131233794e4c02a27ac4f20bd6e5. Unsafe original remains in inherited history. Preserve A06-FU01–09, especially FU02/FU05 CI rationalization (proposal only), no administrative changes. All original evidence and residual risks below retained.

Date: 2026-12-16. Status: A06 complete at agent/owner acceptance scope; independent coordinator verification and authorization remain required before A07. No live or release acceptance. Owner explicitly approved all five residual-risk conditions and formal closure.

## Accepted checkpoints and hosted evidence

| Repository | Exact approved checkpoint | Disposition |
|---|---|---|
| [trade-alerts PR42](https://github.com/jenozu/trade-alerts/pull/42) | 72fb28978a290a6a6e00ddf96680ca694eb92473 | Mandatory integration input, draft/unmerged; base 8f9b2210eae8425be099f7934ee8c035093a2cf7 |
| [trade-brain PR2](https://github.com/jenozu/trade-brain/pull/2) | f58f47a301390fd126fff569417c9247ea32a108 | Owner-authorized merge to main; all four files identical to approved head c8316502e43f0530a2b83e57a7bd6b93b6c3eed2 |
| [topstep PR3](https://github.com/jenozu/topstep/pull/3) | 05bb8e4c21dbd95f15041f849e347b095ee74309 | Accepted pinned P04 successor; draft/unmerged; base 1976ca0e516a7fd4f97af50905958abb4e7aebb7 |

14/14 tracked hosted workflows completed successfully, independently queried at the exact heads:

- trade-alerts PR42: [history](https://github.com/jenozu/trade-alerts/actions/runs/49901479575), [security](https://github.com/jenozu/trade-alerts/actions/runs/49901479609), [contracts](https://github.com/jenozu/trade-alerts/actions/runs/49901479758), [Barchart repairs](https://github.com/jenozu/trade-alerts/actions/runs/49901479529), [storage](https://github.com/jenozu/trade-alerts/actions/runs/49901479571), [journal](https://github.com/jenozu/trade-alerts/actions/runs/49901479949), [analytics](https://github.com/jenozu/trade-alerts/actions/runs/49901479640). Focused security 73 passed; broader full suite 988 passed, 1 skipped, 968 warnings; counts overlap. All seven workflow definitions have explicit contents: read, all 14 checkout steps disable persistence, actions pinned to immutable SHA, no provider secrets referenced.
- trade-brain PR2: [history](https://github.com/jenozu/trade-brain/actions/runs/49900875401) successful at approved premerge head. No separate push run at merge SHA because the workflow has no push trigger; merged-file equivalence independently verified.
- topstep PR3: [history](https://github.com/jenozu/topstep/actions/runs/49901292744), [PR drawing CI](https://github.com/jenozu/topstep/actions/runs/49901292770), [push drawing CI](https://github.com/jenozu/topstep/actions/runs/49901280460). 80 Node tests passed; synthetic browser/Python checks passed.
- Isolated artifact audit checkpoints: trade-alerts 3b807ed4bbede4502a3acfabb3cd9766db751ece [audit](https://github.com/jenozu/trade-alerts/actions/runs/49902178017); topstep 2e0f2bf614fc9cfa85668f1bb970fec10ace46e4 [audit](https://github.com/jenozu/topstep/actions/runs/49902182168) and [drawing CI](https://github.com/jenozu/topstep/actions/runs/49902181887). Evidence only; do not merge audit branches.

## Independent evidence and owner confirmations

- All three repositories independently observed private with authenticated connector read/write access. Earlier public observations are historical. Separate Claude/Codex access and repo-level Actions administrative defaults not independently verified.
- GitHub workflow Run trade experiment (ID 377647661) independently reports disabled_manually. Owner confirms VPS subscription cancelled, server gone, all three legacy VPS Actions secrets removed, no repository deploy keys, no account-level SSH keys and no fine-grained/classic PATs. Owner confirmations, not independent account-setting inspections. No replacement VPS credentials needed.
- Telegram bot no longer exists; Barchart subscription cancelled and no stored authentication remains; both retired from active scope. Remove obsolete Telegram secrets if still present and exclusively tied to retired bot (routine cleanup, not independently verified). ProjectX key enabled and subscription active per owner; actual authentication not tested. Retain unchanged and store securely outside Git. No confirmed genuine credential leak and no evidence requiring blanket rotation; no provider account/API test performed.
- Historical redacted scans: trade-alerts 681 commits/62 refs, trade-brain 83/4, topstep 36/5; total 800 reachable commits at scan time. Zero unreviewed candidates. One Topstep generic-key candidate reviewed as a local storage identifier, not a credential. Inaccessible/deleted refs, previously downloaded copies, binary content and scanner blind spots are not covered.
- Artifact audits at time of run: trade-alerts 138 archives, 940 members, 455 text screened, 485 binary not content-reviewed; topstep 47 archives, 47 binary not content-reviewed. Zero credential-pattern hits in screened text and zero failed downloads. Sampled producing workflows synthetic/mocked/local; not proof of every screenshot. A subsequent synthetic Topstep artifact was inventoried, not in prior audit. Two retained legacy workflow logs were screened without unmasked credential-pattern hits; not proof of all historical logs. No raw log, provider data, report or credential values included.

## Findings disposition

| Finding | Disposition at A06 closure |
|---|---|
| SEC-001 Public visibility | Resolved: all private, independently verified. |
| SEC-002 Proprietary strategy previously public | Mitigated: private; prior copies irrecoverable, owner accepts limitation. |
| SEC-003 Infrastructure information | Current main documentation sanitized by approved PR2; historical copies remain; owner accepts. |
| SEC-004 Provider-derived research | Owner-approved synthetic-only A07; licensing/retention review mandatory before applicable historical data use. Preserve evidence. |
| SEC-005 Unverified SSH host keys | Contained: VPS retired, secrets removed per owner, workflow disabled; replacement quarantine mandatory. |
| SEC-006 Ignore rules | Approved tested fixes; PR42/Topstep successor adoption required. |
| SEC-007 Mutable CI actions | Approved tested fixes; preserve pins and apply to additional integration workflows; broader coverage deferred. |
| SEC-008 Artifact exposure | Text investigation passed within scope; binary uncertainty owner-accepted, synthetic-only restriction. |
| SEC-009 Logging/error redaction | Approved tested PR42 changes mandatory. |
| SEC-010 Extension privileged execution | Approved Topstep successor adds safeguards/tests; preserve permissions, no actual chart activation. |
| SEC-011 Historical credential investigation | Completed within scan scope; no confirmed genuine leak; owner accepts limitations and credential disposition. |
| SEC-012 Missing dashboard lockfile | Deferred engineering task, not A07 entry blocker. |
| SEC-013 Unsafe remote collection | Administrative disablement verified, VPS retired, permanent fail-closed file must replace legacy copies. |

## Permanent restrictions and A07 integration contract

All three repositories remain private. Target local Windows application, ProjectX primary market-data provider; no live provider access, credentials modification, external data transfer, actual chart activation, orders, recording or account operations without separate authorization. Telegram, Barchart and VPS automation retired. Preserve inactive code and historical evidence; no history rewrite/deletion. No implementation merges or A07 start authorized by A06. A05 and other gates remain separate; coordinator must independently verify A06 and authorize subsequent work.

A07 must incorporate all applicable changes at exact PR42 head, resolving overlaps while preserving functional SNR/context/runtime/storage safeguards. All 20 changed files are the mandatory review inventory:

- .github/workflows/run-trade-experiment.yml — exact quarantined blob 380ef46d626e131233794e4c02a27ac4f20bd6e5; manual-only, explicit read-only token, fail closed, no SSH, secret references, artifact transfer or push trigger. Main and PR37/38/39/40 all retained identical original unsafe blob d446fba4fc684ec3ef98c4859c86c75828fef435 at verified checkpoints. Never restore it, rename/reintroduce equivalent remote workflow or enable it. Verify file and administrative disabled_manually state before and after publishing any combined checkpoint; keep unsafe inherited workflow from running. 
- scripts/automation/parse_run_request.py, scripts/automation/execute_run_request.py — constrained request IDs, confined new local run paths, no raw subprocess console/notes or unsafe manifest details.
- scripts/archive_experiment.py — conservative sensitive text/CSV screening, reject unsafe inputs/symlink files; do not treat as complete data loss prevention.
- src/production_logging.py, src/projectx_client.py, src/telegram_transport.py — sensitive-field and provider-error redaction, avoid raw exception chains.
- .gitignore — preserve sensitive-file exclusions.
- .github/workflows/a06-history-scan.yml, .github/workflows/a06-security.yml — preserve redacted scanning and security regressions. Scan trigger/job guard may require authorized manual dispatch for non-security branches; do not count skipped/not-triggered jobs as passed.
- .github/workflows/verify-barchart-repairs.yml, .github/workflows/verify-live-contracts.yml, .github/workflows/verify-performance-analytics.yml, .github/workflows/verify-session-storage.yml, .github/workflows/verify-trading-journal.yml — preserve pinned actions, explicit minimal permissions, persist-credentials: false. Audit additional inherited CI definitions before execution; synthetic only, no provider secrets, no privileged triggers or unexpected data upload, explicit minimum token permissions and non-persistent checkout.
- tests/test_archive_experiment.py, tests/test_automation_commands.py, tests/test_production_operations.py, tests/test_projectx_client.py, docs/A06_SECURITY.md — preserve substantive tests and security contract, run on combined exact SHA.

Re-run focused security, full combined regression, pinned storage compatibility, and browser checks on combined checkpoint. Verify no secret/raw data artifacts, no restored remote capability, no weakened stale-data/atomic publication safeguards. Record exact ancestry, CI and limitations. Topstep PR3 is separately accepted successor, not merged into P04 or trade-alerts. Preserve P03/P04 and B06/B07 gates; no actual chart activation. A06 does not claim Windows, desktop, live or release readiness.

## Deferred engineering backlog (owner approved, not A07 entry blockers unless stated)

- [ ] A06-FU01 Reproducible dashboard dependencies: track package-lock.json, migrate npm install to npm ci where applicable; review dependency audit and validate Windows/CI. Before release reproducibility acceptance.
- [ ] A06-FU02 Broader CI hardening: review/pin actions on remaining integration-only workflows and explicit least privilege/non-persistence; preserve mandatory PR42 controls during A07; check all workflows before executing them.
- [ ] A06-FU03 Historical binary artifact/screenshot privacy review and retention; keep evidence private, no deletion without approval. Owner accepts current bounded audit.
- [ ] A06-FU04 Historical provider-data licensing and retention/necessity review before any applicable historical-data use; synthetic-only until rights/authorization established.
- [ ] A06-FU05 Retired legacy Telegram/Barchart/VPS source and obsolete secret cleanup: no reactivation; review dependency impact and remove only separately authorized obsolete functionality/credentials. Preserve evidence.
- [ ] A06-FU06 Repository administrative Actions defaults, unnecessary PR approval permission, artifact retention and billing limits: owner review; no account-setting changes by this agent.
- [ ] A06-FU07 Verify Claude/Codex private access before assigning work in those environments; connector access verified here, no assumption about other tools.
- [ ] A06-FU08 Secure Windows local ProjectX credential storage and separately authorized read-only authentication test; no key modification, no live access during A07. Gate before live/provider-dependent acceptance.
- [ ] A06-FU09 Optional wider historical investigation only on new evidence or release review; inaccessible history, screenshots and copies cannot be certified absent. No history rewrite absent new explicit authorization.

Owner approved residual risks: historical exposure and binary-review limits with private visibility retained; synthetic-only A07 and deferred licensing review; deferred nonblocking dependencies/CI/legacy cleanup; unchanged ProjectX with separate live authorization; formal A06 closure and handoff. Coordinator independently verifies exact pins and this evidence, then decides when to activate A07. No additional branch merges, history changes, credential changes or live access performed at closure.
