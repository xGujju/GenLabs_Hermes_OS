---
tags: [sop]
date: 2026-03-29
---

# SOP: Blog Production Pipeline

End-to-end workflow from rough topic idea to live SEO-optimized blog post on genlabs.in.th. Chains 11 skills across 8 stages. Covers research, writing, QA, image generation, Airtable publishing, and content repurposing.

Related SOPs: [[references/sops/content-to-image-pipeline]] (image upstream), [[references/sops/image-generation-workflow]] (image downstream), [[references/sops/notebooklm-verification]] (QA gate)

---

## Skill Chain Summary

```
Sway: "Write about X"
    |
    v
[1] blog-strategist ——→ Topic brief, pillar, SEO angle, slug
    |
    v (parallel)
[2] audience-mapper ——→ Avatar, pain, desired outcome
    brand-strategy-interpreter ——→ Brand frame, value prop, message angle
    |
    v
[3] message-hierarchy-builder ——→ Main claim, support points, proof, CTA direction
    |
    v
[4] blog-writer ——→ Full bilingual draft (Thai-first) + SEO metadata
    |
    v
[5] thai-language-qa ——→ Clean Thai copy
    brand-guardian ——→ APPROVED or REVISE
    |
    v
[6] creative-director + image-prompt-architect ——→ 16:9 cover image (in-image text by default, no logo)
    generate_image.py ——→ Image file
    |
    v
[7] Airtable MCP (create record) ——→ GenLabs app sync ——→ Live at /blog/{slug}
    |
    v
[8] Repurpose: carousel + 3 videos + 5 social posts + email + DM + lead magnet
```

---

## Stage 1: RESEARCH — Topic Selection + SEO Angle

**Skill:** `blog-strategist`
**Reads:** [[references/keyword-bank]], [[growth/blog/blog-strategy]], [[growth/blog/blog-pillars]], [[quick-reference/brand-at-a-glance]]

1. Check `references/keyword-bank.md` Priority Queue for the highest-opportunity keyword that matches the content goal. Use as primary keyword. Select 2-3 secondary keywords from the same cluster.
2. Match topic to one of the 5 pillars (production pain, category content, platform-specific, seasonal commerce, creative strategy)
3. Identify the buyer-intent search angle (what would the target audience Google?)
4. Pick article format from [[growth/blog/blog-format-sop]]
5. Propose slug, working title, and target keywords
6. Flag repurposing potential from [[growth/blog/blog-repurposing-engine]]

**Output:** Structured brief — topic, pillar, search angle, article format, slug, target keywords, repurposing hooks

**SEO decisions made here:**
- Primary keyword (Thai) from keyword-bank + secondary keywords from same cluster
- Search intent match (informational vs commercial)
- Slug structure (URL-friendly, keyword-rich)
- Category: `how-to` | `use-case` | `tips` | `update` | `case-study`

---

## Stage 2: AUDIENCE + BRAND FRAME

**Skills:** `audience-mapper` + `brand-strategy-interpreter` (run in parallel)
**Reads:** [[quick-reference/audience-at-a-glance]], [[strategy/audiences/audiences-index]], [[brand/brand-strategy]], [[brand/positioning]], [[brand/value-proposition]], [[strategy/messaging/messaging-architecture]]

1. `audience-mapper`: Match to avatar (solo-product-sellers, growing-sme-owners, freelancers-social-media-managers, small-agencies). Extract pain, desired outcome, trigger language, best message angle.
2. `brand-strategy-interpreter`: Pull brand frame, value prop, message angle (speed/scale/savings/quality/simplicity), proof direction, tone warnings.

**Output:** Avatar profile + brand frame + message angle + proof direction

---

## Stage 3: MESSAGE STRUCTURE

**Skill:** `message-hierarchy-builder`
**Reads:** [[strategy/messaging/messaging-pillars]], [[strategy/messaging/message-by-awareness-stage]], [[references/thai-hook-bank]], [[references/category-headline-bank]]

1. Structure: Main claim + 2-3 support points + proof direction + CTA direction
2. Match awareness stage (Unaware → Problem-aware → Solution-aware → Product-aware → Most-aware)
3. Select hook patterns from thai-hook-bank matching avatar + awareness stage

**Output:** Main claim, support points, proof direction, CTA direction, awareness stage

---

## Stage 4: WRITE — Bilingual Blog Draft

