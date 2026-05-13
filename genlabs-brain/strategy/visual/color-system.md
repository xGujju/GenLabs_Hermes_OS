---
type: canonical
status: canonical
domain: visual
tags: [strategy, visual]
---

# Color System

## Base colors
- deep charcoal black
- near-black navy charcoal
- soft off-white / pure white

## Signature energy colors
- hot orange
- vivid coral-red
- amber highlight

## Palette behavior
- 80% dark neutral
- 15% warm signature glow
- 5% accent experimentation

## Hex values (canonical)

Use these exact values in all image prompts, design specs, and tool outputs.

| Role | Hex | Description |
|---|---|---|
| Background primary | `#0b0f1a` | Deep dark navy — default bg |
| Background deep | `#05070d` | Near-black — gradient end, darkest areas |
| Glow orange 1 | `#ff6a00` | Primary brand energy — circuit lines, icon glows |
| Glow orange 2 | `#ff7a1a` | Mid orange — secondary glow, highlights |
| Glow orange 3 (amber) | `#ff8c2a` | Warm amber — softer glow, ingredient halos |
| Text / UI white | `#ffffff` | All headline and body text |
| Warm beige | `#f5e6d0` | Before-side of split comparisons only — manual/old workflow |

## Rules
### Do
- use warm glow as signature energy
- use white text for clarity
- use gradients with control
- always reference canonical hex values in image prompts — never use semantic names alone

### Avoid
- filling layouts with bright orange
- rainbow gradients as default
- pastel-first direction
- flat corporate blue behavior

## Visual Temperature System

4 temperature classifications for visual variety across the feed while maintaining brand coherence. Each temperature defines base colors, energy colors, mood, and default category routing.

| Temperature | Base Hex | Energy Hex | Mood | Default Categories |
|---|---|---|---|---|
| **Warm Dark** (existing) | `#0b0f1a` / `#05070d` | `#ff6a00` / `#ff7a1a` | Powerful, premium, cinematic | Consumer Tech, authority launches |
| **Cool Dark** | `#0a1628` / `#061220` | `#00b4d8` / `#4cc9f0` + `#ff6a00` orange anchor | Intelligent, clean, trustworthy | Supplements, data, tech authority |
| **Bright Clean** | `#f8f9fa` / `#ffffff` | `#1a1a2e` (dark contrast) + `#ff6a00` structural accent (5%+ frame) | Fresh, luminous, premium studio | Beauty, food, home, lifestyle |
| **Neutral Minimal** | `#f5e6d0` / `#e8d5c0` | `#2d2d44` (dark contrast) + `#ff6a00` functional accent | Sophisticated, editorial, warm-neutral | Fashion, luxury, founder |

Neutral Minimal uses warm beige (`#f5e6d0`) — not near-black — to create true 4-way contrast on mobile: dark-orange / dark-cyan / bright-white / warm-beige. Dark contrast elements (`#2d2d44` titanium, obsidian frames) anchor the beige space with premium weight.

### Hard Rules

- **80/15/5 ratio applies to ALL temperatures** — 80% base, 15% energy, 5% accent
- **Warm Dark = default** when no temperature is specified
- **Orange must be functional/structural in EVERY template at 5%+ frame area** — not decorative. Zero-orange templates are not approved.
- **Bright Clean backgrounds = physical 3D PBR surfaces** (polished Carrara marble with subsurface warm light transmission, matte ceramic with diffuse highlight) — NOT flat white or stock photo triggers
- **Bright Clean MUST include anti-pastel guardrails** in negative prompts
- **Cool Dark MUST include at least one orange anchor element** (rim glow, badge, accent beam)
- **Neutral Minimal MUST include glassmorphic/holographic elements + technology signal** — not just editorial typography

### Automated Category-to-Temperature Mapping

image-prompt-architect reads category and applies default temperature automatically. No manual temperature selection needed.

| Category | Default Temperature | Override |
|---|---|---|
| Consumer Tech | Warm Dark | — |
| Supplements | Cool Dark | Warm Dark for sports/performance |
| Beauty | Bright Clean | Warm Dark for luxury/dark beauty |
| Food | Bright Clean | Warm Dark for premium/gourmet |
| Fashion | Neutral Minimal | Warm Dark for streetwear/activewear |
| Home | Bright Clean | Warm Dark for premium home tech |

### Feed Composition Rules

- Minimum **60% Warm Dark** posts per week
- Maximum **2 consecutive non-Warm-Dark** posts in any channel feed
- Temperature clustering allowed for thematic series (e.g., 3 Bright Clean beauty posts in a row if part of a campaign)
- Seasonal overrides (Songkran, CNY) temporarily shift the 60% rule

### 7-Point Brand DNA Checklist

Every template, regardless of temperature, MUST pass all 7:

1. Cinematic 3D rendering (Octane/UE5 vocabulary, never flat 2D)
2. Glassmorphic or architectural framing (frosted volumes, structural containers)
3. Functional orange element at 5%+ frame area
4. Appropriate typography contrast (white on dark OR dark on light, never muddy)
5. 3+ distinct content zones in composition
6. Premium material vocabulary (PBR surfaces, never generic)
7. At least one technology signal (holographic shimmer, data-line, UI element, glass refraction)

### Seasonal Color Override

Any template can use seasonal color overrides from [[references/seasonal-events-calendar]]. Seasonal palettes temporarily replace the default temperature palette while maintaining the same structural rules (80/15/5 ratio, functional orange, brand DNA checklist).

- Read [[references/seasonal-events-calendar]] before any seasonal post for the locked palette, tone, and visual direction
- Seasonal overrides apply to ALL 4 temperatures — not just Warm Dark
- The 60% Warm Dark feed rule is suspended during active seasonal campaigns
- After the seasonal window closes, revert to standard temperature routing immediately
- All 13 seasonal events in the calendar have pre-defined palettes — do not improvise seasonal colors

## Related notes
- [[strategy/visual/visual-identity]]
- [[strategy/visual/brand-do-and-dont]]
- [[strategy/visual/cta-visual-system]]
- [[references/seasonal-events-calendar]]
