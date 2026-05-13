---
tags: [memory]
type: memory-index-summary
last-updated: 2026-05-01
---

# Memory - Quick Load

Lean session context. Load this before deep memory unless the task requires full history.

## Current System State

GenLabs Brain is the canonical source of truth for Fah/Hermes at `/root/GenLabs_Brain` on Git branch `master`. The old `/root/GenLabs_Repo` and old `/root/Documents/Obsidian Vault/GenLabs` context are legacy and should not be used unless Sway explicitly asks for legacy material.

GenLabs Brain is being cleaned for Hermes migration. The canonical runtime is now `.agents/`, with `.claude/` kept as a compatibility layer. The active workflow surface has been consolidated to six primary workflows:

- `growth-command-center`
- `content-factory`
- `seo-and-free-tools-engine`
- `revenue-engine`
- `inbox-and-relationship-engine`
- `learning-and-governance-engine`

Live inventory captured on 2026-05-01:

- `.agents/skills`: 120 folders
- `.claude/skills`: 119 folders
- `.claude/workflows`: 25 files
- `.agents/workflows`: canonical workflow directory created for Hermes
- Only tree mismatch found: `ffmpeg-analyse-video` exists in `.agents/skills` only

## Current Priority

Hermes readiness cleanup is the active system priority. Do not scale autonomous publishing, outreach, or mass content execution until the registries, approval boundaries, and pilot checks are complete.

## Canonical Files

- `AGENTS.md`
- `.agents/registry/skills.yml`
- `.agents/registry/workflows.yml`
- `.agents/registry/integrations.yml`
- `references/system/system-architecture.md`
- `references/system/skill-registry.md`
- `references/system/workflow-registry.md`
- `references/system/integration-registry.md`
- `references/system/automation-boundaries.md`
- `references/system/hermes-agent-map.md`
- `references/system/hermes-runbook.md`
- `references/system/hermes-readiness-checklist.md`
- `references/system/quarantine-register.md`
- `references/system/content-performance-schema.md`

## Key IDs

- Airtable base: `appyBRn0yYB5UufOu`
- Airtable Posts table: `tblJmoiokkAtTwSOW`
- Airtable Blog Posts table: `tblh3eE3AMe9nCEDu`
- NotebookLM brain notebook: `9945ea21-196a-4e91-881b-9503bd7620bb`
- NotebookLM marketing notebook: `3100aa4c-4976-4294-b26c-8cee9e8d87c0`
- Instagram GenLabs account ID: `37512`
- TikTok GenLabs account ID: `35464`
- Facebook GenLabs account ID: `24417`
- YouTube GenLabs account ID: `31634`

## Hard Rules

- Public-facing output requires `thai-language-qa` and `brand-guardian`.
- Publishing and outbound messaging are A3 supervised by default.
- Mass DMs, mass cold email, credential changes, destructive deletes, and account-wide automation are A5 restricted.
- Quarantined skills must not be used for GenLabs production.
- Performance learning must write to `intelligence/content-performance/` using `references/system/content-performance-schema.md`.

## Open System Items

- Finish the 30-day review before archiving duplicated or contaminated skills.
- Adapt or quarantine imported skills mentioning CreatorOS, Kev's Assistant, Samoa, academy CTAs, or unresolved persona placeholders.
- Run supervised Hermes pilots before allowing A4 controlled external actions.

## Full Detail

Read `memory/index.md` only when the task needs complete session history.

