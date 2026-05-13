---
tags: [project/commercial, specs]
status: approved
date: 2026-04-05
---

# Commercial Spec: "Office Lunch Chaos" — Chef Brother Ghost Pepper Devil Spicy

## Overview

| Field | Value |
|---|---|
| Product | Chef Brother Ghost Pepper Devil Spicy Instant Noodles |
| Commercial ID | TBD (assigned at Step 1) |
| Product Ref | outputs/commercials/2026-04-04/COMM-20260404-_Noodles_002/Noodles_Reference.webp |
| Animation Style | pixar — Pixar / 3D Animation: Polished 3D characters, expressive faces, cinematic lighting |
| Format | 9:16 vertical (phone-first, TikTok/Reels) |
| Language | Thai (th) |
| Duration | ~60 seconds |
| Concept | Office Lunch Chaos |

## Concept

"Office Lunch Chaos" — A cool, beautiful Thai woman eats Chef Brother Ghost Pepper Devil Spicy noodles at her office desk during lunch. The spice triggers a chain reaction across the office — coworkers cry, papers fly, the AC blasts. She keeps eating, completely unbothered, headphones on. Office destroyed. Bowl empty. Zero regrets.

## Packaging-Driven Visual DNA

The Ghost Pepper packaging is itself a design statement — jet black, fire-red, devil energy, dramatic. That aesthetic must bleed into the world of the commercial, not just the product shots.

**Color palette rules (derived from packaging):**
- Normal office world (Frames 1–2): washed-out, pale, desaturated — beige walls, fluorescent white light, sad colors. The "before" world.
- The moment the bag appears (Frame 3+): the visual temperature shifts. Her desk area takes on deeper shadows, darker tones, subtle warm fire-orange rim lighting — the product brings its own atmosphere.
- Steam/spice effects: NOT white steam. Fire-tinted — deep red-orange wisps, ember particles, heat shimmer with a red-gold color cast. Matches the packaging's fire graphic exactly.
- Bowl of noodles: jet black against everything — dark, glossy, visually striking and unlike anything else in the office.
- Chaos frames: spice shockwave should carry the packaging's fire palette — red-orange particle bursts radiating outward, not generic cartoon explosion.
- Her desk area: subtle dark vignette, like she exists in a different visual dimension from the rest of the office. She belongs with the product.

**Tone contrast (packaging-driven):**
- Other coworkers: soft, bright, overlit Pixar comedy
- Her and the product: darker, cooler, more cinematic — the "devil" energy of the packaging is her energy too
- This contrast makes her feel genuinely different — not just cooler, but from a different world entirely

## Main Character — "เธอ" (Her)

- Thai woman, mid-20s, striking Pixar-style features — high cheekbones, fair light-yellow Thai skin tone, expressive almond eyes with natural lashes
- Long, beautiful, flowy dark hair — silky and slightly wavy, moves naturally when she turns or leans in to eat. Pixar hair physics — strands catch office light, flow over her shoulder when she shrugs. One loose strand falls across her face at the first bite moment.
- Matte black over-ear headphones worn around her neck — she puts them ON when the chaos starts (power move)
- Outfit: fitted dark blazer, clean white tee, minimal gold jewelry — effortlessly put-together without trying
- Personality: genuinely curious about her food, warm when she smiles, completely at peace in her own world — not cold, not arrogant, just unbothered
- Expression range: total focus → quiet recognition of heat → slow satisfied smile → completely at peace while office implodes
- CHARACTER REF established in Frame 01

## Reference Consistency Rules (HARD — enforced on every frame)

### Character Reference
- Frame 01 IS the character reference frame — it establishes her face, hair, skin tone, and outfit for the entire commercial
- Every frame with `needs_character_ref: true` MUST include this exact phrase in the image prompt:
  **"maintaining the same character design, face, long flowy dark hair, fair light-yellow Thai skin tone, dark blazer, white tee, and matte black headphones from the character reference image"**
- Her appearance must not drift between frames — same face shape, same hair length and wave, same skin tone, same outfit
- Hair physics may change (flowing, falling forward, blown by fan) but the hair itself stays identical

### Product Reference
- The product ref image is: `outputs/commercials/2026-04-04/COMM-20260404-_Noodles_002/Noodles_Reference.webp`
- Every frame with `needs_product_ref: true` MUST describe the packaging with exact visual consistency locked to the ref:
  **"the Chef Brother Ghost Pepper Devil Spicy noodle package — jet black matte packaging, bold white/red GHOST PEPPER text, Devil Spicy label, Chef Brother cartoon chef and chipmunk mascot logo top-left, fire/flame graphics, matching the product reference image exactly"**
