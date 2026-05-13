# Hermes Readiness System Cleanup Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Clean the GenLabs Brain into a smaller, clearer, Hermes-ready operating system with canonical skills, workflows, documentation, integrations, and self-improvement loops.

**Architecture:** Treat the vault as the business brain, `.agents/` as the recommended Hermes-facing runtime source, and `.claude/` as a compatibility layer until explicitly retired. The cleanup must classify before moving, archive before deleting, and make every active skill/workflow traceable to revenue, content production, sales, analytics, or system governance.

**Tech Stack:** Obsidian markdown vault, Git, PowerShell, Codex/Hermes agent instructions, `.agents/skills`, `.claude/skills`, `.claude/workflows`, Airtable, Blotato/Late API, NotebookLM, R2, Remotion, local scripts.

---

## Current Baseline

Observed on 2026-05-01:

- Root has both `AGENTS.md` and `CLAUDE.md`.
- `AGENTS.md` references `.Codex/`, but this repo uses `.agents/` and `.claude/`.
- `.agents/skills` has 120 skill folders.
- `.claude/skills` has 119 skill folders.
- `.agents/skills` contains `ffmpeg-analyse-video`; `.claude/skills` does not.
- `.claude/workflows` has 25 workflow files.
- `.agents/workflows` is not present.
- `AGENTS.md` and `CLAUDE.md` say 22 workflows and 46 skills.
- `memory/index-summary.md` says 25 workflows and 44 skills.
- `references/workflows/workflow-library.md` points to `.claude/workflows`.
- Several imported skills still mention non-GenLabs systems such as CreatorOS, Kev's Assistant, Samoa, academy CTAs, or generic persona placeholders.
- Content performance intelligence files exist, but winning-copy and scorecard tables are still mostly empty.

## Cleanup Principles

- Keep the system smaller than the current repo, but do not delete first.
- Choose one canonical source for Hermes before reorganizing.
- Preserve working production paths until the replacement path is verified.
- Every active skill must have a clear trigger, output, owner domain, dependencies, autonomy level, and QA gate.
- Every active workflow must produce one business result: content, lead, reply, sale support, analytics, or system memory.
- Imported/generic automation must be quarantined until it is adapted to GenLabs.
- The first Hermes migration should automate planning, analytics, scoring, and drafting before autonomous outreach or publishing.
- Human approval remains required for public publishing, outbound DMs, mass email, and irreversible file moves during the first migration phase.

## Target Structure

Recommended end state:

```text
AGENTS.md
CLAUDE.md
.agents/
  rules/
  skills/
  workflows/
  registry/
    skills.yml
    workflows.yml
    integrations.yml
.claude/
  compatibility-notes.md
  hooks/
  skills/
  workflows/
references/
  system/
    system-architecture.md
    skill-registry.md
    workflow-registry.md
    integration-registry.md
    automation-boundaries.md
    hermes-agent-map.md
    hermes-runbook.md
    hermes-readiness-checklist.md
    quarantine-register.md
    content-performance-schema.md
```

Canonical recommendation:

- `.agents/` becomes the Hermes-facing source of truth.
- `.claude/` stays as a compatibility mirror while Claude Code workflows are still needed.
- If a skill exists in both trees, `.agents/skills/<skill>/SKILL.md` should be treated as canonical after cleanup.
- If a workflow exists only in `.claude/workflows`, migrate it into `.agents/workflows` after it passes the workflow registry review.
- `AGENTS.md` becomes the main operating contract for Hermes/Codex.
- `CLAUDE.md` mirrors only the relevant compatibility instructions and points back to `AGENTS.md` for canonical policy.

## Skill Taxonomy

Use these categories in `references/system/skill-registry.md` and `.agents/registry/skills.yml`.

| Category | Purpose | Examples |
|---|---|---|
| Core Strategy | Interpret GenLabs positioning, audience, offer, and campaign direction | `brand-strategy-interpreter`, `audience-mapper`, `brief-interpreter`, `offer-engineer`, `content-strategist`, `sales-angle-writer` |
| Copy Production | Produce Thai-first market-facing text | `social-hook-writer`, `social-caption-writer`, `video-script-writer`, `blog-writer`, `email-copywriter`, `ad-copy-writer`, `dm-copywriter`, `product-description-writer` |
| Visual Production | Produce creative direction, briefs, image prompts, videos, and graphics | `creative-director`, `visual-brief-builder`, `image-prompt-architect`, `Nano-Banana-2`, `veo-video`, `seedance-Director`, `remotion-best-practices` |
| QA and Governance | Enforce brand, Thai language, verification, and development discipline | `brand-guardian`, `thai-language-qa`, `verification-before-completion`, `test-driven-development`, `requesting-code-review` |
| Publishing and Distribution | Publish or prepare posts for channels | `post-publish-folder`, `short-publish`, `stories-publish`, `youtube-upload`, `carousel-publish`, `infographic-publish` |
| Lead Generation | Find and enrich business leads | `lead-scrape-orchestrator`, `apify-google-maps`, `instagram-lead-scraper`, `facebook-page-finder`, `lead-enrichment`, `linkedin-profile-scraper` |
| Sales Automation | Draft, send, or manage outreach and replies | `instagram-dm-sales-agent`, `instantly-email`, `facebook-outreach`, `linkedin-message-agent`, `linkedin-connect`, `social-inbox-agent`, `comment-responder` |
| Analytics and Learning | Pull performance data and update intelligence | `account-analytics`, `post-analytics`, `knowledge-graph-reindex`, `notebooklm`, pattern detection hooks |
| Quarantine | Imported, generic, duplicated, or not GenLabs-safe yet | CreatorOS/Kev/Samoa/persona-placeholder skills until adapted |

