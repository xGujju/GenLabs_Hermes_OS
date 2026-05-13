---
tags: [reference]
type: reference
status: canonical
---

# Prompt Vocabulary Bank — GenLabs Image Generation

Curated keyword and phrase library for all GenLabs image generation prompts. 70+ items across 9 sections.

**How to use:** Read this file before writing any image prompt. Pull vocabulary directly from these sections into the JSON prompt fields. Do not invent rendering or material terminology — use the approved language below to ensure visual consistency across all 500+ posts.

Referenced by: [[.claude/skills/image-prompt-architect/SKILL]] and [[references/json-prompt-schema]]

---

## Section 1: Rendering & Engine Style

Use these to specify render quality and visual output standard. Never say "beautiful" or "professional" — be precise.

| Keyword / Phrase | Use for |
|---|---|
| `Octane render quality` | Primary engine reference — all brand visuals, always include |
| `Unreal Engine 5 cinematic precision` | High-detail textures, UE5-level surface fidelity |
| `physically based rendering (PBR)` | Accurate material light response — metal, glass, ceramic |
| `hyper-realistic 3D commercial render` | Product-grade commercial output standard |
| `cinematic depth with spatial Z-axis layering` | Enforces foreground / mid / background 3D separation |
| `subsurface scattering` | Light transmitting through semi-opaque materials — glass, resin, gel, liquid |
| `volumetric fog and atmospheric haze` | Depth filler in dark voids without adding clutter |
| `global illumination with indirect bounce` | Realistic light fill inside enclosed or layered spaces |
| `macro-detail surface rendering` | Extreme close-up textures — micro-pores, scoring, crystal, weave |
| `path-traced shadow quality` | Soft contact shadows under floating elements and cards |
| `anti-aliased edge rendering` | No jagged edges on 3D objects, shards, or typography |
| `no digital flatness, no CSS border-box aesthetic` | Blocks AI tendency to produce flat graphic design output |

---

## Section 2: Camera & Lens

Always specify lens behavior — this forces optical physics instead of model-averaged framing.

| Keyword / Phrase | Use for |
|---|---|
| `85mm equivalent, f/2.0` | Standard product portrait — shallow DOF, mild background compression |
| `macro lens, f/5.6, extreme proximity` | Surface texture detail — beauty drops, supplement capsules, food texture |
| `24mm wide, f/8, deep focus` | Multi-product lineup, establishing scene, infographic overview shots |
| `isometric 45° top-down perspective` | Grid layouts, infographic overhead views, flat-lay adjacent compositions |
| `Dutch angle tilt (15–20°)` | Energy and tension — Explosive Statement sub-type |
| `slight upward camera angle (10° below subject)` | Power, scale, dominance — monolith / podium shots, brand authority posts |
| `low orbit / satellite view perspective` | Abstract macro surface coverage — Macro Surface Abstract sub-type |
| `shallow depth of field — subject sharp, background dissolved` | Product isolation on dark void |
| `stacked focus — multiple subjects at different depth planes all sharp` | Card stacks, multi-panel lineup, Glassmorphic Card Stack sub-type |
| `15–20° device tilt angle` | UI Product Mockup sub-type — device at slight perspective angle |
| `extreme macro, surface fills full frame` | Macro Surface Abstract sub-type — texture is the entire composition |
| `soft directional beauty light — 85mm, f/2.8, warm fill, minimal shadow` | Premium product portrait on bright studio surface — beauty, food, home (Bright Clean) |
| `editorial warm-neutral light — 50mm, f/5.6, soft warm ambient on beige, subtle directional key` | Editorial mood on warm beige surface — fashion, luxury, founder (Neutral Minimal) |
| `cool-toned studio setup — 85mm, f/2.0, cyan rim, deep navy background` | Analytical authority shots on deep navy — supplements, data, tech (Cool Dark) |

---

## Section 3: Composition & Spatial Depth

Use these to define where things are in 3D space — not just XY grid position.