- Packaging color, shape, label, logo placement, and material finish must be identical in every product frame

### Both refs in the same frame
- When `needs_character_ref: true` AND `needs_product_ref: true` appear together — include both reference phrases in the prompt
- Example: she's holding the bag, interacting with the bowl — both her AND the product must match their references

## Product Visual Spec (lock across all frames)

- Black packaging with dramatic fire/flame graphics
- Bold "GHOST PEPPER" text in white/red on front
- "Devil Spicy" label prominent
- Chef Brother logo (cartoon chef + chipmunk mascot) top-left
- Dark/black noodles with intense red chilli seasoning
- Multipack background visible (5-pack outer bag) when relevant
- Material: matte-finish plastic packaging, fire-red color accents
- Chopsticks shown with noodles in bowl shots

## 20-Frame Arc

### ACT 1 — THE ORDINARY OFFICE (Frames 1–4)
*Establish the sad lunch reality. Make the viewer feel the pain of boring desk lunches.*

| # | Scene Title | needs_character_ref | needs_product_ref | Description |
|---|---|---|---|---|
| 01 | Her World | false | false | Wide Pixar office shot, midday lunchtime. Open-plan Thai office, warm natural light through large windows. Sad desk lunches everywhere — convenience store sandwiches, plain rice boxes. Our woman sits at her desk center-frame, headphones around her neck, dark blazer, completely focused on her screen. Long flowy dark hair catches the light. She looks like the most composed person in the room. CHARACTER REFERENCE FRAME — establishes her face, hair, outfit, fair skin tone. |
| 02 | Sad Lunch Parade | false | false | Close-up Pixar montage — three cuts: a limp convenience store sandwich, a pale rice box with sad vegetables, a wilted salad. Each shot holds for 1 second. Coworkers in soft focus behind each sad meal, expressions matching the food. The world before Ghost Pepper. |
| 03 | The Black Bag | true | true | Maintaining the same character design, face, long flowy dark hair, fair light-yellow Thai skin tone, dark blazer, white tee, and matte black headphones from the character reference image — she reaches into her desk drawer with quiet deliberate confidence. Her hand wraps around the Chef Brother Ghost Pepper bag (matching product reference exactly) and pulls it out slowly. The moment the bag clears the drawer, the lighting in her immediate area subtly shifts — warmer, darker rim light on her face and the packaging. The jet-black bag absorbs the light differently from everything else in the office. Other coworkers in background don't notice yet. |
| 04 | Product Hero | false | true | Ghost Pepper bag placed on desk, center-frame. Dramatic Pixar cinematic lighting — deep black background behind it, fire-red packaging glows with its own internal warmth. Red-orange rim lighting traces the bag's edges. The pale sad lunches beside it look like they belong to a different movie. PRODUCT HERO SHOT — establishes product visual reference and dark/fire color palette for all subsequent frames. |

### ACT 2 — THE UNBOXING (Frames 5–8)
*Product reveal. Build anticipation. The moment of first contact.*

| # | Scene Title | needs_character_ref | needs_product_ref | Description |
|---|---|---|---|---|
| 05 | The Tear | true | true | Maintaining the same character design, face, long flowy dark hair, fair light-yellow Thai skin tone, dark blazer, white tee, and matte black headphones from the character reference image — she tears the Ghost Pepper bag (matching product reference exactly) open with both hands. A small cloud of red-tinted steam and spice dust escapes in Pixar slow motion, catching the office light like fire-gold particles. The nearest coworker looks up from his rice box, sniffs the air, brow furrowed with confused curiosity. Her expression: calm, expectant. |
| 06 | The Bowl | false | true | Close-up food hero shot — jet black noodles in a dark ceramic bowl, thick glossy sauce coating every strand with deep red-black sheen. Steam curls upward in dramatic Pixar wisps — not white, but fire-tinted red-orange, matching the packaging's flame graphics. Red chilli flakes catch the light like embers. Chopsticks dark wood. The bowl looks like it was designed in the same world as the packaging — dark, intense, beautiful. Pure product beauty shot. |
| 07 | The Lift | true | false | Maintaining the same character design, face, long flowy dark hair, fair light-yellow Thai skin tone, dark blazer, white tee, and matte black headphones from the character reference image — chopsticks lift a perfect tangle of jet-black noodles, strands fall and catch the fire-orange light, steam rises in red-tinted wisps. She watches the noodles with calm anticipation, one strand of hair falling forward. The entire office goes visually quiet for one beat — Pixar stillness before impact. |
| 08 | First Bite | true | false | Maintaining the same character design, face, long flowy dark hair, fair light-yellow Thai skin tone, dark blazer, white tee, and matte black headphones from the character reference image — extreme close-up on her face as she takes the first slurp. Eyes close for exactly one second. A tiny, private smile spreads. One perfect bead of sweat on her forehead. She reaches up slowly and places her headphones OVER her ears — power move. Volume up. She's ready. |

