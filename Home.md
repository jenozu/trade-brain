# Trading Brain

Central knowledge base for the MNQ Live Trading Assistant — Live First v1.3. Updated 2026-12-16. **Core candidate, not release-ready.**

## Start here — current authoritative state

- [Master Completion Checklist](70-Project-State/Master%20Completion%20Checklist.md) — canonical task status and acceptance; A07 draft PR43 accepted, not release-ready
- [B01 Implementation Handoff](70-Project-State/B01%20Implementation%20Handoff.md) — next authorized implementation from accepted A07
- [A08 CI Rationalization](70-Project-State/A08%20CI%20Rationalization.md) — proposed follow-up, not workflow-change authorization
- [Master Completion Checklist](70-Project-State/Master%20Completion%20Checklist.md) — **single operational checklist for finishing all three MVPs; start every new agent here**
- [Current System State](70-Project-State/Current%20System%20State.md) — status vocabulary and CI evidence
- [Repository and Branch Registry](70-Project-State/Repository%20and%20Branch%20Registry.md) — exact refs and PRs
- [MVP Release Milestones](70-Project-State/MVP%20Release%20Milestones.md) — current owner-approved premarket-first priority; full roadmap preserved
- [Live First Development Roadmap](70-Project-State/Live%20First%20Development%20Roadmap.md) — narrow core priority
- [Known Issues](70-Project-State/Known%20Issues.md) — release blockers
- [Current Agent Responsibilities](70-Project-State/Current%20Agent%20Responsibilities.md) and [Live First Agent Handoff](70-Project-State/Live%20First%20Agent%20Handoff.md)

## Strategy and owner decisions
- [Live First Strategy Framework](10-Strategy/Live%20First%20Strategy%20Framework.md)
- [Original Signed SNR](10-Strategy/Original%20Signed%20SNR.md) and [SNR Verification Findings](70-Project-State/SNR%20Verification%20Findings.md)
- [Strategy Owner Decisions](30-Decisions/Strategy%20Owner%20Decisions.md)
- [Original Strategy Sources](90-Sources/Original%20Strategy%20Sources.md)

## Architecture and acceptance
- [Master specification v1.3](20-Architecture/LIVE_FIRST_SPEC.md) and [Coach, Replay and Session Review](20-Architecture/Trading%20Coach%20and%20Session%20Review.md) — requirements, not current implementation status
- [Cross-Repository Integration Architecture](20-Architecture/Cross-Repository%20Integration%20Architecture.md)
- [Independent Contextual Levels](20-Architecture/Independent%20Contextual%20Levels.md)
- [Windows Local Acceptance](70-Project-State/Windows%20Local%20Acceptance.md) and [TopstepX Integration Status](70-Project-State/TopstepX%20Integration%20Status.md)
- [MNQ primary instrument decision](30-Decisions/MNQ%20Primary%20Instrument.md), [Local-first deployment decision](30-Decisions/Local%20First%20Deployment.md)

## Historical research and strategy notes
Preserved September research baselines are historical references, not live operating instructions: [Premarket Breakout](10-Strategy/Premarket%20Breakout.md), [Market Structure](10-Strategy/Market%20Structure.md), [Risk Management](10-Strategy/Risk%20Management.md), [Validated Decisions](30-Decisions/Validated%20Decisions.md), [Backtester Architecture](20-Architecture/Backtester%20Architecture.md). Former placeholder navigation for Volume Confirmation, Live Alert Architecture, ProjectX Integration, Session Engine, Backtest Findings and Rejected Approaches is omitted from active navigation because the corresponding note paths were not verified. See the source register and historical implementation repository for historical research; no historical files were removed.

## Usage
Search vault; read only task-relevant notes. Implementation truth: source/tests/config at exact trade-alerts or topstep ref, default vs draft explicit. Owner-approved requirements govern intended behavior; investigate conflicts. Follow [SCHEMA.md](SCHEMA.md), no automated orders, no unauthorized recording, no live reliance before acceptance.
