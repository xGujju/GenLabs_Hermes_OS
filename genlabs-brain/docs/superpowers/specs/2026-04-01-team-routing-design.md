# Team Routing System — Design Spec
_Date: 2026-04-01_

## Problem

GenLabs Brain has 44+ skills and 23 workflows. Addressing them requires knowing technical names like `social-caption-writer` or `cross-platform-publisher`. Sway thinks in team terms — Marketing, Design, Sales — not skill names. The system should work the way Sway speaks.

## Goal

Let Sway address departments naturally ("Marketing team, post about X") and have Claude automatically route to the right skills and workflows without needing technical names.

## Solution

Two layers that work together:

### Layer 1 — CLAUDE.md Team Routing Rule (always active)

A new **Team Routing** section in CLAUDE.md that:
- Defines three teams with their exact skill and workflow rosters
- Establishes natural-language trigger patterns for each team
- Sets auto-coordination rules for cross-team requests
- Provides Claude with routing logic for ambiguous requests

This is the primary layer — it means team routing "just works" from natural conversation without Sway doing anything special.

### Layer 2 — Three Team Skills (explicit entry points)

Three new skills that act as department head briefings:
- `.claude/skills/marketing-team/SKILL.md`
- `.claude/skills/design-team/SKILL.md`
- `.claude/skills/sales-team/SKILL.md`

Used when:
- Sway wants to be explicit: "Marketing team:" prefix
- Context is ambiguous and Claude needs team context loaded
- Sway wants to understand what a team can do ("What can Design team do?")

---

## Team Definitions

### Marketing Team
**What they do:** Content creation, social media, copywriting, advertising copy, blog, video scripts

**Skills:**
- `social-caption-writer` — Instagram/Facebook/TikTok captions
- `social-hook-writer` — Opening hooks for all social content
- `video-script-writer` — TikTok/Reels video scripts
- `blog-writer` — Long-form SEO blog articles
- `blog-strategist` — Blog topic and angle planning
- `content-strategist` — Content pillars, angles, campaign direction
- `founder-content-strategist` — Founder-led content and thought leadership
- `ad-copy-writer` — Facebook/TikTok paid ad copy
- `website-copywriter` — Website and landing page copy
- `copywriting` — General copy for any channel
- `email-copywriter` — Lifecycle and campaign emails

**Workflows:**
- `single-platform-publisher` — Single channel post (IG/FB/TikTok/YouTube)
- `cross-platform-publisher` — All 4 channels simultaneously
- `founder-publisher` — Founder post
- `video-scriptwriter` — Pre-production video script
- `carousel-publisher` — Carousel post (3–6 slides)
- `copy-approvals-writer` — Batch copy for Airtable-approved posts
- `blog-writer` — Full blog post pipeline
- `blog-repurposer` — Repurpose article → social + email
- `website-page-writer` — Use-case page copy

**Natural-language triggers:** "post about", "write a caption", "social post", "blog about", "ad copy", "video script", "website copy", "content for", "carousel about", "marketing team"

---

### Design Team
**What they do:** Visual creation, image generation, creative direction, brand graphics, infographics

**Skills:**
- `creative-director` — Visual direction, mood, composition, campaign look
- `image-prompt-architect` — AI image generation prompts (JSON schema)
- `visual-brief-builder` — Production-ready visual briefs
- `art-director-agent` — Art direction expertise
- `prompt-master` — Optimized prompts for any AI tool
- `format-architect` — Translates message into visual layout structures
- `brand-guardian` — Final visual quality gate

**Workflows:**
- `brand-visual-creator` — Brand statement graphics
- `infographic-creator` — Explanatory infographics
- `notebooklm-infographic-publisher` — NotebookLM infographic → resize → video → publish
- `seasonal-campaign-publisher` — Seasonal event visual + post

**Natural-language triggers:** "make a visual", "create an image", "design", "graphic for", "infographic", "brand visual", "creative for", "art direct", "design team"

---

### Sales Team
**What they do:** DMs, emails, outreach sequences, offers, product descriptions, conversion copy

**Skills:**
- `dm-copywriter` — Cold DM, follow-up, partnership messages
- `email-copywriter` — Welcome, promo, win-back, activation emails
- `email-strategist` — Email type and objective planning
- `sales-angle-writer` — Sales angle selection + pitch copy
- `objection-handler` — Objection neutralization scripts
- `offer-engineer` — Offer stack construction (Hormozi framework)
- `product-description-writer` — Shopee/Lazada/website product copy
- `message-hierarchy-builder` — Persuasion structure (claim → proof → CTA)

**Workflows:**
- `dm-outreach-writer` — DM outreach sequence (3 messages + objection scripts)
- `paid-ad-writer` — Facebook/TikTok ad set (2 variants)
- `promo-email-writer` — Promotional campaign email
- `welcome-email-writer` — Welcome/activation email
- `winback-email-writer` — Win-back email for churned users
- `product-description-writer` — Product description pipeline

**Natural-language triggers:** "DM for", "outreach to", "email for", "win-back", "product description", "ad for", "offer for", "sales copy", "pitch for", "sales team"

---

### Shared Context (all teams)
Always loaded regardless of team:
- `audience-mapper` — Right audience bucket + message angle
- `brand-strategy-interpreter` — Brand frame, value prop, tone rules
- `thai-language-qa` — Thai language final QA
- `thailand-market-adapter` — Thai market cultural adaptation
- `brief-interpreter` — Turns rough requests into structured briefs

---

## Routing Logic

### Single team
Sway says: "Marketing team, write a post about our resize feature"
→ Claude identifies: Marketing → content request → `cross-platform-publisher` (most complete)

### Explicit team + task
Sway says: "Design team, infographic about AI product photography"
→ Claude identifies: Design → infographic → `infographic-creator`

### Multi-team auto-coordination
Sway says: "Post about our new pricing — make it look good"
→ Claude identifies: content + visual = Marketing + Design → `cross-platform-publisher` (chains both internally)

### Ambiguous (no team mentioned, but clear task)
Sway says: "Write a DM sequence for beauty brand owners"
→ Matches Sales triggers → `dm-outreach-writer`

### Truly ambiguous
Sway says: "Do the thing for X"
→ Claude asks one clarifying question before routing

---

## What Changes

1. **CLAUDE.md** — New "Team Routing" section added (after Workflows section)
2. **3 new skill files:**
   - `.claude/skills/marketing-team/SKILL.md`
   - `.claude/skills/design-team/SKILL.md`
   - `.claude/skills/sales-team/SKILL.md`
3. **No existing files modified** — skills and workflows unchanged

---

## Verification

- Say "Marketing team, post about [topic]" — Claude routes to correct workflow without asking for skill names
- Say "Design team, make a visual for [topic]" — routes to brand-visual-creator or infographic-creator
- Say "Sales team, DM for [avatar]" — routes to dm-outreach-writer
- Say "Marketing and Design, full post for [topic]" — auto-coordinates both teams
- Say "Marketing team:" — Claude describes what Marketing can do (roster loads from skill)