### ACT 3 — THE CHAIN REACTION (Frames 9–16)
*Escalating office chaos. She doesn't notice. Or doesn't care.*

| # | Scene Title | needs_character_ref | needs_product_ref | Description |
|---|---|---|---|---|
| 09 | The Drift | true | false | Maintaining the same character design, face, long flowy dark hair, fair light-yellow Thai skin tone, dark blazer, white tee, and matte black headphones from the character reference image — wide 9:16 shot, she eats calmly in the foreground. A red-orange tinted steam cloud drifts from her bowl like a slow-moving Pixar weather system, ember particles floating in the air. Her desk area glows with dark fire warmth. Coworker in background looks up with increasing alarm. |
| 10 | First Casualty | false | false | The nearest coworker — eyes water instantly, face goes red. He grabs a tissue, knocks over his water bottle in the process. It rolls dramatically off the desk in Pixar slow motion. Close-up on his tear-streaked disbelief. |
| 11 | Second Hit | false | false | A second coworker across the aisle catches the steam. She gasps — stands abruptly — and begins fanning her face with an entire stack of printed reports. Papers scatter. Her chair rolls back into the aisle. |
| 12 | Shockwave | true | false | Maintaining the same character design, face, long flowy dark hair, fair light-yellow Thai skin tone, dark blazer, white tee, and matte black headphones from the character reference image — wide 9:16 overhead shot, she sits at center eating calmly. A ring of fire-red and deep orange particle bursts radiates outward from her bowl — matching the packaging's flame graphic at room scale. Deep blacks and fire-reds at center, pale office chaos at the edges. Coworkers react in concentric rings. |
| 13 | Papers Everywhere | true | false | Maintaining the same character design, face, long flowy dark hair, fair light-yellow Thai skin tone, dark blazer, white tee, and matte black headphones from the character reference image — the desk fan kicks on from ambient heat. Pixar physics — reports, sticky notes, paper airplanes launch into the air. Her long flowy hair catches the breeze beautifully, lit by the fire-orange warmth of her desk zone. She doesn't look up. |
| 14 | Arctic Response | false | false | The office AC unit activates — frost shoots visibly from the ceiling vents in Pixar exaggerated style. White mist rolls across the floor. Two coworkers wrap themselves in their blazers and scarves. One holds up an umbrella indoors. She's in a white tee. Perfectly comfortable. |
| 15 | Full Meltdown | true | false | Maintaining the same character design, face, long flowy dark hair, fair light-yellow Thai skin tone, dark blazer, white tee, and matte black headphones from the character reference image — three coworkers in full Pixar breakdown: one crying with ice pack, one lying across desk, one typing with oven mitts. She looks sideways once — over the rim of her headphones — surveys the scene without expression. Her side of the frame still glows with dark fire warmth. |
| 16 | The Shrug | true | false | Maintaining the same character design, face, long flowy dark hair, fair light-yellow Thai skin tone, dark blazer, white tee, and matte black headphones from the character reference image — she looks back at the bowl. Small, elegant shoulder shrug. Long flowy hair falls perfectly back into place. She picks up the chopsticks and takes another deliberate, satisfying slurp. Turns headphone volume up with one finger. |

### ACT 4 — THE PUNCHLINE (Frames 17–20)
*Office destroyed. She's done. Product wins.*