| Keyword / Phrase | Use for |
|---|---|
| `floating in gravityless void with Z-depth separation` | Any floating element — cards, shards, icons, podiums |
| `elements recede into infinite cinematic depth` | Background density without clutter — scale diminishes as elements recede |
| `product breaks out of card plane — extends through frame boundary` | Glassmorphic Card Stack signature technique |
| `deep vertical cascading layout, top-to-bottom fill` | 9:16 format — fills tall space deliberately |
| `massive negative space void on left or right third` | 16:9 format — cinematic zone for text overlay |
| `center-balanced with strong vertical axis` | 3:4 format primary behavior — default for all static social |
| `explosive radial scatter from single blast point` | Explosive Statement sub-type — fragments radiate outward with kinetic blur |
| `converging upward fiber streams from bottom edge` | UI Product Mockup sub-type — data cables feed into device from below |
| `concentric radial geometry emanating from center hero` | Hub-and-Spoke infographic layout — platforms fan out from center product |
| `layered frosted glass panels offset at diminishing scale` | Glassmorphic Card Stack depth layering trick |

---

## Section 4: Materials & Surface Physics

Use exact material descriptors. Never say "shiny", "dark", or "smooth" without qualification.

| Keyword / Phrase | Material type |
|---|---|
| `viscous liquid obsidian — heavy mercury-like surface, active macroscopic fluid dynamics` | Explosive Statement background |
| `frosted glassmorphic volume with internal orange refraction` | Card panels, info tiles, UI containers |
| `translucent glassmorphic shard — luminous edge glow, refractive interior` | Floating fragment elements, scattered cards |
| `matte deep charcoal architectural void — absorbs ambient, near-black #0b0f1a` | Primary background — all sub-types |
| `near-black anodized carbon fiber panel with micro-weave texture` | Frame accents, border elements, edge panels |
| `brushed titanium with micro-scratch scoring and warm rim highlight` | Premium tech product containers, stainless bottles |
| `amber glass dropper bottle — subsurface scattering warm internal glow` | Beauty serums, skincare essence, supplement liquids |
| `macroscopic fluid tension surface — #ff6a00 orange channels through dark igneous rock` | Macro Surface Abstract sub-type |
| `molten dark matter surface with luminous orange fault lines` | Alternative background for energy posts |
| `opaque ceramic matte surface with soft diffuse highlight` | Skincare jars, powder compacts, supplement caps |
| `rough matte obsidian shard with PBR micro-pore surface detail` | 3D Geometric Tension monolith geometry |
| `hyper-reflective liquid metal with color-accurate environment mapping` | Premium packaging, luxury beauty bottles, metallic wrapping |
| `polished Carrara marble infinite surface — subsurface warm light transmission, visible grey veining, PBR specular highlight` | Primary bright studio surface — beauty, food, home product placement (Bright Clean) |
| `soft matte ceramic pedestal — warm studio diffuse highlight, smooth organic form, micro-texture` | Product hero shots in Bright Clean — beauty, food, home, supplements |
| `frosted pearl white glassmorphic volume — subtle warm internal refraction, clean edge glow` | Floating glassmorphic panels on bright backgrounds — info tiles, containers (Bright Clean) |
| `brushed platinum panel — cool metallic reflection, no warm tint, PBR micro-scratch` | Tech authority panels and structural accents on deep navy (Cool Dark) |
| `warm beige infinite surface — #f5e6d0, soft directional light, subtle warm grain texture, PBR diffuse` | Primary editorial background surface — fashion, luxury, founder (Neutral Minimal) |
| `dark brushed titanium structural frame — #2d2d44, cool metallic contrast on warm beige, technology signal` | Architectural slab and frame elements grounding warm-neutral space (Neutral Minimal) |
| `matte obsidian accent slab — near-black architectural element grounding warm-neutral space` | Dark anchor element on beige backgrounds — editorial weight and contrast (Neutral Minimal) |
| `full-grain pebbled leather — natural grain variation, soft micro-highlight along curved edges` | Premium leather goods, handbags, shoes, belts |
| `brushed suede microfiber — directional surface texture, warm matte diffuse, soft shadow falloff` | Footwear, accessories, luxury fashion products |
| `oxidized sterling silver with polished face — sharp reflective catch-light on curved surface, matte recessed zones` | Jewelry, watches, metal accessories |
| `matte ABS plastic housing with micro-texture — soft studio diffuse highlight, recessed ports and seams visible` | Consumer electronics, earbuds, speakers, smart devices |
| `tempered glass face with anti-glare coating — faint screen reflection, aluminum bezel, clean edge reveal` | Phone accessories, wearables, display surfaces |
| `food-grade kraft brown pouch — matte finish, debossed brand panel, sealed flat bottom, soft edge shadow` | Snack pouches, dry goods, premium food packaging |
| `clear glass food jar — moisture fog ring, premium lid seal, label zone visible, warm studio side light` | Jarred sauces, honey, premium condiments |
| `retail-ready product with printed label — clean brand typography on packaging surface, sealed cap, commercial shelf finish` | Any branded product hero shot — default packaging state |
| `labeled product packaging lineup — branded bottles/boxes in varied heights and forms, commercial shelf-ready presentation` | Multi-product category shots |
| `booking-ready service offer card — premium Thai typography, clear package name, price or benefit chip, LINE/booking CTA zone` | Service-business promo graphics |
| `clinic treatment room scene — clean premium space, privacy-safe composition, practitioner credibility cue, no medical claims or invasive detail` | Clinics, dental, physical therapy, chiropractic, wellness healthcare |
| `restaurant menu hero scene — dish or drink on premium table surface, atmosphere cue, promo card and reservation/delivery CTA` | Restaurants, cafes, bars, delivery |
| `real estate listing showcase — property interior/exterior thumbnail, location chip, open-house or inquiry CTA, premium listing card` | Real estate, rentals, hotels, property |
| `local service proof card — service moment, trust badge, quote/request CTA, clean before-after-safe composition` | Home services, auto services, repair, professional services |

