---
tags: [system, workflows, Hermes]
status: canonical
last-updated: 2026-05-01
---

# Workflow Registry

Hermes should use six primary workflows. Existing `.claude/workflows/*.md` files are legacy modes, aliases, or compatibility references.

Machine-readable registry: `.agents/registry/workflows.yml`.

| Workflow | Business Result | Canonical Path | Compatibility Path | Status | Trigger Phrases | Skills Used | External Systems | Approval Gate | Telemetry Written |
|---|---|---|---|---|---|---|---|---|---|
| `growth-command-center` | Decide priorities and route work | `.agents/workflows/growth-command-center.md` | `.claude/workflows/weekly-planner.md`, `.claude/workflows/source-intake-agent.md`, `.claude/workflows/feature-distributor.md` | active | "Good morning", "plan this week", "route this request", "distribute this feature", "add this source" | `brief-interpreter`, `brand-strategy-interpreter`, `audience-mapper`, `content-strategist`, `notebooklm` | NotebookLM, Obsidian | A2 internal write | `context/current-priorities.md`, `decisions/log.md`, `skill-scorecard.md` |
| `content-factory` | Produce GenLabs social, visual, and video assets | `.agents/workflows/content-factory.md` | Most social, image, and video `.claude/workflows` | active | "make a post", "TikTok about", "carousel about", "create a visual", "video script" | strategy, copy, visual, QA skills | Airtable, R2, Blotato/Late, generation tools | A3 supervised external | image registry, winning copy, skill scorecard |
| `seo-and-free-tools-engine` | Organic acquisition from search, blogs, pages, and tools | `.agents/workflows/seo-and-free-tools-engine.md` | `.claude/workflows/blog-writer.md`, `.claude/workflows/blog-repurposer.md`, `.claude/workflows/website-page-writer.md` | active | "blog about", "website page", "free tool page", "SEO cluster" | blog, website, audience, brand, QA skills | Airtable Blog Posts, website CMS/admin when configured | A3 for publish | winning copy, SEO notes, skill scorecard |
| `revenue-engine` | Leads, outreach drafts, sales assets, conversion support | `.agents/workflows/revenue-engine.md` | `.claude/workflows/dm-outreach-writer.md`, `.claude/workflows/paid-ad-writer.md`, lifecycle email workflows | active | "find leads", "write outreach", "paid ad", "product description", "cold email" | lead, sales, copy, QA skills | Apify, Airtable, Instantly, LinkedIn, Facebook, Instagram | A3 supervised; A5 mass outbound | lead notes, skill scorecard, decisions |
| `inbox-and-relationship-engine` | Safe replies, DMs, comments, follow-up | `.agents/workflows/inbox-and-relationship-engine.md` | Inbox/comment skills and social reply adapters | active | "reply to this", "check inbox", "handle this objection", "follow up" | `social-inbox-agent`, `dm-copywriter`, `objection-handler`, QA skills | Late API, LinkedIn, Facebook, Instagram, YouTube | A3 supervised | skill scorecard, decisions |
| `learning-and-governance-engine` | Analytics, scoring, memory updates, cleanup governance | `.agents/workflows/learning-and-governance-engine.md` | Analytics skills, vault intelligence, quarantine review | active | "sync analytics", "score this post", "update winning copy", "review skills", "check readiness" | analytics, NotebookLM, QA, Obsidian skills | Airtable, Late API, NotebookLM | A2 internal; A4 approved analytics sync | winning copy, skill scorecard, readiness checklist, quarantine register |

## Legacy Workflow Merge Map

| Legacy Workflow | Primary Workflow | Mode |
|---|---|---|
| `weekly-planner` | `growth-command-center` | `weekly-plan` |
| `source-intake-agent` | `growth-command-center` | `source-intake` |
| `feature-distributor` | `growth-command-center` | `feature-distribution` |
| `single-platform-publisher` | `content-factory` | `single-post` |
| `cross-platform-publisher` | `content-factory` | `cross-platform-batch` |
| `founder-publisher` | `content-factory` | `founder-post` |
| `custom-image-publisher` | `content-factory` | `static-visual` |
| `brand-visual-creator` | `content-factory` | `static-visual` |
| `carousel-publisher` | `content-factory` | `carousel` |
| `infographic-creator` | `content-factory` | `infographic` |
| `notebooklm-infographic-publisher` | `content-factory` | `notebooklm-infographic` |
| `seasonal-campaign-publisher` | `content-factory` | `seasonal-campaign` |
| `screencast-ad-publisher` | `content-factory` | `screencast-ad` |
| `commercial-generator` | `content-factory` | `commercial` |
| `video-scriptwriter` | `content-factory` | `short-video` |
| `copy-approvals-writer` | `content-factory` | `copy-approval` |
| `blog-writer` | `seo-and-free-tools-engine` | `blog` |
| `blog-repurposer` | `seo-and-free-tools-engine` | `blog-repurpose` |
| `website-page-writer` | `seo-and-free-tools-engine` | `website-page` or `free-tool-page` |
| `dm-outreach-writer` | `revenue-engine` | `dm-sequence` |
| `paid-ad-writer` | `revenue-engine` | `paid-ad` |
| `product-description-writer` | `revenue-engine` | `product-description` |
| `promo-email-writer` | `revenue-engine` | `lifecycle-email` |
| `welcome-email-writer` | `revenue-engine` | `lifecycle-email` |
| `winback-email-writer` | `revenue-engine` | `lifecycle-email` |

## Merge-Up Rule

Do not create new primary workflows for platforms, formats, or tools. Add a mode to the relevant primary workflow.

