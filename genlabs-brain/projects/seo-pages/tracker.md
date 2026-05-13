---
tags: [project]
status: active
date: 2026-03-29
---

# SEO Pages Tracker

> Tracks content production and deployment status for all SEO landing pages on genlabs.in.th. Each page goes through Brain skill chain -> QA -> deploy to GitHub -> enable. Staggered rollout: 1-2 pages per week max to avoid Google spam signals.

**Source:** [[references/sops/blog-production-pipeline]] (blog posts via blog-writer) | [[.claude/workflows/website-page-writer]] (landing pages)
**Keywords:** [[references/keyword-bank]]
**GitHub:** USE_CASE_PAGES + COMPARISON_PAGES constants in server.js (enabled:true/false flag)

---

## Status Key

- **content-pending** -- page slug registered in GitHub, no content written yet
- **content-draft** -- Brain produced bilingual copy, awaiting QA
- **qa-pass** -- brand-guardian approved, ready for GitHub deploy
- **deployed** -- content inserted into server.js, enabled:true, live on site
- **live** -- indexed by Google, verified in Search Console

---

## Use-Case Pages

| Slug | Target Keyword (Tier) | Content | QA | Deploy | Live Date | Notes |
|------|----------------------|---------|----|---------|-----------| ------|
| shopee-product-image-ai | ai ทำรูป shopee (T3) | content-pending | -- | -- | -- | |
| lazada-product-image-ai | รูปสินค้า lazada (T3) | content-pending | -- | -- | -- | |
| tiktok-shop-product-image-ai | ai สร้างภาพสินค้า tiktok (T3) | content-pending | -- | -- | -- | |
| ai-product-photography-thailand | ai สร้างภาพสินค้า (T2) | content-pending | -- | -- | -- | Priority: first-mover T2 |
| ai-social-media-graphics | ai กราฟิก โซเชียล (T2) | content-pending | -- | -- | -- | |
| ai-food-photography | ai ถ่ายรูปอาหาร (T4) | content-pending | -- | -- | -- | First-mover play |
| ai-fashion-product-photo | รูปสินค้าแฟชั่น AI (T4) | content-pending | -- | -- | -- | |
| ai-advertising-creatives | ai สร้างภาพโฆษณา (T2) | content-pending | -- | -- | -- | |

---

## Free Tool Pages

Priority tier — 6 tool landing pages targeting Thai free-tool search intent. Each page pairs a working tool with SEO copy and upsell to Starter ฿99.

| Slug | Target Keyword | Vol/mo | SD | Content | QA | Deploy | Live Date | Notes |
|------|---------------|--------|----|---------|----|----|-----------| ------|
| image-compressor | บีบอัดรูปภาพ | 4,400 | **2** | content-pending | -- | -- | -- | EASIEST WIN. Sharp (free). Ship first |
| image-converter | แปลงไฟล์รูป | 1,900 | **5** | content-pending | -- | -- | -- | HEIC support critical for iPhone users |
| enhance-photo | แก้ภาพเบลอ | 880 | 22 | content-pending | -- | -- | -- | FAL clarity-upscaler proxy |
| watermark-remover | ลบลายน้ำรูป | 6,600 | 34 | content-pending | -- | -- | -- | Needs FAL inpainting QA first |
| ai-image-generator | สร้างรูป ai | 8,100 | 34 | content-pending | -- | -- | -- | Core product exposure |
| ai-photo-editor | แต่งรูป ai | 40,500 | 55 | content-pending | -- | -- | -- | Highest volume in bank |

---

## Background Remover Optimization Tasks

Existing page at `/bgremove` — 10 SEO changes to capture ลบพื้นหลัง (368K/mo) + ตัดพื้นหลัง (90.5K/mo). See [[intelligence/market/background-removal-seo]].

| # | Task | Status |
|---|---|---|
| 1 | Thai H1: `ลบพื้นหลัง / ตัดพื้นหลังรูปภาพ ฟรี` | pending |
| 2 | Meta title leading with Thai keywords | pending |
| 3 | Bilingual body paragraph (40–60 words) w/ keyword cluster | pending |
| 4 | 4 new Thai FAQ entries + FAQPage JSON-LD update | pending |
| 5 | Bilingual meta description | pending |
| 6 | H2 sections per keyword cluster | pending |
| 7 | Expanded meta keywords tag | pending |
| 8 | Thai URL 301 handling verification | pending |
| 9 | Hreflang tag verification (th, en, x-default) | pending |
| 10 | Updated OG tags with Thai keywords | pending |

