---
type: decision
status: active
created: 2026-12-11
updated: 2026-12-11
confidence: observed
tags: [nq, live-first, deployment, local]
---
# Local-first deployment decision

On 2026-12-11 the user confirmed that the former VPS is no longer available and that the application should initially run on their personal computer with 32 GB RAM. This supersedes earlier deployment assumptions about the VPS, /docker/trade-alerts, SSH and systemd as current requirements. Preserve historical VPS documentation as provenance, not active instructions.

## Requirements
- Run ProjectX market-data ingestion, deterministic Python analysis, backend, dashboard, session storage, journal and replay locally.
- Assume no existing local clone, environment or credentials until checked. Provide setup instructions for the actual OS and shell (Windows PowerShell if confirmed); use an ordinary local project directory, isolated Python environment and private .env excluded from Git.
- Default dashboard/API binding to loopback (127.0.0.1); no public ingress, port forwarding or cloud deployment required. The browser extension remains subject to its documented drawing-only approval.
- Preserve existing Linux/VPS deployment scripts and historical research; do not require or remove them for local development.
- Verify credentials locally with sanitized read-only diagnostics; reuse existing key if securely available, otherwise guide user to create one. Never request a key in chat. Verify active MNQ contract, completed REST bars and then MarketHub streaming while TopstepX is open.
- PC must be awake and online for live capture. Design restart recovery, reconnect/backfill, explicit gap/staleness markers and local disk monitoring. Provide a simple local start/stop workflow; optional startup scheduling later.
- Verify retention and usage permissions before persistent data capture, including local storage; keep personal journal and execution data private. External AI coaching remains optional and permission-dependent.
- 32 GB RAM is a user-reported resource, not a benchmark. Measure latency, disk and memory before considering optimization or hosting changes.
- VPS/cloud deployment is deferred; a low-cost Hostinger VPS may be evaluated later only if continuous unattended operation or remote access warrants it and provider permissions permit. No purchase or deployment authorized.

See [master specification](../20-Architecture/LIVE_FIRST_SPEC.md) and [agent handoff](../70-Project-State/Live%20First%20Agent%20Handoff.md).