---

## Section 5: Lighting Behavior

Describe what the light *does* — direction, surface interaction, and falloff. Never just name a light type.

| Keyword / Phrase | Use for |
|---|---|
| `volumetric warm orange bloom from center-back — dissolves into #05070d at frame edges` | Standard brand glow — applies to all sub-types as base |
| `subsurface scattering through amber glass — warm internal glow visible through translucent walls` | Any glass or resin product |
| `cinematic Octane rim lighting — hot #ff6a00 edge separation against deep void background` | Product isolation, dramatic hero shots |
| `single vertical ignition column — fire bloom rises from center blast point upward` | Explosive Statement sub-type specific |
| `refractive bloom at glass-air boundary — prismatic orange-to-white spectral split` | Glass bottle neck edges, liquid surface interfaces |
| `distributed surface luminosity — orange energy flows through material channels, no external source` | Macro Surface Abstract and 3D Geometric Tension |
| `upward-converging fiber optic streams — warm data light flowing into device base` | UI Product Mockup sub-type specific |
| `device screen self-illumination — internal dashboard glow casting light onto surface below` | UI Product Mockup sub-type specific |
| `studio-grade dark field illumination — subject isolated on invisible negative space` | Product isolation shots, hero product close-ups |
| `holographic cold-blue emission with warm orange trim at element boundary` | Icon clusters, holographic overlays, data node edges |
| `radial volumetric spill between dense glass layers — subsurface bleed from center-back` | Glassmorphic Card Stack sub-type specific |
| `soft golden-hour directional light — warm fill from upper-left, no harsh shadows, subsurface glow on translucent materials` | Primary bright studio key light — beauty, food, home product hero shots (Bright Clean) |
| `electric cyan volumetric bloom — #00b4d8 core emission, soft #4cc9f0 halo falloff` | Primary energy glow on deep navy backgrounds — data authority, supplements (Cool Dark) |
| `warm diffuse ambient fill on beige — soft editorial light, subtle directional key from upper-right, gentle contact shadows` | Primary editorial ambient light on warm-neutral surfaces — fashion, luxury (Neutral Minimal) |
| `studio-grade bright-field illumination — subject on luminous physical 3D surface, soft contact shadows` | Bright studio product isolation — subject on marble or ceramic surface (Bright Clean) |

