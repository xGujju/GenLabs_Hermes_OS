---
tags: [sop]
date: 2026-03-28
---

# SOP: Content-to-Image Pipeline

End-to-end workflow from content idea to generated image. This SOP covers everything BEFORE the image generation workflow begins — the ideation, strategy, messaging, and brief layers that feed into prompt creation.

The image generation workflow ([[references/sops/image-generation-workflow]]) starts at Step 7 of this pipeline. This SOP documents Steps 1–6 — the upstream work that was previously implicit.

---

## Pipeline Overview

```
STEP 1: brief-interpreter (if rough request)
   ↓
STEP 2: brand-strategy-interpreter
   ↓
STEP 3: content-strategist + audience-mapper
   ↓
STEP 4: message-hierarchy-builder
   ↓
STEP 5: format-architect
   ↓
STEP 6: creative-director + visual-brief-builder
   ↓
STEP 7: image-prompt-architect
   ↓
STEP 8: NotebookLM verification gate
   ↓
STEP 9: generate_image.py
   ↓
STEP 10: Visual QA (creative-director + brand-guardian + thai-language-qa)
   ↓
STEP 11: Caption + packaging + tracking
```

Steps 7–11 are documented in [[references/sops/image-generation-workflow]].
Step 8 is documented in [[references/sops/notebooklm-verification]].
This SOP covers Steps 1–6.

---

## When to Use This SOP

Use the full pipeline (Steps 1–6) when:
- Creating new content from scratch (not from existing batch specs)
- Creating a themed series (e.g. "5 GenLabs Features")
- The request is rough or open-ended
- You need to decide WHAT to say before deciding HOW it looks

Skip to Step 6 when:
- Working from existing batch specs (post-tracker rows with embedded JSON prompts)
- The message, audience, and format are already defined
- You're regenerating a rejected image with a revised prompt

---

## Step 1 — Interpret the Brief

**Skill:** `brief-interpreter`
**When:** The request is rough, informal, multi-part, or missing key details.
**Skip if:** The request already specifies audience, channel, deliverable type, and angle.

**Input:** Raw request from Sway (e.g. "make 5 images for GenLabs features for social media")

**Output:** Structured brief with:
- Objective (what this content should achieve)
- Audience (which avatar or broad target)
- Channel (IG, TikTok, FB, etc.)
- Deliverable type (static image, carousel, reel, etc.)
- Core angle (what message thread to pull)
- Number of pieces
- Constraints (ratio, seasonal, category-specific)
- Product specificity level (generic GenLabs, category-specific, product-specific)

**Vault reads:**
- None required (this skill structures the request itself)

---

## Step 2 — Load Brand Context

**Skill:** `brand-strategy-interpreter`
**When:** Always. This is the first strategic skill in every pipeline.

**Input:** Structured brief from Step 1 (or clear request)

**Output:** Brand frame containing:
- Avatar identification (which of the 4 named avatars)
- Value proposition angle (which pillar: speed, scale, savings, quality, simplicity)
- Message angle selection
- Awareness stage of the target audience
- Proof direction (which proof points to use)
- Tone rules for this channel
- Warnings (things to avoid for this specific task)

**Vault reads:**
- [[quick-reference/brand-at-a-glance]]
- [[brand/value-proposition]]
- [[brand/positioning]]
- [[strategy/messaging/messaging-architecture]]

---

## Step 3 — Map Content Strategy + Audience

**Skills:** `content-strategist` + `audience-mapper` (run together)
**When:** Always for new content. These two skills inform WHAT to say and TO WHOM.

### content-strategist output:
- Content angles (3–5 options per series piece)
- Which content pillar each angle serves
- Format recommendations per angle
- CTA direction per angle
- How this content fits the broader funnel

**Vault reads:**
- [[growth/marketing/content-strategy]]
- [[growth/marketing/content-pillars]]
- [[references/content-format-taxonomy]]

### audience-mapper output:
- Target avatar identification (confirmed or refined from Step 2)
- Avatar-specific pain points relevant to this content
- Desired outcome the avatar seeks
- Best message angle for this avatar
- Trigger language that resonates
- Proof direction that matters to this avatar

**Vault reads:**
- [[strategy/audiences/audiences-index]]
- The specific avatar file (e.g. [[strategy/audiences/audience-solo-product-sellers]])
- [[strategy/audiences/audience-language-and-cultural-notes-thailand]]

