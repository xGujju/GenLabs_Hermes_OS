---
tags: [system, architecture, Hermes]
status: canonical
last-updated: 2026-05-01
---

# GenLabs Brain System Architecture

## Purpose

GenLabs Brain is the operating system for AI-assisted marketing, sales, content production, analytics, and governance. Hermes should use it as a business brain, not as a loose folder of disconnected prompts.

## Current Folder Roles

| Path | Role | Hermes Treatment |
|---|---|---|
| `AGENTS.md` | Canonical operating contract | Read first |
| `.agents/skills/` | Canonical skill implementations | Primary skill source |
| `.agents/workflows/` | Canonical six-workflow operating layer | Primary workflow source |
| `.agents/registry/` | Machine-readable routing, status, autonomy, and integration metadata | Required for routing |
| `.claude/skills/` | Compatibility skill mirror | Use only when `.agents` copy is missing |
| `.claude/workflows/` | Legacy workflow library | Treat as mode references or compatibility wrappers |
| `.claude/hooks/` | Existing Claude Code automation hooks | Keep until Hermes replacement is proven |
| `.claude/rules/` | Existing Claude Code rules | Compatibility until migrated to `.agents/rules/` |
| `brand/` | Brand source of truth | Read for strategy and voice |
| `strategy/` | Audience, messaging, offers, visual identity, website strategy | Read for planning and content |
| `growth/` | Marketing execution, email, blog, social, partner growth | Read for campaigns |
| `context/` | Current live context | Load at session start |
| `memory/` | Session memory and system summaries | Load summary first |
| `decisions/` | Append-only decision log | Write meaningful system decisions |
| `quick-reference/` | Compressed business summaries | Prefer for fast lookup |
| `references/` | SOPs, examples, maps, system docs | Use as operational reference |
| `intelligence/` | Market, customer, product, and performance intelligence | Write learning loop outputs |
| `projects/` | Active workstreams | Read/write only when task-specific |
| `archives/` | Completed or retired material | Move only after approval |

## Canonical Decision

`.agents/` is the Hermes-facing source of truth.

`.claude/` remains a compatibility layer because existing hooks, rules, and workflows may still support production tasks. Do not delete or move `.claude/` content until a 30-day Hermes pilot proves the canonical replacements.

Old Codex-path references are deprecated.

## Workflow Architecture

Hermes should see six business-lane workflows:

1. `growth-command-center`
2. `content-factory`
3. `seo-and-free-tools-engine`
4. `revenue-engine`
5. `inbox-and-relationship-engine`
6. `learning-and-governance-engine`

Platform, content format, and tool differences are modes inside those workflows.

## Skill Architecture

Hermes should route through operator groups, not raw individual skills:

- Strategy router
- Copy operator
- Visual operator
- QA operator
- Publish operator
- Lead operator
- Sales operator
- Analytics operator

The registry decides whether each skill is active, support, adapt, quarantine, compatibility mirror, or archive candidate.

## External Systems Map

| System | Primary Use | Approval Boundary |
|---|---|---|
| Airtable Posts | Content pipeline state, captions, media URLs, QA fields | Writes that trigger publishing require approval |
| Airtable Blog Posts | Blog content pipeline | Publishing status changes require approval |
| Blotato/Late API | Social publishing | Public posting requires approval |
| R2 | Asset hosting | Uploads allowed after asset QA; public URLs must be checked |
| NotebookLM | Research, verification, source grounding | Read and verification allowed; source sync should be logged |
| Remotion | Video rendering | Rendering allowed; publishing still gated |
| fal.ai / Nano Banana / Veo / Seedance | Image/video generation | Final public campaign generation requires approval |
| Instagram/TikTok/Facebook/YouTube/LinkedIn | Public distribution and engagement | External actions require approval |
| Instantly | Cold email | A5 restricted for mass send |
| Apify | Lead scraping | Read/scrape allowed only within rate and ToS limits |

## Migration Boundary

Hermes day one should automate:

- Routing.
- Planning.
- Drafting.
- Internal documentation updates.
- Analytics ingestion.
- Scoring and recommendations.
- Cleanup proposals.

Hermes day one should not autonomously:

- Publish public content.
- Send outbound DMs or mass email.
- Move/archive large file batches.
- Change credentials.
- Override QA gates.