---

## Section 6: Graphic Elements Library

Recurring 3D objects and effects that define the GenLabs visual world. Reference by name in prompts.

### Structural Elements
- `octagonal glowing 3D podium — matte dark surface, #ff6a00 orange rim glow at base edge`
- `modular rounded dark card array — frosted glass face, floating with Z-depth offset`
- `concentric holographic ring system — suspended in void, implying rotational motion`
- `floating frosted glass tile stack — overlapping, offset, product physically breaking through card face`
- `massive brutalist obsidian monolith — rough PBR micro-pore surface, gravityless void float`

### Motion and Energy
- `pulsating orange laser beam connection between nodes — hot #ff6a00 core, soft halo falloff`
- `fiber optic data stream cascade — warm orange individual strands converging upward`
- `explosive radial product burst — kinetic motion blur on outward momentum, sharp product at center`
- `macroscopic fluid dynamics ripple — viscous surface deformation, physical soft-body wave simulation`
- `radial momentum lines — speed blur fragments radiating from single impact point`

### Icons and UI
- `glowing holographic icon cluster — 3D volumetric sculpted symbols, NOT flat SVG icons`
- `floating platform badge — frosted glass body + orange inner glow + platform name white label`
- `UI dashboard panel — dark glassmorphic face, content card grid inside, sidebar nav structure`
- `holographic data readout — suspended number or stat display with glowing digit rendering`

### Scale and Multiplicity
- `implied infinite output multiplicity — same subject repeated at diminishing scale receding into depth`
- `format output panel stack — frosted cards labeled with platform names: Instagram, TikTok, Shopee, Facebook, LINE`

### Organic and Data Elements
- `floating botanical particle field — soft bokeh depth, organic ingredients, subsurface-scattered petals` (Bright Clean beauty)
- `holographic data constellation — connected cyan nodes in network pattern, glassmorphic node bodies` (Cool Dark)

---

## Section 7: Typography Rendering

How to specify text rendering for clean, legible, brand-aligned output. Use these exact phrases.

| Keyword / Phrase | Use for |
|---|---|
| `ultra-sleek variable-weight modern sans-serif — Kanit Bold equivalent` | All Thai and English headlines across all sub-types |
| `physical 3D typographic presence — letterforms cast micro-shadows on background surface` | Large headline statements — any sub-type |
| `3D-extruded editorial slab typography — thick letterforms with dramatic depth extrusion` | Explosive Statement headlines only ("DEAD.", "NOW.") |
| `perfect anti-aliasing, zero pixelation, glossy specular highlights on letterforms` | All rendered text — quality baseline |
| `crisp UI-grade Thai typography — no glyph distortion, no romanization artifacts` | Thai text rendering quality standard |
| `layered text hierarchy — headline 3x weight of sub-label, sub-label 2x weight of descriptor` | Multi-level text layouts (card labels, infographic headers) |
| `text in protected dark zone — no bleed into high-frequency texture region` | Safe zone instruction — always include for text-heavy layouts |
| `text floating in physical Z-space — subtle cast shadow on surface below` | Text placed over textured or material backgrounds |
| `clean white UI label on frosted glass card face — left-aligned, 2-line name + descriptor` | Glassmorphic Card Stack card labels |

---

## Section 8: Color Behavior

Canonical hex values and how each color behaves optically in the scene. Always use hex — never semantic names like "orange" or "dark blue".

