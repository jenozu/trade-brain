# Evidence index

Paths are relative to the coordinator folder (also the layout inside the ZIP). Raw logs stay local
and in the ZIP only; they are not published to the public repositories. Large copies, dependency
folders and screenshots are omitted from the ZIP.

| Workstream | Report | What it shows | Caveats |
|---|---|---|---|
| B02 verification | `evidence/b02/REPORT.md` | PR52 244baec: 1339 local / 1340 hosted tests, focused 72, C03 73/73, browser 6/6, perf JSON, hosted job IDs, provenance root cause, D-1/D-2 probes | Perf run `perf_contended.json` overlapped another pytest; clean run is authoritative; six TradingView samples not re-run |
| B02 fix (WIP) | `evidence/b02/FIX.md` | cb2be18 state: D-1 pass (18), D-2 pass-after not run | Unreviewed |
| B03 | `evidence/b03/REPORT.md` | Fixture defect, fail-open omitted category, trial-merge results, f84d850 counts | B03 preview not run by hosted CI |
| B06-A | `evidence/b06a/REPORT.md` | Contract matrix, M1-M10, seams S1-S9 | Reviewed head e2e7649 |
| B06-B original | `evidence/b06b/REPORT.md`, `probes.cjs/.log` | SR-01/02/04 reproductions, 78-ID digest | Includes topstepx.com load incident |
| B06-B fixes | `evidence/b06b/FIX.md` | eb3a1a4, fa0f080, c1639d6 | |
| B06-B review | `evidence/b06b-review/` | Independent probes L1-L6; ACCEPT-WITH-LIMITS c1639d6 | |
| B06-C verification and fixes | `evidence/b06c/REPORT.md`, `FIX2.md` | Four defects fixed (3d9d880), watermark/permit (067ee81) | |
| B06-C review | `evidence/b06c-review/` | ACCEPT-WITH-LIMITS 067ee81 | |
| B06 integration | `evidence/b06-integration/REPORT.md` | Contract v2, 226/226, producer 26/26, mutation checks, owner decisions | Hosted CI fails 2 timeout tests (see MASTER_HANDOFF) |
| B06 integration review | `evidence/b06-integration-review/` | ACCEPT-WITH-LIMITS a224952/7d6c7b1; F1, F2, O5, O6 | Does not cover the final delta |
| B07 (partial) | `evidence/b07/REPORT.md`, `logs/` | Harness design, baselines, 0/54 executed, commands to finish | |
| Coordinator ledger | `LEDGER.md` | Chronological decisions, including the owner's public-repo decision | |

## Hosted CI references

- B02 244baec: signed-SNR run https://github.com/jenozu/trade-alerts/actions/runs/50142105606
- B06 integration 1060835 (failed, 2 tests): https://github.com/jenozu/topstep/actions/runs/50196804767
- b06b-fix c1639d6: https://github.com/jenozu/topstep/actions/runs/50196790107 (success)
- b06c-fix2 067ee81: https://github.com/jenozu/topstep/actions/runs/50196797003 (success)
- b07 WIP 448d624: https://github.com/jenozu/topstep/actions/runs/50196811298 (success; no scenarios inside)
- Prior published heads: see the PR checks on PR49-52 and topstep PR4-7.

Evidence class is synthetic/mock throughout. Nothing here is desktop, provider, live or release acceptance.
