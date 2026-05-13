---
tags: [reference, overview, Hermes]
type: overview
status: canonical
last-updated: 2026-05-01
---

# GenLabs Brain

GenLabs Brain is the knowledge base and agent operating system for GenLabs. It is both an Obsidian vault and the runtime context for AI agents that help Sway run marketing, sales, content, analytics, and system governance.

## What This System Does

- Stores canonical brand, audience, offer, messaging, and growth context.
- Routes agent work through a lean set of skills and workflows.
- Produces Thai-first GenLabs marketing and sales assets.
- Tracks content performance so future output improves.
- Defines safety boundaries before Hermes handles public or outbound actions.

## Canonical Runtime

Use these paths first:

- `AGENTS.md` - main operating contract
- `.agents/skills/` - canonical skills
- `.agents/workflows/` - six primary Hermes workflows
- `.agents/registry/skills.yml` - skill routing and status
- `.agents/registry/workflows.yml` - workflow routing and modes
- `.agents/registry/integrations.yml` - external system map
- `references/system/` - human-readable system docs

Compatibility paths:

- `.claude/skills/` - compatibility mirror for existing Claude Code skills
- `.claude/workflows/` - legacy workflow files and mode references
- `.claude/hooks/` and `.claude/rules/` - existing Claude runtime automation

Old Codex-path references are deprecated.

## Primary Workflows

Hermes should expose six workflows:

1. `growth-command-center`
2. `content-factory`
3. `seo-and-free-tools-engine`
4. `revenue-engine`
5. `inbox-and-relationship-engine`
6. `learning-and-governance-engine`

Format, platform, and tool differences are workflow modes, not separate business workflows.

## Key References

- `references/workflows/workflow-library.md`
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

## Approval Boundaries

Hermes can draft, analyze, plan, and update internal memory. Human approval is still required for:

- Public publishing.
- Outbound DMs, comments, replies, WhatsApp, LinkedIn messages, and cold emails.
- Airtable writes that trigger publishing or scheduling.
- Final image or video generation for public campaigns.
- Credential changes, destructive deletes, or archive batches.

## Navigation

Start from:

- `brand/master-index.md`
- `quick-reference/brand-at-a-glance.md`
- `quick-reference/audience-at-a-glance.md`
- `quick-reference/growth-at-a-glance.md`
- `memory/index-summary.md`
- `decisions/log.md`

## Cleanup Policy

This repo keeps before it deletes. Duplicated, generic, or imported automation is classified in `references/system/quarantine-register.md` before any archive move. Archive moves require a 30-day Hermes pilot review and explicit approval.
