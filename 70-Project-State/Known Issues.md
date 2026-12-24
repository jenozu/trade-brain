---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first]
---
# Known Issues

**Current A07 baseline (2026-12-16):** [Trade Alerts draft PR43](https://github.com/jenozu/trade-alerts/pull/43), `integration/live-first-mvp1-combined` @ `39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b`. Accepted synthetic/mock foundation, not merged, not live/Windows release acceptance. All 15 applicable hosted workflows passed; see [[Master Completion Checklist]] for exact evidence. New MVP1 application work starts at this SHA unless the coordinator accepts a successor. Do not branch from old main or isolated component heads.

**Current verdict: NO-GO for live reliance.** Resolved at accepted synthetic scope: A02/A05 six-sample signed SNR remediation and policy, A03 independent levels, A04 runtime sidecar wiring, A06 containment/hardening, A07 merged-in-draft runtime conflict resolution and combined synthetic CI. These do not close all original audit findings or establish actual Windows/provider acceptance.

| Scope | Remaining |
|---|---|
| MVP1 | B01 timestamped premarket refresh; B02 independent current SNR/context through warmup and calendar implementation; B03 supported report; B06 producer lease/timestamp/sequence/revision/response metadata and provenance plus approved transport; B07 integrated chart safety; B08 final Windows, reconnect/gaps/rollover/currentness and timing; B09 audit/owner review |
| MVP2 | C01 decisions, C02 planner/audit positive and negative paths, C03 sustained latency/freshness, C04 PR41 discipline, C05 continuous monitoring, C06 alerts, C07 practice/review |
| MVP3 | D01 storage/replay, D02 journal, D03 analytics, D05 integrated review, D06/D07 final audit and release; existing implementations need verification |
| Deferred | Barchart, batch historical backtesting, D04 coach-specific development; preserve shared tests |
| Cross-cutting | A06-FU01–09, lockfiles and LF reproducibility by release, historical artifact/privacy and permission limitations, no unauthorized recording |

Original audit PR35 remains independent evidence (24 findings; F-001 recovery, F-002–004 and F-008–011 strategy, F-013–017/F-024 review, F-021 browser synchronization, plus all other applicable findings). Do not mark individual audit IDs resolved solely from green CI. D06 must classify exact-ref resolved/deferred/blocked and preserve shared safety. Exact MNQ, completed/provisional separation, observed-only context, conservative seed validation, zero unexplained omissions, disabled ATR-only exception, atomic publication, original provider expiry and no retained lease renewal remain binding. Manual execution only; no unauthorized provider recording, network, account/order operations or actual chart changes. Preserve A06 hardening and the quarantined VPS workflow.

## Historical record — superseded where inconsistent (preserved)

The material below records earlier observations or assignments. Do not use it to select the current baseline, task status or operating instructions; the current section and [[Master Completion Checklist]] control.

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