### Seasonal check:
If the content is seasonal or near a Thai holiday, run `seasonal-campaign-director` here to get palette overrides, tone shifts, and seasonal hooks BEFORE proceeding.

**Vault reads for seasonal:**
- [[references/seasonal-events-calendar]]

---

## Step 4 — Build Message Hierarchy

**Skill:** `message-hierarchy-builder`
**When:** Always for text-heavy content (infographic, feature post, comparison, how-it-works). Optional for brand visual / statement posts with minimal text.

**Input:** Brand frame (Step 2) + content angle (Step 3) + audience pain/trigger (Step 3)

**Output:** Per image, a structured message containing:
- **Main claim** (1 sentence — the headline idea)
- **Support points** (2–3 proof elements backing the claim)
- **Proof direction** (specific numbers, testimonials, or demonstrations to use)
- **CTA direction** (what action the viewer should take)
- **Awareness stage match** (confirm the message matches the target stage)

This output directly feeds format-architect and creative-director.

**Vault reads:**
- [[strategy/messaging/messaging-pillars]]
- [[strategy/messaging/message-by-awareness-stage]]
- [[strategy/messaging/proof-and-claims]]
- [[references/thai-hook-bank]] (pull Thai hooks that match the message angle)
- [[references/category-headline-bank]] (pull Thai headlines if category-specific)

---

## Step 5 — Select Visual Format

**Skill:** `format-architect`
**When:** Always. This skill bridges messaging (WHAT to say) into layout structure (HOW to arrange it visually).

**Input:** Message hierarchy (Step 4) + content goal + channel

**Output:** Per image:
- **Format vessel** selected from [[references/content-format-taxonomy]] (e.g. "Split Lightning / Before-After", "Hub-and-Spoke", etc.)
- **Graphic type** determination: Infographic or Brand Visual (see [[references/infographic-layout-taxonomy]] vs [[references/brand-visual-taxonomy]])
- **Layout zone mapping** (what goes where — headline zone, proof zone, product zone, CTA zone)
- **On-image text** finalized in Thai (exact strings, pulled from hook bank or headline bank, refined for this specific message)
- **Ratio confirmation** (3:4 for feed, 9:16 for Reels/Stories/TikTok)

**Decision rules for graphic type:**
| Signal | Type |
|---|---|
| Shows features, steps, comparison, data | Infographic |
| Shows mood, energy, brand statement | Brand Visual |
| Has 3+ text elements, tables, icons | Infographic |
| Has 1–2 text lines, minimal copy | Brand Visual |

**Vault reads:**
- [[references/content-format-taxonomy]]
- [[references/infographic-layout-taxonomy]]
- [[references/brand-visual-taxonomy]]

---

## Step 6 — Creative Direction + Visual Brief

**Skills:** `creative-director` → `visual-brief-builder` (run in sequence)
**When:** Always. This is the last step before prompt writing.

### creative-director output:
- Visual mood and energy level
- Composition direction (which layout type from taxonomy)
- Color behavior (standard dark premium + orange glow, or seasonal override)
- Lighting direction
- Product representation mode (generic category, mixed family, specific hero)
- Text placement and hierarchy
- Commercial density check: minimum 3 content zones, less than 20% void
- Required content elements list
- Logo handling (default: logo-added-in-post)

**Vault reads:**
- [[strategy/visual/visual-identity]]
- [[strategy/visual/color-system]]
- [[strategy/visual/imagery-direction]]
- [[strategy/visual/brand-do-and-dont]]
- [[strategy/visual/layout-system]]
- [[strategy/visual/graphic-language]]
- [[references/examples/]] (compare against approved outputs)

### visual-brief-builder output:
Production-ready brief containing ALL information needed for prompt writing:
- **Objective:** What this image must achieve
- **Format:** Ratio, platform, graphic type (infographic/brand visual)
- **Layout type:** Specific taxonomy type selected
- **Composition zones:** What goes in each zone (product, text, icons, proof elements)
- **Text hierarchy:** Exact Thai strings with placement (headline, subline, CTA, feature labels)
- **Style direction:** Rendering approach (Octane/UE5), material treatment, glow behavior
- **Product representation:** What products appear, how they're shown
- **Color:** Hex values, glow source behavior for this specific layout
- **Density check result:** Confirmed 3+ zones, <20% void
- **Category subtype:** If applicable, which subtype and product family (not stereotype default)
- **Seasonal overrides:** If applicable, palette/tone from seasonal-campaign-director

