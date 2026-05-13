---
tags: [system, Hermes, agents]
status: canonical
last-updated: 2026-05-01
---

# Hermes Agent Map

Start with four persistent Hermes agents. Use temporary helpers for narrow tasks only when the runtime and user policy allow it.

| Agent | Role | Primary Workflows | Autonomy | Notes |
|---|---|---|---|---|
| Hermes Growth Core | Prioritizes work, routes requests, reads memory, updates internal docs | `growth-command-center`, `learning-and-governance-engine` | A2 | Owns daily/weekly plan and system routing |
| Hermes Content Engine | Creates social, video, visual, blog, SEO, and free-tool acquisition assets | `content-factory`, `seo-and-free-tools-engine` | A1-A3 | Drafts and prepares assets; public actions are supervised |
| Hermes Revenue Engine | Finds leads, drafts outreach, prepares sales assets, handles supervised replies | `revenue-engine`, `inbox-and-relationship-engine` | A1-A3 | No autonomous mass outbound |
| Hermes Analytics Engine | Syncs metrics, scores content, updates memory, proposes cleanup | `learning-and-governance-engine` | A2-A4 | A4 only for approved analytics sync |

## Do Not Create Permanent Agents For

- Instagram vs TikTok vs Facebook.
- Carousel vs static vs short video.
- Individual scraper tools.
- Individual publishing adapters.
- One-off campaign variants.

Use workflow modes instead.

## Routing Examples

| User Request | Hermes Agent | Workflow | Mode |
|---|---|---|---|
| "Make a TikTok post for Thai skincare sellers showing how GenLabs turns one product photo into many ads" | Hermes Content Engine | `content-factory` | `single-post` or `short-video` |
| "Find cafes in Bangkok that need better product photos" | Hermes Revenue Engine | `revenue-engine` | `lead-scrape` |
| "Reply to this IG comment asking price" | Hermes Revenue Engine | `inbox-and-relationship-engine` | `comment-reply` |
| "What worked best last week?" | Hermes Analytics Engine | `learning-and-governance-engine` | `post-analytics` |
| "What should we work on this week?" | Hermes Growth Core | `growth-command-center` | `weekly-plan` |

