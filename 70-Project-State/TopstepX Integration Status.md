---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first]
---
# TopstepX Integration Status

**Current A07 baseline (2026-12-16):** [Trade Alerts draft PR43](https://github.com/jenozu/trade-alerts/pull/43), `integration/live-first-mvp1-combined` @ `39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b`. Accepted synthetic/mock foundation, not merged, not live/Windows release acceptance. All 15 applicable hosted workflows passed; see [[Master Completion Checklist]] for exact evidence. New MVP1 application work starts at this SHA unless the coordinator accepts a successor. Do not branch from old main or isolated component heads.

B04 and B05 accepted separately, current exact refs remain as recorded below; B06 preparation [PR6](https://github.com/jenozu/trade-brain/pull/6) at 3e373e85d9869bc6c032e121ae9c5cabdd8619d7 is draft and does not authorize transport. A07 producer lacks original absolute server lease deadline, publication timestamp, sequence/revision, response creation/expiry and trusted provenance. Original provider deadline exists and is not renewed; never invent expiry at import or refresh. Digest is not authentication. B06 must start extension work from Topstep PR3 @ 05bb8e4c21dbd95f15041f849e347b095ee74309 and coordinate application changes with accepted PR43 successor. No P04 activation or practice mutations without owner authorization.

## Current acceptance — 2026-12-16 (supersedes older status below)

| Phase / checklist | Current disposition | Exact accepted checkpoint |
|---|---|---|
| B04 / P03 | Owner desktop acceptance COMPLETE, coordinator verified evidence and CI | Topstep PR1 f5f2e574d7363b8662174d388388f910038c81ca, extension v0.3.1 |
| B05 / P04 offline | Accepted synthetic adapter/mock synchronization; no activation | Topstep PR2 1976ca0e516a7fd4f97af50905958abb4e7aebb7 |
| A06 security-hardened P04 successor | Accepted security checkpoint; future integration must preserve lineage and safeguards | Topstep PR3 05bb8e4c21dbd95f15041f849e347b095ee74309 |
| B06 / P04-C | Blocked pending accepted producer contract, original absolute server lease, trusted provenance, approved transport and explicit authorization | None |
| B07 / P05 | Not activated; integrated safety acceptance pending | None |

Coordinator independently confirmed PR1/2/3 exact heads remain draft/unmerged, PR3 base equals accepted PR2, [PR1 CI 49725785109](https://github.com/jenozu/topstep/actions/runs/49725785109) completed successfully including pinned upstream checks, Node/Python and three mock browser checks. [Official B04 desktop acceptance record](https://github.com/jenozu/topstep/pull/1#issuecomment-7788867363) contains all 12 checks, evidence classifications and explicit owner approval. Agent reported 63 Node and 7 Python tests passed. Desktop evidence is recorded agent observation and owner confirmation, not a new coordinator desktop rerun.

### B04 accepted desktop scope and results

Single owner-attested MNQH27 practice chart, exact v0.3.1 build, 78 original drawing IDs (not a claim of P02 ID-set equivalence), all preserved. Eleven synthetic TEST lines created, duplicate-free refresh, one update with no new ID, London category removed/restored, clear, reload/explicit restore, expired lease rejection, final clear and inspection. Zero synthetic drawings remain; P03 disabled. No extension-initiated network requests observed during scoped checks; permissions restricted to required site, no incognito/file access. Original evidence records partial owner-confirmed steps, label/style not separately captured unobscured, one accidental refresh with unknown target, final original layout confirmed. Network checks were not exhaustive; no funded/live account approval, order/feed operations, wrong-contract/multichart live test or durable cross-device identity. Stale visual lines may remain until explicit clear. P02 legacy isolated label placement A/B and dedicated browser test limitations remain separately tracked. No raw IDs, prices, account screenshots or provider data copied here.

B04 complete; B05 offline acceptance unchanged. Use PR3 lineage for future B06/P05 work. No transport, P04 activation, additional chart mutation, P05 implementation, merges or release authorized. See [[Master Completion Checklist]] and [[A06 Security Remediation]].

## Historical status — 2026-12-15 (retained for provenance)

Observed 2026-12-15 at [draft PR1](https://github.com/jenozu/topstep/pull/1) @ 1aaac118822fe7d3e6151ded37d6d89966fdc868. Default branch remains original diagnostic; older PR description and synthetic handoff are historical, not current phase status.

| Phase | Evidence-based status |
|---|---|
| P00 | Accepted research/architecture |
| P01 | Live acceptance passed, owner-reported, only apex single chart MNQH27 practice; narrow written support approval reviewed by implementation agent |
| P02 | Live acceptance passed for nine owner-requested checks at cfc75d6c54a7caf31f69af4b69f80639a107375c; all 77 user drawings preserved |
| P03 | Implemented, synthetic verification passed; owner-reported local Step 1 60 Node + 7 Python passed prior code; browser acceptance outstanding |
| P04 | Planned, blocked on P03 + upstream contextual runtime/projection and approval |
| P05 | Planned, blocked on integrated reliability/security/live acceptance |

Exact-head CI [PR run 49622499787](https://github.com/jenozu/topstep/actions/runs/49622499787) and [push run 49622489299](https://github.com/jenozu/topstep/actions/runs/49622489299) completed success, both Synthetic drawing checkpoint. The coordinating agent independently reconfirmed the latest GitHub CI success at this exact head on 2026-12-15; P03 browser acceptance remains outstanding. Latest dependency file pins tzdata==2026.6. [Progress](https://github.com/jenozu/topstep/blob/1aaac118822fe7d3e6151ded37d6d89966fdc868/docs/PROGRESS.md), [P02 live evidence](https://github.com/jenozu/topstep/blob/1aaac118822fe7d3e6151ded37d6d89966fdc868/docs/P02_LIVE_VERIFICATION.md), [P03 procedure](https://github.com/jenozu/topstep/blob/1aaac118822fe7d3e6151ded37d6d89966fdc868/docs/manual-tests/P03_DRAWINGS.md). P02 evidence is sanitized owner report (not independently observed here); legacy label placement A/B and dedicated P02 mock-browser check remain open or require explicit deferral.

P03 separate synthetic practice-only MV3 extension, explicit apply/refresh/clear/restore; registry metadata, original ID digest, generation and random marker checks; stop on uncertain ownership/partial failure. No user drawings modified, no label-only adoption, no orders/account/trade reads, no extension network requests. Stale visual lines may persist until explicit clear; do not claim automatic cleanup. No background action; exact contract, tab/chart binding and lease required. Undocumented chart interface can change. Authorization does not cover other contracts/layouts, funded acceptance, arbitrary network transport or auto orders. P04 must consume validated upstream context, not invent strategy or reuse stale levels. No merge or production readiness.
