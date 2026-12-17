---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first]
---
# Repository and Branch Registry

**Current A07 baseline (2026-12-16):** [Trade Alerts draft PR43](https://github.com/jenozu/trade-alerts/pull/43), `integration/live-first-mvp1-combined` @ `39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b`. Accepted synthetic/mock foundation, not merged, not live/Windows release acceptance. All 15 applicable hosted workflows passed; see [[Master Completion Checklist]] for exact evidence. New MVP1 application work starts at this SHA unless the coordinator accepts a successor. Do not branch from old main or isolated component heads.

### Current repository refs (independently queried)
| Repository | Default branch / exact SHA | Visibility |
|---|---|---|
| trade-brain | main / 941ec71b6673be7ea897844d77e8ddc6a7c0ea4d | private |
| trade-alerts | main / 8f9b2210eae8425be099f7934ee8c035093a2cf7 | private |
| topstep | claude/topstepx-auto-levels-917jaj / 556d75c3a20916a72b3e6db57f70d53eaed93dd8 | private |

All three connector permissions include pull/push; no inference about local Claude Code authorization. Older public observations superseded. All PRs in next tables independently observed open/draft/unmerged; base SHAs are observed PR metadata.

| Trade Alerts PR | Head branch and exact SHA | Base branch / SHA | Disposition |
|---|---|---|---|
| 37 | integration/live-first-core-mvp / 6c89036d588ed687855ccd410a5e486c4ebafdb4 | main / 8f9b2210eae8425be099f7934ee8c035093a2cf7 | ancestor of 43, 28 ahead / 0 behind |
| 38 | feat/independent-chart-levels / 12f9a183d0bd6485d4fa9e69c7acc7e9343a533d | integration/live-first-core-mvp / 6c89036d588ed687855ccd410a5e486c4ebafdb4 | ancestor, 24/0 |
| 39 | feat/core-mvp-snr-remediation / 0afd8abf5f3821d9bc30188ded3216f6a2590318 | integration/live-first-core-mvp / 6c89036d588ed687855ccd410a5e486c4ebafdb4 | ancestor, 23/0; A05 policy |
| 40 | feat/core-mvp-contextual-runtime / 9e12f920178d48b329b2da3c0483513862dca47d | feat/independent-chart-levels / 12f9a183d0bd6485d4fa9e69c7acc7e9343a533d | ancestor, 15/0 |
| 41 | feat/setup-status-labels / f1a8fccce9985908c8d453e50b88995d85885043 | main / 8f9b2210eae8425be099f7934ee8c035093a2cf7 | divergent, 97 ahead / 2 behind; C04 only, review unique changes |
| 42 | security/a06-repository-hardening / 72fb28978a290a6a6e00ddf96680ca694eb92473 | main / 8f9b2210eae8425be099f7934ee8c035093a2cf7 | ancestor, 94/0; mandatory safeguards |
| 43 | integration/live-first-mvp1-combined / 39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b | main / 8f9b2210eae8425be099f7934ee8c035093a2cf7 | accepted A07, canonical MVP1 baseline |

GitHub comparisons against PR43 confirm PR24,25,26,27,28,32,34,36 are also ancestors (zero behind); recommend retaining as historical dependencies rather than merging independently. PR33 diverges by one commit (92 ahead/1 behind); coach-only work deferred, no equivalence claim. PR35 diverges (97/29); audit evidence remains authoritative for independent re-verification, not an integration candidate. PR10–13,20–21 are open draft historical backtest research/queue work, deferred; no closure or ancestry-equivalence assertion. Accepted component ancestry does not establish line-by-line identity after conflict reconciliation; preserve source pins and coordinator approval before any disposition. PR41 remains a future implementation candidate, not a PR43 dependency. Reverse compare identifies its three unique files: `.github/workflows/verify-setup-status-labels.yml`, `src/setup_status_labels.py`, `tests/test_setup_status_labels.py`. PR33's unique commit changes only `docs/LIVE_FIRST_TRADING_COACH_HANDOFF.md` and `docs/LIVE_FIRST_TRADING_COACH_TRACEABILITY.md`; do not merge them simply to synchronize deferred documentation. Topstep PR2 is 17 commits ahead/zero behind PR1; PR3 is 4 ahead/zero behind PR2, independently compared. The older `fix/premarket-fresh-snapshot` checkpoint 88e037c88c6c52309a2b8971421ca8ec322815e8 is an ancestor of PR43 (218 ahead/zero behind); inspect inherited behavior rather than remerge.

| Topstep PR | Head branch / SHA | Base branch / SHA | Scope |
|---|---|---|---|
| 1 | feat/live-first-topstepx-drawings / f5f2e574d7363b8662174d388388f910038c81ca | claude/topstepx-auto-levels-917jaj / 556d75c3a20916a72b3e6db57f70d53eaed93dd8 | B04 scoped desktop accepted |
| 2 | feat/live-first-p04-contextual-sync / 1976ca0e516a7fd4f97af50905958abb4e7aebb7 | feat/live-first-topstepx-drawings / f5f2e574d7363b8662174d388388f910038c81ca | B05 offline accepted |
| 3 | security/a06-extension-hardening / 05bb8e4c21dbd95f15041f849e347b095ee74309 | feat/live-first-p04-contextual-sync / 1976ca0e516a7fd4f97af50905958abb4e7aebb7 | required security-hardened successor for B06/B07 |

| Trade Brain PR | Head branch / SHA | Recorded base SHA (main) | Scope |
|---|---|---|---|
| 3 | docs/b08-windows-acceptance-prep / 47f1f558bbca379e64410be3bcb7d6250726d0d8 | 34de500d11d002274f74cd1865070cd732a584e9 | accepted preparation only |
| 4 | docs/b02-cme-mnq-calendar-verification / 96b2757ff7a977439ec4c6b1588b06bd8767b4f8 | 2e45480b60ca63df5ca7a8fdf6d37f0e99c80839 | accepted evidence only |
| 5 | docs/c01-strategy-owner-decisions / 72f2e81de6cbd565d84e5f54246bfa6686cb926b | bb77ad10d16ece7107ac7f5356721c3f57aed813 | working register; not accepted |
| 6 | docs/b06-p04c-integration-preparation / 3e373e85d9869bc6c032e121ae9c5cabdd8619d7 | bb77ad10d16ece7107ac7f5356721c3f57aed813 | preparation draft; not acceptance |
| 7 | docs/c03-runtime-performance-preparation / f23125fd2d7a22583023b96310dab9ea3e1ea008 | 45618c96c3e4fb779ac1d638e81ccfd74bbe8362 | preparation draft; not acceptance |

Trade Brain PR2 security documentation merged at f58f47a301390fd126fff569417c9247ea32a108 per accepted record. A08 owns only existing project-state files and distinct new handoff/spec notes; PR3–7 each touch a separate file and are not copied or merged. Recommend coordinator review/accept A08, then reconcile documentation drafts individually against latest main and merge only with approval. No implementation branch closure, deletion or merge authorized.

## Historical record — superseded where inconsistent (preserved)

The material below records earlier observations or assignments. Do not use it to select the current baseline, task status or operating instructions; the current section and [[Master Completion Checklist]] control.

Observed via GitHub metadata on 2026-12-15; head SHAs, not merge commit SHAs. Recheck before branching. All five repositories accessible; only Trade Brain may be changed by this assignment.

| Repository | Default ref and observed head | Role |
|---|---|---|
| [trade-brain](https://github.com/jenozu/trade-brain) | main @ 5144e84397756e56b7293ab0cb454ef09edaf6df | Knowledge, requirements, decisions |
| [trade-alerts](https://github.com/jenozu/trade-alerts) | main @ 8f9b2210eae8425be099f7934ee8c035093a2cf7 | Python engine, dashboard, review |
| [topstep](https://github.com/jenozu/topstep) | claude/topstepx-auto-levels-917jaj @ 556d75c3a20916a72b3e6db57f70d53eaed93dd8 | Drawing-only extension |
| [trading](https://github.com/jenozu/trading) | main @ a660e24198c2fd5a2783b40f5d5af66cb31732fa | Historical companion playbook |
| [nq](https://github.com/jenozu/nq) | main @ bd2bc715888c836ec9120018ab41c2b2e02e7208 | Historical synthetic research UI |

## Trade Alerts PRs
| PR | Component | Branch | Exact head | GitHub state |
|---|---|---|---|---|
| [#22](https://github.com/jenozu/trade-alerts/pull/22) | Specification | `docs/live-first-v1.3-mnq` | `98b86e77164b22817eee91fe1a4fcb344ad21755` | Merged into main |
| [#23](https://github.com/jenozu/trade-alerts/pull/23) | Contracts | `feat/live-first-data-contracts` | `48aea20f1919e4f5edbb9e4dcf7b30a4612f323f` | Merged into main |
| [#24](https://github.com/jenozu/trade-alerts/pull/24) | Signed SNR | `feat/live-first-signed-snr` | `d28d295b45630895d5b3ca3b5281794b0b343ae7` | Open draft |
| [#25](https://github.com/jenozu/trade-alerts/pull/25) | Dashboard | `feat/live-first-dashboard` | `aa70f8c01763288714bfd725ed7f9b7067993802` | Open draft |
| [#26](https://github.com/jenozu/trade-alerts/pull/26) | Analysis | `feat/live-first-analysis-engine` | `93843abc289332f9459093339adc43f315510aeb` | Open draft |
| [#27](https://github.com/jenozu/trade-alerts/pull/27) | ProjectX | `feat/live-first-projectx-market-data` | `e71ea49936058ebac80717f9f066ad11c04b0201` | Open draft |
| [#28](https://github.com/jenozu/trade-alerts/pull/28) | Local app | `feat/live-first-application-integration` | `bd8106d8f66fdf4e1c55dc86564662b2a88f9bbf` | Open draft |
| [#29](https://github.com/jenozu/trade-alerts/pull/29) | Storage | `feat/live-first-session-storage` | `a073e8f6129ad65a2b887cbe2e44db41feb98882` | Merged into main |
| [#30](https://github.com/jenozu/trade-alerts/pull/30) | Journal | `feat/live-first-trading-journal` | `9320da5d41639ceb98bbce4803a180807ad1cb1e` | Merged into main |
| [#31](https://github.com/jenozu/trade-alerts/pull/31) | Analytics | `feat/live-first-performance-analytics` | `f0f5ecc354d04d4d59630df9393bb1571cdf05ff` | Merged into main |
| [#32](https://github.com/jenozu/trade-alerts/pull/32) | Replay | `feat/live-first-market-replay` | `6b313660862ed99d1d276ccbcb70cb23a11ddc25` | Open draft |
| [#33](https://github.com/jenozu/trade-alerts/pull/33) | Coach | `feat/live-first-trading-coach` | `01ff66e871d48acf9465d58d3010bcc540004bb1` | Open draft |
| [#34](https://github.com/jenozu/trade-alerts/pull/34) | Dashboard features | `feat/live-first-dashboard-features` | `027108f2ab62acfc59a7cb6c97bf6b51968882ec` | Open draft |
| [#35](https://github.com/jenozu/trade-alerts/pull/35) | Audit | `audit/live-first-v1.3` | `3f31489a64632961821602c8b4c231096d5f0b1c` | Open draft |
| [#36](https://github.com/jenozu/trade-alerts/pull/36) | Windows fixes | `fix/live-first-windows-market-data-integration` | `1d59df3f5635d091669bb97f4d2d6b0c996bf195` | Open draft |
| [#37](https://github.com/jenozu/trade-alerts/pull/37) | Core MVP | `integration/live-first-core-mvp` | `6c89036d588ed687855ccd410a5e486c4ebafdb4` | Open draft |
| [#38](https://github.com/jenozu/trade-alerts/pull/38) | Contextual levels | `feat/independent-chart-levels` | `12f9a183d0bd6485d4fa9e69c7acc7e9343a533d` | Open draft |

PR38 targets PR37 branch; PR36 targets PR28; other listed PRs target main. PR37 combines PR34 and PR36, not a main merge. Topstep [draft #1](https://github.com/jenozu/topstep/pull/1) feat/live-first-topstepx-drawings @ 1aaac118822fe7d3e6151ded37d6d89966fdc868 targets its original default branch. See [[TopstepX Integration Status]].

No distinct signed-SNR remediation branch visible in the branch search on 2026-12-15 (search paginated; absence is not proof of nonexistence). Runtime inspected at PR38 still uses UTC full buckets. Obtain published fix SHA from assigned agent before treating remediation as implemented. Historical local-only Windows integration and owner reports are not remote branches.

Verification evidence: [[Current System State]], [[SNR Verification Findings]], [[Windows Local Acceptance]]. Default branch status and candidate status must never be conflated.
