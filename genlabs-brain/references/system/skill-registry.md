---
tags: [system, skills, Hermes]
status: canonical
last-updated: 2026-05-01
---

# Skill Registry

Hermes should not choose from all skill folders directly. It should route through operator groups and use this registry to decide which skills are active, support-only, need adaptation, quarantined, or archive candidates.

Machine-readable registry: `.agents/registry/skills.yml`.

## Status Definitions

| Status | Meaning |
|---|---|
| active | Safe top-level skill for Hermes or human routing |
| support | Helper skill or implementation adapter called by workflows |
| adapt | Useful but must be rewritten or gated before production use |
| quarantine | Do not use for GenLabs production until fixed |
| compatibility-mirror | Retained in `.claude/` only for older workflows |
| archive-candidate | Candidate for archive after 30-day no-use review |

## Operator Groups

| Operator Group | Active Entrypoint | Support Skills |
|---|---|---|
| strategy-router | `brief-interpreter` | `brand-strategy-interpreter`, `audience-mapper`, `content-strategist`, `message-hierarchy-builder`, `format-architect`, `offer-engineer` |
| copy-operator | `social-caption-writer` | `social-hook-writer`, `video-script-writer`, `blog-writer`, `email-copywriter`, `ad-copy-writer`, `dm-copywriter`, `product-description-writer`, `website-copywriter` |
| visual-operator | `visual-brief-builder` | `creative-director`, `image-prompt-architect`, `Nano-Banana-2`, `remotion-best-practices`, `seedance-Director`, `veo-video` after adaptation |
| qa-operator | `brand-guardian`, `thai-language-qa` | `verification-before-completion`, `test-driven-development`, `requesting-code-review` |
| publish-operator | Registry-routed publishing mode | `post-publish-folder`, `short-publish`, `short-publish-folder`, `stories-publish`, `stories-publish-folder`, `carousel-publish`, `infographic-publish`, `youtube-upload` after adaptation |
| lead-operator | `lead-scrape-orchestrator` | `apify-google-maps`, `instagram-lead-scraper`, `facebook-page-finder`, `linkedin-profile-scraper`, `lead-enrichment` |
| sales-operator | `sales-angle-writer` | `dm-copywriter`, `objection-handler`, supervised outreach adapters |
| analytics-operator | `post-analytics` | `account-analytics`, `knowledge-graph-reindex`, content scorecard updates |

## Active Skills

These are the first Hermes-safe skill surface. External actions still obey approval boundaries.

| Skill | Category | Autonomy | Notes |
|---|---|---|---|
| `account-analytics` | analytics | A2 | Internal account performance summaries; A4 only after connector approval |
| `ad-copy-writer` | copy | A1 | Draft only; QA required |
| `audience-mapper` | strategy | A1 | Maps avatar and pains |
| `blog-strategist` | strategy | A1 | SEO and blog planning |
| `blog-writer` | copy | A1 | Draft only; QA required |
| `brainstorming` | strategy | A1 | Campaign and strategy ideation |
| `brand-guardian` | QA | A2 | Required for public output |
| `brand-strategy-interpreter` | strategy | A1 | Reads brand context |
| `brief-interpreter` | strategy | A1 | First routing skill |
| `content-strategist` | strategy | A1 | Campaign and content angle planning |
| `creative-director` | visual | A1 | Art direction; no generation by itself |
| `dm-copywriter` | copy/sales | A1 | Draft only; outbound requires approval |
| `email-copywriter` | copy | A1 | Draft only; outbound requires approval |
| `email-strategist` | strategy | A1 | Email planning |
| `format-architect` | strategy | A1 | Chooses format and structure |
| `image-prompt-architect` | visual | A1 | Prompt drafting; generation gated |
| `lead-enrichment` | lead | A2 | Internal enrichment; external writes gated |
| `lead-scrape-orchestrator` | lead | A2 | Lead supply planning and supervised scrape |
| `message-hierarchy-builder` | strategy | A1 | Persuasive structure |
| `notebooklm` | research | A2 | Verification and source grounding |
| `objection-handler` | sales | A1 | Draft only |
| `offer-engineer` | strategy/sales | A1 | Offer and package logic |
| `post-analytics` | analytics | A2 | Post-level performance learning |
| `product-description-writer` | copy/sales | A1 | Draft only; QA required |
| `sales-angle-writer` | sales | A1 | Sales angle selection |
| `seedance-Director` | video-generation | A1 | Seedance 2.0 video prompt direction; final public video generation remains approval-gated |
| `social-caption-writer` | copy | A1 | Draft only; QA required |
| `social-hook-writer` | copy | A1 | Draft only; QA required |
| `social-inbox-agent` | inbox | A3 | Draft/supervised replies only until adapted |
| `thailand-market-adapter` | localization | A1 | Thai market framing |
| `thai-language-qa` | QA | A2 | Required for public Thai output |
| `video-script-writer` | copy/video | A1 | Draft only; QA required |
| `visual-brief-builder` | visual | A1 | Production brief drafting |
| `website-copy-strategist` | strategy | A1 | Website/page strategy |
| `website-copywriter` | copy | A1 | Draft only; QA required |