**Skill:** `blog-writer`
**Reads:** [[growth/blog/blog-format-sop]], [[brand/voice-and-tone]], [[brand/thai-language-governance]]

**Article structure (locked):**
1. Hook the pain
2. Reframe the problem
3. Practical framework
4. GenLabs fit (earn the pitch before pitching)
5. One CTA (no multiple options)

**Fields to produce:**

| Field | Rules |
|---|---|
| `content_th` | Thai-first, ~800-1500 words, Markdown |
| `content_en` | Adapted (not literal translation) |
| `title_th` + `title_en` | Clear, benefit-led |
| `excerpt_th` + `excerpt_en` | 2-3 sentence teaser |
| `meta_title_th` | Max 60 chars, keyword-front-loaded |
| `meta_title_en` | Max 60 chars |
| `meta_description_th` | Max 160 chars, includes CTA verb |
| `meta_description_en` | Max 160 chars |
| `tags` | Comma-separated |
| `marketplace_tags` | lazada, shopee, tiktok-shop, etc. |
| `category` | how-to, use-case, tips, update, case-study |

**Content rules:**
- Every section ties back to GenLabs — never generic marketing advice
- Message sequence: Pain → Speed → Output → Business Result
- One CTA only — links to `/pricing`
- Make it useful BEFORE pitching
- No hard stats unless confirmed from real data

---

## Stage 5: QA — Thai Language + Brand Guardian

**Skills:** `thai-language-qa` → `brand-guardian` (sequential)

**Step 5a — Thai Language QA:**
- Fix robotic Thai, forced translations, bilingual balance issues, tone mismatch
- Return corrected copy + QA notes

**Step 5b — Brand Guardian (final gate):**
- Positioning correct? (AI creative engine, not "design tool")
- Dream outcome present? (business result, not feature)
- Proof included? (directional, not fabricated)
- Message hierarchy intact? (Pain → Speed → Output → Result)
- Tone match? (educational + practical, not corporate)
- Thai natural? (conversational, not textbook)
- CTA clear? (one action, tied to benefit)
- No AI hype language? ("revolutionary", "game-changing" = hard block)

**If rejected:** Loop back to Stage 4 with revision notes. Do not proceed.

**Optional — NotebookLM Verification:**
- For posts making specific claims about GenLabs capabilities
- Run verification from [[references/sops/notebooklm-verification]]

---

## Stage 6: COVER IMAGE

**Skills:** `creative-director` → `image-prompt-architect`
**Reads:** [[strategy/visual/visual-identity]], [[strategy/visual/color-system]], [[references/brand-visual-taxonomy]], [[references/prompt-vocabulary]], [[references/json-prompt-schema]]

**Blog cover image rules (different from social posts):**
- Ratio: **16:9** (not 3:4 or 9:16)
- Recommended size: **1200x630px** minimum (OG tags)
- In-image text is allowed and now preferred when a short Thai cover headline improves clarity; keep it concise and structurally integrated
- **No logo** — logo is in site header
- Clean/minimal hero banner aesthetic
- `meta.text_mode: "text-rendered-in-image"` by default
- `meta.text_mode: "text-rendered-in-image-minimal"` for quieter covers
- `meta.text_mode: "graphics-only-no-text"` only when a text-free blog cover is intentionally desired
- `meta.logo_mode: "no-logo"`
- `meta.aspect_ratio: "16:9"`

**Generation:** `scripts/generate_image.py` with JSON prompt → raw image file
**No logo compositing needed for blog covers.**

---

## Stage 7: PUBLISH — Airtable → Website

**Tool:** Airtable MCP + GenLabs app sync

1. Create Airtable record via `mcp__airtable__create_records_for_table`:
   - Base: `appyBRn0yYB5UufOu`
   - Table: `Blog Posts` (`tblh3eE3AMe9nCEDu`)
   - All 18 fields from Stage 4
   - Cover image: Airtable attachment field
   - Status: `draft` or `published`

2. Trigger sync (admin panel "Sync from Airtable" button or POST `/api/admin/blog/airtable-sync`)

3. Sync auto-handles:
   - Downloads cover image → converts to WebP (quality 80) → saves to `/uploads/blog/`
   - Upserts to PostgreSQL `blog_posts` table (ON CONFLICT slug)
   - Sets `published_at` if status = 'published'
   - Sets `source` = 'airtable'