| Hex | Name | Scene behavior |
|---|---|---|
| `#0b0f1a` | Primary background | Deep navy-charcoal void. Absorbs ambient light. Sets premium dark tone. Primary fill for ~80% of all frame area. Default background for all sub-types. |
| `#05070d` | Deep void anchor | Near-black. Use at frame edges and behind layered elements to extend infinite depth illusion beyond the composition. |
| `#ff6a00` | Primary glow | Hot orange core emission. Use as: subsurface bloom source, rim lighting color, icon inner glow, laser beam core, data stream strand color, liquid channel fill, fault line fill. |
| `#ff7a1a` | Warm accent | Soft amber-orange. Use as: secondary glow layer (halo around #ff6a00 core), frosted glass warm tint, highlight graduation on curved surfaces, energy falloff color at bloom edges. |
| `#ffffff` | Text and highlight | Pure white. All typography rendered in image. Thin edge accents on glassmorphic volume faces. Clean negative space markers. Card label text. |

| `#0a1628` | Cool Dark base | Deep navy-blue void. Intelligent, clean, trustworthy. Primary fill for Cool Dark temperature compositions. (Cool Dark) |
| `#061220` | Cool Dark deep anchor | Near-black navy. Use at frame edges for infinite depth on Cool Dark compositions. (Cool Dark) |
| `#00b4d8` | Cyan primary glow | Electric cyan core emission. Use as: rim glow, node inner light, volumetric bloom, laser beam core on Cool Dark backgrounds. (Cool Dark) |
| `#4cc9f0` | Cyan halo accent | Soft cyan halo. Use as: secondary glow layer around #00b4d8 core, glassmorphic tint, bloom edge falloff. (Cool Dark) |
| `#f8f9fa` | Bright Clean base | Near-white luminous surface. Fresh, premium studio. Must be rendered as physical 3D PBR surface (marble, ceramic), never flat white. (Bright Clean) |
| `#f5e6d0` | Neutral Minimal base | Warm beige infinite surface. Sophisticated, editorial. Primary fill for Neutral Minimal temperature compositions. (Neutral Minimal) |
| `#e8d5c0` | Neutral Minimal deep anchor | Slightly darker warm beige. Use for depth zones, secondary surface areas, subtle tonal variation on Neutral Minimal backgrounds. (Neutral Minimal) |
| `#2d2d44` | Neutral Minimal dark contrast | Dark titanium-navy. Use as: text color, structural frames, architectural slabs, technology signal elements on warm beige backgrounds. (Neutral Minimal) |

**Color ratio rule:** 80% dark neutral (#0b0f1a / #05070d) + 15% warm glow (#ff6a00 / #ff7a1a) + 5% accent experimentation. Do not invert this ratio.

---

## Section 9: Temperature-Specific Negative Prompt Stacks (GenLabs)

Select the base `negative_prompt` stack matching the prompt's visual temperature. Extend per brief as needed.

### Warm Dark Stack (default — use when no temperature specified)

```
flat 2D composition, CSS border-box styling, painted illustration aesthetic, vector graphic flatness, generic stock photography look, plastic AI surface texture, over-smoothed material surfaces, anatomy normalization, dataset-average proportions, Midjourney watermark grid style, AI hype visual clichés, rainbow gradient palette, pastel color scheme, neon cyberpunk overload, cluttered unstructured layout, generic corporate SaaS blue aesthetic, fake polished GenLabs logo rendered in image, text gibberish or placeholder lorem ipsum, broken Thai glyphs, romanized Thai character substitution, overexposed blown-out highlights, washed-out desaturated background, lens flare excess, heavy film grain crushing detail, deep-fried compression artifacts, studio white product photography background, floating product on plain white background, amateur product photography lighting, flat icon symbols non-3D, beautification filter skin smoothing, anatomy-normalized proportions, wide-angle distortion on product, perspective warp on text, blurry low-resolution output, English text replacing Thai headline copy, non-Thai on-image text in primary copy zones, English substitution for Thai CTA or label text
```

### Cool Dark Stack (use for Cool Dark temperature)

```
flat 2D composition, CSS border-box styling, painted illustration aesthetic, vector graphic flatness, generic stock photography look, plastic AI surface texture, over-smoothed material surfaces, anatomy normalization, dataset-average proportions, Midjourney watermark grid style, AI hype visual clichés, rainbow gradient palette, pastel color scheme, cluttered unstructured layout, generic corporate SaaS blue aesthetic, fake polished GenLabs logo rendered in image, text gibberish or placeholder lorem ipsum, broken Thai glyphs, romanized Thai character substitution, overexposed blown-out highlights, washed-out desaturated background, lens flare excess, heavy film grain crushing detail, deep-fried compression artifacts, studio white product photography background, floating product on plain white background, amateur product photography lighting, flat icon symbols non-3D, beautification filter skin smoothing, anatomy-normalized proportions, wide-angle distortion on product, perspective warp on text, blurry low-resolution output, no warm orange as primary energy, no amber glow, no fire/flame, English text replacing Thai headline copy, non-Thai on-image text in primary copy zones, English substitution for Thai CTA or label text
```

### Bright Clean Stack (use for Bright Clean temperature)

```
flat 2D composition, CSS border-box styling, painted illustration aesthetic, vector graphic flatness, generic stock photography look, plastic AI surface texture, over-smoothed material surfaces, anatomy normalization, dataset-average proportions, Midjourney watermark grid style, AI hype visual clichés, rainbow gradient palette, pastel color scheme, neon cyberpunk overload, cluttered unstructured layout, generic corporate SaaS blue aesthetic, fake polished GenLabs logo rendered in image, text gibberish or placeholder lorem ipsum, broken Thai glyphs, romanized Thai character substitution, lens flare excess, heavy film grain crushing detail, deep-fried compression artifacts, amateur product photography lighting, flat icon symbols non-3D, beautification filter skin smoothing, anatomy-normalized proportions, wide-angle distortion on product, perspective warp on text, blurry low-resolution output, no dark void background, no aggressive neon glow, no heavy volumetric fog, no pastel watercolor wash, no flat matte white, English text replacing Thai headline copy, non-Thai on-image text in primary copy zones, English substitution for Thai CTA or label text
```

### Neutral Minimal Stack (use for Neutral Minimal temperature)

```
flat 2D composition, CSS border-box styling, painted illustration aesthetic, vector graphic flatness, generic stock photography look, plastic AI surface texture, over-smoothed material surfaces, anatomy normalization, dataset-average proportions, Midjourney watermark grid style, AI hype visual clichés, rainbow gradient palette, pastel color scheme, neon cyberpunk overload, cluttered unstructured layout, generic corporate SaaS blue aesthetic, fake polished GenLabs logo rendered in image, text gibberish or placeholder lorem ipsum, broken Thai glyphs, romanized Thai character substitution, overexposed blown-out highlights, washed-out desaturated background, lens flare excess, heavy film grain crushing detail, deep-fried compression artifacts, amateur product photography lighting, flat icon symbols non-3D, beautification filter skin smoothing, anatomy-normalized proportions, wide-angle distortion on product, perspective warp on text, blurry low-resolution output, no dramatic volumetric explosions, no fire/flame, no plasma/liquid dynamics, no aggressive energy, no pastel watercolor wash, no flat beige without 3D depth, English text replacing Thai headline copy, non-Thai on-image text in primary copy zones, English substitution for Thai CTA or label text
```

**Always-active negative prompt additions (add to every generation):**
- `no generic serum bottle as default beauty product, no unlabeled plain product objects unless abstract mode`

**Brief-specific extensions (add when relevant):**
- Food posts: `no amateur food photography, no fast food aesthetic, no oversaturated colors`
- Tech posts: `no sci-fi blue glow overload, no circuit board background as primary element`
- Fashion posts: `no white studio background, no catalog photography, no flat lay without depth`
- Infographic mode: `no prompt label text visible in image, no TOP TITLE text rendered literally`
- Supplements posts: `no bare white capsule on white background, no clinical pharmacy aesthetic, no oversized single pill as the only element`
- Home/Lifestyle posts: `no stock-photo home staging, no catalog flatness, no generic diffuser on marble as the only prop`

---

## Related notes
- [[references/json-prompt-schema]]
- [[references/brand-visual-taxonomy]]
- [[references/infographic-layout-taxonomy]]
- [[.claude/skills/image-prompt-architect/SKILL]]
- [[strategy/visual/color-system]]
- [[strategy/visual/graphic-language]]
- [[strategy/visual/layout-system]]