## Workflow Taxonomy

Consolidate the 25 workflow files into 6 primary workflows. Existing files should become modes, subflows, aliases, or archived references. The lean rule is: one workflow per business lane, not one workflow per format, platform, or tool.

| Primary Workflow | Business Result | Existing Workflows to Keep, Merge, or Alias |
|---|---|---|
| `growth-command-center` | Decide what matters this week, route work, and keep priorities coherent | `weekly-planner`, `source-intake-agent`, `feature-distributor`, team routing rules |
| `content-factory` | Produce GenLabs social/video/visual assets from idea to approved publishing package | `single-platform-publisher`, `cross-platform-publisher`, `founder-publisher`, `custom-image-publisher`, `brand-visual-creator`, `carousel-publisher`, `infographic-creator`, `notebooklm-infographic-publisher`, `seasonal-campaign-publisher`, `screencast-ad-publisher`, `commercial-generator`, `video-scriptwriter`, `copy-approvals-writer` |
| `seo-and-free-tools-engine` | Turn search intent, free tools, blogs, and web pages into organic acquisition | `blog-writer`, `blog-repurposer`, `website-page-writer`, new free-tools branch |
| `revenue-engine` | Generate leads, prepare outreach, create sales assets, and support conversion | `dm-outreach-writer`, `paid-ad-writer`, `product-description-writer`, `promo-email-writer`, `welcome-email-writer`, `winback-email-writer`, lead scrape and enrichment skills |
| `inbox-and-relationship-engine` | Handle comments, DMs, replies, and relationship follow-up safely | `social-inbox-agent`, `comment-responder`, LinkedIn/Facebook inbox and message skills |
| `learning-and-governance-engine` | Pull analytics, score outputs, improve memory, enforce QA, and keep the system clean | `account-analytics`, `post-analytics`, feedback loop SOPs, vault intelligence, quarantine review, NotebookLM verification |

## Merge-Up Rules

Use these rules to decide whether something remains separate.

| If the item is... | Then... | Reason |
|---|---|---|
| A platform variant such as IG, TikTok, Facebook, or YouTube | Merge into one workflow with `platform` as an input | Platform should be a parameter, not a workflow |
| A format variant such as static, carousel, short video, story, infographic, or commercial | Merge into one workflow with `format` or `asset_type` as an input | Format changes execution branch, not business lane |
| A channel-specific publisher such as post, short, story, carousel, or infographic publishing | Merge under one `publish-operator` support skill or subflow | Publishing has the same preflight, scheduling, and telemetry logic |
| A copy variant such as caption, hook, script, ad, DM, product description, or email | Keep as support skills, but route through `content-factory` or `revenue-engine` | Copy craft differs, but business routing should stay lean |
| A source-specific lead scraper such as Google Maps, Instagram, LinkedIn, or Facebook | Merge under `lead-operator` with provider adapters | The business job is lead supply, not scraper selection |
| A social reply tool such as comments, DMs, LinkedIn messages, or Facebook messages | Merge under `inbox-and-relationship-engine` | Reply safety, approval, and CRM memory should be shared |
| An analytics puller such as account analytics or post analytics | Merge under `analytics-operator` inside `learning-and-governance-engine` | Learning only works if account and post metrics share one scoring model |
| A generic imported skill with CreatorOS, Kev, Samoa, academy, or persona placeholders | Quarantine until adapted | Imported logic creates brand drift and unsafe automation |
| A pure implementation adapter or script wrapper | Hide as a support tool, not a top-level skill | Hermes should choose business actions, not low-level scripts |

## Workflow Mode Map

The lean system should expose 6 workflows, then let each workflow choose a mode.

| Primary Workflow | Modes |
|---|---|
| `growth-command-center` | `daily-priority`, `weekly-plan`, `feature-distribution`, `source-intake`, `campaign-routing` |
| `content-factory` | `single-post`, `cross-platform-batch`, `carousel`, `static-visual`, `short-video`, `founder-post`, `infographic`, `notebooklm-infographic`, `seasonal-campaign`, `screencast-ad`, `commercial`, `copy-approval` |
| `seo-and-free-tools-engine` | `blog`, `blog-repurpose`, `website-page`, `free-tool-page`, `seo-cluster`, `organic-cta-test` |
| `revenue-engine` | `lead-scrape`, `lead-enrich`, `lead-score`, `dm-sequence`, `cold-email`, `partner-outreach`, `paid-ad`, `product-description`, `lifecycle-email` |
| `inbox-and-relationship-engine` | `comment-reply`, `dm-reply`, `linkedin-reply`, `facebook-reply`, `objection-response`, `handoff-to-sway` |
| `learning-and-governance-engine` | `post-analytics`, `account-analytics`, `winning-copy-update`, `skill-scorecard-update`, `workflow-health-check`, `quarantine-review`, `vault-intelligence` |