**Vault reads:**
- All visual strategy files (same as creative-director)
- [[references/category-product-map]]
- [[references/category-subtype-map]]

---

## After Step 6 — Hand Off to Image Generation Pipeline

The visual brief from Step 6 feeds directly into:

**Step 7:** `image-prompt-architect` — writes the structured JSON prompt
- Routes through the current production-class system (`meta.post_type`) instead of legacy mode labels
- Uses `meta.text_mode` to lock the typography path: `text-rendered-in-image`, `text-rendered-in-image-minimal`, or `graphics-only-no-text`
- Uses [[references/prompt-vocabulary]] for rendering language
- Uses [[references/json-prompt-schema]] for JSON structure

**Step 8:** NotebookLM verification gate ([[references/sops/notebooklm-verification]])

**Steps 9–11:** Generation, QA, caption, packaging ([[references/sops/image-generation-workflow]])

---

## For Batch Series (Multiple Images)

When creating a themed series (e.g. "5 GenLabs Features"):

1. Run Steps 1–3 **once** for the entire series (shared brief, brand context, audience)
2. Run Step 4 **per image** (each image gets its own message hierarchy)
3. Run Step 5 **per image** (each image may use a different format/layout)
4. Run Step 6 **per image** (each image gets its own visual brief)
5. Run Steps 7–8 **per image** (each prompt verified individually)
6. Run Steps 9–11 in batch (generate all, then QA all)

This ensures strategic consistency across the series while allowing visual variety.

---

## Quick Reference: Skill Chain

| Step | Skill | Input from | Output feeds |
|---|---|---|---|
| 1 | brief-interpreter | Raw request | Step 2 |
| 2 | brand-strategy-interpreter | Structured brief | Steps 3, 4, 6 |
| 3 | content-strategist + audience-mapper | Brand frame | Steps 4, 5 |
| 3s | seasonal-campaign-director (if seasonal) | Event + category | Step 6 |
| 4 | message-hierarchy-builder | Brand frame + content angle + audience | Steps 5, 6 |
| 5 | format-architect | Message hierarchy + channel | Step 6 |
| 6 | creative-director → visual-brief-builder | All upstream outputs | Step 7 |
| 7 | image-prompt-architect | Visual brief | Step 8 |
| 8 | NotebookLM verification | JSON prompt | Step 9 |
| 9 | generate_image.py | Verified prompt | Step 10 |
| 10 | creative-director + brand-guardian + thai-language-qa | Generated image | Step 11 |
| 11 | social-caption-writer → final-packaging | Approved image | Publishing |

---

## Common Mistakes This Pipeline Prevents

| Mistake | Which step catches it |
|---|---|
| Writing prompts without knowing the target avatar | Step 3 (audience-mapper) |
| Defaulting to the same layout every time | Step 5 (format-architect selects from 40 types) |
| Thai text that sounds robotic or translated | Step 4 (hook bank + headline bank provide natural Thai) |
| GenLabs positioned as product seller or client service business instead of creative service | Step 2 (brand-strategy-interpreter) + Step 8 (NLM verification) |
| Wrong seasonal palette | Step 3s (seasonal-campaign-director) |
| Category defaulting to stereotype product | Step 6 (visual-brief-builder checks subtype map) |
| Flat 2D composition instead of cinematic 3D | Step 7 (image-prompt-architect enforces vocabulary) |
| Missing content zones / too much void | Step 6 (creative-director density check) |
| Skipping brand voice rules | Step 10 (brand-guardian final gate) |

---

## Related notes
- [[references/sops/image-generation-workflow]]
- [[references/sops/notebooklm-verification]]
- [[references/content-format-taxonomy]]
- [[references/brand-visual-taxonomy]]
- [[references/infographic-layout-taxonomy]]
- [[references/thai-hook-bank]]
- [[references/category-headline-bank]]
- [[references/prompt-vocabulary]]
- [[references/json-prompt-schema]]
- [[strategy/visual/visual-identity]]
- [[growth/marketing/content-pillars]]
- [[growth/marketing/content-strategy]]
