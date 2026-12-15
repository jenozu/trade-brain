# Trading Brain Note Schema

Use this schema for durable knowledge added to the vault.

## Frontmatter

```yaml
---
type: strategy
status: active
created: YYYY-MM-DD
updated: YYYY-MM-DD
confidence: validated
tags:
  - nq
---
```

## Allowed `type` values

- `strategy`
- `concept`
- `decision`
- `research`
- `backtest`
- `architecture`
- `data-source`
- `project-state`
- `glossary`
- `source`

## Suggested `status` values

- `draft`
- `active`
- `validated`
- `deprecated`
- `superseded`

## Suggested `confidence` values

- `hypothesis`
- `observed`
- `tested`
- `validated`

## Note body

Prefer small, focused notes instead of large catch-all documents.

A durable note should normally contain:

1. A clear title.
2. What the concept or decision means.
3. Confirmed rules or findings.
4. Relevant `[[wikilinks]]` to related concepts.
5. Implementation references when applicable.
6. Evidence/source references when applicable.
7. Open questions if uncertainty remains.

## What belongs in the brain

Save information that would prevent future re-investigation, preserve important context, or materially reduce the chance of a future mistake. Examples include:

- stable strategy definitions;
- validated backtest findings;
- architecture decisions and rationale;
- important rejected approaches and why they were rejected;
- durable external API/data-source knowledge;
- canonical terminology;
- known pitfalls;
- important implementation rationale.

## What does not belong

Do not create permanent notes for:

- routine pytest output;
- ordinary commits;
- temporary debugging notes;
- one-off shell commands;
- transient errors with no durable lesson;
- intermediate model reasoning.

## Authority and conflicts

The brain is supporting knowledge, not implementation truth.

For implemented behavior, prefer exact-ref `jenozu/trade-alerts` or `jenozu/topstep` source, tests and configuration. Default branch, open draft and local-only work are distinct. If the vault and implementation disagree, identify the conflict and investigate it. Do not silently overwrite either interpretation.

## Retrieval rule

Do not load the entire vault into context. Search first, open the smallest set of relevant notes, and follow `[[wikilinks]]` only when additional context is needed.

## Development evidence (2026-12-15)
Frontmatter status is the note lifecycle, not component release status. Use the explicit development vocabulary in [[Current System State]] in the body. Every checkpoint needs observation date, repository, branch, PR, exact SHA and evidence class (reported, independently queried CI, local or live acceptance). Preserve superseded notes with explicit historical banners or archived sections; do not promote proposals to approved policy. Exactly one active YAML frontmatter block may appear at the start of a note. Embedded historical frontmatter, prompts and operational instructions must be visibly labeled non-operative and fenced as literal text, or kept in a separately labeled archive. A historical-only standalone note should identify its superseded status as a live authority; retain historical facts without presenting them as current instructions. See [[Live First Agent Handoff]] for the update protocol.