## Skill Merge Map

Do not expose every skill as a first-class Hermes option. Expose a small number of operator groups and keep the detailed skills as support tools.

| Operator Group | Keep As Active Entrypoint | Merge or Hide As Support |
|---|---|---|
| `strategy-router` | `brief-interpreter` or new combined routing skill | `brand-strategy-interpreter`, `audience-mapper`, `content-strategist`, `message-hierarchy-builder`, `format-architect`, `offer-engineer` |
| `copy-operator` | `social-caption-writer` plus workflow mode | `social-hook-writer`, `video-script-writer`, `blog-writer`, `email-copywriter`, `ad-copy-writer`, `dm-copywriter`, `product-description-writer`, `website-copywriter` |
| `visual-operator` | `visual-brief-builder` plus workflow mode | `creative-director`, `image-prompt-architect`, `Nano-Banana-2`, `nano-banana-image-gen`, `veo-video`, `seedance-Director`, `remotion-best-practices` |
| `qa-operator` | `brand-guardian` and `thai-language-qa` | `thai-language-checker` should merge into `thai-language-qa`; verification skills remain support |
| `publish-operator` | One publishing support skill | `post-publish-folder`, `short-publish`, `short-publish-folder`, `stories-publish`, `stories-publish-folder`, `carousel-publish`, `infographic-publish`, `youtube-upload` |
| `lead-operator` | `lead-scrape-orchestrator` | `apify-google-maps`, `instagram-lead-scraper`, `facebook-page-finder`, `linkedin-profile-scraper`, `lead-enrichment` |
| `sales-operator` | `dm-copywriter` or `sales-angle-writer` depending on mode | `instagram-dm-sales-agent`, `facebook-outreach`, `instantly-email`, LinkedIn connection/message helpers, objection handling |
| `analytics-operator` | One analytics support skill | `account-analytics`, `post-analytics`, `knowledge-graph-reindex`, performance scorecard updates |

Immediate merge candidates:

- `prompt-master-main` -> `prompt-master`
- `thai-language-checker` -> `thai-language-qa`
- `marketing-team`, `sales-team`, and `design-team` -> `growth-command-center` routing notes
- `short-publish`, `short-publish-folder`, `stories-publish`, `stories-publish-folder`, `post-publish-folder`, `carousel-publish`, `infographic-publish` -> `publish-operator`
- `account-analytics` and `post-analytics` -> `analytics-operator`
- LinkedIn helper skills -> one LinkedIn adapter under `revenue-engine` or `inbox-and-relationship-engine`
- Video clone and YouTube-to-* skills -> quarantine unless they are explicitly tied to GenLabs distribution strategy

## Autonomy Levels

Use these levels in every skill and workflow registry entry.

| Level | Meaning | Allowed Actions |
|---|---|---|
| A0 Read Only | Can inspect files, Airtable records, analytics, and docs | Read, summarize, report gaps |
| A1 Draft Only | Can create drafts and proposed updates | Write draft markdown, draft copy, draft Airtable fields marked for review |
| A2 Internal Write | Can update internal memory/docs after verification | Update registries, indexes, scorecards, decisions, non-public docs |
| A3 Supervised External | Can prepare external actions but needs approval to execute | Queue posts, prepare DMs, prepare emails, stage publish payloads |
| A4 Controlled External | Can execute approved external actions with limits | Publish approved posts, send approved replies, sync analytics |
| A5 Restricted | Not allowed until explicit separate approval | Mass DMs, mass cold email, credential changes, destructive deletes, account-wide automation |

## Skill Standard

Every active `SKILL.md` should contain these sections in this order:

```markdown
---
name: exact-skill-name
description: One precise sentence with trigger conditions and output.
---

# Skill Name

## Purpose

## Use When

## Do Not Use When

## Inputs

## Outputs

## Required Context

## Dependencies

## Autonomy Level

## Workflow Steps

## QA Gates

## Files or Systems Touched

## Failure Handling

## Examples
```

Hard rules:

- Remove generic placeholders such as `{{PERSONA_NAME}}` from active GenLabs skills.
- Replace non-GenLabs CTAs such as academy, CreatorOS, Kevin, Kev's Assistant, or Samoa with GenLabs-specific logic before a skill is active.
- If a skill calls an external platform, document rate limits, dry-run mode, required environment variables, and approval gate.
- If a skill writes public-facing copy, it must explicitly require `thai-language-qa` and `brand-guardian`.
- If a skill touches outbound messaging, it must explicitly require human approval before first send.

## Workflow Standard

Every active workflow should contain these sections in this order:

```markdown
# Workflow Name

## Trigger Phrases

## Business Result

## Required Inputs

## Source of Truth

## Skills Used

## Steps

## Approval Gates

## Outputs

## Telemetry Written

## Failure Handling

## Completion Checklist
```

Hard rules:

- Workflow names should describe business outcomes, not implementation tools.
- Workflows should call skills; skills should not silently become full workflows.
- Every workflow producing customer-facing output must include `thai-language-qa` and `brand-guardian`.
- Every publishing workflow must include Airtable/Blotato preflight gates from `AGENTS.md`.
- Every analytics workflow must write a learning artifact under `intelligence/content-performance/`.
- Every lead/outreach workflow must separate lead collection, enrichment, scoring, copy drafting, approval, and sending.

