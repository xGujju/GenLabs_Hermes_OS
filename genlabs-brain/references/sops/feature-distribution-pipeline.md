---
tags: [sop]
date: 2026-03-29
---

# SOP: Feature-to-Content Distribution Pipeline

Converts shipped GenLabs product features into blog articles, keyword expansions, social posts, and visual content. Chains `feature-distribution-director` with existing blog, social, and image pipelines.

Related SOPs: [[references/sops/blog-production-pipeline]] (blog downstream), [[references/sops/content-to-image-pipeline]] (image upstream), [[references/sops/image-generation-workflow]] (image downstream)

---

## Pipeline Overview

```
FEATURES.md change detected (vault protocol Step 9)
    |
    v
[1] SYNC — Read FEATURES.md → update features-snapshot.md → identify undistributed
    |
    v
[2] BRIEF — feature-distribution-director → Feature Content Brief
    |
    v (Sway reviews and approves brief)
    |
    v (parallel — all channels run simultaneously)
[3a] KEYWORDS — extract proposed keywords → append to keyword-bank.md
[3b] BLOG — brief → blog-strategist → full 8-stage blog pipeline
[3c] SOCIAL — brief → social-hook-writer → social-caption-writer → brand-guardian
[3d] IMAGE — brief → prompt-master → image-prompt-architect → generate
[3e] AD (optional) — brief → ad-copy-writer
    |
    v
[4] QA — brand-guardian on all outputs
    |
    v
[5] TRACK — update tracker.md per channel
    |
    v
[6] PUBLISH — blog via Airtable, social via Blotato, images to outputs/
```

---

## Stage 1: SYNC — Feature Detection + Snapshot Update

**Trigger:** Vault protocol Step 9 or manual "check for new features"

**Process:**
1. Read FEATURES.md from `/Users/sway/Documents/GitHub/GenLabs/FEATURES.md`
2. Compare "Recent Updates" table against `intelligence/product/features-snapshot.md` `last-synced:` date
3. If new features found:
   - Add to "Undistributed Features" table in features-snapshot.md
   - Add to "Full Feature Registry" with priority assessment
   - Update `last-synced:` date
4. If no new features: report "no new features since last sync"

**Change detection command:**
```bash
git -C /Users/sway/Documents/GitHub/GenLabs log --oneline -5 -- FEATURES.md
```

Compare most recent commit date against `last-synced:` frontmatter value.

---

## Stage 2: BRIEF — Feature Content Brief Generation

**Skill:** `feature-distribution-director`
**Reads:** [[intelligence/product/features-snapshot]], [[references/keyword-bank]], [[quick-reference/brand-at-a-glance]], [[quick-reference/audience-at-a-glance]], [[growth/marketing/content-pillars]], [[references/content-format-taxonomy]]

1. Select feature from Undistributed Features queue (or Sway specifies one)
2. Run `feature-distribution-director` → produces Feature Content Brief with 7 sections:
   - Audience (avatar, pain, dream outcome)
   - Message (main claim, support points, proof direction)
   - Keyword expansion (proposed new Thai keywords)
   - Blog spec (topic, pillar, slug, keywords)
   - Social spec (angle, formats, hooks, channel priority)
   - Visual spec (image concept, production class / `meta.post_type`, `meta.text_mode`, ratio)
   - Ad spec (optional — high-commercial-value features only)
3. Call `prompt-master` 3 times:
   - PM-1: Blog writing prompt (seeds blog-strategist)
   - PM-2: Social content prompt (seeds hook-writer + caption-writer)
   - PM-3: Image generation prompt (seeds image-prompt-architect)

**Output:** Complete Feature Content Brief + 3 Prompt Master outputs

**Gate:** Sway reviews and approves before any downstream execution.

---

## Stage 3a: KEYWORDS — Keyword Bank Expansion

**After approval:**

1. Review proposed keywords from the brief's KEYWORD EXPANSION section
2. For each proposed keyword:
   - If confirmed (Ubersuggest data available): add to keyword-bank.md in appropriate tier with volume data
   - If unverified (no search data): add to keyword-bank.md with `status: proposed` flag
3. Update keyword clusters if the feature creates a new cluster
4. Flag any keywords that overlap with existing entries (strengthen, not duplicate)

**File:** [[references/keyword-bank]]
**Gate:** Sway confirms before appending — never auto-write to keyword-bank

---

## Stage 3b: BLOG — Feature Blog Article

**Feed:** Blog spec from Feature Content Brief → `blog-strategist`

The blog-strategist receives a pre-built Stage 1 brief (topic, pillar, keywords, avatar, angle already determined). This skips the keyword research step and goes directly to article structuring.

