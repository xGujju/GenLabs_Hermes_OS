---
tags: [source/intake]
post-id: W14-01
date: 2026-04-01
channel: cross-platform
ratio: 4:5
model: nano-banana-2
category: beauty
---

```json
{
  "meta": {
    "id": "W14-01-4x5",
    "post_type": "dense-marketing-visual",
    "concept_family": "altar",
    "aspect_ratio": "4:5",
    "temperature": "bright-clean",
    "text_mode": "text-rendered-in-image",
    "logo_mode": "logo-added-in-post"
  },
  "global_style": {
    "theme": "Luminous Product Altar — premium beauty testimonial, before-after transformation framing, GenLabs as the creative engine behind the result",
    "color_palette": ["#f8f9fa", "#ff6a00", "#ff7a1a", "#1a1a2e", "#ffffff"],
    "lighting": "soft golden-hour directional light from upper-left, subsurface warm transmission through polished marble surface, subtle ambient studio fill with no harsh shadows",
    "materials": ["polished Carrara marble infinite surface — subsurface warm light transmission, visible grey veining, PBR specular highlight", "soft matte ceramic pedestal — warm studio diffuse highlight, smooth organic form, micro-texture", "frosted pearl white glassmorphic volume — subtle warm internal refraction, clean edge glow", "amber glass serum dropper bottle — subsurface scattering warm internal glow"],
    "render_style": "Octane render quality, physically based rendering (PBR), hyper-realistic 3D commercial render, cinematic depth with spatial Z-axis layering, macro-detail surface rendering",
    "background": "polished Carrara marble infinite surface extending to bright luminous horizon, soft warm studio ambient fill, no dark void — bright premium studio environment",
    "mood": "aspirational, premium, attainable, transformative — beauty brand that finally looks as professional as the big brands"
  },
  "message": {
    "primary_claim": "ก่อนใช้ GenLabs ถ่ายรูปครีมทีนึง จ้างช่างหมดเป็นพัน ตอนนี้ได้ภาพพร้อมโพสต์ภายในไม่กี่นาที",
    "proof_points": ["จ้างช่างถ่ายครีม = ฿1,000+ ต่อครั้ง", "GenLabs = ไม่กี่นาที ได้ภาพพร้อมโพสต์", "Solo seller ทำได้คนเดียว ไม่ต้องง้อช่าง"],
    "cta": "ลองฟรีวันนี้"
  },
  "composition": {
    "hero_object": "hero beauty product — premium skincare cream jar on soft matte ceramic pedestal at center frame, warm studio light catching the jar's curved surface with subsurface glow",
    "supporting_objects": [
      "2 frosted pearl white glassmorphic panels floating behind the hero at different depth planes — left panel contains Thai testimonial text block, right panel shows cost comparison badge",
      "floating botanical micro-particle field at macro bokeh depth — ingredient petals and moisture droplets encircling the hero product",
      "holographic data readout suspended above product — luminous number display showing 'ไม่กี่นาที' as glowing stat text",
      "GenLabs orange (#ff6a00) rim accent on pedestal base edge — thin luminous line approximately 5% frame area",
      "clean top zone reserved for logo placement — minimum 15% height from top edge, no composition elements"
    ],
    "layout": "center-balanced with strong vertical axis; hero product occupies lower-center mid-ground; glassmorphic panels frame left and right behind product; testimonial headline anchored upper frame; logo clear zone at top",
    "depth_structure": "foreground: floating botanical particles with extreme bokeh; midground: hero product on pedestal, sharply focused; background: glassmorphic panels and marble surface receding softly",
    "routing_system": "soft warm ambient light flows from upper-left, subsurface scatters through marble and pedestal, wraps the hero product in golden studio glow",
    "camera": "soft directional beauty light — 85mm, f/2.8, warm fill, minimal shadow; slight upward camera angle (10° below subject) to convey premium scale",
    "negative_space_rule": "bright marble surface provides generous negative space in lower third; top 15% reserved for logo; no clutter around the hero product pedestal"
  },
  "product_logic": {
    "source_type": "premium generic branded beauty product — skincare cream jar as representative beauty category hero",
    "product_treatment": "altar — single hero product on ceramic pedestal, elevated as aspirational object of transformation",
    "branding_level": "premium-generic-branded-object",
    "preservation_rules": [
      "product must be clearly identifiable as a skincare cream jar",
      "no fake GenLabs logo rendered on product packaging",
      "pedestal must have GenLabs orange rim glow at base edge",
      "holographic technology signal must be visible near product"
    ]
  },
  "text_and_brand": {
    "headline": "ก่อนใช้ GenLabs: จ้างช่างหมดเป็นพัน ตอนนี้: ภาพพร้อมโพสต์ไม่กี่นาที",
    "subheadline": "Solo seller ทำคนเดียวได้ ไม่ต้องง้อช่างถ่ายอีกแล้ว",
    "badges": ["฿1,000+ ต่อครั้ง → ฿10/ภาพ", "ไม่กี่นาที พร้อมโพสต์"],
    "cta": "ลองฟรีวันนี้",
    "headline_placement": "upper-center frame, inside left glassmorphic panel, bold Thai sans-serif, dark navy #1a1a2e on frosted white",
    "cta_placement": "lower-center above marble horizon, inside small glassmorphic CTA tile",
    "logo_zone": "top-center 15% height clear zone — no composition elements — logo added in post",
    "thai_handling": "all primary headline and badge copy rendered in Thai using crisp UI-grade Thai typography — Kanit Bold equivalent, no glyph distortion, no romanization artifacts"
  },
  "quality_guardrails": {
    "must_have": [
      "Octane render quality, cinematic 3D depth, not flat 2D",
      "glassmorphic panels with frosted pearl white material and warm internal refraction",
      "GenLabs orange (#ff6a00) functional rim on pedestal base — not decorative, structural",
      "holographic technology signal near product — luminous data readout or suspended metric",
      "Thai headline text crisp, legible, no broken glyphs",
      "top 15% clean logo zone with no composition intrusion",
      "NO fake GenLabs logo rendered in image",
      "bright-clean temperature — no dark void background"
    ],
    "avoid": [
      "dark void background — this is Bright Clean temperature, must stay bright studio",
      "white flat background without 3D PBR surface rendering",
      "generic unlabeled plain product objects",
      "text gibberish or placeholder lorem ipsum",
      "broken Thai glyphs or romanized Thai substitution",
      "fake polished GenLabs logo rendered in image",
      "no dramatic volumetric explosions or fire elements in Bright Clean mode"
    ],
    "repetition_breakers": [
      "variation memory is empty — this is the first prompt; no repetition risk",
      "Bright Clean temperature chosen over default Warm Dark to match beauty testimonial aspirational mood",
      "altar concept family instead of funnel or orbit",
      "testimonial before-after framing within the glassmorphic panel layout rather than product showcase grid"
    ]
  },
  "prompt": "PORTRAIT FRAME 4:5 — vertical orientation, taller than wide. Octane render quality, physically based rendering (PBR), hyper-realistic 3D commercial render, cinematic depth with spatial Z-axis layering. Bright Clean temperature — polished Carrara marble infinite surface extending to a luminous bright studio horizon, subsurface warm light transmission through marble with visible grey veining and PBR specular highlight. Soft golden-hour directional light from upper-left illuminates the entire scene with warm fill and minimal shadow. Center frame: a premium skincare cream jar elevated on a soft matte ceramic pedestal with smooth organic form and micro-texture surface, warm studio diffuse highlight catching the jar's curved top, GenLabs orange (#ff6a00) thin luminous rim glow at the pedestal base edge approximately 5% frame area. The jar exhibits subsurface warm glow where the studio light catches the translucent product material. Floating macro botanical particle field in foreground — ingredient petals and moisture droplets at extreme depth-of-field bokeh encircling the hero product from the front plane. Two frosted pearl white glassmorphic volumes float behind the hero product at different Z-depth planes — left panel is larger, contains Thai testimonial headline text block rendered in crisp UI-grade Kanit Bold equivalent: 'ก่อนใช้ GenLabs: จ้างช่างหมดเป็นพัน ตอนนี้: ภาพพร้อมโพสต์ไม่กี่นาที' in dark navy #1a1a2e, bold, left-aligned on frosted glass face; right panel smaller, shows cost comparison badge text: '฿1,000+ ต่อครั้ง → ฿10/ภาพ' in dark navy. Holographic data readout suspended in Z-space above the product jar — luminous glowing Thai text: 'ไม่กี่นาที' as a suspended metric, subtle orange inner glow on data node. Small glassmorphic CTA tile at lower-center with Thai text: 'Solo seller ทำคนเดียวได้ ไม่ต้องง้อช่างถ่ายอีกแล้ว' in smaller weight. Top 15% of frame is completely clean — no composition elements, reserved for logo placement added in post. All Thai text uses crisp UI-grade typography, zero glyph distortion, zero romanization artifacts. Ultra-sleek variable-weight modern sans-serif — Kanit Bold equivalent. Perfect anti-aliasing, zero pixelation, glossy specular highlights on letterforms. Studio-grade bright-field illumination — subject on luminous physical 3D Carrara marble surface, soft contact shadows. No fake GenLabs logo rendered in image. No dark void background.",
  "negative_prompt": "flat 2D composition, CSS border-box styling, painted illustration aesthetic, vector graphic flatness, generic stock photography look, plastic AI surface texture, over-smoothed material surfaces, anatomy normalization, dataset-average proportions, Midjourney watermark grid style, AI hype visual clichés, rainbow gradient palette, pastel color scheme, neon cyberpunk overload, cluttered unstructured layout, generic corporate SaaS blue aesthetic, fake polished GenLabs logo rendered in image, text gibberish or placeholder lorem ipsum, broken Thai glyphs, romanized Thai character substitution, lens flare excess, heavy film grain crushing detail, deep-fried compression artifacts, amateur product photography lighting, flat icon symbols non-3D, beautification filter skin smoothing, anatomy-normalized proportions, wide-angle distortion on product, perspective warp on text, blurry low-resolution output, no dark void background, no aggressive neon glow, no heavy volumetric fog, no pastel watercolor wash, no flat matte white, English text replacing Thai headline copy, non-Thai on-image text in primary copy zones, English substitution for Thai CTA or label text, no generic serum bottle as default beauty product, no unlabeled plain product objects unless abstract mode"
}
```
