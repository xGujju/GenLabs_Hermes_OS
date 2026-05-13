---
tags: [project/image-generation, variation-memory]
status: active
date: 2026-04-02
---

# Variation Memory

Lightweight operating memory for recent GenLabs image routes.

Use this note before writing any new social prompt so recent outputs do not collapse into the same concept family, structure, temperature, or proof pattern.

## Operating Rules

- Read the latest 8 relevant rows before locking a new prompt route.
- Focus on the pattern, not exact counts. If the same combination keeps appearing, break it.
- Change at least 2 of these when the brief allows: `concept_family`, structural architecture, temperature, proof modules.
- Do not force novelty when consistency is strategically required. This is a steering note, not a ban list.
- Write the actual differences into `quality_guardrails.repetition_breakers` in the prompt JSON.
- After a prompt route is locked, append exactly one concise row for each prompt variant produced.
- Keep each cell short: use 1 short phrase per column, not full sentences, unless the note would be unclear without one.
- Archive rule: when `Active Registry` goes above 20 rows, move the oldest rows to `Archive Notes` until 12 rows remain active.

## Append Format

Use this order every time. Do not add or rename columns.

`Date | Post ID | Workflow | Variant | Post Type | Concept Family | Structure | Temperature | Proof Modules | Break From Recent`

Quick fill template:

`YYYY-MM-DD | post-id | workflow | variant | post-type | concept-family | structure | temperature | proof-modules | break-from-recent`

Example:

`2026-04-02 | post-142 | cross-platform-publisher | 3:4 | static-social | before-after | split-screen | cool-dark | volume-proof + speed-proof | changed structure + proof mix`

## Field Guide

| Column | Meaning |
|---|---|
| Date | Prompt date |
| Post ID | Airtable or post identifier |
| Workflow | `cross-platform-publisher`, `carousel-publisher`, etc. |
| Variant | Ratio or slide role |
| Post Type | Locked production class |
| Concept Family | Locked concept family |
| Structure | Main spatial architecture or geometry |
| Temperature | `warm-dark`, `cool-dark`, `bright-clean`, or `neutral-minimal` |
| Proof Modules | Main selling proof used in-frame |
| Break From Recent | What changed versus recent memory |

## Active Registry