Then follows the standard 8-stage blog pipeline:
1. ~~Research~~ (pre-done by feature-distribution-director)
2. Audience + Brand Frame (audience-mapper + brand-strategy-interpreter)
3. Message Structure (message-hierarchy-builder)
4. Write (blog-writer)
5. QA (thai-language-qa → brand-guardian)
6. Cover Image (creative-director → image-prompt-architect, 16:9)
7. Publish (Airtable → website sync)
8. Repurpose (carousel + videos + social + email + DM)

**SOP:** [[references/sops/blog-production-pipeline]]

---

## Stage 3c: SOCIAL — Feature Announcement Posts

**Feed:** Social spec from Feature Content Brief → social pipeline

1. `social-hook-writer` — uses hook directions from brief, avatar context, Thai-first
2. `social-caption-writer` — full caption per platform (IG, FB, TikTok)
3. `thai-language-qa` — Thai fluency check
4. `brand-guardian` — final QA gate
5. `final-packaging` — clean deliverable

**Post types per feature:**
- 1 feature announcement post (carousel or single image)
- 1 demo/before-after post (if feature is visual)
- 1 founder insight post ("why we built this")

**Formats:** Selected from `references/content-format-taxonomy.md` by the brief

---

## Stage 3d: IMAGE — Feature Announcement Visual

**Feed:** Visual spec from Feature Content Brief → prompt-master → image pipeline

1. `prompt-master` (PM-3) → optimized image generation prompt
2. `image-prompt-architect` → full JSON prompt (cinematic 3D vocabulary)
3. `generate_image.py` → image

**Rules:**
- Social announcement: 3:4 (feed) or 9:16 (Reels/Stories)
- Blog cover: 16:9 (handled by the blog pipeline Stage 6 cover rules)
- Route the final prompt through the current production-class system: use the visual spec to choose the correct `meta.post_type`, then set `meta.text_mode` to `text-rendered-in-image`, `text-rendered-in-image-minimal`, or `graphics-only-no-text` based on the actual brief rather than legacy mode labels.

---

## Stage 3e: AD — Feature Ad Copy (Optional)

**Only for high-commercial-value features** (AI Ad Generator, QuickGen, Brand Intelligence, AI Learning Engine)

**Feed:** Ad spec from Feature Content Brief → `ad-copy-writer`

1. `ad-copy-writer` → Facebook + TikTok ad copy
2. `brand-guardian` → QA
3. Output: hook, primary text, headline, CTA per platform

---

## Stage 4: QA — Brand Guardian Gate

All outputs from Stages 3a-3e pass through `brand-guardian` before publishing:
- Positioning correct?
- Dream outcome present?
- Proof included?
- Message hierarchy intact? (Pain → Speed → Output → Result)
- Thai natural?
- CTA clear?
- No AI hype language?

**If rejected:** Loop back to the relevant stage with revision notes.

---

## Stage 5: TRACK — Update Distribution Tracker

After each channel is completed:

1. Update `projects/feature-distribution/tracker.md`:
   - Set channel status: `pending` → `draft` → `published`
   - Set overall status: `queued` → `in-progress` → `done`
2. Update `intelligence/product/features-snapshot.md`:
   - Update channel columns in Full Feature Registry

---

## Stage 6: PUBLISH

| Channel | Publishing Method |
|---------|-------------------|
| Blog | Airtable MCP → GenLabs app sync → live at /blog/{slug} |
| Social | Blotato MCP → scheduled to IG/FB/TikTok |
| Images | outputs/images/ → R2 upload or GitHub raw URL |
| Keywords | Appended to keyword-bank.md (manual) |
| Ads | Saved for ad campaign launch (manual) |

---

## Backlog Strategy

21+ existing features have never been distributed. Process in this order:

**Phase 1 — Recent Updates (5 features):**
AI Image Transform, Airtable Blog Sync, Inspiration Board, Brand Intelligence, Learning Engine

**Phase 2 — High-Commercial Value (3 features):**
AI Ad Generator, QuickGen, Brand Kit

**Phase 3 — Bundles (3 bundles):**
Tool Suite (BG Removal + Upscaler + Enhancement + Smart Crop), Multi-Platform (Smart Crop + Resize), Pricing (Plans + Credits + Free Tier)

**Phase 4 — Remaining features as content calendar needs arise**

---

## Related notes

- [[intelligence/product/features-snapshot]]
- [[projects/feature-distribution/tracker]]
- [[references/sops/blog-production-pipeline]]
- [[references/keyword-bank]]
- [[growth/marketing/content-pillars]]
- [[growth/blog/blog-strategy]]
