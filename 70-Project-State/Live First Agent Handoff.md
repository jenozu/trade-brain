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
