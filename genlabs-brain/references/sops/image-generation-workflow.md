---
tags: [sop]
date: 2026-03-27
---

# SOP: Image Generation Workflow

Step-by-step process for generating, saving, and tracking content through the GenLabs production pipeline. Image generation uses fal.ai nano-banana-2; video conversion uses fal.ai xai/grok-imagine-video. Every post published to social media is a 10-second video — no plain image uploads.

**Upstream SOP:** For new content (not from existing batch specs), run [[references/sops/content-to-image-pipeline]] Steps 1–6 first. That pipeline covers ideation, strategy, messaging, and briefing — everything that feeds into the prompt creation below.

## Before You Start (One-Time Setup)

1. Install Python dependencies: `pip install -r scripts/requirements.txt`
2. Set image API key: `export FAL_KEY=your_api_key_here`
3. Set video API key: add `FAL_KEY=your_api_key_here` to `.env` at vault root (same as image generation)
4. Verify folder structure exists: `outputs/images/social-media/` and `outputs/videos/social-media/`

---

## Social Media Post Pipeline (Batch Production)

### Step 1 — Pick a post

Open [[projects/500-posts/post-tracker]] and find a post with status `draft` or `ready`.

Note the post ID, channel, ratio, and any notes.

### Step 1b — Spec verification (MANDATORY before any generation)

Batch spec files contain draft briefs and embedded prompts written at a point in time. Before spending any API credits, verify the spec is still aligned with current brand strategy and skill standards.

Read the post spec from the batch file (e.g. `projects/500-posts/batch-01-beauty.md`), then run:

1. **`brand-strategy-interpreter`** — confirm the spec's message angle, value prop framing, and tone still match current brand positioning. Flag any drift.
2. **`audience-mapper`** — confirm the target avatar and awareness stage are correctly matched to the post's theme. Flag if avatar or angle needs updating.
3. **`creative-director`** — review the draft brief and embedded prompt for commercial density, layout alignment, and visual direction. Flag anything that conflicts with current skill standards.

**Verdict:**
- **CURRENT** — spec passes all 3 checks. Proceed to Step 2 with confidence.
- **STALE** — one or more checks flag issues (outdated copy angle, wrong avatar, density fails, skill standard drift). Update the spec before generating:
  - Rewrite the relevant section of the batch spec
  - Update the embedded JSON prompt if needed
  - Re-run the flagged skill check to confirm the fix

**When to fast-track:** If the spec was written in the current session or the batch file has a recent date, Step 1b can be a quick read-and-confirm pass rather than a full skill chain. The goal is to catch stale specs, not create friction on fresh ones.

### Step 2 — Run the brief and prompt pipeline (MANDATORY — never skip)

In Claude Code:

1. `creative-director` → commercial intent, required content elements, density check
2. `visual-brief-builder` → production brief (format, composition, text, style direction, minimum content elements)
3. `image-prompt-architect` → full canonical JSON image prompt (`dense-marketing-visual` by default for standard social production)

**Batch production rule:** Pre-embedded JSON prompts in batch spec files are DRAFTS, not final prompts. Before generation, each prompt must be validated against the creative-director Commercial Density Standard. If the embedded prompt has fewer than 3 content zones or more than 20% void, it must be rewritten through the full pipeline above.

### Step 2b — NotebookLM verification gate (MANDATORY)

Before saving or generating, verify the prompt against the GenLabs Brain notebook:

```bash
notebooklm use 9945ea21-196a-4e91-881b-9503bd7620bb
notebooklm ask "Verify this image generation prompt against the GenLabs brand system. Check: (1) COLOR — dark premium background + orange glow, seasonal overrides? (2) RENDERING — cinematic 3D vocabulary (Octane/UE5)? (3) COMPOSITION — matches taxonomy layout type? (4) NEGATIVE PROMPT — standard stack? (5) POSITIONING — GenLabs as the creative engine, not the product seller, clinic, restaurant, property brand, or client business? (6) THAI TEXT — natural, follows messaging architecture? (7) AUDIENCE — correct avatar and message angle? Return PASS or FAIL per check with source references. PROMPT JSON: [paste prompt]"
```

- **PASS all 7** → proceed to Step 3
- **FAIL any** → fix flagged issues, re-run Step 2 pipeline, re-verify
- Log result: `NLM: PASS` or `NLM: FAIL — [reason]` in registry `qa-notes`

Full verification prompt templates: [[references/sops/notebooklm-verification]]

### Step 3 — Save the prompt

Save the final prompt to:
```
outputs/prompts/social-media/YYYY-MM-DD/[POST-ID]-prompt.md
```

