---
type: project-state
status: active
created: 2026-12-16
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first, mvp, roadmap]
---
# Master Completion Checklist

**Start here for every new trading development conversation.** Owner direction 2026-12-16: finish the whole trading assistant in dependency order, not against a market-open deadline. Preserve all three milestones in [[MVP Release Milestones]]. This is the operational checklist, not a claim of release readiness. NO-GO for live trading reliance until applicable gates pass. Manual execution only. Practice/synthetic validation first. No unauthorized actual market-data recording, order/account operations, transport or sharing.

## How to use this checklist

- One accountable agent per workstream. Owner naming instruction 2026-12-16: every new assignment chat title must start with the checklist task ID and include the P-phase where applicable (e.g. A02 - SNR Remediation, A04 - Contextual Runtime, B04 / P03 - Drawing Management, B05 / P04 - Automatic Chart Synchronization, B07 / P05 - Integrated Safety Verification). Preserve IDs in follow-up prompts and rename existing conversations manually if necessary. Earlier labels below are retained for continuity.
- Each new assignment includes its task IDs, exact baseline, branch, dependencies, authorized scope, acceptance criteria and prohibition on unapproved merge. Read only relevant notes, not the entire vault.
- Before marking a task complete: attach date, repo, PR, exact SHA, evidence class, tests/CI and owner acceptance if required. A green synthetic workflow is not live acceptance. Partial work stays unchecked. Update this checklist in Trade Brain through the coordinator; avoid competing edits.
- At handoff, commit/push isolated work, document limitations and next action, use a concise local handoff without secrets/provider data, then start a fresh context if needed. Preserve unrelated local changes. No arbitrary new agents or scope expansion.
- Older draft PRs already contained in the integration branch are historical dependencies, not independent merge candidates. Confirm ancestry before closing them. Do not automatically merge all open PRs.
- Sources: [[Repository and Branch Registry]], [[Current System State]], [[Strategy Owner Decisions]], [[Known Issues]], [[Live First Development Roadmap]], [[Windows Local Acceptance]], [[TopstepX Integration Status]], [independent audit PR35](https://github.com/jenozu/trade-alerts/pull/35).

## Verified checkpoint — 2026-12-16

| Workstream | Exact head and evidence | Disposition |
|---|---|---|
| trade-alerts PR37 | 6c89036d588ed687855ccd410a5e486c4ebafdb4; 11/11 hosted workflows green | Shared core integration base; not merged to main |
| PR38 | 12f9a183d0bd6485d4fa9e69c7acc7e9343a533d; 5/5 green | Independent contextual calculator + display; parent of PR40 |
| PR39 | e03ef67a2d34afa7f9d64b7e3612c3b6afe8f62a; 5/5 green including pinned storage compatibility [49673265979](https://github.com/jenozu/trade-alerts/actions/runs/49673265979) | SNR numerical acceptance for six reference samples; integration review and seed policy outstanding |
| PR40 | 6fc04504f0270ca822b7202eb170dcfe790e9d69; 3/4 green | [49651660575](https://github.com/jenozu/trade-alerts/actions/runs/49651660575) integrated job fails KeyError contextual_processing_ms in test_runtime_session; correct before combining |
| PR41 | 8e6e6ad4252f7d1f31de9ecab1e4f4e0c0dd91f9; no hosted runs found | Read-only label helper, unwired, READY safety corrections required; MVP2 |
| topstep PR1 | f5f2e574d7363b8662174d388388f910038c81ca; [49725785109](https://github.com/jenozu/topstep/actions/runs/49725785109) green | P03 Chrome registry argument correction; desktop retest not evidenced |
| P04/P05 | No published P04 branch or PR in topstep; P05 not published | Offline P04 assignment ready; no inference about unpushed work |
| Standalone browser SNR | Owner screenshot 2026-12-16 showed six completed REST readings; preview not yet tracked/accepted in GitHub | Optional companion; distinct from verified Python engine; no claim of parity or streaming |
| Documentation | Main 2b38206762dda15c40eab47ca78464c507cd6fe7 before this checklist | MVP1/2/3 established |

All three repositories were independently observed public on 2026-12-16. Do not include private local paths, credentials, account details, actual market data, or sensitive personal information in this public vault. PR39 local full suite 1,144 passing at earlier da73af6 was agent-reported, not the final combined result. At that ref, six TradingView samples passed revised criteria, same-input mathematics verified; 169/253 stale polls with full analysis running (median cycle 11.3s). Do not reopen tiny numerical discrepancies without new evidence. No broad parity or production acceptance claim.

## Coordinator reconciliation — 2026-12-16 (hosted evidence only)

Original checkpoint: 205cae2ecf6d3cc2e122805e4e1a9fe4586df1f1. The preceding table is preserved as the initial checkpoint. Subsequent independently queried branch/PR/Actions evidence:

| Workstream | Latest observed exact head and hosted evidence | Disposition |
|---|---|---|
| PR37 / PR38 / PR39 | Heads unchanged; independently confirmed 11/11, 5/5 and 5/5 pull_request workflows successful respectively | A02/A03 remain checked at their original evidence scope; A05 outstanding |
| PR40 | d2af4577b5e7951d36ff9eaea92660794d371f0c; [integrated application](https://github.com/jenozu/trade-alerts/actions/runs/49841038443), [contextual publication](https://github.com/jenozu/trade-alerts/actions/runs/49841038618), [dashboard](https://github.com/jenozu/trade-alerts/actions/runs/49841038138) green; [dashboard feature integration](https://github.com/jenozu/trade-alerts/actions/runs/49841038518) failed | Historical superseded failure (A04 closure below). Linux full Python 1138 passed and browser fixture 14 passed; real backend browser fails at scripts/check_dashboard_workspace_browser.py:139 because .banner matches mode and UPDATING. PR39 already contains a targeted selector correction preserving the backend assertion; port/review narrowly on PR40, rerun all workflows. |
| PR41 | f1a8fccce9985908c8d453e50b88995d85885043; [setup label CI](https://github.com/jenozu/trade-alerts/actions/runs/49840048169) green | PR description reports fail-closed fixes; C04 remains deferred pending independent review and accepted integration baseline. |
| Topstep PR1 | f5f2e574d7363b8662174d388388f910038c81ca; [P03 CI](https://github.com/jenozu/topstep/actions/runs/49725785109) green | B04 desktop acceptance still not evidenced. |
| Topstep PR2 | 1976ca0e516a7fd4f97af50905958abb4e7aebb7; [push CI](https://github.com/jenozu/topstep/actions/runs/49845010547) and [PR CI](https://github.com/jenozu/topstep/actions/runs/49845057953) green | Existing B05 offline candidate, no duplicate assignment. Review exact code/contract and reconcile against accepted upstream/P03; B06 blocked, P05 not activated. |

Ancestry confirmed by GitHub comparisons: PR38 descends from PR37, PR40 descends from PR38, PR39 descends independently from PR37; PR39 and PR40 diverge at PR37. Topstep PR2 descends from exact P03 PR1 head; its changed-file list leaves P03 extension code unchanged. Shared runtime seam requires A07 reconciliation. All three repositories independently observed public; A06 remains open. No merge, release, transport or actual chart authorization.

P04 handoff identifies missing original absolute server lease deadline in inspected producer API. B06 requires producer-defined original deadline, receipt/currentness, ordering/revision and trustworthy publication provenance, not an import-time renewal or a digest treated as authentication. Assess this contract gap in A07; implementation/transport scope requires coordinator review and owner authorization where applicable. No task closed in this reconciliation; hosted CI is not desktop/live acceptance. No private reference data or secrets included.

## Phase A — Finish active work and protect the project

- [x] A01 — Establish Trade Brain, original strategy/SNR sources, three MVP milestones, exact checkpoint registry.
- [x] A02 — PR39 SNR remediation hosted CI green, including pinned recorder correction; six-sample numerical criteria accepted.
- [x] A03 — PR38 independent level module and dashboard synthetic tests green.
- [x] A04 — **CORE - Contextual Runtime**: complete 2026-12-16; trade-alerts PR40 @ 9e12f920178d48b329b2da3c0483513862dca47d. Coordinator independently confirmed all four hosted workflows green: [contextual publication](https://github.com/jenozu/trade-alerts/actions/runs/49846745060), [dashboard](https://github.com/jenozu/trade-alerts/actions/runs/49846745005), [dashboard feature integration](https://github.com/jenozu/trade-alerts/actions/runs/49846745177), [integrated application](https://github.com/jenozu/trade-alerts/actions/runs/49846745099). Hosted synthetic evidence: 1138 full Python, 108 focused cross-component, 14 browser fixture, 8 contextual runtime tests passed; real backend/restart and contextual loopback passed. Verified only scripts/check_dashboard_workspace_browser.py changed from d2af4577, with specific mode selector, count and original assertion preserved. No runtime safeguard changes in correction. Draft, no merge or live acceptance; A07 combined verification outstanding.
- [ ] A05 — **CORE - SNR Remediation** / owner: review final PR39 scope and historical compatibility; independently validate Thanksgiving closures before approval; explicitly decide bounded 59-minute historical omissions policy (not proof of no trades, never applies to live strategy candles). Document conservative fallback and numerical implications. No gap/closure approval implied.
- [ ] A06 — **DOCS - Trade Brain** / owner: make a deliberate repository visibility decision, review public history for sensitive material/credential leakage without exposing secrets, rotate keys if exposure suspected; make private if owner chooses and confirms connector access. No visibility change is authorized by this checklist.
- [ ] A07 — **CORE - Combined Integration**: reconcile clean local environment and unrelated dirty checkout; use isolated worktree, verify ancestry of PR37/38/40/39, pin heads, preserve both SNR and contextual changes. Run full combined CI, focused tests, browser checks; review storage compatibility and correct all conflicts. No direct main merge without authorization.
- [ ] A08 — Update exact registry, current state and handoff after A04/A05/A07. Mark old PRs superseded only after ancestry/merge verification and coordinator approval.

## Phase B — MVP1 Premarket Trading Assistant

- [ ] B01 — **MVP1 - Premarket Assistant** (Claude): assess current dashboard and implement only missing timestamped analysis/explicit refresh path on approved A07 combined checkpoint. Historical report remains visibly as-of; never renew live lease or allow old report to drive active export/action/plotting.
- [ ] B02 — Independent SNR and contextual publication during warmup/analysis. Fresh current context must not wait on full strategy. Validate exact MNQ identity, completed/provisional separation, session boundaries, data coverage, stale/expiry, rollover, no fabricated data, atomic publication.
- [ ] B03 — Premarket scenario report: supported HTF/intraday context, SNR and eight session levels; only existing validated significant structure/liquidity, confirmation and invalidation; unapproved strategy cases withheld. Manual fallback markup if automatic plotting unavailable; not full MVP1 acceptance.
- [ ] B04 — **P03 - Drawing Management**: update installed extension to exact verified P03 fix, verify practice scope explicitly, rerun read-only Inspect, establish original ID digest; complete full owner desktop procedure (11 test lines, idempotent refresh, update, category removal/return, clear, reload/restore, expired lease, no user drawing loss, no extension network requests). Stop on any unexpected output; no storage reset. Record exact SHA and sanitized evidence. [Procedure](https://github.com/jenozu/topstep/blob/f5f2e574d7363b8662174d388388f910038c81ca/docs/manual-tests/P03_DRAWINGS.md).
- [x] B05 — **B05 / P04 - Automatic Chart Synchronization**: isolated offline implementation accepted 2026-12-16 at [Topstep PR2](https://github.com/jenozu/topstep/pull/2) @ 1976ca0e516a7fd4f97af50905958abb4e7aebb7. [Hosted PR CI](https://github.com/jenozu/topstep/actions/runs/49845057953) independently verified successful; [push CI](https://github.com/jenozu/topstep/actions/runs/49845010547) previously verified. Agent final review against accepted PR40 reported no further offline corrections required; 78 Node, 15 Python and four mock browser checks reported in PR. Provisional adapter and mock controller only, no real chart activation or transport. B06 still requires accepted combined producer contract, original absolute lease and trustworthy provenance, P03 desktop acceptance, approved transport and explicit authorization. No merge or P05 activation.
- [ ] B06 — P04-C: owner reviews minimum local transport and exact authorization scope; approved explicit import/refresh or other separately authorized transport, no unapproved network permissions or unattended actual chart mutation. Verify producer/consumer schema/version compatibility including 4h contract changes. Complete authorized practice chart application-to-extension acceptance.
- [ ] B07 — **P05 - Integrated Safety Verification**: fail-closed drawing lifecycle, stale/disconnect/rollover/restart, partial mutation/recovery, original ID-set and ownership checks, expiry, permission/network boundaries; no new active plots from historical analysis. Complete applicable MVP1 gates before live use.
- [ ] B08 — **CORE - Windows Acceptance** (Claude + owner): exact combined checkpoint, clean dependencies, launch/stop scripts, read-only ProjectX sim, no persistence; repeat all six SNR checks with current cutoff, contextual windows and report refresh. Reconnect/gap repair and rollover; measure cold startup, warm refresh and plotting separately, p50/p95 and failures. Owner goal warm analysis + plot ~30s; other engineering targets in milestone note are proposed. Resolve stale current-context issue, not by extending leases.
- [ ] B09 — Independent review of MVP1-specific audit findings, release limitations and manual-vs-automatic acceptance. Record owner approval, verified refs, release/rollback instructions; merge only with explicit authorization. No continuous trade confirmation claimed.
- [ ] B10 — Optional **MVP1 - Standalone SNR Utility**: recover the actual extension source, version it separately, synthetic + same-cutoff browser/Python verification (incl. 4h seed differences), approved calendar/contract expiry, safe credential handling, incremental completed-candle refresh and rate limits; optional streaming belongs to a separately approved path. Preview success does not certify live parity. Not a dependency for the main application.

## Phase C — MVP2 Live Trading Assistant and execution discipline

- [ ] C01 — **MVP2 - Strategy Owner Decisions**: resolve applicable D01–D29 from the audit and [[Strategy Owner Decisions]] in small batches. Preserve original signed thresholds and manual 09:30–10:30 ET entry window unless owner explicitly changes them. Record no-man's-land/PD, HTF hierarchy, valid significance, sweep/displacement/MSS, FVG/OB/retest, distinct micro-BOS, stops/zero-to-four structural targets, invalidation and expiry; do not invent rules.
- [ ] C02 — **MVP2 - Strategy Validation**: fix audit planner/provenance/state findings, including F002–004, F008–011 and related decisions. Golden candle-derived positive/negative reversal and continuation paths, no early entries, no forced targets, no lookahead, deterministic scenario identity. Use validated structure and strategy rules; no promise of profitability.
- [ ] C03 — **MVP2 - Runtime Performance**: profile full warm 11.3s cycle, incremental/cached completed data, independent publication and responsive ingest; sustain freshness through market open, reconnection and realistic history length. Preserve leases, cancellation/order, correction provenance and no stale actionable UI. Measure p50/p95 and availability. Avoid full rewrite if smaller fix works.
- [ ] C04 — **MVP2 - Setup Status and Execution Discipline**: PR41 correct unknown family/direction, missing/unverified freshness and scenario identity; READY only valid current ENTRY_VALID. No default-ready or bypass. Add tests and hosted CI, then integrate on accepted MVP1+strategy baseline. HOLD_OFF/READY/STAND_DOWN/STALE (or existing approved equivalent); explain next condition, show confirmation progress and invalidation, avoid prescriptive unauthorized trade execution.
- [ ] C05 — Continuous strategy/SNR and completed vs developing updates. Correct multi-timeframe alignment, no duplicate events, approved data feed/stream ownership, stale/expiry and contract changes. If optional browser streaming, ensure no concurrent session interference.
- [ ] C06 — Notifications and live monitoring: explicit opt-in, deduplication, cooldown, correct timing, cancellation on invalidation, no stale alerts, no automatic orders, no unapproved external data transfer.
- [ ] C07 — Practice/shadow testing and independent audit: positive and negative scenarios, missed/late/repeated data, sustained latency and recovery, no false READY; owner sets acceptance thresholds and reviews discipline evidence. Reverify remaining MVP2 findings and obtain explicit release/merge approval.

## Phase D — MVP3 Trading Intelligence Platform

- [ ] D01 — **MVP3 - Recording and Replay**: verify existing PR29 recording and PR32 replay in combined build; storage immutable canonical provenance, restart recovery, replay no-lookahead and blind/review isolation, old UTC4h compatibility. Keep actual provider recording disabled unless explicit retention rights verified; synthetic/manual evidence path remains available.
- [ ] D02 — **MVP3 - Trading Journal**: verify PR30 FIFO matching, exact instrument/quantity/tick values, realized gross/net, unknown fees, partials, actual-vs-practice separation; validate real export format only with authorized sanitized sample, no account API access beyond approved scope.
- [ ] D03 — **MVP3 - Performance Analytics**: verify PR31 metrics, confidence/limitations, costs and unknown fields; group by setup/context/discipline without implying causality or calibrated win probability. Replay/practice distinct from actual.
- [ ] D04 — **MVP3 - Trading Coach**: verify PR33 and original coach/session review spec; evidence-grounded review of premature entry, invalidation, risk/plan deviations; no invented trades, no automatic actions, no unapproved LLM data sharing. Review features integrated in PR34/37 are candidates, not accepted releases.
- [ ] D05 — Integrated review workflow: synthetic practice -> replay -> journal -> analytics -> coach, safe import/export, storage/recovery and privacy. Cover outstanding F013–017 and F024, other audit findings as relevant.
- [ ] D06 — **FINAL - Independent System Audit**: reverify all 24 original audit findings at exact integrated release ref; track resolved/deferred/blocked with evidence; unresolved safety blocker prevents release. Verify dependencies, reproducible installation, backups/rollback, no secrets/data leakage, complete CI and Windows/practice checks. Confirm remaining owner decisions and limitations.
- [ ] D07 — **FINAL - Release and Handoff**: explicit owner acceptance of all applicable milestones, merge approved branches in dependency order, release tags/notes and verified clean startup, update Trade Brain, archive superseded PRs without losing history, maintain calendar/rollover update procedure. No automatic order execution. Software acceptance does not prove trading profitability or justify risking funds.

## Immediate next actions (in parallel)

1. A04 complete at 9e12f920178d48b329b2da3c0483513862dca47d; preserve branch for A07. No additional runtime agent or merge.
2. Complete B04 on owner desktop when available; rerun with corrected P03 build. Do not repeat the old invalid registry path.
3. B05 offline implementation accepted at 1976ca0e; preserve draft Topstep PR2. No duplicate implementation, installation or activation. B06/P05 remain gated.
4. Review A05 and A06 with owner. Prepare A07 combined application assignment after A04/A05. Claude can assess B01 read-only before A07; avoid competing runtime edits.
5. Keep PR41 isolated until C04; small safety correction may be prepared offline, but do not distract from the core dependencies.
6. Continue C and D after the previous acceptance gates, reusing existing implementation. Do not equate feature count with readiness.

Every task closure updates this file and the relevant detailed evidence note. This checklist supersedes older sequencing instructions where they conflict; the original requirements, owner-approved rules and audit criteria remain authoritative.
