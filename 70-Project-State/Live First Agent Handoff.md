---
type: project-state
status: active
created: 2026-12-11
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first]
---
# Live First Agent Handoff

**Current A07 baseline (2026-12-16):** [Trade Alerts draft PR43](https://github.com/jenozu/trade-alerts/pull/43), `integration/live-first-mvp1-combined` @ `39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b`. Accepted synthetic/mock foundation, not merged, not live/Windows release acceptance. All 15 applicable hosted workflows passed; see [[Master Completion Checklist]] for exact evidence. New MVP1 application work starts at this SHA unless the coordinator accepts a successor. Do not branch from old main or isolated component heads.

Start with [[Master Completion Checklist]], [[Repository and Branch Registry]], [[Current System State]], and task-specific docs. Claude Code Local is the local implementation executor. Verify authorized access and branch SHA; use isolated worktree and never modify accepted inputs. A07 accepted at the exact pinned SHA; no need to rerun A07. B01 is next: [[B01 Implementation Handoff]]. B02 and B06 coordinate shared runtime/schema ownership; B06 preparation remains separate. [[A08 CI Rationalization]] proposes a future review, not permission to edit workflows or skip applicable gates.

Exact MNQ, completed/provisional separation, observed-only context, conservative seed validation, zero unexplained omissions, disabled ATR-only exception, atomic publication, original provider expiry and no retained lease renewal remain binding. Manual execution only; no unauthorized provider recording, network, account/order operations or actual chart changes. Preserve A06 hardening and the quarantined VPS workflow.

Barchart/download/repair, standalone historical strategy backtesting/optimization/reporting, and D04 Trading Coach are deferred; preserve code/history/tests. ProjectX read-only when authorized, same-contract SNR initialization, synthetic regressions, practice/session replay, journal, analytics, execution discipline and shared safety remain active. D05 ends at analytics; D06/D07 retain shared audit findings.

Keep the repeatable handoff protocol below; older checkpoint and prompts are historical only.

## Historical record — superseded where inconsistent (preserved)

The material below records earlier observations or assignments. Do not use it to select the current baseline, task status or operating instructions; the current section and [[Master Completion Checklist]] control.

Start here for a fresh GPT/Claude conversation. Read only relevant notes: [[Current System State]], [[Repository and Branch Registry]], [[Live First Development Roadmap]], [[Known Issues]], [[Current Agent Responsibilities]] and the [master specification](../20-Architecture/LIVE_FIRST_SPEC.md). Read task-specific strategy/architecture note and linked implementation handoff at exact ref. Default branch and draft candidates are different; no merge or release authority unless explicitly assigned.

## Handoff to coordinator
PR37 6c89036d588ed687855ccd410a5e486c4ebafdb4: 11 hosted workflows passed; PR38 12f9a183d0bd6485d4fa9e69c7acc7e9343a533d: five passed, runtime wiring still open. Topstep draft #1 1aaac118822fe7d3e6151ded37d6d89966fdc868: push/PR synthetic workflow passed, P03 browser acceptance outstanding. Data/SNR corrections first; then contextual runtime, dashboard and P04/P05 after scoped acceptance. No automatic trade actions. Remaining owner strategy questions are pending; original signed SNR and both remediation priorities are already approved (see [[Strategy Owner Decisions]]). Provider recording disabled. See focused notes for evidence and limitations.

## Repeatable handoff protocol
1. Publish only assigned repository changes on dedicated branch; identify base ref/SHA and dependencies; no unapproved merge.
2. Record branch, PR, exact final SHA, default/draft/local distinction; recheck head at handoff.
3. Query actual CI run/job conclusions at exact SHA, note date and evidence class; local/synthetic/live separate. Report failures, skips, untested gates.
4. Record approved decisions with owner, date and scope; document conflicts, dependencies, limitations and proposed next acceptance. Keep raw logs/debugging in implementation repo, private provider data/secrets outside GitHub.
5. Update relevant Trade Brain project-state note(s), registry, blockers and roadmap; preserve historical notes; link exact source instead of duplicating technical logs.
6. Provide concise next-agent prompt: role, repo, exact base, allowed scope, required reading, acceptance, unresolved gates, owner authority. Ask coordinator to verify and authorize next assignment; don't self-activate.

Example fresh prompt: “You own [specific workstream] in [repo]. Read Trade Brain Home and [focused note], verify current head against [branch/PR/SHA] and actual CI. Preserve exact MNQ, causal data and manual-only scope. Implement only assigned work, report blockers and update Trade Brain after publication. Do not merge.”

## Historical 2026-12-11 prompts (preserved, not current implementation instructions)

**ARCHIVED TRANSCRIPT ONLY — NOT ACTIVE METADATA, AGENT ASSIGNMENTS OR OPERATING INSTRUCTIONS.** Former frontmatter, prompts and setup instructions are preserved below as literal historical text. Do not execute or activate them; use the current handoff above and the latest coordinator authorization. Only the first YAML block at the beginning of this file is active note metadata.

```text
---
type: project-state
status: active
created: 2026-12-11
updated: 2026-12-11
confidence: observed
tags: [nq, live-first]
---
# Live First Agent Handoff

User-approved development direction: prioritize live analysis over extensive historical optimization. Read [master specification](../20-Architecture/LIVE_FIRST_SPEC.md) before work. Implementation truth remains trade-alerts main, code and tests; investigate conflicts. Preserve history. No automated orders.

## Current deployment decision — local first
The user no longer has a VPS and will use their 32 GB RAM personal computer. See [local-first decision](../30-Decisions/Local%20First%20Deployment.md). Replace current VPS/SSH setup steps with native local instructions, confirm OS and shell, verify local clone and credentials without exposing secrets, and bind services to loopback. Preserve historical Linux scripts; no VPS purchase required.

## Current instrument decision — MNQ
User trades MNQ, not NQ. See [MNQ primary instrument](../30-Decisions/MNQ%20Primary%20Instrument.md). Supersede the Phase 0 NQ selection proposal; retain existing MNQ default if present. Use exact MNQ contracts for live connectivity, warmup, SNR, charts, fixtures, replay and reviews; apply MNQ multiplier to risk/P&L. Audit historical instrument provenance without relabeling or rerunning research. Topstep must validate MNQ symbol/contract before plotting.

## Prompt: trade-alerts
Act as lead engineer for jenozu/trade-alerts. Read the master specification at https://github.com/jenozu/trade-brain/blob/main/20-Architecture/LIVE_FIRST_SPEC.md. Audit main, open PRs, RULES.md, roadmap, existing schemas, source and tests before changes. Preserve all historical research. Prioritize read-only ProjectX authentication, active contract discovery, warmup, live feed, reconnect/backfill and freshness checks. Handle GatewayMarketDataReplaced, GatewayLogout and 429 per current provider documentation. Reuse existing strategy modules; separate scenario preference from confirmed entry; support WAIT/WATCH/READY/ENTRY VALID/INVALIDATED/NO ANALYSIS. Continuous completed-bar analysis including 09:25 and 09:28. Use structural targets, no fixed distances or mandatory four targets. Recover original signed Pine SNR, verify parity, preserve unsigned metric separately; display 1m/5m/15m/30m/1h/4h, ±1.25 thresholds, slope and history. Build dashboard per specification. Publish versioned market-state JSON schema and synthetic fixtures for topstep; do not assume network synchronization permission. Prioritize unit/integration tests, replay and shadow forward testing; defer extensive backtests and Rust. Start with audit, reusable/missing functionality, conflicts, phased plan and first ProjectX connectivity step. Use dedicated branches; no expensive experiments or deployment without authorization.

### Additional approved module — Trading Coach
Read [Trading Coach, Market Replay and Session Review](../20-Architecture/Trading%20Coach%20and%20Session%20Review.md). Include permitted session recording and immutable as-of snapshots in the first live data milestone. Plan educational mode, causal replay, journal/CSV import, session metrics and evidence-grounded coach as later milestones. Keep live latency unaffected; no lookahead, invented fills or automated orders. Verify data retention and privacy before storage or external LLM use. Optional read-only execution history requires separate authorization.

## Prompt: topstep
Act as lead developer for jenozu/topstep. Read the same master specification. Audit AGENTS.md, README, security/progress docs, P01 diagnostic and tests. Verify chart compatibility for creating, labeling, updating and removing extension-owned horizontal lines, preserving user drawings, reloads, timeframe and symbol changes. Implement approved local paste/import MVP with stable IDs and 0.25 tick validation. Consume trade-alerts schema and synthetic fixtures; never calculate signals independently. No orders, account/position/market data reads, credentials, security bypass or unapproved network requests. Investigate zones, SNR overlay and automatic external delivery only as future scope requiring technical verification and permission. Begin with audit, blockers and plan, then approved drawing-only MVP.

## Prompt: trade-brain
Act as knowledge architect. Read master specification and SCHEMA.md. Audit strategy notes, original conversations, indicators, decisions and research; preserve provenance and conflicts. Record current strategy: HTF context vs LTF momentum, CHoCH not automatic bias flip, liquidity not automatic reversal, preferred/alternative scenarios, confirmation before entry, structural invalidation and stops, meaningful target zones without fixed spacing or 100-point minimum. Recover both original TradingView SNR versions, exact Pine formulas, smoothing, warmup, thresholds, MTF and signed/unsigned distinctions; provisional formula is not verified. Record Live First decision, deferred backtests/Rust, forward testing, manual execution, deterministic calculations, continuous updates and extension permission boundaries. Reference agreed schema once published. Distinguish user requirements, proposals and tested findings. Begin with knowledge audit, conflicts and missing sources; update incrementally.

These are condensed operational handoffs based on the three prompts in the 2026-12-11 conversation, not verbatim transcripts. The master specification governs detailed requirements.
```