Use this format — frontmatter followed by one canonical JSON block:

````
---
tags: [source/intake]
post-id: [POST-ID]
date: YYYY-MM-DD
channel: [channel]
ratio: [ratio]
model: nano-banana-2
---

```json
{
  "meta": {
    "id": "[POST-ID]-[YYYY-MM-DD]-v1",
    "post_type": "dense-marketing-visual | statement-visual | infographic | comparison-before-after | product-showcase-system | seasonal-campaign-visual | output-grid-one-to-many",
    "concept_family": "generator-console",
    "aspect_ratio": "[ratio]",
    "temperature": "warm-dark",
    "text_mode": "text-rendered-in-image | text-rendered-in-image-minimal | graphics-only-no-text",
    "logo_mode": "logo-added-in-post"
  },
  "global_style": {
    "theme": "...",
    "color_palette": ["..."],
    "lighting": "...",
    "materials": ["glass", "chrome"],
    "render_style": "...",
    "background": "...",
    "mood": "..."
  },
  "message": {
    "primary_claim": "...",
    "proof_points": ["..."],
    "cta": "..."
  },
  "composition": {
    "hero_object": "...",
    "supporting_objects": ["..."],
    "layout": "...",
    "depth_structure": "...",
    "routing_system": "...",
    "camera": "...",
    "negative_space_rule": "..."
  },
  "business_input_logic": {
    "source_type": "...",
    "input_treatment": "...",
    "branding_level": "abstract-demo",
    "preservation_rules": ["..."]
  },
  "text_and_brand": {
    "headline": "...",
    "subheadline": "...",
    "badges": ["..."],
    "cta": "...",
    "headline_placement": "...",
    "cta_placement": "...",
    "logo_zone": "...",
    "thai_handling": "exact Thai text rendered from these structured fields"
  },
  "quality_guardrails": {
    "must_have": ["..."],
    "avoid": ["..."],
    "repetition_breakers": ["..."]
  },
  "prompt": "...",
  "negative_prompt": "..."
}
```
````

The prompt note body must contain one `json` block only. The `generate_image.py` script detects that block automatically and extracts `prompt` and `negative_prompt` before sending to fal.ai. Do not save legacy prompt notes that only carry `mode`, `sub_type`, or ad-hoc settings fields.

Schema reference: [[references/json-prompt-schema]]
Vocabulary bank: [[references/prompt-vocabulary]]

### Step 4 — Generate the image

```bash
export FAL_KEY=your_api_key_here

python scripts/generate_image.py \
  --post-id B-001 \
  --prompt-file outputs/prompts/social-media/2026-03-27/B-001-prompt.md \
  --ratio 3:4
```

Or pass the final assembled prompt string inline:
```bash
python scripts/generate_image.py \
  --post-id B-001 \
  --prompt "Your full prompt text here" \
  --ratio 3:4
```

Use inline handoff only when the workflow intentionally skips saving the canonical JSON artifact. The source-of-truth prompt structure is still the full JSON schema from [[references/json-prompt-schema]].

The script:
- Creates `outputs/images/social-media/YYYY-MM-DD/[category]/[POST-ID]-[RATIO]-v1.png`
- Auto-increments version on regen (`v2`, `v3`, etc.)
- Appends to `projects/image-generation/generation-log.md`
- Validates that social-media generations match the canonical `post-tracker.md` ratio by default

**Carousel slides:** Add `--slide N` (1-based slide number):
```bash
python scripts/generate_image.py \
  --post-id W14-07 \
  --prompt-file outputs/prompts/social-media/YYYY-MM-DD/W14-07-s01-prompt.md \
  --ratio 3:4 \
  --category beauty \
  --airtable \
  --slide 1
```

- Slide 1 = main banner — filename becomes `W14-07-s01-3x4-v1.png`, auto-sets Airtable Image Preview (gallery cover)
- Slides 2-N = content slides — skip Image 3:4/9:16 URL fields (single-image fields only)
- After all N slides complete: collect the `SLIDE N URL:` lines from each run, then write all to Airtable `Slide URLs` field (fldMHlDqQg72tK2Tq) in one batch MCP update

If you are generating an exploratory variant on purpose, use:
```bash
python scripts/generate_image.py \
  --post-id B-001 \
  --prompt-file outputs/prompts/social-media/2026-03-27/B-001-prompt.md \
  --ratio 9:16 \
  --allow-tracker-mismatch
```

Use this override only for experiments or alternate channel tests.

### Step 5 — Visual QA (mandatory before any post moves to scheduling)

Read the generated image, then run these three checks in sequence:

