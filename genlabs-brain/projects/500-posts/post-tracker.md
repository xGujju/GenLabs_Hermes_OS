---
tags: [project]
status: active
date: 2026-03-27
---

# Post Tracker — Batch 01 (60 Posts)

> Track status of every post from spec → image → video → scheduled → live. Update this table as posts move through the pipeline. All 60 specs are production-ready with embedded JSON prompts — pipe to `generate_image.py`, then `generate_video.py`.

## Column Definitions

- **Subtype**: the specific product subtype used (e.g. "makeup", "sachet/stick pack", "sneaker flat lay")
- **Layout Type**: composition/visual type (e.g. "BV2 Explosive Statement", "IL4 Four-Corner Grid", "studio hero")
- **Product Objects**: exact product objects rendered (e.g. "compact + lipstick + mascara")

## Status Key
- `draft` — spec written, image not yet generated
- `ready` — spec approved, queued for generation
- `image` — image generated, not yet scheduled
- `scheduled` — queued in Blotato with date + time
- `live` — published
- `paused` — on hold

---

## Beauty (B-001 to B-010)

| ID | Format | Subtype | Layout Type | Product Objects | Channel | Ratio | Theme | Avatar | Mode | Scheduled Date | Time | Status | Image File | Video File | Generated Date | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

---

## Supplements (S-001 to S-010)

| ID | Format | Subtype | Layout Type | Product Objects | Channel | Ratio | Theme | Avatar | Mode | Scheduled Date | Time | Status | Image File | Video File | Generated Date | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

---

## Food & Beverage (F-001 to F-010)

| ID | Format | Subtype | Layout Type | Product Objects | Channel | Ratio | Theme | Avatar | Mode | Scheduled Date | Time | Status | Image File | Video File | Generated Date | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

---

## Fashion & Accessories (A-001 to A-010)

| ID | Format | Subtype | Layout Type | Product Objects | Channel | Ratio | Theme | Avatar | Mode | Scheduled Date | Time | Status | Image File | Video File | Generated Date | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

---

## Home & Lifestyle (H-001 to H-010)

| ID | Format | Subtype | Layout Type | Product Objects | Channel | Ratio | Theme | Avatar | Mode | Scheduled Date | Time | Status | Image File | Video File | Generated Date | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

---

## Consumer Tech (T-001 to T-010)

| ID | Format | Subtype | Layout Type | Product Objects | Channel | Ratio | Theme | Avatar | Mode | Scheduled Date | Time | Status | Image File | Video File | Generated Date | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

---

## Batch 01 Progress

| Category | Total | Draft | Ready | Image | Scheduled | Live |
|---|---|---|---|---|---|---|
| Beauty | 0 | 0 | 0 | 0 | 0 | 0 |
| Supplements | 0 | 0 | 0 | 0 | 0 | 0 |
| Food & Beverage | 0 | 0 | 0 | 0 | 0 | 0 |
| Fashion & Accessories | 0 | 0 | 0 | 0 | 0 | 0 |
| Home & Lifestyle | 0 | 0 | 0 | 0 | 0 | 0 |
| Consumer Tech | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **0** | **0** | **0** | **0** | **0** | **0** |

## Custom Posts

| ID | Format | Theme | Channel | Ratio | Status | Image 3:4 | Image 9:16 | Video File | Generated Date | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| Custom-02 | image-video | AI Content Factory | IG + TikTok + FB + YouTube | 3:4 + 9:16 | review | GenLabs_Custom_02_3x4.png | GenLabs_Custom_02_9x16.png | Custom-02-3x4-v1.mp4 | 2026-04-02 | Multi-platform ad showcase. Airtable: recSaYOSB3uwKl1UR |
| Custom-01 | image-video | — | IG + TikTok + FB | 3:4 + 9:16 | review | — | — | CUSTOM-01-4x5-v1.mp4 + CUSTOM-01-9x16-v1.mp4 | 2026-04-02 | — |

---

## Related notes
- [[projects/500-posts/README]]
- [[references/json-prompt-schema]]
- [[references/hashtag-bank]]
- [[references/posting-times]]
- [[references/sops/image-generation-workflow]]
- [[projects/image-generation/registry]]