---

## Comparison Pages

| Slug | Target Keyword (Tier) | Content | QA | Deploy | Live Date | Notes |
|------|----------------------|---------|----|---------|-----------| ------|
| genlabs-vs-photoroom | GenLabs vs Photoroom (T4) | content-pending | -- | -- | -- | |
| genlabs-vs-canva | GenLabs vs Canva (T4) | content-pending | -- | -- | -- | |
| genlabs-vs-midjourney | GenLabs vs Midjourney (T4) | content-pending | -- | -- | -- | |
| photoroom-alternative-thailand | Photoroom alternative Thailand (T4) | content-pending | -- | -- | -- | |

---

## Authority Pages

| Page | Template | Content | QA | Deploy | Live Date | Notes |
|------|----------|---------|----|---------|-----------| ------|
| /about | about.html | deployed (skeleton) | -- | deployed | 2026-03-29 | Needs Brain-quality copy |
| /faq | faq.html | deployed (skeleton) | -- | deployed | 2026-03-29 | Needs Brain-quality copy |

## Search Console & Webmaster Tools

| Task | Status | Date |
|------|--------|------|
| Google Site Verification env var set | done | 2026-03-30 |
| Google Search Console submitted | done | 2026-03-30 |
| Bing Webmaster Tools submitted | done | 2026-03-30 |

---

## Case Studies (future)

| Slug | Topic | Content | QA | Deploy | Live Date | Notes |
|------|-------|---------|----|---------|-----------| ------|
| thai-restaurant-ai-food-photography | Restaurant AI food photos | content-pending | -- | -- | -- | |
| shopee-seller-product-images | Shopee seller scaling | content-pending | -- | -- | -- | |

---

## Suggested Rollout Order

**Priority 0 (ship first — easiest wins + monster volume):**
1. Background Remover optimization (10 tasks) — existing page, 368K + 90.5K volume
2. image-compressor tool page (SD 2 — easiest rank in bank)
3. image-converter tool page (SD 5)

**Priority 1 (after Priority 0):**
4. enhance-photo tool page (existing FAL capability, SD 22)
5. ai-product-photography-thailand (T2 -- highest commercial intent, broadest)
6. shopee-product-image-ai (T3 -- highest platform volume)

**Priority 2:**
7. watermark-remover tool page (needs FAL inpainting QA first)
8. ai-image-generator + ai-photo-editor tool pages
9. ai-advertising-creatives (T2 -- commercial)
10. lazada-product-image-ai (T3 -- platform)
11. ai-social-media-graphics (T2 -- commercial)
12. tiktok-shop-product-image-ai (T3 -- platform)
13. ai-food-photography (T4 -- first-mover)
14. ai-fashion-product-photo (T4 -- first-mover)

Comparisons: Start after 3+ use-case pages are live (need credibility context).

---

## Publishing Cadence

- Use-case pages: 1-2 per week
- Comparison pages: 1 per week (start week 4+)
- Blog posts: 2-3 per week via blog-writer workflow
- Case studies: 1 per 2 weeks (start when real customer data available)

---

## Skill Chain for Page Content

**Use website-page-writer workflow** (or manual chain):
1. Read [[references/keyword-bank]] -- find target keyword cluster
2. audience-mapper -- match page to avatar/pain/outcome
3. brand-strategy-interpreter -- get brand frame
4. message-hierarchy-builder -- structure main claim, support, proof
5. website-copywriter -- write bilingual hero (40-60 word "atomic answer"), features, FAQ, CTA
6. thai-language-qa + brand-guardian -- QA gate
7. Hand off to GitHub: insert content into USE_CASE_PAGES/COMPARISON_PAGES, set enabled:true

---

## Related notes

- [[references/keyword-bank]]
- [[intelligence/market/thai-seo-landscape]]
- [[intelligence/market/background-removal-seo]]
- [[intelligence/market/free-tools-seo]]
- [[references/sops/tool-page-template]]
- [[references/workflows/workflow-library]]
- [[references/sops/blog-production-pipeline]]
- [[memory/index]]