| Date | Post ID | Workflow | Variant | Post Type | Concept Family | Structure | Temperature | Proof Modules | Break From Recent |
|---|---|---|---|---|---|---|---|---|---|
| 2026-04-02 | W14-05 | cross-platform-publisher | 3:4 | dense-marketing-visual | output-matrix | glassmorphic card stack + orange routing streams | warm-dark | 1-to-many transformation + 50+ สไตล์ counter | First entry |
| 2026-04-02 | W14-05 | cross-platform-publisher | 9:16 | dense-marketing-visual | output-matrix | vertical cascade — hero card + 4 output cards diminishing below | warm-dark | 1-to-many + 50+ badge | Same family/temp as 3:4 — adapted to vertical |
| 2026-04-02 | W14-08 | cross-platform-publisher | 3:4 | dense-marketing-visual | cascade | bright marble studio — collagen bottle on pedestal + 3 output cards | bright-clean | case study outcome + daily delivery proof | Different family + temperature from W14-05 |
| 2026-04-02 | W14-08 | cross-platform-publisher | 9:16 | dense-marketing-visual | cascade | vertical cascade — bottle hero + 3 diminishing output cards | bright-clean | daily delivery + output cascade | Same family/temp as 3:4 — adapted to vertical |
| 2026-04-02 | W14-10 | cross-platform-publisher | 3:4 | dense-marketing-visual | split-transformation | editorial beige — side-by-side split + orange rule divider | neutral-minimal | price comparison ฿5,000 vs ฿99 | Third temperature — fully distinct from W14-05/W14-08 |
| 2026-04-02 | W14-10 | cross-platform-publisher | 9:16 | dense-marketing-visual | split-transformation | vertical split — headline top + photographer panel + VS + dress+orbit panel | neutral-minimal | price savings + เลือกเอง badge | Stacked panels vs side-by-side — same family/temp |
| 2026-04-01 | W14-01 | cross-platform-publisher | 3:4 | dense-marketing-visual | altar | hero jar on pedestal, glassmorphic panels L+R, botanical particle field | bright-clean | testimonial before/after + cost badge + ไม่กี่นาที holographic | bright-clean altar vs warm-dark cascade/split used recently |
| 2026-04-01 | W14-01 | cross-platform-publisher | 9:16 | dense-marketing-visual | altar | vertical cascade, upper+lower panel bookends, jar hero center | bright-clean | testimonial upper panel + cost+CTA lower panel | 9:16 vertical bookend panels vs diminishing card cascade |
| 2026-04-01 | W14-03 | cross-platform-publisher | 3:4 | dense-marketing-visual | split-transformation | vertical split, left dim cool world vs right orange world, VS diamond | warm-dark | cost ฿3,000 vs ฿10 + 500+สไตล์ | warm-dark split vs neutral-minimal split for W14-10; cost framing vs price comparison |
| 2026-04-01 | W14-03 | cross-platform-publisher | 9:16 | dense-marketing-visual | split-transformation | horizontal split at midpoint, old world top dim, GenLabs world bottom orange | warm-dark | ฿3,000/เซ็ต vs ฿10/ภาพ massive labels + VS midpoint | horizontal split for 9:16 vs stacked panels used in W14-10; orange rises from bottom |
| 2026-04-01 | W14-04 | cross-platform-publisher | 3:4 | dense-marketing-visual | generator-console | tilted console center, fiber optic streams from bottom, floating output cards | warm-dark | 4นาที speed badge + process arrow flow + 500+สไตล์ | generator-console first use — machine/throughput vs split and altar |
| 2026-04-01 | W14-04 | cross-platform-publisher | 9:16 | dense-marketing-visual | generator-console | console center, output cards cascading vertically L+R, fiber optic dense from bottom | warm-dark | 4นาที badge + vertical card cascade + rising fiber energy | 9:16 vertical card cascade flanking console vs horizontal output cards in 3:4 |
| 2026-04-02 | W14-02 | carousel-publisher | S1 banner-hook | output-grid-one-to-many | hub-and-spoke | Radial hub/spoke — supplement bottle at center, 4 platform badges at spokes, laser connectors | warm-dark | Platform badge fan (IG TikTok Lazada LINE) | Hub-and-spoke vs card-galaxy (W14-06) |
| 2026-04-02 | W14-02 | carousel-publisher | S2–S4 platform slides | output-grid-one-to-many | hub-and-spoke | Single platform frame center-fill per slide (IG 3:4 / TikTok 9:16 tall / Lazada 1:1 white) | warm-dark | Platform badge + format label + orange frame trace | Per-platform frame vs multi-platform radial (S1) |
| 2026-04-02 | W14-02 | carousel-publisher | S5 cta-close | output-grid-one-to-many | hub-and-spoke | Large CTA card, mini hub-and-spoke inside, ฿99 + URL + 4 แพลตฟอร์ม | warm-dark | Price proof + URL + platform count | CTA close card vs platform frame slides |
| 2026-04-02 | W14-06 | carousel-publisher | S1 banner-hook | product-showcase-system | card-galaxy | Vertical glassmorphic card stack — 3 tech products breaking through planes | warm-dark | Category trio (case+cable+earphones) | Card-galaxy vs hub-and-spoke (W14-02) |
| 2026-04-02 | W14-06 | carousel-publisher | S2–S4 product slides | product-showcase-system | card-galaxy | Hero card left + 3 style tiles stacked right + orange connectors (one product per slide) | warm-dark | 3 style variants per product (commercial/lifestyle/premium) | Single-product spotlight per slide vs multi-product stack (S1) |
| 2026-04-02 | W14-06 | carousel-publisher | S5 cta-close | product-showcase-system | card-galaxy | Large CTA card, mini 3-product row inside, ฿99 + URL + 3 ประเภท | warm-dark | Price proof + URL + product category count | CTA close vs individual product spotlights |
| 2026-04-02 | W14-07 | carousel-publisher | S1 banner-hook | comparison-before-after | split-transformation | Vertical split-screen, #ff6a00 orange slash divider, same product both sides | warm-dark (dual-temp) | ก่อน/หลัง labels, dramatic quality contrast | Only B/A in batch; dual-temperature composition |
| 2026-04-02 | W14-07 | carousel-publisher | S2 before / S3 after | comparison-before-after | split-transformation | S2: full-frame before (neutral-minimal, annotation callouts) / S3: full-frame after (bright-clean, marble altar, botanicals) | neutral-minimal / bright-clean | Thai annotation callouts documenting limitation→improvement | Dual single-frame detail vs split-screen overview (S1) |
| 2026-04-02 | W14-07 | carousel-publisher | S4 cta-close | comparison-before-after | split-transformation | Large CTA card, mini B/A thumbnails, ฿99 + 4.9/5 + genlabs.in.th | warm-dark | Price proof + rating proof + URL | CTA close card vs documentation slides |
| 2026-04-02 | W14-09 | carousel-publisher | S1 banner-hook | output-grid-one-to-many | output-matrix | 3x3 output grid, food tiles in frosted cards, IG/FB/TikTok/Lazada badges at corners | warm-dark | 9 ชิ้นงาน count, all-platform badge corners | Output-matrix vs hub-and-spoke (W14-02); food vs supplements |
| 2026-04-02 | W14-09 | carousel-publisher | S2–S4 platform slides | output-grid-one-to-many | output-matrix | S2: dual IG+FB frames / S3: 3 tall TikTok frames / S4: 3 Lazada e-commerce frames in row | warm-dark | Platform-specific count badges per slide | Evolving frame arrangement per slide — dual/triple/row |
| 2026-04-02 | W14-09 | carousel-publisher | S5 cta-close | output-grid-one-to-many | output-matrix | Large CTA card, compact 9-tile grid inside, platform badges row + ฿99 + URL | warm-dark | 9 ชิ้นงาน badge, 4-platform row, agency proof | CTA close vs platform format showcases |

## Archive Notes

Move archived rows here as plain markdown table rows. No extra notes unless a pattern is worth remembering.