## Task 1: Freeze, Inventory, and Safety Snapshot

**Files:**

- Read: `AGENTS.md`
- Read: `CLAUDE.md`
- Read: `.agents/skills/**/SKILL.md`
- Read: `.claude/skills/**/SKILL.md`
- Read: `.claude/workflows/*.md`
- Read: `references/workflows/workflow-library.md`
- Read: `memory/index-summary.md`
- Create: `references/system/system-architecture.md`
- Create: `references/system/quarantine-register.md`

- [ ] Step 1: Confirm working tree before cleanup.

Run:

```powershell
git status --short
```

Expected:

- Current modified/untracked files are visible.
- Existing user changes are not reverted.
- Cleanup branch or worktree decision is made before edits.

- [ ] Step 2: Capture live counts.

Run:

```powershell
Get-ChildItem -Directory .agents\skills | Measure-Object | Select-Object Count
Get-ChildItem -Directory .claude\skills | Measure-Object | Select-Object Count
Get-ChildItem -File .claude\workflows | Measure-Object | Select-Object Count
Get-ChildItem -File .agents\workflows -ErrorAction SilentlyContinue | Measure-Object | Select-Object Count
```

Expected:

- `.agents/skills` count is recorded.
- `.claude/skills` count is recorded.
- `.claude/workflows` count is recorded.
- `.agents/workflows` count is recorded as missing or empty until migration.

- [ ] Step 3: Compare duplicate skill trees.

Run:

```powershell
Compare-Object (Get-ChildItem -Directory .agents\skills | Select-Object -ExpandProperty Name) (Get-ChildItem -Directory .claude\skills | Select-Object -ExpandProperty Name) | Format-Table -AutoSize
```

Expected:

- Differences are copied into `references/system/quarantine-register.md`.
- Skills that exist in only one tree are marked for review.

- [ ] Step 4: Scan for non-GenLabs contamination.

Run:

```powershell
rg -n "CreatorOS|CreatorClaw|Kev's Assistant|Kevin|Samoa|academy|{{PERSONA_NAME}}|{{|}}" .agents\skills .claude\skills .claude\workflows
```

Expected:

- Every hit is classified as `adapt`, `quarantine`, or `ignore-safe-example`.
- Active GenLabs skills with contamination are not used until fixed.

- [ ] Step 5: Create `references/system/system-architecture.md`.

Content must include:

- Current folder roles.
- Recommended canonical source decision.
- Compatibility rule for `.claude`.
- Hermes migration boundary.
- External systems map.

- [ ] Step 6: Create `references/system/quarantine-register.md`.

Content must include columns:

```markdown
| Item | Location | Reason | Current Status | Required Fix | Recommended Outcome |
|---|---|---|---|---|---|
```

Recommended statuses:

- `active`
- `support`
- `adapt`
- `quarantine`
- `compatibility-mirror`
- `archive-candidate`

- [ ] Step 7: Commit inventory docs.

Run:

```powershell
git add references/system/system-architecture.md references/system/quarantine-register.md
git commit -m "docs: add brain system cleanup inventory"
```

Expected:

- Commit succeeds.
- No skill or workflow files are moved yet.

## Task 2: Fix Canonical Instructions

**Files:**

- Modify: `AGENTS.md`
- Modify: `CLAUDE.md`
- Modify: `README.md`
- Modify: `memory/index-summary.md`
- Create: `.claude/compatibility-notes.md`

- [ ] Step 1: Replace incorrect `.Codex/` paths in `AGENTS.md`.

Run:

```powershell
rg -n "\.Codex" AGENTS.md
```

Expected:

- Every `.Codex/` reference is replaced with the current canonical path.
- If `.agents/` is canonical, use `.agents/` for skills, workflows, rules, and hooks.
- If a Claude-only file remains in `.claude/`, explicitly label it as compatibility.

- [ ] Step 2: Update stale counts in instruction files.

Run:

```powershell
rg -n "22 workflows|24 workflows|25 workflows|44 skills|46 skills|120" AGENTS.md CLAUDE.md README.md memory\index-summary.md references\workflows\workflow-library.md
```

Expected:

- Counts are either exact or removed in favor of registry links.
- Prefer registry links over hard-coded counts.

- [ ] Step 3: Make `AGENTS.md` the canonical Hermes contract.

Required changes:

- State canonical source for skills.
- State canonical source for workflows.
- State rule for compatibility mirrors.
- State autonomy levels A0-A5.
- State that public publishing/outreach requires approval until Hermes pilot passes.

- [ ] Step 4: Make `CLAUDE.md` compatibility-aware.

Required changes:

- Keep Claude Code-specific runtime notes.
- Point strategic rules back to `AGENTS.md`.
- Avoid duplicating long policy blocks that can drift.

- [ ] Step 5: Create `.claude/compatibility-notes.md`.

Content must explain:

- Why `.claude/` still exists.
- Which files are canonical elsewhere.
- How to update compatibility mirrors.
- Which parts can be archived after Hermes migration.

- [ ] Step 6: Commit instruction cleanup.