**1. `creative-director` — Visual execution + density check**
- Dark premium background (#0b0f1a / #05070d range)?
- Warm luminous orange glow (#ff6a00 / #ff7a1a)?
- Composition matches the intended layout type (infographic or brand visual)?
- If `meta.text_mode` includes in-image text: text is rendered in safe zones, not too close to edges, and not in the bottom risk zone?
- Business input is specific and clearly identified: product, service offer, menu item, treatment, listing, space, class, room, package, consultation, or local-service promo (not a generic category silhouette)?
- Correct ratio execution (3:4 center-balanced, 9:16 deep vertical, 16:9 left/right third)?
- No structural prompt labels rendered as visible image text?
- **DENSITY CHECK: Does the image have at least 3 distinct content zones?**
- **DENSITY CHECK: Is less than 20% of the frame pure unoccupied dark void?**
- **DENSITY CHECK: Does this look like a finished marketing asset — not a mood board or wallpaper?**
- **DENSITY CHECK: Compare against `references/examples/` — is the information density comparable?**
- **If any density check fails → REJECT and return to Step 2 for prompt rewrite**

**2. `brand-guardian` — Brand accuracy check**
- Does the image position GenLabs as an IMAGE CREATION SERVICE — not a product seller, clinic, restaurant, property brand, educator, spa, or client service business?
- **Hard block:** If on-image text or visual makes GenLabs appear to be selling the physical product or providing the client service directly → REJECT
- **Hard block:** If a client product, menu, listing, treatment asset, room, space, service card, or local-offer graphic shows GenLabs branding as if GenLabs owns that business → REJECT (GenLabs is the creative service, not the client brand)
- If `meta.text_mode` is `graphics-only-no-text`, confirm the no-text choice was explicitly requested rather than assumed.
- No AI hype language, no generic SaaS aesthetics?
- No fake GenLabs logo rendered in the image?

**3. `thai-language-qa` — Thai in-image text check (if `meta.text_mode` is not `graphics-only-no-text`)**
- Thai characters render correctly — no broken glyphs?
- Text is natural, not robotic or translated-sounding?
- Matches the approved Thai copy from the structured `text_and_brand` fields / post spec?

**QA verdict:**
- **APPROVED** → proceed to Step 5b. Set `qa-result: approved` in registry.
- **REJECTED** → log rejection reason in registry `qa-notes`. Fix the prompt (correct the copy, composition, or product specificity). Re-run Step 4 (version auto-increments to v2). Return to Step 5.

**Important:** Post-tracker `Image File` must always reflect the **approved version** filename — never a rejected version.

### Step 5b — Generate video (MANDATORY — no plain images to social media)

After Visual QA approves the raw image, convert it to a 10-second loopable video using fal.ai xai/grok-imagine-video:

```bash
python scripts/generate_video.py \
  --post-id B-001 \
  --image outputs/images/social-media/2026-03-28/beauty/B-001-3x4-v1.png \
  --ratio 3:4
```

The script:
- Encodes the image as base64 and submits to fal.ai xai/grok-imagine-video API
- Uses a fixed prompt locked for all GenLabs posts (subtle ambient motion, no layout changes)
- Duration: 10 seconds, loopable
- Polls until complete (up to 5 minutes), then downloads and saves the `.mp4`
- Saves to `outputs/videos/social-media/YYYY-MM-DD/[category]/[POST-ID]-[RATIO]-v[N].mp4`
- Uploads to R2 and prints the public URL — **copy this for Blotato**
- Appends to `generation-log.md`

**Fixed video prompt** (do not change — optimised for Grok Imagine):
> Subtle ambient motion only. Holographic icons gently float with slow vertical drift, 2–4px range. Soft glow pulses expand and contract at low intensity around glowing UI elements. Light particle shimmer drifts across the dark background. Camera completely static. All text stays locked. Motion is smooth, continuous, and seamless for looping. Clean, modern, premium feel.

**After generation — quick check:**
1. Video plays correctly and motion is subtle?
2. Text and layout are unchanged from the source image?
3. R2 URL printed and resolves in browser?

If video quality is poor: re-run (auto-increments to v2) or revisit source image quality.

### Step 6 — Update tracking

**In [[projects/500-posts/post-tracker]]:**
- Set `Status` → `image`
- Set `Image File` → **approved version** filename (e.g. `B-001-3x4-v2.png` if v1 was rejected)
- Set `Video File` → video filename (e.g. `B-001-3x4-v1.mp4`) — populated after Step 5b
- Set `Generated Date` → today's date
- Only do this when the approved asset matches the canonical post `Channel` + `Ratio`
- If you used `--allow-tracker-mismatch`, keep the tracker row unchanged until the canonical post spec is updated
- For publishing, always use the **Video File** R2 URL in Blotato — never the raw image URL

**In [[projects/image-generation/registry]]:**
Append a new row with all fields filled:

```
| B-001 | social-media | 2026-03-27 | beauty | IG | 3:4 | B-001-3x4-v1.png | outputs/images/social-media/2026-03-27/beauty/B-001-3x4-v1.png | v1 | nano-banana-2 | high | approved | [fal-request-id] | |
```

### Step 7 — Caption, QA, packaging

Back in Claude Code:
- `social-caption-writer` → Thai-first caption
- `thai-language-qa` → language check
- `final-packaging` → deliverable ready for Blotato

### Step 8 — Commit and push

```bash
git add outputs/ projects/image-generation/registry.md projects/image-generation/generation-log.md projects/500-posts/post-tracker.md
git commit -m "Add generated images + videos: [POST-IDs] ([YYYY-MM-DD])"
git push -u origin [branch]
```

Images and videos go to GitHub — accessible from anywhere. R2 URLs are the canonical Blotato source.

### Step 9 — Schedule and publish via Blotato

Follow [[references/sops/blotato-publishing-sop]] Steps 3–9:

1. `social-caption-writer` → Thai caption per platform
2. `thai-language-qa` → language check
3. Pull hashtags from [[references/hashtag-bank]] per category + channel
4. `final-packaging` → clean deliverable
5. `blotato_create_post` with video R2 URL in `mediaUrls` + `scheduledTime` or `useNextFreeSlot`
   - Instagram: add `"mediaType": "reel"`
   - TikTok: include all 7 required fields (see SOP)
6. Update post-tracker: Status → `scheduled`, add `blotato:[postSubmissionId]` to Notes
7. After publish: Status → `live`, add `url:[publicUrl]` to Notes

**Account quick-ref:** IG 37512 | TikTok 35464 | FB 24417 (pageId 436505900461518)

See [[references/sops/blotato-publishing-sop]] for platform-specific fields, TikTok defaults, and troubleshooting.

---

## Article / Blog Image Pipeline

Same as above but use `--type article` and store prompts under `outputs/prompts/articles/`.

```bash
python scripts/generate_image.py \
  --post-id article-slug \
  --prompt "Your prompt" \
  --ratio 16:9 \
  --type article
```

Output: `outputs/images/articles/YYYY-MM-DD/general/article-slug-16x9-v1.png`

---

## Naming Convention

| Component | Format | Example |
|---|---|---|
| Post ID | Category letter + 3-digit number | `B-001` |
| Ratio slug | `3x4`, `9x16`, `1x1`, `16x9` | `3x4` |
| Version | `v1`, `v2`, `v3` | `v1` |
| Image filename | `[POST-ID]-[RATIO]-v[VERSION].png` | `B-001-3x4-v1.png` |
| Carousel slide filename | `[POST-ID]-s[SLIDE]-[RATIO]-v[VERSION].png` | `W14-07-s01-3x4-v1.png` |
| Video filename | `[POST-ID]-[RATIO]-v[VERSION].mp4` | `B-001-3x4-v1.mp4` |

---

## Aspect Ratio Reference

| Ratio | Dimensions | Primary use |
|---|---|---|
| `1:1` | 1024 × 1024 | IG square, FB square |
| `3:4` | 768 × 1024 | IG portrait (best for feed) |
| `9:16` | 576 × 1024 | IG/FB Stories cover |
| `16:9` | 1024 × 576 | FB landscape, TW, blog hero |

All generations use:
- **Model:** fal-ai/nano-banana-2
- **Thinking level:** high (always)
- **Resolution:** 1K

---

## Output Folder Structure

```
outputs/
  images/
    social-media/
      YYYY-MM-DD/
        beauty/
        supplements/
        food/
        fashion/
        home/
        tech/
    articles/
      YYYY-MM-DD/
        general/
  videos/
    social-media/
      YYYY-MM-DD/
        beauty/
        supplements/
        food/
        fashion/
        home/
        tech/
  prompts/
    social-media/
      YYYY-MM-DD/
    articles/
      YYYY-MM-DD/
```

---

## Tracking Files

| File | Purpose |
|---|---|
| [[projects/500-posts/post-tracker]] | Per-post status (draft → image → live) |
| [[projects/image-generation/registry]] | Master log of every generated file |
| [[projects/image-generation/generation-log]] | Daily session log, auto-appended by script |

---

## Related notes
- [[projects/image-generation/registry]]
- [[projects/500-posts/post-tracker]]
- [[projects/500-posts/README]]
- [[references/sops/notebooklm-to-vault]]