## Support Skills

Support skills can remain available when called by a canonical workflow. They should not be exposed as primary Hermes choices.

`accessibility-compliance`, `agent-tools`, `apify-google-maps`, `audit-website`, `better-auth-best-practices`, `copywriting`, `cost-optimization`, `daily-briefing`, `daily-wrapup`, `defuddle`, `facebook-page-finder`, `feature-distribution-director`, `ffmpeg-analyse-video`, `final-packaging`, `find-skills`, `frontend-design`, `instagram-lead-scraper`, `json-canvas`, `knowledge-graph-reindex`, `linkedin-profile-scraper`, `mobile-ios-design`, `Nano-Banana-2`, `obsidian-bases`, `obsidian-cli`, `obsidian-markdown`, `post-publish-folder`, `prompt-master`, `receiving-code-review`, `remotion-best-practices`, `requesting-code-review`, `responsive-design`, `seasonal-campaign-director`, `seo-audit`, `skill-creator`, `superdesign`, `test-driven-development`, `ui-ux-pro-max`, `verification-before-completion`, `web-design-guidelines`.

## Adapt Before Production

These skills are useful but need GenLabs-specific rewrites, approval gates, dry-run modes, or placeholder cleanup.

`art-director-agent`, `carousel-publish`, `comment-responder`, `design-team`, `facebook-outreach`, `gemini-viral-shorts`, `infographic-publish`, `instagram-dm-sales-agent`, `instagram-engage`, `instantly-email`, `klap-generate-shorts`, `linkedin-connect`, `linkedin-connection-agent`, `linkedin-email-enrichment`, `linkedin-engage`, `linkedin-lead-enrichment`, `linkedin-message-agent`, `linkedin-notifications`, `linkedin-post`, `longform-publish-folder`, `marketing-team`, `nano-banana-image-gen`, `sales-team`, `short-publish`, `short-publish-folder`, `stories-publish`, `stories-publish-folder`, `twitter-engage`, `veo-video`, `vercel-react-native-skills`, `whatsapp-outreach`, `youtube-engage`, `youtube-to-viral-posts`, `youtube-upload`.

## Quarantine

Do not use these for GenLabs production until rewritten and approved.

`infographic-gen`, `longform-video-clone-edit`, `short-form-video-clone-edit`, `short-video`, `shorts-creatorclaw`, `stories-gen`, `wan-video-clone`, `youtube-to-heygen-longform`, `youtube-to-heygen-video`.

## Archive Candidates

Archive only after 30-day no-use review:

- `prompt-master-main` -> merge into `prompt-master`
- `thai-language-checker` -> merge into `thai-language-qa`

## QA Requirements

- Any public copy skill requires `thai-language-qa` and `brand-guardian`.
- Any visual generation skill requires image QA gates from `AGENTS.md`.
- Any publishing skill requires Airtable, media URL, caption, QA, and schedule preflight.
- Any outbound messaging skill requires human approval before send.