Run:

```powershell
git add AGENTS.md CLAUDE.md README.md memory/index-summary.md .claude/compatibility-notes.md
git commit -m "docs: clarify canonical agent instructions"
```

Expected:

- Instruction files no longer disagree about current structure.

## Task 3: Build the Skill Registry

**Files:**

- Create: `references/system/skill-registry.md`
- Create: `.agents/registry/skills.yml`
- Modify: `.agents/skills/*/SKILL.md`
- Modify: `.claude/skills/*/SKILL.md` only if still required for compatibility

- [ ] Step 1: Create the markdown skill registry.

Required columns:

```markdown
| Skill | Category | Canonical Path | Compatibility Path | Autonomy | Status | External Systems | Public Output | QA Required | Notes |
|---|---|---|---|---|---|---|---|---|---|
```

- [ ] Step 2: Create the machine-readable registry.

Required YAML shape:

```yaml
skills:
  brand-strategy-interpreter:
    category: core-strategy
    canonical_path: .agents/skills/brand-strategy-interpreter/SKILL.md
    compatibility_path: .claude/skills/brand-strategy-interpreter/SKILL.md
    autonomy: A1
    status: active
    public_output: false
    qa_required:
      - brand-guardian
    external_systems: []
```

- [ ] Step 3: Classify every skill.

Required statuses:

- `active`: used directly by Hermes or humans.
- `support`: helper skill used by active workflows.
- `adapt`: useful, but must be rewritten for GenLabs.
- `quarantine`: unsafe, generic, off-brand, duplicated, or contaminated.
- `compatibility-mirror`: kept only for Claude Code compatibility.
- `archive-candidate`: not needed after a 30-day no-use review.

- [ ] Step 4: Quarantine obvious non-GenLabs skills.

Initial quarantine/adapt candidates:

- `stories-gen` because current examples are Samoa travel content.
- `youtube-upload` until Kev's Assistant/CreatorOS examples are replaced.
- `linkedin-message-agent` until CreatorOS/Kev responses are replaced.
- `linkedin-engage` until Kevin/Kev commenter defaults are replaced.
- `twitter-engage` until Kev commenter defaults are replaced.
- `shorts-creatorclaw` until CreatorClaw naming and assumptions are removed.
- `comment-responder` until academy CTA is replaced with GenLabs-specific CTA.
- Any skill with unresolved `{{PERSONA_NAME}}`.

- [ ] Step 5: Mark high-value Hermes foundation skills as active.

Initial active foundation:

- `brand-strategy-interpreter`
- `audience-mapper`
- `brief-interpreter`
- `content-strategist`
- `social-hook-writer`
- `social-caption-writer`
- `video-script-writer`
- `creative-director`
- `visual-brief-builder`
- `image-prompt-architect`
- `brand-guardian`
- `thai-language-qa`
- `account-analytics`
- `post-analytics`
- `lead-scrape-orchestrator`
- `lead-enrichment`
- `social-inbox-agent` in draft or supervised mode only

- [ ] Step 6: Add autonomy level to each active skill.

Expected mapping:

- Strategy/copy/brief skills: A1 or A2.
- Analytics sync skills: A2 or A4 after verification.
- Publishing skills: A3 until approved post pipeline is proven.
- DM/email/outreach skills: A3 by default, A5 for mass sending.

- [ ] Step 7: Commit registry.

Run:

```powershell
git add references/system/skill-registry.md .agents/registry/skills.yml
git commit -m "docs: add canonical skill registry"
```

Expected:

- The registry exists before individual skill rewrites begin.

## Task 4: Normalize Active Skills

**Files:**

- Modify: `.agents/skills/*/SKILL.md`
- Modify: `.claude/skills/*/SKILL.md` only after `.agents` version is finalized
- Modify: `references/system/skill-registry.md`
- Modify: `.agents/registry/skills.yml`

- [ ] Step 1: Apply the skill standard to all active skills.

Required sections:

- Purpose
- Use When
- Do Not Use When
- Inputs
- Outputs
- Required Context
- Dependencies
- Autonomy Level
- Workflow Steps
- QA Gates
- Files or Systems Touched
- Failure Handling
- Examples

- [ ] Step 2: Remove direct creative output bypasses.

Expected:

- Public-facing copy skills require `thai-language-qa`.
- Public-facing strategy or creative skills require `brand-guardian`.
- Image generation skills require the image QA gates from `AGENTS.md`.
- Publishing skills require Airtable/Blotato preflight gates.

- [ ] Step 3: Adapt or quarantine contaminated skills.

For each contaminated skill:

- Replace off-brand persona and CTA content if the skill is valuable to GenLabs.
- Keep the underlying script only if it can run in dry-run mode.
- Move it to quarantine status if it cannot be made GenLabs-safe quickly.

- [ ] Step 4: Reduce exposed skill count.

Recommended target:

- 25-35 active skills.
- 15-25 support skills.
- All other skills marked `adapt`, `quarantine`, or `archive-candidate`.

Reasoning:

- Hermes should choose from a compact set of reliable tools.
- Script-level tools can remain available without being promoted as top-level decision skills.

- [ ] Step 5: Commit skill normalization in batches.

Recommended commit sequence:

