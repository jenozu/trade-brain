# B09 MVP1 release-audit preparation

**Status:** preparation only; B09 is not accepted and no release, merge, live activation, or production connectivity is authorized.

## Candidate source pins

The current synthetic coordination candidate is documented for review only:

- Trade Alerts producer: `d64969a27bc726b88d56b6c8519c505745484380`
- Topstep consumer baseline: `42dc89c9e7eb081ba95ab27ad1b3aa40a00948df`
- Incorporated B06 implementation: `8d07e14c028c3175448785a69c6ccfcef96327b3`
- Topstep B07 corrected successor: `88ded20bd1e8471148b313ca75aae2961efe68cc`
- Trade Brain PR13 review pin: `0880f05feb8dac2762570e983df46ca8b836dcb9`
- Original B07 oracle: `d0ed49af16b4f651b5986b01dddebb6463dfb469`

These are not a frozen paired release candidate. The combined candidate remains null until approved producer and consumer seams, identical manifests, clean worktrees, exact schema/vector hashes, and the coordinator’s freeze are all recorded.

## Audit preparation gates

Before B09 can review a candidate, B07 must complete the original 54 scenario IDs and required variants against the frozen pair with raw synthetic traces and independent oracle verification. The audit must confirm zero unauthorized chart calls, zero protected user-drawing changes, zero sensitive persistence, zero network attempts outside the explicitly bounded synthetic harness, fail-closed stale/expiry/restart/recovery behavior, and exact ownership/ID-set preservation. The corrected T09 boundary result is adapter-level evidence only: a real historical-purpose publication stops with `UNKNOWN_SCHEMA_OR_PURPOSE`, zero calls, and no mutation.

The B06 implementation closure is bounded and synthetic. Its explicit Clear, metadata-only finals, restart consistency, pending/recovery, timeout/revocation, watermark, and pre-apply bounds have focused evidence, but that does not substitute for integrated P05/P08/F04/F09 execution. Those remaining seams are release blockers until demonstrated through approved interfaces.

B08 must separately complete its owner-authorized Windows read-only simulation at the final approved MVP1 checkpoint: clean launch/stop, six SNR checks, context/refresh, reconnect/gap and synthetic rollover handling, 5 cold, 30 warm and 20 plotting attempts, warm p95 target, zero safety failures, exact manifest/lockfile reproducibility, and the applicable calendar/identity checks. The prepared offline synthetic preview is not B08 evidence.

The final B09 review should then record resolved, deferred, and blocked findings; exact source and workflow refs; reproducible installation and lockfiles; security/quarantine and dependency checks; rollback and recovery instructions; manual versus automatic behavior; owner acceptance; and explicit limitations. It must reject any claim of continuous trade confirmation, automatic order execution, live parity, or profitability. Merge and activation remain separate owner-authorized actions.

## Current disposition

B09 preparation is eligible and recorded, but the candidate is **NOT READY FOR ACCEPTANCE**. T09 is resolved at the adapter boundary, while P05/P08 category/recovery bindings, F04 owned-remove fault injection, F09 Restore wiring, frozen paired-candidate creation, full B07 matrix execution, and B08 actual acceptance remain outstanding. Any unresolved safety or reproducibility issue must remain fail closed and block release.
