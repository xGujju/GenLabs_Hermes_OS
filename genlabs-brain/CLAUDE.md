---
tags: [claude, brain, compatibility]
status: compatibility
last-updated: 2026-05-01
---

# GenLabs Brain Claude Compatibility

`AGENTS.md` is the canonical operating contract for GenLabs Brain.

Use this file only for Claude Code compatibility. Do not add new operating policy here unless it is also added to `AGENTS.md` or the relevant `.agents/registry/*.yml` file.

## Compatibility Paths

- Canonical skills: `.agents/skills/`
- Canonical workflows: `.agents/workflows/`
- Canonical registries: `.agents/registry/`
- Claude compatibility skills: `.claude/skills/`
- Claude compatibility workflows: `.claude/workflows/`
- Claude compatibility hooks and rules: `.claude/hooks/`, `.claude/rules/`

Old Codex-path references are deprecated.

## Claude Runtime Notes

Existing Claude hooks and some legacy workflows still live under `.claude/`. Treat those files as compatibility wrappers or historical references unless `references/system/workflow-registry.md` marks them active.

When a request maps to marketing, sales, design, publishing, outreach, analytics, or governance, route through the six canonical workflows in `.agents/workflows/`:

- `growth-command-center`
- `content-factory`
- `seo-and-free-tools-engine`
- `revenue-engine`
- `inbox-and-relationship-engine`
- `learning-and-governance-engine`

## Required Reading

- `AGENTS.md`
- `.claude/compatibility-notes.md`
- `.agents/registry/skills.yml`
- `.agents/registry/workflows.yml`
- `.agents/registry/integrations.yml`
- `references/workflows/workflow-library.md`
- `references/system/automation-boundaries.md`
- `references/system/hermes-runbook.md`

## Hard Rules

- Customer-facing output still requires `thai-language-qa` and `brand-guardian`.
- External publishing and outbound messaging require human approval until explicitly upgraded.
- Do not revive legacy `.claude/workflows/*.md` logic as primary routing unless it has been merged into a canonical `.agents/workflows/*.md` file.
- Do not use quarantined or contaminated skills for GenLabs work until their registry status changes.
