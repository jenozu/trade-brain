---
type: project-state
status: proposed-handoff
created: 2026-12-16
updated: 2026-12-16
tags: [mnq, live-first, mvp]
---
# B01 Implementation Handoff

Name conversation: B01 - Premarket Assistant. You are Claude Code Local, responsible only for B01 of [[Master Completion Checklist]].

Repository https://github.com/jenozu/trade-alerts. Accepted baseline: 39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b (draft PR43). Suggested isolated branch feat/b01-timestamped-premarket. Verify local private access, exact SHA and clean isolated worktree. Do not alter PR43, other agents' branches, main, Topstep or Trade Brain directly; report documentation updates to coordinator. No merge.

Read pinned [A07 handoff](https://github.com/jenozu/trade-alerts/blob/39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b/docs/A07_COMBINED_INTEGRATION.md), [checklist](https://github.com/jenozu/trade-brain/blob/941ec71b6673be7ea897844d77e8ddc6a7c0ea4d/70-Project-State/Master%20Completion%20Checklist.md), [[MVP Release Milestones]], A06 requirements and original strategy/SNR notes. Inspect current dashboard and backend before changing anything. A08 observed existing src/premarket_refresh.py and tests/test_premarket_refresh.py (causal 09:25 comparator with independent as-of snapshots and no post-09:25 input), src/dashboard_workspace.py and dashboard/src/workspace.tsx (historical inspection with selected knowledge cursor); also dashboard/src/main.tsx, contracts.ts, contextual.tsx, src/live_first_runtime.py and existing API/tests. Existing 09:25 helper is not proof of a complete live-first manual refresh path and must not be silently generalized or override owner rules. Check earlier local B01 prep and branch fix/premarket-fresh-snapshot before reinventing; its acceptance/ancestry is not established. Reuse verified interfaces.

Scope: implement only missing explicit timestamped premarket analysis and refresh presentation/behavior. Display exact MNQ contract, analysis cutoff and completion time, readiness and reason; allow retained historical report to remain readable with prominent as-of/non-actionable status. Manual refresh must use independent current valid observation cutoff; no hidden post-cutoff data, no stale export, no automatic trading or plotting based on historical analysis. Fresh context/SNR remain independently visible through warmup/analysis; reuse B02-owned contracts, do not implement calendar or transport. Coordinate file ownership with B02 (runtime/schema/dashboard), avoid broad refactor. B03 owns full supported scenario report; withhold unapproved strategy cases. No provider access or actual chart actions without separate scope.

Exact MNQ, completed/provisional separation, observed-only context, conservative seed validation, zero unexplained omissions, disabled ATR-only exception, atomic publication, original provider expiry and no retained lease renewal remain binding. Manual execution only; no unauthorized provider recording, network, account/order operations or actual chart changes. Preserve A06 hardening and the quarantined VPS workflow.

Test with synthetic fixtures: initial ready/unavailable, manual refresh progresses and yields distinct causal cutoff, pending/failed/out-of-order refresh keeps old report historical, stale/disconnect/expired snapshot never becomes current or authorizes plotting/export/actions, repeated identical snapshot does not renew lease/provider expiry, exact contract/rollover isolation, completed/provisional and no-lookahead boundaries, independent context during delayed strategy, backend/UI integration and restart. Use focused component tests and relevant cross-component security/runtime/browser checks, then applicable complete hosted acceptance checks at exact final SHA. CI redesign is proposal only; do not weaken tests or skip existing applicable checks. No continuous monitoring or redundant A07 rerun. Report measured synthetic latency separately from live performance; no production claim.

Deliver a reviewable draft PR, exact base/head, changed files and why, existing code reused, scoped tests and actual CI runs, limitations, dependencies and coordinator handoff. No acceptance claim before coordinator review. B08 actual Windows testing at final integrated candidate only.