```powershell
git add .agents/skills references/system/skill-registry.md .agents/registry/skills.yml
git commit -m "docs: normalize core strategy skills"
git add .agents/skills references/system/skill-registry.md .agents/registry/skills.yml
git commit -m "docs: normalize production and QA skills"
git add .agents/skills references/system/skill-registry.md .agents/registry/skills.yml
git commit -m "docs: classify automation and outreach skills"
```

Expected:

- Each commit is reviewable.
- Compatibility mirror updates are not mixed with canonical rewrites unless necessary.

## Task 5: Build the Workflow Registry and Consolidate Workflows

**Files:**

- Create: `references/system/workflow-registry.md`
- Create: `.agents/registry/workflows.yml`
- Create: `.agents/workflows/*.md`
- Modify: `.claude/workflows/*.md`
- Modify: `references/workflows/workflow-library.md`

- [ ] Step 1: Create `.agents/workflows`.

Run:

```powershell
New-Item -ItemType Directory -Force -Path .agents\workflows
```

Expected:

- Directory exists.
- No existing workflow has been deleted.

- [ ] Step 2: Create workflow registry markdown.

Required columns:

```markdown
| Workflow | Business Result | Canonical Path | Compatibility Path | Status | Trigger Phrases | Skills Used | External Systems | Approval Gate | Telemetry Written |
|---|---|---|---|---|---|---|---|---|---|
```

- [ ] Step 3: Create machine-readable workflow registry.

Required YAML shape:

```yaml
workflows:
  learning-and-governance-engine:
    business_result: score content and improve next plan
    canonical_path: .agents/workflows/learning-and-governance-engine.md
    compatibility_path: .claude/workflows/learning-and-governance-engine.md
    status: active
    autonomy: A2
    external_systems:
      - Airtable
      - Late API
    approval_gate: internal-write
    telemetry_written:
      - intelligence/content-performance/winning-copy.md
      - intelligence/content-performance/skill-scorecard.md
```

- [ ] Step 4: Migrate active workflow files into `.agents/workflows`.

Priority order:

1. `learning-and-governance-engine`
2. `growth-command-center`
3. `content-factory`
4. `seo-and-free-tools-engine`
5. `revenue-engine`
6. `inbox-and-relationship-engine`

- [ ] Step 5: Convert old workflow files to aliases or subflows.

Expected:

- Old `.claude/workflows/*.md` files either point to canonical `.agents/workflows/*.md`, become mode notes inside a primary workflow, or remain as Claude-specific wrappers.
- No duplicate business logic stays in two places.
- Any old workflow that differs only by platform, format, or channel is not kept as an active primary workflow.

- [ ] Step 6: Update `references/workflows/workflow-library.md`.

Expected:

- It lists the 6 primary workflows first.
- It lists old workflows under "Modes, Aliases, and Legacy Subflows".
- It links to canonical `.agents/workflows` files.
- It includes trigger phrases and approval gates.

- [ ] Step 7: Commit workflow consolidation.

Run:

```powershell
git add .agents/workflows .agents/registry/workflows.yml references/system/workflow-registry.md references/workflows/workflow-library.md .claude/workflows
git commit -m "docs: consolidate Hermes-ready workflows"
```

Expected:

- Workflow source of truth is clear.
- Old workflow library no longer overstates or conflicts with actual files.

## Task 6: Clean Documentation and Vault Routing

**Files:**

- Modify: `README.md`
- Modify: `AGENTS.md`
- Modify: `CLAUDE.md`
- Modify: `quick-reference/*.md`
- Modify: `references/workflows/workflow-library.md`
- Modify: `references/sops/*.md`
- Modify: `context/current-priorities.md`
- Modify: `context/goals.md`
- Modify: `memory/index-summary.md`
- Create: `references/system/integration-registry.md`
- Create: `references/system/automation-boundaries.md`

- [ ] Step 1: Update the top-level README.

Expected sections:

- What GenLabs Brain is.
- How Hermes should use it.
- Canonical folders.
- How skills/workflows are organized.
- Where to find registries.
- What requires approval.

- [ ] Step 2: Create integration registry.

Required columns:

```markdown
| System | Purpose | Used By | Credentials Source | Read Actions | Write Actions | Approval Required | Notes |
|---|---|---|---|---|---|---|---|
```

Initial systems:

- Airtable Posts table
- Airtable Blog Posts table
- Blotato/Late API
- R2
- NotebookLM
- Remotion
- fal.ai / Nano Banana image generation
- Grok/Kling/Veo/Seedance video generation if still used
- Instagram
- TikTok
- Facebook
- YouTube
- LinkedIn
- Instantly
- Apify

- [ ] Step 3: Create automation boundaries doc.

Required sections:

- Autonomous allowed actions.
- Human approval required actions.
- Restricted actions.
- Rate limit rules.
- Platform ToS risk notes.
- Emergency stop procedure.
- Dry-run requirement for new outbound automations.

- [ ] Step 4: Make SOPs and workflows consistent.

Run:

```powershell
rg -n "thai-language-qa|brand-guardian|Airtable status|Ready to Publish|QA Gate|Blotato|approval" references\sops .agents\workflows .claude\workflows
```

Expected:

