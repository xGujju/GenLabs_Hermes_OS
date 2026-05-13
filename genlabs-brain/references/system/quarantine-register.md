---
tags: [system, quarantine, Hermes]
status: active
last-updated: 2026-05-01
---

# Quarantine Register

This register classifies duplicated, imported, generic, or unsafe automation before anything is moved or deleted. Do not archive until after a 30-day Hermes pilot and explicit approval.

## Live Inventory Snapshot

| Area | Count | Notes |
|---|---:|---|
| `.agents/skills` | 120 | Canonical skill tree |
| `.claude/skills` | 119 | Compatibility mirror |
| `.claude/workflows` | 25 | Legacy workflow files |
| `.agents/workflows` | 6 | Canonical Hermes workflow files after cleanup |

Skill tree mismatch:

| Item | Location | Reason | Current Status | Required Fix | Recommended Outcome |
|---|---|---|---|---|---|
| `ffmpeg-analyse-video` | `.agents/skills/ffmpeg-analyse-video` | Exists only in `.agents`; no `.claude` mirror | support | Keep as analysis helper; document only if workflows call it | Keep canonical only |

## High-Priority Quarantine and Adapt List

| Item | Location | Reason | Current Status | Required Fix | Recommended Outcome |
|---|---|---|---|---|---|
| `stories-gen` | `.agents/skills/stories-gen`, `.claude/skills/stories-gen` | Samoa travel examples and persona placeholders | quarantine | Rewrite for GenLabs product-business promotion or retire | Quarantine until adapted |
| `short-video` | `.agents/skills/short-video`, `.claude/skills/short-video` | Samoa tourism pipeline and persona placeholders | quarantine | Replace topic bank, prompts, and sidecar paths | Quarantine until adapted |
| `infographic-gen` | `.agents/skills/infographic-gen`, `.claude/skills/infographic-gen` | Samoa news and travel pipeline | quarantine | Rewrite for GenLabs market education and product-business pain points | Quarantine until adapted |
| `shorts-creatorclaw` | `.agents/skills/shorts-creatorclaw`, `.claude/skills/shorts-creatorclaw` | CreatorClaw naming and assumptions | quarantine | Rename, rewrite brand assumptions, prove GenLabs use case | Archive candidate unless needed |
| `wan-video-clone` | `.agents/skills/wan-video-clone`, `.claude/skills/wan-video-clone` | Kevin/Kev's Assistant face and voice cloning | quarantine | Remove unrelated identity assumptions; legal/safety review | Quarantine |
| `longform-video-clone-edit` | `.agents/skills/longform-video-clone-edit`, `.claude/skills/longform-video-clone-edit` | Cloning pipeline needs rights and brand review | quarantine | Add source-rights gate and GenLabs use case | Quarantine |
| `short-form-video-clone-edit` | `.agents/skills/short-form-video-clone-edit`, `.claude/skills/short-form-video-clone-edit` | Cloning pipeline needs rights and brand review | quarantine | Add source-rights gate and GenLabs use case | Quarantine |
| `youtube-to-heygen-longform` | `.agents/skills/youtube-to-heygen-longform`, `.claude/skills/youtube-to-heygen-longform` | Source-video repurposing risk | quarantine | Add rights, attribution, and GenLabs positioning gates | Quarantine |
| `youtube-to-heygen-video` | `.agents/skills/youtube-to-heygen-video`, `.claude/skills/youtube-to-heygen-video` | Source-video repurposing risk | quarantine | Add rights, attribution, and GenLabs positioning gates | Quarantine |
| `youtube-to-viral-posts` | `.agents/skills/youtube-to-viral-posts`, `.claude/skills/youtube-to-viral-posts` | Generic viral content flow | adapt | Rewrite for GenLabs educational distribution | Support only after adapted |
| `gemini-viral-shorts` | `.agents/skills/gemini-viral-shorts`, `.claude/skills/gemini-viral-shorts` | Generic viral repurposing | adapt | Add GenLabs framing and source-rights gate | Support only |
| `klap-generate-shorts` | `.agents/skills/klap-generate-shorts`, `.claude/skills/klap-generate-shorts` | Tool wrapper without GenLabs governance | adapt | Add source-rights, QA, and approval gates | Support only |
| `youtube-upload` | `.agents/skills/youtube-upload`, `.claude/skills/youtube-upload` | Kev's Assistant and CreatorOS examples | adapt | Replace examples, add GenLabs preflight | Support after adapted |
| `linkedin-message-agent` | `.agents/skills/linkedin-message-agent`, `.claude/skills/linkedin-message-agent` | CreatorOS/Kev response defaults | quarantine | Rewrite reply persona, approval, CRM memory | Adapt into inbox workflow |
| `linkedin-engage` | `.agents/skills/linkedin-engage`, `.claude/skills/linkedin-engage` | Kevin/Kev's Assistant defaults | adapt | Rewrite commenter defaults, add approval | Support only |
| `twitter-engage` | `.agents/skills/twitter-engage`, `.claude/skills/twitter-engage` | Kev's Assistant defaults | adapt | Rewrite commenter defaults, add approval | Support only |
| `youtube-engage` | `.agents/skills/youtube-engage`, `.claude/skills/youtube-engage` | Kev's Assistant defaults | adapt | Rewrite commenter defaults, add approval | Support only |
| `comment-responder` | `.agents/skills/comment-responder`, `.claude/skills/comment-responder` | Academy CTA and auto-response behavior | adapt | Replace CTA, require supervised replies | Merge into inbox workflow |
| `carousel-publish` | `.agents/skills/carousel-publish`, `.claude/skills/carousel-publish` | Persona placeholders | adapt | Replace placeholders, add GenLabs preflight | Merge into publish operator |
| `infographic-publish` | `.agents/skills/infographic-publish`, `.claude/skills/infographic-publish` | Persona placeholders | adapt | Replace placeholders, add GenLabs preflight | Merge into publish operator |
| `short-publish` | `.agents/skills/short-publish`, `.claude/skills/short-publish` | Persona placeholders | adapt | Replace placeholders, add GenLabs preflight | Merge into publish operator |
| `stories-publish` | `.agents/skills/stories-publish`, `.claude/skills/stories-publish` | Persona placeholders | adapt | Replace placeholders, add GenLabs preflight | Merge into publish operator |
| `social-inbox-agent` | `.agents/skills/social-inbox-agent`, `.claude/skills/social-inbox-agent` | Persona placeholder and external reply behavior | adapt | Keep draft-only until persona and approval gates are fixed | Supervised active after fix |
| `nano-banana-image-gen` | `.agents/skills/nano-banana-image-gen`, `.claude/skills/nano-banana-image-gen` | Persona placeholder and unrelated reference image assumptions | adapt | Convert to GenLabs product/business visual mode | Support after adapted |
| `veo-video` | `.agents/skills/veo-video`, `.claude/skills/veo-video` | Kev's Assistant examples | adapt | Replace examples and add video QA gate | Support after adapted |
| `prompt-master-main` | `.agents/skills/prompt-master-main`, `.claude/skills/prompt-master-main` | Duplicate of `prompt-master` | archive-candidate | Confirm no references after 30 days | Archive candidate |
| `thai-language-checker` | `.agents/skills/thai-language-checker`, `.claude/skills/thai-language-checker` | Duplicates `thai-language-qa` | archive-candidate | Merge any unique checks into `thai-language-qa` | Archive candidate |
| `marketing-team`, `sales-team`, `design-team` | `.agents/skills/*-team`, `.claude/skills/*-team` | Team routing should live in `growth-command-center` | support | Keep as compatibility notes only | Merge into routing docs |

## Safe Support Candidates

The following are not first-class Hermes workflows, but can remain support tools when called by a canonical workflow:

- `apify-google-maps`
- `facebook-page-finder`
- `instagram-lead-scraper`
- `linkedin-profile-scraper`
- `lead-enrichment`
- `post-publish-folder`
- `short-publish-folder`
- `stories-publish-folder`
- `longform-publish-folder`
- `account-analytics`
- `post-analytics`
- `knowledge-graph-reindex`
- `ffmpeg-analyse-video`
- `remotion-best-practices`
- `obsidian-cli`
- `obsidian-markdown`
- `obsidian-bases`

## Archive Rule

No file move has been approved yet. The next eligible archive review is after 30 days of Hermes pilot usage.

