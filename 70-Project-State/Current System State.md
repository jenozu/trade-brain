---
type: project-state
status: active
created: 2026-09-02
updated: 2026-12-16
confidence: observed
tags: [mnq, live-first, project-state]
---
# Current System State

**Current A07 baseline (2026-12-16):** [Trade Alerts draft PR43](https://github.com/jenozu/trade-alerts/pull/43), `integration/live-first-mvp1-combined` @ `39a1fd38c4bd449e0ad5f8d20e999ef48ca2bc9b`. Accepted synthetic/mock foundation, not merged, not live/Windows release acceptance. All 15 applicable hosted workflows passed; see [[Master Completion Checklist]] for exact evidence. New MVP1 application work starts at this SHA unless the coordinator accepts a successor. Do not branch from old main or isolated component heads.

**NO-GO for live trading reliance.** Foundation A01–A07 and B04/B05 accepted; A08 pending review. B08 preparation and B02/B08 calendar evidence accepted but not implementation. Nine of 31 non-deferred tasks accepted. See checklist for current counts. Local Windows / loopback, exact MNQ. All three repositories private.

A07 combines corrected signed SNR, independent contextual levels, contextual runtime and A06 security, preserving retained-publication expiry and atomic observed-only sidecars. Hosted conclusions rechecked; detailed counts remain in the coordinator acceptance record, not summed or rerun. P03 v0.3.1 owner-scoped desktop accepted, 78 original IDs preserved, zero synthetic lines remain, disabled; offline P04 accepted, no real transport. Use Topstep PR3 security lineage. B06 producer original absolute lease deadline, publication timestamp/sequence/revision, response expiry and trustworthy provenance remain missing. Provider deadline already exposed; digest alone is not authentication.

Next: B01 timestamped premarket analysis/refresh; B02 independent readiness/calendar; B03 supported scenarios; B06 approved synchronization; B07 chart safety; B08 final Windows candidate; B09 independent review. B10 optional. See [[Live First Development Roadmap]]. Barchart/download/repair, standalone historical strategy backtesting/optimization/reporting, and D04 Trading Coach are deferred; preserve code/history/tests. ProjectX read-only when authorized, same-contract SNR initialization, synthetic regressions, practice/session replay, journal, analytics, execution discipline and shared safety remain active. D05 ends at analytics; D06/D07 retain shared audit findings.

Exact MNQ, completed/provisional separation, observed-only context, conservative seed validation, zero unexplained omissions, disabled ATR-only exception, atomic publication, original provider expiry and no retained lease renewal remain binding. Manual execution only; no unauthorized provider recording, network, account/order operations or actual chart changes. Preserve A06 hardening and the quarantined VPS workflow.

## Historical record — superseded where inconsistent (preserved)

The material below records earlier observations or assignments. Do not use it to select the current baseline, task status or operating instructions; the current section and [[Master Completion Checklist]] control.

**Operational update 2026-12-16:** [[Master Completion Checklist]] is the current task order, latest exact-head evidence and agent naming reference for all three MVPs. Earlier checkpoint descriptions below are retained for provenance; use the checklist for current PR39/40/41 and P03 status. Full requirements and safety gates remain unchanged.

**As of 2026-12-15: core candidate integrated in draft branches; NO-GO for live trading reliance.** Local Windows PC (32 GB RAM), exact MNQ, read-only ProjectX, loopback dashboard, manual execution only. September VPS and test counts below are historical, not startup instructions. [[Repository and Branch Registry]] records exact default heads and PR refs; [[Live First Development Roadmap]] governs current priority.

## Current release priority — owner clarification 2026-12-15

[[MVP Release Milestones]] is now the release-order authority. MVP1 premarket-first, MVP2 continuous live monitoring, MVP3 trading intelligence. The NO-GO status for live reliance is unchanged; a narrower timestamped premarket acceptance must be explicitly demonstrated. The component and hosted evidence table below records earlier checkpoints, not a claim that PR39/40 are accepted. No deadline overrides validation.

## Status vocabulary
Planned = not started; In development = work underway; Implemented = code exists at named ref; Synthetic verification passed = tests at named ref passed (not live); Local verification passed = exact local environment evidence; Live acceptance passed = explicitly scoped actual observed acceptance; Integrated = components combined at named ref, not necessarily merged; Release-ready = all applicable gates accepted by owner; Blocked = missing prerequisite/evidence; Deferred = intentionally not current priority. Use multiple labels only when each is evidenced. Date and evidence class mandatory.

| Component | Current status |
|---|---|
| Main | PR22/23 specification/contracts and PR29–31 storage/journal/analytics merged; other listed components draft |
| PR37 core | Integrated candidate; Synthetic verification passed at 6c89036d588ed687855ccd410a5e486c4ebafdb4; no main merge or combined live acceptance |
| PR38 | Implemented independent calculator, sidecar and dashboard; Synthetic verification passed at 12f9a183d0bd6485d4fa9e69c7acc7e9343a533d; runtime wiring Blocked |
| PR36 | Windows/feed fixes Implemented; reported local and limited read-only live observations; hosted integration failed at own head; combined acceptance pending |
| Signed SNR | Implemented, synthetic pass; reported partial numerical agreement, approved remediation direction; publication and 15m/4h parity verification Blocked |
| Topstep | P01/P02 scoped owner-reported Live acceptance passed; P03 Implemented and synthetic pass; P03 browser, P04/P05 Blocked |
| Review capabilities | Storage/journal/analytics merged individually; replay/coach/feature integration in draft; further work Deferred |
| Release | Blocked; audit NO-GO remains until independent re-verification and owner acceptance |

## Exact hosted evidence independently queried 2026-12-15
PR37 pull_request workflows all 11 completed success: Dashboard Feature Integration [49448997827](https://github.com/jenozu/trade-alerts/actions/runs/49448997827), Trading Coach [49448997868](https://github.com/jenozu/trade-alerts/actions/runs/49448997868), Live Dashboard [49448997839](https://github.com/jenozu/trade-alerts/actions/runs/49448997839), Session Storage [49448997810](https://github.com/jenozu/trade-alerts/actions/runs/49448997810), Performance Analytics [49448997931](https://github.com/jenozu/trade-alerts/actions/runs/49448997931), Analysis Engine [49448997906](https://github.com/jenozu/trade-alerts/actions/runs/49448997906), Barchart repairs [49448997936](https://github.com/jenozu/trade-alerts/actions/runs/49448997936), Data Contracts [49448997884](https://github.com/jenozu/trade-alerts/actions/runs/49448997884), Trading Journal [49448997915](https://github.com/jenozu/trade-alerts/actions/runs/49448997915), Signed SNR [49448997843](https://github.com/jenozu/trade-alerts/actions/runs/49448997843), Integrated Application [49448997934](https://github.com/jenozu/trade-alerts/actions/runs/49448997934).

PR38 all five completed success: Live Dashboard [49479909260](https://github.com/jenozu/trade-alerts/actions/runs/49479909260), Dashboard Features [49479909242](https://github.com/jenozu/trade-alerts/actions/runs/49479909242), Contextual Publication [49479909252](https://github.com/jenozu/trade-alerts/actions/runs/49479909252), Independent Chart Levels [49479909148](https://github.com/jenozu/trade-alerts/actions/runs/49479909148), Integrated Application [49479909188](https://github.com/jenozu/trade-alerts/actions/runs/49479909188). No push runs returned for PR37/38. These are workflow conclusions, not individual test counts or live validation. No tests executed by documentation agent. Topstep and PR36 evidence in their status notes.

## Read next
[[Known Issues]], [[Windows Local Acceptance]], [[SNR Verification Findings]], [[Independent Contextual Levels]], [[TopstepX Integration Status]], [[Strategy Owner Decisions]], [[Live First Agent Handoff]]. Canonical implementation evidence is code/tests/config at exact ref, with default vs draft explicit. Never change strategy on the basis of passing tests alone.

## Historical snapshot — superseded operational baseline (2026-09-02)

**ARCHIVED TRANSCRIPT ONLY — NOT ACTIVE METADATA OR OPERATING INSTRUCTIONS.** The quoted original note, including its former frontmatter, VPS paths, test counts and phase checklist, is preserved as literal text for historical provenance. Never use it to choose the current branch, environment, startup commands or next assignment. Only the first YAML block at the beginning of this file is active note metadata.

```text
---
type: project-state
status: active
created: 2026-09-02
updated: 2026-09-02
confidence: observed
tags:
  - project-state
  - trade-alerts
  - baseline
---

# Current System State

## Repository

Implementation repository: `jenozu/trade-alerts`

Primary branch: `main`

Trading VPS project path: `/docker/trade-alerts`

Python environment: `/docker/trade-alerts/.venv`

## Latest observed test baseline

Manual VPS verification on 2026-09-02 reported:

- **200 passed**
- **25 warnings**
- no reported failures

The warnings were non-fatal and were not treated as reasons to weaken or alter strategy behavior.

`phases.md` still contains an older recorded full-suite count of 180 passes in parts of the document. The repository checklist should be reconciled with the newer verified 200-pass baseline before it is used as the authoritative progress count.

## Completed foundation

The current repository already contains the core research modules for:

- data loading and validation
- resampling
- session logic
- volume / RVOL
- signal-to-noise (`snr.py` means signal-to-noise, not support/resistance)
- swings
- liquidity
- FVG / IFVG
- market structure
- HTF bias
- draw on liquidity
- scoring
- historical backtesting
- rollover/stitching
- ProjectX market-data access

ProjectX Phase 1 is recorded in `phases.md` as fully complete and verified on 2026-09-02.

## Current active direction

The project is moving from a historical research framework toward one production-safe deterministic engine for:

- historical replay
- morning/premarket analysis
- live alerts
- post-session evaluation

The next major work remains centered on production-safe time semantics, especially the explicit `as_of` contract, completed-bar visibility, session correctness, additional session/level coverage, and no-lookahead regression protection.

## Important project constraints

- GitHub `main` is implementation truth.
- Do not recreate modules simply because an old roadmap lists them as future work.
- Preserve no-lookahead behavior.
- Keep data ingestion separate from strategy calculations.
- Python owns objective numeric calculations.
- No automated order placement or brokerage position management.
- Support/resistance confluence must remain separate from signal-to-noise.
- Raw 0–100 score is a confluence score, not a calibrated win probability.

## Coordination

`phases.md` is the canonical implementation checklist for coordinating work across agents and conversations, but unchecked items are not blanket authorization to implement everything. Inspect current code/tests first and work from the first genuinely unresolved item in the active phase.

## Related notes

- [[Backtester Architecture]]
- [[Validated Decisions]]
- [[Premarket Breakout]]

## Implementation references

- `jenozu/trade-alerts/phases.md`
- `jenozu/trade-alerts/config/strategy.yaml`
- `jenozu/trade-alerts/config/sessions.yaml`
- `jenozu/trade-alerts/run_pipeline.py`
```
