---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first]
---
# Known Issues

**Operational update 2026-12-16:** [[Master Completion Checklist]] is the current task order, latest exact-head evidence and agent naming reference for all three MVPs. Earlier checkpoint descriptions below are retained for provenance; use the checklist for current PR39/40/41 and P03 status. Full requirements and safety gates remain unchanged.

Release verdict: **NO-GO for live trading reliance** as of 2026-12-15. [Independent audit #35](https://github.com/jenozu/trade-alerts/pull/35) pinned PR34; reported 24 open findings (17 P1, 7 P2), no verified production fixes at audit checkpoint. Read [findings](https://github.com/jenozu/trade-alerts/blob/3f31489a64632961821602c8b4c231096d5f0b1c/docs/audit/FINDINGS_REGISTER.md), [remediation plan](https://github.com/jenozu/trade-alerts/blob/3f31489a64632961821602c8b4c231096d5f0b1c/docs/audit/REMEDIATION_MASTER_PLAN.md), [reverification](https://github.com/jenozu/trade-alerts/blob/3f31489a64632961821602c8b4c231096d5f0b1c/docs/audit/INDEPENDENT_REVERIFICATION_CRITERIA.md). Later PRs address portions; do not silently close audit IDs without re-verification.

| Gate | Status and remaining work |
|---|---|
| Exact contract / feed | PR36 parser, batched trades, pump and preview boundary fixes implemented, local observation reported; PR36 hosted integration failed. PR37 synthetic green; combined Windows/live reconnect, historical gap repair and rollover acceptance still blocked. F-001 prefix insertion/recovery and immutable history require positive evidence. |
| SNR | 15m/4h outside reported tolerance, approved CME-aligned 4h and pre-roll same-contract ATR remediation still awaiting published implementation and verification; see [[SNR Verification Findings]]. |
| Session context | PR38 synthetic green; no actual runtime sidecar wiring, same-cutoff provider freshness must be supplied; automatic structural significance and shortened-session policy unresolved. |
| Dashboard responsiveness | Earlier 13.5–17s updates, blank publication and large ~2.28 MB poll reported; fixes preserve updating context and lease, live sample median 555ms/p95 703ms reported on PR36, not a final SLA. Measure integrated sustained/open/reconnect load and stale suppression. |
| Strategy policy | Audit F-002 legacy targets/caps, F-004 sequence substitution, scenario-bound invalidation/retest, positive candle-derived paths; remaining D01–29 policy decisions (excluding approved portions of D19/D20) + golden fixtures. No strategy action reliance. |
| TopstepX | P03 browser procedure outstanding; P04 context-only publication mapping and P05 safety/reliability pending. Verify ownership, no duplicate, stale/mismatch and recovery; user lines never modified. |
| Governance | Provider retention unapproved; actual recording disabled, synthetic distinct; no unauthorized account/order/network access or external LLM sharing. Time-limited approved closures must be reviewed, no blanket missing-bar exception. |
| Review features | Substantially implemented, deferred for core MVP; audit review/replay/accounting provenance and evidence limitations remain tracked. F-021 browser synchronization assertions ported; verify exact checkpoint and do not treat test fix as financial validation. |

Global fail-closed invariants: unknown gaps, invalid contract, missing/provisional confirmation, stale/replaced feed, expired publication, ambiguous drawing ownership. Preserve completed vs provisional and immutable as-of snapshots; no synthetic prices used as actual; no action on stale. Do not run backtests or access live provider to resolve documentation. Record a blocker as resolved only with exact SHA, test and appropriate local/live acceptance evidence. [[Windows Local Acceptance]], [[TopstepX Integration Status]], [[Strategy Owner Decisions]].
