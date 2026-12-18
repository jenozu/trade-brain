---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-15
confidence: observed
tags: [mnq, live-first]
---
# Repository and Branch Registry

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


## B06/B07 successor dependency manifest — 2026-12-18

The following exact synthetic QA pins are recorded for coordination only; they are not a main-branch merge or release manifest:

| Dependency | Exact ref/SHA | Role and status |
|---|---|---|
| Trade Alerts producer | `d64969a27bc726b88d56b6c8519c505745484380` | Pinned producer candidate; synthetic only |
| Topstep consumer baseline | `42dc89c9e7eb081ba95ab27ad1b3aa40a00948df` | Consumer/integration baseline; unmerged |
| Topstep B06 implementation | `8d07e14c028c3175448785a69c6ccfcef96327b3` | Incorporated lifecycle/privacy implementation; hosted B06 closure separately evidenced |
| Topstep B06 persisted branch tip | `08cf0847a25caa53b0882ce1c341325112461786` | Documentation/provenance tip on `qa/b06-negative-control-76e13ef` |
| Topstep B07 corrected successor | `28c5d4879d0f04ebd7e5ccfe728627f224202acd` | Draft PR15, focused QA evidence only |
| B07 corrected T09 implementation | `3d402100d702f4d720b80cf7ab570622c02b88e3` | Valid historical-purpose rejection binding |
| Trade Brain PR13 | `0880f05feb8dac2762570e983df46ca8b836dcb9` | Coordination/review pin |
| B07 oracle | `d0ed49af16b4f651b5986b01dddebb6463dfb469` | Original 54-case/130-variant oracle; unchanged |

B06 hosted focused closure is run `50341728243` / job `155295767504` with 68/68 focused and 237/237 full checks, zero failures/skips. Topstep’s incorporated local B06 focused lifecycle/interface rerun is 111/111. The paired candidate remains unfrozen and `combinedCandidate` is null; P05/P08/F04/F09 bindings and the full 54-case execution remain gated. Preserve exact pins, fail-closed behavior, and no live endpoint/permission activation.
