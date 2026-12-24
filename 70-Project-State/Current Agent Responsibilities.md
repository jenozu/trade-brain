---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first]
---
# Current Agent Responsibilities

**Current A07 baseline (2026-12-16):** [Trade Alerts draft PR43](https://github.com/jenozu/trade-alerts/pull/43), `integration/live-first-mvp1-combined` @ `39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b`. Accepted synthetic/mock foundation, not merged, not live/Windows release acceptance. All 15 applicable hosted workflows passed; see [[Master Completion Checklist]] for exact evidence. New MVP1 application work starts at this SHA unless the coordinator accepts a successor. Do not branch from old main or isolated component heads.

| Assignment | Owner / current state |
|---|---|
| A07 | Claude Code Local; accepted, no further implementation or monitoring |
| A08 | Documentation reconciliation; draft awaiting coordinator acceptance |
| B01 | Claude Code Local, next authorized implementation; [[B01 Implementation Handoff]] |
| B02 | Independent readiness/calendar owner; evidence PR4 accepted, implementation pending |
| B06/P04-C | Assigned preparation, Trade Brain PR6 exists; no transport/actual acceptance |
| B08 | Claude Code Local + owner; accepted prep PR3, actual final-candidate testing pending |
| C01 | Assigned strategy owner decisions, PR5 working register |
| C03 | Assigned performance preparation, PR7 exists |
| B03/B07/B09/C02/C04–C07/D01–D07 | Coordinator assigns when dependencies accepted; D04 deferred; B10 optional |

No inference of active execution from a draft or prompt. Keep PR3–7 files and other agents' branches isolated. Coordinator alone authorizes acceptance/merge/release; use Claude Code Local (not Codex) for local execution and verify private access before starting.

## Historical record — superseded where inconsistent (preserved)

The material below records earlier observations or assignments. Do not use it to select the current baseline, task status or operating instructions; the current section and [[Master Completion Checklist]] control.

**Operational update 2026-12-16:** [[Master Completion Checklist]] is the current task order, latest exact-head evidence and agent naming reference for all three MVPs. Earlier checkpoint descriptions below are retained for provenance; use the checklist for current PR39/40/41 and P03 status. Full requirements and safety gates remain unchanged.

Responsibility map, not activation of new agents. [[MVP Release Milestones]] sets the premarket-first release priority. Coordinator owns assignment authorization, branch ancestry, approvals, merge and release decisions.

| Workstream | Repository | Next handoff |
|---|---|---|
| Coordinator | all read; merges only by authority | Review PR37/38/Topstep checkpoints; approve exact next dependencies |
| Data/Windows runtime | trade-alerts | Combined baseline, reconnect/gap/rollover and same-cutoff observation health; after SNR closure prepare timestamped premarket workflow, implement only on coordinator-approved combined ref |
| Signed SNR | trade-alerts | Publish 4h session alignment and same-contract ATR remediation checkpoint; reference parity |
| Contextual levels / runtime | trade-alerts | PR38 module complete synthetic; runtime owner wires sidecar without altering canonical record |
| Dashboard integration | trade-alerts | Retain context during warmup/updating, no actionable stale, verify latency |
| Drawing extension | topstep | P03 owner desktop acceptance; separate P04 offline adapter/sync may proceed in parallel; live transport and P05 gated |
| Strategy policy / independent audit | trade-alerts | Owner approves D decisions; audit re-verifies fixes and positive cases; no automatic activation |
| Knowledge architect | trade-brain | Durable source/decision/status/handoff links, documentation only |
| Storage/journal/analytics/replay/coach | trade-alerts | Substantial implementation; further advanced work deferred |

Do not assume named agents are currently active. Audit prepared W01–W09 assignments remain unactivated unless coordinator explicitly assigns them. Read [[Repository and Branch Registry]] and [[Live First Agent Handoff]]; do not duplicate implementation.
