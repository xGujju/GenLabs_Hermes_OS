---
tags: [reference]
type: reference
status: canonical
---

# JSON Prompt Schema — GenLabs Image Generation

Defines the canonical JSON shape for GenLabs image prompts written by downstream prompt skills.

All prompts saved to `outputs/prompts/` must use this schema. The body of each prompt note should contain one `json` block only.

For vocabulary, pull from [[references/prompt-vocabulary]].

---

## Canonical Schema

```json
{
  "meta": {
    "id": "string - unique prompt id",
    "post_type": "statement-visual | dense-marketing-visual | infographic | comparison-before-after | product-showcase-system | seasonal-campaign-visual | output-grid-one-to-many",
    "concept_family": "funnel | orbit | cascade | altar | generator-console | app-explosion | hub-and-spoke | split-transformation | card-galaxy | output-matrix",
    "aspect_ratio": "3:4 | 9:16 | 16:9 | 1:1",
    "temperature": "warm-dark | cool-dark | bright-clean | neutral-minimal",
    "text_mode": "text-rendered-in-image | text-rendered-in-image-minimal | graphics-only-no-text",
    "logo_mode": "logo-added-in-post | logo-placeholder-space | logo-rendered-in-image | no-logo"
  },
  "global_style": {
    "theme": "string - GenLabs visual world for this asset",
    "color_palette": ["array of exact palette names or hexes"],
    "lighting": "string - what the light does",
    "materials": ["glass", "chrome", "liquid energy", "holographic ui"],
    "render_style": "string - premium 3D/commercial finish",
    "background": "string - environment and base world",
    "mood": "string - premium, controlled, fast, playful, etc."
  },
  "message": {
    "primary_claim": "string - the one idea the visual must communicate",
    "proof_points": ["array of proof cues or supporting claims"],
    "cta": "string - final action line if needed"
  },
  "composition": {
    "hero_object": "string - main source object, product, service offer, space, listing, dashboard, or engine",
    "supporting_objects": ["array of outputs, cards, proof modules, or platform objects"],
    "layout": "string - explicit spatial arrangement",
    "depth_structure": "string - foreground/midground/background behavior",
    "routing_system": "string - rails, streams, veins, water trails, etc.",
    "camera": "string - lens, angle, crop logic",
    "negative_space_rule": "string - where quiet space is allowed and where density is required"
  },
  "business_input_logic": {
    "source_type": "string - product photo, service offer, menu item, treatment, listing, space, upload card, app tile, dashboard scene, lineup",
    "input_treatment": "string - altar, technical display, transformation feed, category lineup, service scene, offer card, listing showcase",
    "branding_level": "abstract-demo | realistic-client-product | realistic-service-business | premium-generic-branded-object",
    "preservation_rules": ["array of non-negotiable product/service/object traits"]
  },
  "text_and_brand": {
    "headline": "string - exact text or placeholder rule",
    "subheadline": "string - optional",
    "badges": ["array of exact badge text if any"],
    "cta": "string - optional exact CTA",
    "headline_placement": "string",
    "cta_placement": "string",
    "logo_zone": "string - reserve area or explicit logo treatment",
    "thai_handling": "string - exact Thai rendered in-image from structured JSON text fields"
  },
  "quality_guardrails": {
    "must_have": ["array of required quality traits"],
    "avoid": ["array of failure patterns to block"],
    "repetition_breakers": ["array of ways this prompt differs from recent prompts"]
  },
  "prompt": "string - dense final prompt assembled from the fields above",
  "negative_prompt": "string - comma-separated blockers"
}
```

---

## Field Rules

| Field | Required | Notes |
|---|---|---|
| `meta` | Yes | Canonical routing layer. Must match the Nano Banana 2 skill taxonomy. |
| `meta.post_type` | Yes | Default standard social production to `dense-marketing-visual`, not a legacy aesthetic mode. |
| `meta.concept_family` | Yes | Lock one primary visual concept before writing `prompt`. |
| `meta.text_mode` | Yes | Default to `text-rendered-in-image`. Use `text-rendered-in-image-minimal` only when the brief truly needs less copy. |
| `meta.logo_mode` | Yes | Default: `logo-added-in-post` unless a workflow intentionally overrides it. |
| `global_style` | Yes | Encodes the visual world so the prompt does not drift into generic AI output. |
| `message` | Yes | Keeps the image tied to one commercial claim plus proof. |
| `composition` | Yes | Required scene architecture. Do not leave layout implicit. |
| `business_input_logic` | Yes | Required whenever a product, service offer, source object, or output object appears. Legacy prompt files may call this `product_logic`; new prompts should use `business_input_logic`. |
| `text_and_brand` | Yes | Explicit text, placement, logo-zone, and Thai handling policy. |
| `quality_guardrails` | Yes | Required anti-generic, anti-repetition, and trust-building constraints. |
| `prompt` | Yes | Final dense prompt string built from all structured fields above. |
| `negative_prompt` | Yes | Start with the standard GenLabs blocker stack, then extend per brief. |

---

## Prompt Construction Order

Build prompts in this order:

1. Set `meta.post_type`.
2. Lock `meta.concept_family`.
3. Define `message.primary_claim` and `message.proof_points`.
4. Define `composition` and `business_input_logic`.
5. Choose `meta.text_mode` and complete `text_and_brand`.
6. Add `quality_guardrails`.
7. Assemble the final `prompt`.
8. Write `negative_prompt`.

If steps 1-6 are missing, the prompt is under-specified.

---

## Typography Policy

- Default to in-image typography using structured JSON prompting.
- Use `text-rendered-in-image` for normal GenLabs production.
- Use `text-rendered-in-image-minimal` only when the brief intentionally calls for very little copy inside the image.
- Use `graphics-only-no-text` only when the user explicitly requests no text or graphics-only output.
- Strengthen the JSON structure and CRITICAL TEXT RULES before reducing text load.

---

## Prompt Handoff

Two handoff paths are valid:

1. Inline workflow handoff:
   pass the final JSON directly to generation commands that support `--prompt`.
2. Saved prompt note handoff:
   persist the same JSON to `outputs/prompts/` and pass the note via `--prompt-file` when the workflow or toolchain requires a saved canonical artifact.

The JSON structure itself must stay identical across both paths.

---

## Saved File Format

Every prompt note should follow this structure:

```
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
  "meta": { ... },
  "global_style": { ... },
  "message": { ... },
  "composition": { ... },
  "business_input_logic": { ... },
  "text_and_brand": { ... },
  "quality_guardrails": { ... },
  "prompt": "...",
  "negative_prompt": "..."
}
```
```

---

## Related notes
- [[references/prompt-vocabulary]]
- [[references/brand-visual-taxonomy]]
- [[references/infographic-layout-taxonomy]]
- [[.claude/skills/image-prompt-architect/SKILL]]
- [[references/sops/image-generation-workflow]]
- [[strategy/visual/color-system]]