| # | Scene Title | needs_character_ref | needs_product_ref | Description |
|---|---|---|---|---|
| 17 | Broth Finish | true | false | Maintaining the same character design, face, long flowy dark hair, fair light-yellow Thai skin tone, dark blazer, white tee, and matte black headphones from the character reference image — wide 9:16, office completely wrecked behind her: papers everywhere, coworkers collapsed, AC frost lingering. She lifts the bowl with both hands and drinks the last of the broth in one smooth motion. Eyes closed. Dark fire-warm glow on her face. Perfect satisfaction. |
| 18 | The Wipe | true | false | Maintaining the same character design, face, long flowy dark hair, fair light-yellow Thai skin tone, dark blazer, white tee, and matte black headphones from the character reference image — she sets the bowl down gently. Wipes the corner of her mouth with one finger. Smooths her flowy hair back with her other hand — one clean gesture. Returns eyes to screen. Back to work. The most powerful person in the room. |
| 19 | The Question | true | true | Maintaining the same character design, face, long flowy dark hair, fair light-yellow Thai skin tone, dark blazer, white tee, and matte black headphones from the character reference image — a coworker's hand slides a handwritten note: "อะไรน่ะ??" She doesn't look away from her screen. She reaches over, picks up the Chef Brother Ghost Pepper bag (matching product reference exactly — jet black packaging, bold GHOST PEPPER text, fire graphics), and holds it up toward him face-forward. The bag glows in the dark-warm desk light. |
| 20 | Hero Shot | false | true | Clean product hero shot — Ghost Pepper Devil Spicy bag center-frame, dramatic Pixar studio lighting, fire-red glow, dark background. Thai text overlay: **"แซ่บจนออฟฟิศแตก"** — Spicy enough to destroy the office. Chef Brother logo visible. No character — pure product CTA frame. |

## Voiceover Structure (Thai)

- **Hook (0–5s):** อาหารกลางวันน่าเบื่อ... ทุกวัน ทุกวัน ทุกวัน
- **Problem (5–15s):** ข้าวกล่องเดิม แซนวิชเดิม ซาลัดจืดชืดเดิม — ออฟฟิศนี้ไม่เคยมีอะไรน่าตื่นเต้น
- **Discovery (15–30s):** จนกระทั่งเธอหยิบ Ghost Pepper ของ Chef Brother ออกมา... บะหมี่กึ่งสำเร็จรูปรสปีศาจ แซ่บที่สุดในจักรวาล
- **Proof (30–45s):** Ghost Pepper แท้ แซ่บระดับสายฟ้าฟาด ไม่ใช่แค่เผ็ด — มันเผาทุกอย่างในเส้นทาง
- **Transformation (45–55s):** เธอกินครบชาม ยิ้มเล็กน้อย แล้วก็กลับไปทำงาน ออฟฟิศ... ไม่เหมือนเดิมอีกต่อไป
- **CTA (55–60s):** Chef Brother Ghost Pepper — แซ่บจนออฟฟิศแตก

## Music Direction

- Genre: dark lo-fi hip-hop base with Pixar comedic orchestral swells — the music should feel like it came from the same world as the black packaging: cool, slightly edgy, then explosive
- Energy arc: muted and grey (Act 1, matching the sad office) → a single deep bass note when the black bag appears (Frame 3) → building dark tension (Act 2) → full comedic fire-orchestra chaos (Act 3) → triumphant cool resolution — one clean note, silence, then bass drop (Act 4)
- BPM: 80 base (Act 1) → 95 when bag appears → swells to 130+ during chain reaction → drops back to 80 for her final wipe
- Instruments: deep sub-bass, dark muted trumpet, dramatic string hits for each new casualty, fire crackle sound design layered under chaos frames
- The music should feel like the packaging looks — black, intense, fire-forward, with a cool confidence underneath

## Animation Style Notes (Kling 3.0)

- Pixar-quality character consistency across all frames — her hair physics, skin tone, outfit locked throughout
- Expressive Pixar face rigs — micro-expressions visible (the single bead of sweat, the tiny smile, the one-second eye close)
- **Two-world color grading (packaging-driven):**
  - "Normal office" zone: pale, desaturated, overlit — soft beige, fluorescent white, muted tones
  - "Ghost Pepper" zone (her desk + product): deep blacks, fire-red/orange rim lighting, dark cinematic warmth — the packaging's visual DNA
  - These two worlds exist in the same frame — the contrast IS the joke and the power
- Steam/spice effects: fire-tinted red-orange throughout — never plain white steam. Ember particles, heat shimmer with warm golden-red cast.
- Chaos shockwave: red-orange particle bursts radiating from her desk — the packaging's flame graphic brought to life at scale
- Chaos physics: Pixar exaggeration — papers float longer than real, water bottles roll in slow motion, ice mist spreads theatrically
- Her hair: flowy, physics-accurate, reacts to the desk fan breeze in Act 3 beautifully — lit with the fire-orange warmth of her desk zone

## Execution

Run via commercial-generator workflow:
- Script: `scripts/generate_commercial.py`
- Product ref: `outputs/commercials/2026-04-04/COMM-20260404-_Noodles_002/Noodles_Reference.webp`
- Animation style: `pixar`
- Storyline: Office Lunch Chaos — Thai woman eats Ghost Pepper noodles at her desk, triggers chain reaction across the office, finishes bowl unbothered