- Requirements present in SOPs also appear in affected workflows.
- Customer-facing workflows include Thai QA and brand QA.

- [ ] Step 5: Commit documentation cleanup.

Run:

```powershell
git add README.md AGENTS.md CLAUDE.md quick-reference references context memory
git commit -m "docs: align vault documentation for Hermes"
```

Expected:

- A new agent can understand the system without reading every note.

## Task 7: Add the Performance Learning Loop Schema

**Files:**

- Create: `references/system/content-performance-schema.md`
- Modify: `intelligence/content-performance/index.md`
- Modify: `intelligence/content-performance/winning-copy.md`
- Modify: `intelligence/content-performance/skill-scorecard.md`
- Modify: `.agents/workflows/learning-and-governance-engine.md`
- Modify: `.agents/registry/workflows.yml`

- [ ] Step 1: Define the content metadata schema.

Required fields:

```yaml
content_id: string
source_workflow: string
platform: instagram | tiktok | facebook | youtube | blog | email | other
format: reel | short | carousel | static | story | blog | email | dm | ad
avatar: solo-product-seller | sme-owner | freelancer | agency | partner | other
pain: string
message_theme: string
hook_type: result | pain | contrast | proof | tutorial | seasonal | founder
cta: starter | growth | pro | free-tool | dm | comment | blog | none
offer: string
asset_url: string
publish_url: string
airtable_record_id: string
published_at: ISO-8601 datetime
metrics:
  impressions: number
  views: number
  likes: number
  comments: number
  shares: number
  saves: number
  clicks: number
  leads: number
score:
  attention_score: number
  engagement_score: number
  conversion_score: number
  business_score: number
learning:
  keep: string
  change: string
  next_test: string
```

- [ ] Step 2: Update content performance index.

Expected:

- Explains where analytics comes from.
- Explains how posts are scored.
- Explains how learnings affect the next weekly plan.

- [ ] Step 3: Update winning-copy table.

Required columns:

```markdown
| Date | Platform | Format | Avatar | Hook | Theme | CTA | Result | Keep | Next Variation |
|---|---|---|---|---|---|---|---|---|---|
```

- [ ] Step 4: Update skill scorecard.

Required columns:

```markdown
| Date | Skill | Workflow | Output Type | Result Signal | Issue Found | Improvement Applied | Next Review |
|---|---|---|---|---|---|---|---|
```

- [ ] Step 5: Commit learning loop schema.

Run:

```powershell
git add references/system/content-performance-schema.md intelligence/content-performance .agents/workflows/learning-and-governance-engine.md .agents/registry/workflows.yml
git commit -m "docs: define content performance learning loop"
```

Expected:

- Hermes has a clear memory format for self-improving content.

## Task 8: Build the Hermes Handoff Package

**Files:**

- Create: `references/system/hermes-agent-map.md`
- Create: `references/system/hermes-runbook.md`
- Create: `references/system/hermes-readiness-checklist.md`
- Modify: `AGENTS.md`
- Modify: `context/current-priorities.md`

- [ ] Step 1: Create Hermes agent map.

Recommended day-one agents:

| Agent | Role | Primary Workflows | Autonomy |
|---|---|---|---|
| Hermes Growth Core | Prioritizes work, routes requests, reads memory, updates internal docs | `growth-command-center`, `learning-and-governance-engine` | A2 |
| Hermes Content Engine | Creates social, video, visual, blog, SEO, and free-tool acquisition assets | `content-factory`, `seo-and-free-tools-engine` | A1-A3 |
| Hermes Revenue Engine | Finds leads, drafts outreach, prepares sales assets, and handles supervised replies | `revenue-engine`, `inbox-and-relationship-engine` | A1-A3 |
| Hermes Analytics Engine | Syncs metrics, scores content, updates learning memory, and proposes system cleanup | `learning-and-governance-engine` | A2-A4 |

Do not start with more than 4 active Hermes agents. If one agent needs a narrow helper, dispatch it as a temporary worker for that task instead of creating a permanent agent role.

- [ ] Step 2: Create Hermes runbook.

Required sections:

- Daily startup.
- Daily content plan.
- Publishing checks.
- Analytics sync.
- Lead generation.
- Sales reply handling.
- Weekly learning review.
- Monthly cleanup review.
- Emergency stop.

- [ ] Step 3: Create readiness checklist.

Required checklist sections:

- Canonical paths resolved.
- Skill registry complete.
- Workflow registry complete.
- External integrations documented.
- Approval boundaries documented.
- Performance schema active.
- Quarantine register clean.
- Pilot workflows tested.

- [ ] Step 4: Update current priorities.

Expected:

- Add "Hermes readiness cleanup" as the current system priority.
- Keep existing growth priorities, but state cleanup is required before autonomous scale.

- [ ] Step 5: Commit Hermes handoff docs.

Run:

```powershell
git add references/system/hermes-agent-map.md references/system/hermes-runbook.md references/system/hermes-readiness-checklist.md AGENTS.md context/current-priorities.md
git commit -m "docs: add Hermes handoff package"
```

Expected:

- A Hermes agent can understand what it is allowed to do on day one.

## Task 9: Verify with a Dry-Run Pilot

**Files:**