4. SEO auto-handled by app:
   - Sitemap.xml includes new post
   - JSON-LD Article + BreadcrumbList schemas generated
   - Canonical URL, OG tags, hreflang tags all populated
   - Related posts (3, same category) linked

**Output:** Live at `genlabs.in.th/blog/{slug}`

---

## Stage 8: REPURPOSE

**Source:** [[growth/blog/blog-repurposing-engine]]

Every strong blog produces:

| Output | Skill | Format |
|---|---|---|
| 1 carousel (5-7 slides) | `format-architect` → `image-prompt-architect` | 3:4 |
| 3 short video scripts | `video-script-writer` | 9:16 |
| 5 social posts | `social-caption-writer` + `social-hook-writer` | Caption text |
| 1 founder email | `email-copywriter` | Email body |
| 1 DM talking point | `dm-copywriter` | Message text |
| 1 lead magnet concept | `content-strategist` | Brief |

---

## CTA Strategy

**Rule:** One CTA per post. No multiple options. No passive CTAs.

**Placement:** End of article, after "GenLabs fit" section has earned the pitch.

**Patterns by awareness stage:**
- Problem-aware: "ลองสร้างภาพสินค้าชิ้นแรก" / "ลองทำภาพโปรบริการแรก" (Try creating your first product image / service promo)
- Solution-aware: "ดูตัวอย่างสไตล์ทั้งหมด" (See all styles)
- Product-aware: "เริ่มต้นเลย — 10 เครดิตแรก ฿99" (Start now — first 10 credits ฿99)

**Destination:** Always `/pricing`

**Voice:** Direct, action-oriented, short. Tied to benefit. Thai-first. Never passive.

---

## SEO Architecture (Built Into the App)

| Element | Implementation |
|---|---|
| Page title | `meta_title_th` (max 60 chars), server-injected |
| Meta description | `meta_description_th` (max 160 chars), server-injected |
| Canonical URL | `/blog/{slug}`, server-injected |
| OG image | Cover image or fallback, 1200x630 |
| JSON-LD | Article + BreadcrumbList, generated per post |
| Sitemap | Auto-includes published posts, hourly cache |
| robots.txt | Allows `/blog`, allows AI bots |
| hreflang | th, en, x-default |
| Internal links | Related posts (3, same category) |
| Bilingual | Thai/EN toggle, localStorage-persisted |

**Writer SEO responsibilities (Stage 4):**
- Front-load primary keyword in `meta_title_th`
- Include keyword naturally in first 100 words
- Use H2/H3 headings with keyword variations
- `meta_description_th` = mini-pitch with CTA verb
- Alt text describes image content (not keyword stuffing)
- Slug: short, keyword-rich, no filler words

---

## Feedback Loops

| Loop | Blog Impact |
|---|---|
| L1 — Rejection Analysis | Why drafts failed QA → Known Failure Patterns in blog-writer |
| L2 — Example Library | Winning posts → Proven Winners in blog-writer |
| L6 — Cross-Skill Grading | Which upstream skills produce good/bad inputs |
| L9 — Vocab Evolution | Refine messaging language based on resonance |

**Tracking files:**
- [[intelligence/content-performance/winning-copy]] — winning hooks, CTAs, angles
- [[intelligence/content-performance/rejection-patterns]] — what doesn't work
- [[intelligence/content-performance/qa-log]] — verification results
- Google Analytics via GTM (page views, scroll depth, CTA clicks)

---

## Airtable Table Reference

- **Base ID:** `appyBRn0yYB5UufOu`
- **Table:** Blog Posts (`tblh3eE3AMe9nCEDu`)
- **18 fields:** slug, title_th, title_en, excerpt_th, excerpt_en, content_th, content_en, meta_title_th, meta_title_en, meta_description_th, meta_description_en, cover_image (attachment), cover_image_alt_th, cover_image_alt_en, category (single select), tags, marketplace_tags, status (single select: draft/published)

## Related notes

- [[growth/blog/blog-strategy]]
- [[growth/blog/blog-pillars]]
- [[growth/blog/blog-format-sop]]
- [[growth/blog/blog-repurposing-engine]]
- [[references/sops/content-to-image-pipeline]]
- [[references/sops/image-generation-workflow]]
- [[references/sops/notebooklm-verification]]
- [[brand/voice-and-tone]]
- [[brand/thai-language-governance]]
