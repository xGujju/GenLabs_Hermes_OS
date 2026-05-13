---
type: canonical
status: canonical
domain: visual
tags: [strategy, visual]
---

# Typography System

## Canonical fonts

### Thai primary
Kanit

### English companion
Inter

## Type personality
- bold
- geometric
- modern sans serif
- punchy
- premium
- mobile-legible

## Hierarchy
- Level 1: hero headline
- Level 2: supporting statement
- Level 3: proof point / feature label / UI label
- Level 4: CTA label / badge / micro-label

## Core policy
GenLabs defaults to **in-image typography via structured JSON prompting**. Typography should be treated as part of the composition, not as a normal post-production overlay.

The canonical decision lives in `meta.text_mode` and must stay aligned with `text_and_brand` in the prompt schema.

## Canonical routing

### Default path: in-image typography
Use structured JSON prompting first. The prompt should lock exact text behavior through:
- `meta.text_mode`
- `text_and_brand.headline`
- `text_and_brand.subheadline`
- `text_and_brand.badges`
- `text_and_brand.cta`
- `text_and_brand.headline_placement`
- `text_and_brand.cta_placement`
- `text_and_brand.logo_zone`
- `text_and_brand.thai_handling`

This is the standard GenLabs path for social graphics, campaign visuals, and other publishable marketing assets. Start by strengthening the JSON structure and exact text rules before considering any exception route.

### Approved `meta.text_mode` values
| `meta.text_mode` | Status | Use when |
|---|---|---|
| `text-rendered-in-image` | Default | Normal GenLabs visuals with in-image typography as the standard path. |
| `text-rendered-in-image-minimal` | Controlled variant | The composition intentionally needs very little text inside the image. |
| `graphics-only-no-text` | Explicit exception | The user explicitly wants a graphics-only visual with no text inside the image. |

## Exception path: no-text graphics
No-text graphics are valid only when the user explicitly wants a graphics-only visual.

Use them when:
- the user explicitly requests no text
- the asset is meant to function as a pure graphics deliverable without typography

## Thai handling
`text_and_brand.thai_handling` should explicitly state whether the asset is:
- rendered Thai in-image
- minimal rendered Thai in-image
- no text in-image by request

Default toward rendered Thai in-image. If Thai quality is mission-critical, strengthen the JSON prompt structure and exact text rules before reducing text load.

## Typographic integration inside the image
In-image text should feel structurally integrated, not pasted on. Approved treatments include:
- premium Thai hero headline
- extruded headline slab
- crisp editorial overlay
- floating metric chip
- glass badge label
- technical UI label

Typography should support the selected production class, concept family, and building-block mix. The text layer is part of the scene architecture, not a separate afterthought.

## Bilingual rule
Thai and English should feel intentionally designed, not improvised. Thai-first is the default for customer-facing visuals.

## Related notes
- [[strategy/visual/visual-identity]]
- [[strategy/visual/layout-system]]
- [[strategy/visual/color-system]]
- [[references/json-prompt-schema]]
- [[.claude/skills/image-prompt-architect/SKILL]]