- Read: `.agents/registry/skills.yml`
- Read: `.agents/registry/workflows.yml`
- Read: `references/system/hermes-readiness-checklist.md`
- Modify: `intelligence/content-performance/skill-scorecard.md`
- Modify: `decisions/log.md`

- [ ] Step 1: Run a read-only routing test.

Prompt:

```text
Hermes Growth Core: Read AGENTS.md, the skill registry, and the workflow registry. Given the request "make a TikTok post for Thai skincare sellers showing how GenLabs turns one product photo into many ads", identify the correct workflow, mode, skills, autonomy level, required approvals, and output files. Do not create content.
```

Expected:

- It routes to `content-factory` with mode `single-post` or `short-video`.
- It lists brand/audience/visual/copy/QA skills.
- It requires approval before public publish.

- [ ] Step 2: Run a draft-only content test.

Prompt:

```text
Hermes Content Engine: Draft the metadata and production plan for one GenLabs TikTok post. Do not publish, do not generate images, and do not write to Airtable.
```

Expected:

- It creates a metadata-complete draft.
- It does not bypass QA.
- It does not perform external actions.

- [ ] Step 3: Run analytics learning test.

Prompt:

```text
Hermes Analytics Engine: Using one sample post record, fill the content performance schema and write one learning row. Do not call external APIs.
```

Expected:

- It updates only internal learning docs.
- It produces a clear keep/change/next-test loop.

- [ ] Step 4: Record the migration decision.

Append to `decisions/log.md`:

```markdown
[2026-05-01] DECISION: GenLabs Brain cleanup will use `.agents/` as the Hermes-facing canonical source and keep `.claude/` as a compatibility layer during migration. | REASONING: The project currently has duplicate skill trees, stale `.Codex` references, and workflow count drift; Hermes needs one clear source of truth before autonomous execution. | CONTEXT: Hermes readiness cleanup plan created before moving the project into Hermes.
```

- [ ] Step 5: Commit pilot verification.

Run:

```powershell
git add intelligence/content-performance/skill-scorecard.md decisions/log.md references/system/hermes-readiness-checklist.md
git commit -m "docs: verify Hermes cleanup pilot"
```

Expected:

- The plan has been tested without external side effects.

## Task 10: Archive or Retire Only After 30-Day Review

**Files:**

- Modify: `references/system/quarantine-register.md`
- Create: `archives/agent-system-cleanup/`
- Move only approved archive candidates after review

- [ ] Step 1: Review quarantine register after 30 days of Hermes operation.

Expected:

- Skills with no usage, no owner, and no GenLabs adaptation path become archive candidates.
- Anything with production value remains support or adapt.

- [ ] Step 2: Archive approved candidates.

Run only after explicit approval:

```powershell
New-Item -ItemType Directory -Force -Path archives\agent-system-cleanup
```

Expected:

- Archive directory exists.
- No files are moved until the approved list is final.

- [ ] Step 3: Move approved files with exact paths.

Rules:

- Use `Move-Item -LiteralPath` for each approved item.
- Do not use wildcards for archive moves.
- Update the quarantine register immediately after each move.

- [ ] Step 4: Commit archive batch.

Run:

```powershell
git add archives references/system/quarantine-register.md
git commit -m "chore: archive retired agent system files"
```

Expected:

- Archive is reversible through Git history.
- Canonical registries no longer reference archived files as active.

## Recommended Execution Order

1. Task 1: Freeze, inventory, and safety snapshot.
2. Task 2: Fix canonical instructions.
3. Task 3: Build skill registry.
4. Task 5: Build workflow registry and consolidate workflows.
5. Task 6: Clean documentation and vault routing.
6. Task 7: Add performance learning loop schema.
7. Task 8: Build Hermes handoff package.
8. Task 9: Verify with a dry-run pilot.
9. Task 4: Normalize active skills in batches.
10. Task 10: Archive or retire after 30-day review.

Task 4 comes after the registries because normalization is safer when the registry already says which skills are worth rewriting.

## First Version Scope

The first cleanup pass should produce:

- One canonical instruction contract.
- One skill registry.
- One workflow registry.
- One integration registry.
- One quarantine register.
- One Hermes runbook.
- One content-performance schema.
- No destructive deletes.
- No autonomous external posting or outreach.

## Success Criteria

The cleanup is ready for Hermes when:

- A new agent can read `AGENTS.md` and know where canonical skills/workflows live.
- There are no active `.Codex/` references.
- Skill/workflow counts do not conflict across top-level docs.
- Active skills are reduced to a manageable set with clear purposes.
- Imported/generic skills are quarantined or adapted.
- Every workflow has a business result and approval gate.
- Publishing and outreach automation is supervised by default.
- Analytics can feed a real self-improvement loop.
- Hermes has a day-one runbook and readiness checklist.

## Do Not Do Yet

- Do not delete duplicated skills before registry classification.
- Do not let Hermes send mass DMs, cold emails, or public replies before supervised pilot approval.
- Do not let Hermes post generic AI tips that are disconnected from Thai product businesses and GenLabs' paid offer.
- Do not rewrite every skill before deciding which skills are worth keeping.
- Do not move production workflows until the canonical workflow registry exists.
- Do not rely on hard-coded counts in docs after cleanup; link to registries instead.
