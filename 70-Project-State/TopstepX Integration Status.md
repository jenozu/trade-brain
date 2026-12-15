---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-15
confidence: observed
tags: [mnq, live-first]
---
# TopstepX Integration Status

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
