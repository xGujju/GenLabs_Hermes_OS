---
tags: [project]
status: active
date: 2026-03-29
---

# Weekly Content Production System

> Produce 35 social media posts per week across Instagram, Facebook, TikTok, and YouTube Shorts. Thai-first. Every post promotes a GenLabs selling point through a rotating matrix of categories and avatars. weekly-planner plans the week, cross-platform-publisher and carousel-publisher execute.

## Pipeline

```
weekly-planner (Weekly Plan) → Airtable (Sway approves) → cross-platform-publisher (Video Posts) / carousel-publisher (Carousel Posts) → Blotato (4 channels)
```

1. **weekly-planner** generates 35 post specs for the week — selling points, categories, avatars, formats, hooks all pre-assigned
2. Posts enter **Airtable** as drafts for Sway to review and approve
3. Approved video posts run through **cross-platform-publisher** (cross-platform video pipeline)
4. Approved carousel posts run through **carousel-publisher** (carousel pipeline)
5. All posts publish via **Blotato** to IG, FB, TikTok, YouTube Shorts

## Weekly Volume

| Post type | Posts/week | Images | Videos | Captions | Blotato publishes |
|---|---|---|---|---|---|
| Video (3:4 + 9:16) | 28 | 56 | 56 | 28 x 4 channels = 112 | 112 |
| Carousel | 7 | 35 (5 slides each) | 0 | 7 x 3 channels = 21 | 21 |
| **Total** | **35** | **91** | **56** | **133** | **133** |

## Selling Points (7 angles — rotated weekly)

All content focuses on GenLabs selling points. No founder posts.

| # | Selling Point | Core Message |
|---|---|---|
| 1 | Benefits | What GenLabs does for your business — speed, output, quality |
| 2 | Resize | One upload, every platform format — IG, TikTok, Lazada, Shopee |
| 3 | Price | 10 baht per image — cheaper than any photographer or designer |
| 4 | Speed | Upload to finished in under 1 minute |
| 5 | Output Volume | 500+ styles from a single product photo |
| 6 | Before/After | Raw photo vs GenLabs output — instant proof |
| 7 | Category Demo | Show GenLabs working for a specific business type |

## Distribution Constraints

weekly-planner enforces rotation across three axes every week:

- **7 selling points** — each appears 5x per week (35 / 7)
- **6 categories** — beauty, supplements, food, fashion, home, consumer tech — exactly 5 posts per category per week (5 categories × 6 = 30 posts with explicit category assignment; 5 remaining posts = seasonal, cross-category, or founder content)
- **4 avatars** — solo product sellers, growing SME owners, freelancers/SM managers, small agencies — each appears 8-9x per week

No two posts in the same week share the same selling point + category + avatar combination.

Cross-week variety rule: Do not repeat the same Category + Subtype combination in consecutive weeks. Use the Subtype column in the post tracker to check what was used last week before planning this week.

## Channels

| Channel | Account | Video posts | Carousel posts | Aspect ratios |
|---|---|---|---|---|
| Instagram | @genlabs.th (37512) | 28 | 7 | 3:4 (feed), 9:16 (Reels) |
| Facebook | GenLabs (24417) | 28 | 7 | 3:4 (feed), 9:16 (Reels) |
| TikTok | @genlabs_th (35464) | 28 | — | 9:16 |
| YouTube Shorts | GenLabsTH (31634) | 28 | — | 9:16 |

## Reference Files

Read before producing any post:

- [[references/content-format-taxonomy]] — 40 format types with platform, ratio, pillar, angle, and skill mapping
- [[references/thai-hook-bank]] — 56+ Thai hooks by avatar x message theme
- [[references/category-headline-bank]] — on-image headlines per product category and subtype
- [[references/seasonal-events-calendar]] — Thai seasonal calendar with palette, tone, and hook overrides
- [[references/hashtag-bank]] — hashtag sets per category, channel, subtype, and seasonal overlays
- [[references/posting-times]] — Thai market posting windows per channel with format-specific rules
- [[references/keyword-bank]] — 4-tier keyword system for SEO-informed hooks and captions

## Status Flow

```
planned → approved (Sway) → generating → scheduled → live
```

- **planned** — weekly-planner output, sitting in Airtable as draft
- **approved** — Sway reviewed and approved in Airtable
- **generating** — images, videos, captions being produced via cross-platform-publisher or carousel-publisher
- **scheduled** — Blotato schedule created, waiting for publish time
- **live** — published, publicUrl confirmed

## Weekly Plans

Weekly plan files saved to `projects/500-posts/weekly-plans/` with naming: `week-YYYY-MM-DD.md` (Monday date of the week).

Each plan contains the full 35-post matrix with pre-assigned selling point, category, avatar, format type, aspect ratio, channel targets, and hook direction.

## Seasonal Overrides

Seasonal events override palette, tone, and hooks per [[references/seasonal-events-calendar]].

**Immediate:** Songkran (Apr 13-15)
- Songkran posts scheduled for **Apr 10-12** (pre-event window)
- Palette override: **cyan #00d4ff** — not orange
- `seasonal-campaign-director` skill runs before visual brief for all seasonal posts
- Seasonal posts replace regular slots in the weekly plan — they do not add to the 35/week total

## Airtable Review Gate

Airtable is the single approval layer between planning and execution:

1. weekly-planner outputs 35 post specs
2. Specs enter Airtable as draft rows
3. Sway reviews — approves, rejects, or requests changes
4. Only approved posts proceed to cross-platform-publisher / carousel-publisher execution
5. Rejected posts get replacement specs in the next weekly-planner run

This ensures Sway maintains creative control without bottlenecking execution.

## Related notes

- [[references/content-format-taxonomy]]
- [[references/thai-hook-bank]]
- [[references/category-headline-bank]]
- [[references/seasonal-events-calendar]]
- [[references/hashtag-bank]]
- [[references/posting-times]]
- [[references/keyword-bank]]
- [[references/workflows/workflow-library]]
- [[growth/marketing/content-pillars]]
- [[growth/marketing/channel-strategy]]
- [[references/sops/blotato-publishing-sop]]
