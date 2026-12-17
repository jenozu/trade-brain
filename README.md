# trade-brain

Persistent second brain for the MNQ Live Trading Assistant — Live First v1.3 and preserved NQ research.

This repository is an Obsidian-compatible Markdown knowledge base. It stores durable strategy knowledge, architecture decisions, validated research findings, backtest conclusions, data-source notes, and project context that should survive individual AI sessions.

## Authority

This repository is a knowledge layer, not implementation truth. The `jenozu/trade-alerts` and `jenozu/topstep` repositories are implementation truth at exact inspected refs. Default branches describe merged behavior; draft PRs and local-only work must be labeled separately. Start at the [Master Completion Checklist](70-Project-State/Master%20Completion%20Checklist.md), then [current state](70-Project-State/Current%20System%20State.md) and [registry](70-Project-State/Repository%20and%20Branch%20Registry.md). Owner-approved requirements govern intended behavior; a code/test result is not approval or live acceptance.

If a note here conflicts with current code or tests, the conflict must be investigated rather than silently resolved in favor of the note.

## Structure

- `00-Inbox/` — unsorted notes awaiting review
- `10-Strategy/` — stable trading rules and setup definitions
- `20-Architecture/` — system and software architecture
- `30-Decisions/` — durable design/strategy decisions and rationale
- `40-Research/` — research notes and hypotheses
- `50-Backtests/` — validated backtest findings and summaries
- `60-Data-Sources/` — ProjectX, TopstepX, LSE, TradingView, and other data-source knowledge
- `70-Project-State/` — current system state, known issues, milestones
- `80-Glossary/` — canonical terminology and definitions
- `90-Sources/` — source notes, references, and ingest material
- `Templates/` — note templates

Start with `Home.md` and follow `SCHEMA.md` when creating or updating notes.
