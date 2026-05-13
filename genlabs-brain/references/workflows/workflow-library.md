---
tags: [reference, workflow, Hermes]
last-updated: 2026-05-01
primary-workflows: 6
status: canonical
---

# Workflow Library

Hermes should use six primary workflows. Legacy `.claude/workflows/*.md` files are now modes, aliases, or compatibility references.

Canonical workflow registry: `.agents/registry/workflows.yml`.
Detailed registry: `references/system/workflow-registry.md`.

## Primary Workflows

| Workflow | Use For | Trigger Examples | Approval Gate |
|---|---|---|---|
| `growth-command-center` | Planning, routing, feature distribution, source intake, priority updates | "plan this week", "route this request", "distribute this feature", "add this source" | A2 internal write after verification |
| `content-factory` | Social posts, captions, videos, carousels, visuals, infographics, commercials, approved content packages | "make a post", "TikTok about", "carousel about", "create a visual", "video script" | Public output and publishing approval |
| `seo-and-free-tools-engine` | Blogs, blog repurposing, website pages, free-tool pages, SEO clusters | "blog about", "website page", "free tool page", "SEO cluster" | Publish/status-change approval |
| `revenue-engine` | Lead generation, lead enrichment, outreach drafts, ads, product descriptions, lifecycle emails | "find leads", "write outreach", "paid ad", "product description", "cold email" | Outbound send approval; mass outbound is A5 |
| `inbox-and-relationship-engine` | Comments, DMs, replies, objections, follow-up, handoff notes | "reply to this", "check inbox", "handle this objection" | Reply send approval |
| `learning-and-governance-engine` | Analytics, scoring, winning copy, skill scorecards, readiness checks, quarantine review | "sync analytics", "score this post", "update winning copy", "check readiness" | Internal write after verification; archive requires approval |

## Mode Map

| Primary Workflow | Modes |
|---|---|
| `growth-command-center` | `daily-priority`, `weekly-plan`, `feature-distribution`, `source-intake`, `campaign-routing` |
| `content-factory` | `single-post`, `cross-platform-batch`, `carousel`, `static-visual`, `short-video`, `founder-post`, `infographic`, `notebooklm-infographic`, `seasonal-campaign`, `screencast-ad`, `commercial`, `copy-approval` |
| `seo-and-free-tools-engine` | `blog`, `blog-repurpose`, `website-page`, `free-tool-page`, `seo-cluster`, `organic-cta-test` |
| `revenue-engine` | `lead-scrape`, `lead-enrich`, `lead-score`, `dm-sequence`, `cold-email`, `partner-outreach`, `paid-ad`, `product-description`, `lifecycle-email` |
| `inbox-and-relationship-engine` | `comment-reply`, `dm-reply`, `linkedin-reply`, `facebook-reply`, `objection-response`, `handoff-to-sway` |
| `learning-and-governance-engine` | `post-analytics`, `account-analytics`, `winning-copy-update`, `skill-scorecard-update`, `workflow-health-check`, `quarantine-review`, `vault-intelligence` |

## Legacy Workflow Aliases

| Legacy Workflow | Canonical Workflow | Mode |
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

## Merge-Up Rules

- Platform variants are inputs, not workflows.
- Format variants are modes, not workflows.
- Publishing adapters are support skills under the publish operator.
- Lead source adapters are support skills under the lead operator.
- Reply tools are modes inside `inbox-and-relationship-engine`.
- Analytics pullers are modes inside `learning-and-governance-engine`.
- Imported or contaminated skills stay quarantined until adapted.

## Daily Operating Rhythm

Daily rhythm remains available through skills:

| Trigger | Skill | Output |
|---|---|---|
| "Good Morning" | `daily-briefing` | Priorities, open items, suggested focus |
| "Good Night" | `daily-wrapup` | Wrap-up, pending items, memory update |

These should route through `growth-command-center` when Hermes owns the day-to-day loop.

## Related Notes

- `AGENTS.md`
- `.agents/workflows/growth-command-center.md`
- `.agents/workflows/content-factory.md`
- `.agents/workflows/seo-and-free-tools-engine.md`
- `.agents/workflows/revenue-engine.md`
- `.agents/workflows/inbox-and-relationship-engine.md`
- `.agents/workflows/learning-and-governance-engine.md`
- `references/system/workflow-registry.md`
- `references/system/automation-boundaries.md`

