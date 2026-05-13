---
tags: [system, integrations, Hermes]
status: canonical
last-updated: 2026-05-01
---

# Integration Registry

Machine-readable registry: `.agents/registry/integrations.yml`.

| System | Purpose | Used By | Credentials Source | Read Actions | Write Actions | Approval Required | Notes |
|---|---|---|---|---|---|---|---|
| Airtable Posts | Social content pipeline, QA fields, captions, media URLs | `content-factory`, `learning-and-governance-engine` | Environment/connector | Read post status, captions, media URLs, QA fields | Update drafts, QA notes, status, media URLs | Yes for status changes that trigger generation, scheduling, or publishing | Base `appyBRn0yYB5UufOu`, table `tblJmoiokkAtTwSOW` |
| Airtable Blog Posts | Blog pipeline | `seo-and-free-tools-engine` | Environment/connector | Read blog records | Update blog drafts/status | Yes for publish/status change | Table `tblh3eE3AMe9nCEDu` |
| Blotato/Late API | Social publishing and inbox adapters | `content-factory`, `inbox-and-relationship-engine` | Environment/connector | Read accounts, posts, comments, inbox where configured | Create posts, replies, schedule posts | Yes for all public posting and replies | GenLabs accounts: IG `37512`, TikTok `35464`, FB `24417`, YouTube `31634` |
| R2 | Asset hosting | `content-factory` | Environment | Read/check public asset URLs | Upload generated assets | Yes for public campaign asset upload unless task explicitly approves generation | URL must resolve before publish |
| NotebookLM | Research and verification | `growth-command-center`, `content-factory`, `learning-and-governance-engine` | CLI/session auth | Read sources, run verification prompts | Add sources when approved | Approval for adding/removing sources | Brain notebook `9945ea21-196a-4e91-881b-9503bd7620bb` |
| Remotion | Video rendering | `content-factory` | Local scripts/env | Read composition inputs | Render local videos | Approval before public generation/publishing | Render output still needs QA |
| fal.ai / Nano Banana | Image generation | `content-factory` | Environment | Read generation configs | Generate images | Approval before final public campaign generation | Must pass image QA gates |
| Grok / Kling / Veo / Seedance | Video generation | `content-factory` | Environment | Read generation configs | Generate videos | Approval before final public campaign generation | Source image ratio and video thumbnail must be checked |
| Instagram | Public content and DMs | `content-factory`, `revenue-engine`, `inbox-and-relationship-engine` | Blotato/Late/browser/session | Read comments, posts, metrics where allowed | Publish, reply, DM | Yes | Mass DM is A5 restricted |
| TikTok | Public content and metrics | `content-factory`, `learning-and-governance-engine` | Blotato/Late/browser/session | Read posts/metrics where allowed | Publish | Yes | No direct public action without preflight |
| Facebook | Public content, page discovery, messages | `content-factory`, `revenue-engine`, `inbox-and-relationship-engine` | Blotato/Late/browser/session | Read pages, comments, posts, messages where allowed | Publish, reply, message | Yes | Outbound messages supervised |
| YouTube | Shorts/video publishing and comments | `content-factory`, `inbox-and-relationship-engine` | Browser/API session | Read videos/comments | Upload/reply | Yes | Legacy `youtube-upload` must be adapted |
| LinkedIn | Leads, connection requests, messages | `revenue-engine`, `inbox-and-relationship-engine` | Browser/API session | Read profiles, notifications, inbox | Connect, message, comment, post | Yes | Existing skills contain non-GenLabs defaults; adapt before use |
| Instantly | Cold email | `revenue-engine` | Environment/API key | Read campaigns/leads | Upload leads, send campaigns | A5 restricted | No mass send without explicit approval |
| Apify | Lead scraping | `revenue-engine` | Environment/API key | Run/read scrape results | Store/export leads | Approval for high-volume runs | Follow platform limits and ToS |

