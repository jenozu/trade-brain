---
type: project-state
status: active
created: 2026-12-15
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first]
---
# Current Agent Responsibilities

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
