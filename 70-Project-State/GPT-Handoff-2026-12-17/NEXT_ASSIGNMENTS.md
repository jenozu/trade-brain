# Next assignments, in order

Authorization boundaries from MASTER_HANDOFF.md section 1 apply to all of these. Each assignment
should be one fresh agent (or one local script run) with its own worktree. Create worktrees with
`scripts/setup_worktrees.ps1`. Recovery branches are the starting points; nothing is merged.

## Sequential critical path

1. **B06 integration hosted-CI failure (topstep, first).** Start: `recovery/b06-integration-1060835`.
   Reproduce on Linux with Node 22 (WSL, Docker or a hosted rerun after a fix): the two failing
   timeout tests (`tests/b06-integration.test.js`, "a hung lifecycle.apply times out..." and "a timeout
   during a hung recheck mid-apply stops all later mutations"). Classify: product defect vs
   timer/Node-version-sensitive test. Do not loosen assertions or lengthen the timeout to pass.
   Done when: both pass on Node 22 in CI and locally; then independent review of
   `a224952..1060835` and of trade-alerts `7d6c7b1..e8d8a26`; hosted CI green on the exact SHA.
2. **B02 fixes.** Start: `recovery/b02-d1-d2-WIP-unverified-cb2be18` (contains the provenance fix
   0ba4b3d). Run in this order, each with a result file: the new D-2 test; `tests/test_b02_context_first.py`
   (expect 19 passed); the five focused files in `.github/workflows/verify-signed-snr.yml` (about
   line 69); the provenance group on a fresh clone with `core.autocrlf=true`
   (`scripts/provenance_crlf_check.ps1`); the full suite once (about 20 minutes, run alone). Then an
   independent review. Done when: reviewer ACCEPT or ACCEPT-WITH-LIMITS on the exact SHA, hosted CI
   executed on it (the 20-minute job limit may need an owner-approved workflow change: record, do not
   edit unasked), owner accepts B02 (also D-2 policy and the optional full-job skip rule).
3. **B03 reconciliation.** Needs step 2. Start `recovery/b03-recon-trial-WIP-unverified-cc97735`
   plus `recovery/b03-verify-f84d850`. Add the B02 `structural_evaluated` marker (owner/B02 contract
   decision), fix the warmup wording, wire `PremarketPanel`, run the dashboard fixture generator,
   build, Playwright and the backend transformation tests on the integrated candidate. Reports stay
   informational and non-actionable. Done when integrated tests pass and a reviewer verifies it.
4. **B06 runtime adapter (producer into B02).** Needs step 2. Seams S1-S9 in
   `evidence/b06a/REPORT.md`; the producer's lease argument must come from the immutable B02 publication.
   Never extend a lease. No listener beyond in-process pipes until separately authorized.
5. **B07 execution.** Needs step 1. Start `recovery/b07-binding-WIP-unverified-448d624`, which has the
   harness (`tests/b07/`). Write `lib/rig.js`, scenario files and `run.js`; run all applicable
   scenarios of the 54 plus variants; run `verify-trace.cjs` on traces; classify every scenario
   PASS / FAIL / NOT-APPLICABLE / OWNER-DECISION / NOT-EXECUTABLE; preserve raw traces locally. Browser
   checks only with all non-local network blocked. Done when each of the 54 has a class and a trace.
6. **B08 / B09 preparation.** Reuse Trade Brain PR3 and `B08_WINDOWS_ACCEPTANCE_PREP_2026-12-16.md`. Do
   all offline and synthetic checks; assemble the owner-only practice/provider/chart steps for the
   owner; do not run them without separate authorization.

## Can run in parallel now (separate worktrees)

- Step 1 (Topstep) and step 2 (trade-alerts) are independent.
- B07 harness completion can begin in parallel with step 1 but its final run waits for step 1.
- B08/B09 documentation and offline checks.
- C03: preserved PR46; real optimization only after step 2 (touches B02 files).
- D01-D03 PR45 verification stays preserved; integrate after B02 is stable.

## Owner decisions that gate the above

See MASTER_HANDOFF.md section 5. Needed soonest: B02 D-2/skip rule and CI timeout policy (step 2),
O5/O7/SR-03/restart behaviour (steps 1 and 5).

## Acceptance for any "ACCEPT"

Exact SHA, tests actually executed with counts, hosted job steps confirmed executed (not billing
blocks), independent review by an agent that did not write the code, limitations stated, no safety
gate crossed. The coordinator alone updates the Master Completion Checklist.
