---
tags: [project, website]
type: implementation-checklist
status: pending
assigned-to: web-dev
page: /tools/background-remover (Thai default) + /en/tools/background-remover (English)
date: 2026-04-06
priority: high
---

# SEO Implementation — Background Remover Tool Page

Dev-ready implementation guide based on actual codebase inspection. Every change references the exact file and current state. Copy is ready to paste — no guessing required.

---

## Architecture Notes (Read First)

The site runs on Node.js + Express with token-injected HTML templates. **Not Next.js.** Changes are spread across multiple files:

| What | File | Role |
|---|---|---|
| Title tag + meta description | `server/i18nMeta.js` | Injected server-side via `{{PAGE_TITLE}}` and `{{PAGE_DESC}}` tokens |
| Body copy translations | `server/i18nBody.js` | Injected via `{{BODY_*}}` tokens — check if this file has bgremove entries |
| H1, H2, FAQ, meta keywords | `views/bgremove-tool.html` | Hardcoded in template with bilingual `lang-th-text` / `lang-en-text hidden` spans |
| JSON-LD FAQPage schema | `views/bgremove-tool.html` lines 89–136 | Thai-only schema regardless of language — must update when adding FAQ items |
| Sitemap lastmod | `server.js` lines 6955–6957 | Static date string, update after deploying changes |
| URL routing | `server/i18nRouting.js` | Thai = bare path (canonical), English = `/en/` prefix. `/th/` → 302 → bare path |

**Thai URL = the bare path.** `genlabs.in.th/tools/background-remover` IS the Thai URL. There is no separate `/th/` to create — it already exists and already redirects. Hreflang is already configured via the `hreflangTags()` function in i18nRouting.js.

---

## Current State vs Target State

### Title Tag

| | Thai (bare path) | English (/en/) |
|---|---|---|
| **Current** | `ลบพื้นหลังรูปภาพ ฟรี \| เปลี่ยนพื้นหลังรูปภาพ AI \| GenLabs` | `Free AI Background Remover — Instant Transparent PNG \| GenLabs` |
| **Target** | `ลบพื้นหลังรูปภาพ ฟรี \| ตัดพื้นหลัง AI อัตโนมัติ — GenLabs` | `Free AI Background Remover — Instant Transparent PNG \| GenLabs` *(no change)* |
| **Why** | เปลี่ยนพื้นหลัง (SD 37, 4.4K) is weaker than ตัดพื้นหลัง (SD 35, 90.5K) | English title already targets the right SD-83 terms for English market |

### Meta Description

| | Thai | English |
|---|---|---|
| **Current** | `ลบพื้นหลังรูปภาพออนไลน์ฟรี ใช้ AI เปลี่ยนพื้นหลังรูปภาพอัตโนมัติ ได้ผลลัพธ์ PNG โปร่งใส ไม่ต้องสมัครสมาชิก 3 ครั้งฟรีต่อวัน` | `Remove image backgrounds online in seconds with AI. Get a clean transparent PNG automatically — no sign-up required. Free 3 times per day, powered by GenLabs.` |
| **Target** | `ลบพื้นหลังรูปภาพฟรี ตัดพื้นหลัง AI อัตโนมัติ — ได้ PNG โปร่งใสภายในไม่กี่วินาที รองรับ Shopee, Lazada และโซเชียลมีเดีย ใช้ฟรี 3 ครั้ง/วัน ไม่ต้องสมัครสมาชิก` | *(no change)* |
| **Why** | Adds ตัดพื้นหลัง (90.5K) and Shopee/Lazada use case signal | English description is already good for the English market |

### H1

| | Thai span | English span |
|---|---|---|
| **Current** | `ลบพื้นหลังรูปภาพ ฟรี` ("ฟรี" in brand orange) | `Remove Image Background Free` |
| **Target** | `ลบพื้นหลังรูปภาพ ฟรี — ตัดพื้นหลัง AI อัตโนมัติ` | *(no change)* |
| **Why** | Adding ตัดพื้นหลัง to H1 captures 90.5K secondary keyword in the most important on-page tag |

### Sub-headline Body Copy

| | Thai | English |
|---|---|---|
| **Current** | `เปลี่ยนพื้นหลังรูปภาพด้วย AI อัตโนมัติ ได้ผลลัพธ์ PNG โปร่งใสภายไม่กี่วินาที` | `Remove backgrounds instantly with AI. Get transparent PNG results in seconds.` |
| **Target** | `ลบพื้นหลังรูปภาพฟรีด้วย AI อัตโนมัติ ตัดพื้นหลังอัตโนมัติภายในไม่กี่วินาที ใช้ได้ฟรี 3 ครั้งต่อวัน ไม่ต้องสมัครสมาชิก รองรับ PNG, JPG และ WebP ผลลัพธ์เป็นไฟล์ PNG โปร่งใสคุณภาพสูง เหมาะสำหรับรูปสินค้า Shopee / Lazada ภาพโซเชียลมีเดีย และงานออกแบบทุกประเภท` | *(no change — English page targets different market)* |
| **Why** | Covers all top-cluster keywords naturally: ลบพื้นหลัง, ตัดพื้นหลัง, PNG โปร่งใส, Shopee/Lazada, ไม่ต้องสมัครสมาชิก |

---

## 🔴 CRITICAL — Implement First

### Change 1 — Title Tag (Thai)

**File:** `server/i18nMeta.js`
**Key:** `'/tools/background-remover'` → `th.title`

```
CURRENT:
'ลบพื้นหลังรูปภาพ ฟรี | เปลี่ยนพื้นหลังรูปภาพ AI | GenLabs'

NEW:
'ลบพื้นหลังรูปภาพ ฟรี | ตัดพื้นหลัง AI อัตโนมัติ — GenLabs'
```

---

### Change 2 — Meta Description (Thai)

**File:** `server/i18nMeta.js`
**Key:** `'/tools/background-remover'` → `th.description`

```
CURRENT:
'ลบพื้นหลังรูปภาพออนไลน์ฟรี ใช้ AI เปลี่ยนพื้นหลังรูปภาพอัตโนมัติ ได้ผลลัพธ์ PNG โปร่งใส ไม่ต้องสมัครสมาชิก 3 ครั้งฟรีต่อวัน'

NEW:
'ลบพื้นหลังรูปภาพฟรี ตัดพื้นหลัง AI อัตโนมัติ — ได้ PNG โปร่งใสภายในไม่กี่วินาที รองรับ Shopee, Lazada และโซเชียลมีเดีย ใช้ฟรี 3 ครั้ง/วัน ไม่ต้องสมัครสมาชิก'
```

---

### Change 3 — H1 Thai Span

**File:** `views/bgremove-tool.html`
**Find:** `<span class="lang-th-text">` inside the `<h1>` tag

```
CURRENT (Thai span):
ลบพื้นหลังรูปภาพ <span style="color:var(--fire)">ฟรี</span>

NEW:
ลบพื้นหลังรูปภาพ <span style="color:var(--fire)">ฟรี</span> — ตัดพื้นหลัง AI อัตโนมัติ
```

Note: Do not touch the English span (`lang-en-text hidden`).

---

### Change 4 — Sub-headline Body Copy (Thai)

**File:** `views/bgremove-tool.html`
**Find:** The paragraph element containing `เปลี่ยนพื้นหลังรูปภาพด้วย AI อัตโนมัติ` in the Thai span

```
CURRENT (Thai span):
เปลี่ยนพื้นหลังรูปภาพด้วย AI อัตโนมัติ ได้ผลลัพธ์ PNG โปร่งใสภายไม่กี่วินาที

NEW (Thai span):
ลบพื้นหลังรูปภาพฟรีด้วย AI อัตโนมัติ ตัดพื้นหลังอัตโนมัติภายในไม่กี่วินาที ใช้ได้ฟรี 3 ครั้งต่อวัน ไม่ต้องสมัครสมาชิก รองรับ PNG, JPG และ WebP ผลลัพธ์เป็นไฟล์ PNG โปร่งใสคุณภาพสูง เหมาะสำหรับรูปสินค้า Shopee / Lazada ภาพโซเชียลมีเดีย และงานออกแบบทุกประเภท
```

Note: Do not touch the English paragraph span.

---

### Change 5 — Add 4 New FAQ Items

**File:** `views/bgremove-tool.html`
**Where:** After the last existing FAQ item (currently 5 items — add after item 5)

Each FAQ item follows the existing HTML pattern with bilingual spans. Add these 4 items:

**New FAQ Item 6:**
```html
<div class="faq-item">
  <button class="faq-question" onclick="toggleFaq(this)">
    <span class="lang-th-text">ตัดพื้นหลังรูปภาพ ออนไลน์ ทำยังไง?</span>
    <span class="lang-en-text hidden">How do I cut out an image background online?</span>
    <svg><!-- existing chevron SVG --></svg>
  </button>
  <div class="faq-answer hidden">
    <span class="lang-th-text">อัปโหลดรูปภาพของคุณ → AI ตัดพื้นหลังอัตโนมัติ → ดาวน์โหลดไฟล์ PNG โปร่งใส ไม่ต้องติดตั้งโปรแกรม ไม่ต้องสมัครสมาชิก ทำได้ทันทีบนเว็บ ใช้ฟรี 3 ครั้งต่อวัน</span>
    <span class="lang-en-text hidden">Upload your image → AI automatically cuts the background → Download your transparent PNG. No software to install, no signup required. Works instantly in your browser. Free 3 times per day.</span>
  </div>
</div>
```

**New FAQ Item 7:**
```html
<div class="faq-item">
  <button class="faq-question" onclick="toggleFaq(this)">
    <span class="lang-th-text">เว็บลบพื้นหลังรูปภาพที่ดีที่สุดคืออะไร?</span>
    <span class="lang-en-text hidden">What is the best website to remove image backgrounds?</span>
    <svg><!-- existing chevron SVG --></svg>
  </button>
  <div class="faq-answer hidden">
    <span class="lang-th-text">GenLabs ลบพื้นหลังรูปภาพด้วย AI อัตโนมัติ ได้ผลลัพธ์ PNG โปร่งใสคุณภาพสูง ใช้ฟรี 3 ครั้ง/วัน ไม่ต้องสมัครสมาชิก รองรับรูปสินค้า Shopee/Lazada รูปบุคคล และทุกประเภทภาพ</span>
    <span class="lang-en-text hidden">GenLabs removes image backgrounds with AI automatically, delivering high-quality transparent PNG results. Free 3 times per day, no signup required. Works great for product photos, portraits, and any image type.</span>
  </div>
</div>
```

**New FAQ Item 8:**
```html
<div class="faq-item">
  <button class="faq-question" onclick="toggleFaq(this)">
    <span class="lang-th-text">ลบพื้นหลัง PNG ฟรี ได้ที่ไหน?</span>
    <span class="lang-en-text hidden">Where can I remove a background and get a free PNG?</span>
    <svg><!-- existing chevron SVG --></svg>
  </button>
  <div class="faq-answer hidden">
    <span class="lang-th-text">ที่ GenLabs — ลบพื้นหลังรูปภาพได้ฟรี ผลลัพธ์เป็นไฟล์ PNG โปร่งใส ไม่มีลายน้ำ ไม่ต้องสมัครสมาชิก ใช้ได้ฟรี 3 ครั้งต่อวัน ดาวน์โหลดได้ทันที</span>
    <span class="lang-en-text hidden">At GenLabs — remove image backgrounds for free and download a transparent PNG with no watermark. No signup required. Free 3 times per day.</span>
  </div>
</div>
```

**New FAQ Item 9:**
```html
<div class="faq-item">
  <button class="faq-question" onclick="toggleFaq(this)">
    <span class="lang-th-text">ลบพื้นหลังรูปสินค้า Shopee / Lazada ได้ไหม?</span>
    <span class="lang-en-text hidden">Can I use this to remove backgrounds from product photos for Shopee or Lazada?</span>
    <svg><!-- existing chevron SVG --></svg>
  </button>
  <div class="faq-answer hidden">
    <span class="lang-th-text">ได้เลย — GenLabs เหมาะมากสำหรับรูปสินค้า Shopee และ Lazada AI ลบพื้นหลังอัตโนมัติ ได้ PNG โปร่งใส พร้อมลิสต์สินค้าทันที ใช้ฟรี 3 ครั้ง/วัน หรืออัปเกรดเป็น Starter ฿99 สำหรับ 10 เครดิต</span>
    <span class="lang-en-text hidden">Absolutely — GenLabs works great for Shopee and Lazada product photos. AI removes the background automatically, giving you a transparent PNG ready to list immediately. Free 3 times per day, or upgrade to Starter ฿99 for 10 credits.</span>
  </div>
</div>
```

**Also update the JSON-LD FAQPage schema** (lines 89–136 of bgremove-tool.html) to add these 4 Q&A pairs. Copy the existing pattern and add 4 new `{"@type": "Question", ...}` objects:

```json
{
  "@type": "Question",
  "name": "ตัดพื้นหลังรูปภาพ ออนไลน์ ทำยังไง?",
  "acceptedAnswer": {
    "@type": "Answer",
    "text": "อัปโหลดรูปภาพ → AI ตัดพื้นหลังอัตโนมัติ → ดาวน์โหลด PNG โปร่งใส ไม่ต้องติดตั้งโปรแกรม ไม่ต้องสมัครสมาชิก ใช้ฟรี 3 ครั้งต่อวัน"
  }
},
{
  "@type": "Question",
  "name": "เว็บลบพื้นหลังรูปภาพที่ดีที่สุดคืออะไร?",
  "acceptedAnswer": {
    "@type": "Answer",
    "text": "GenLabs ลบพื้นหลังด้วย AI อัตโนมัติ PNG โปร่งใสคุณภาพสูง ฟรี 3 ครั้ง/วัน ไม่ต้องสมัครสมาชิก"
  }
},
{
  "@type": "Question",
  "name": "ลบพื้นหลัง PNG ฟรี ได้ที่ไหน?",
  "acceptedAnswer": {
    "@type": "Answer",
    "text": "ที่ GenLabs — ลบพื้นหลังฟรี PNG โปร่งใส ไม่มีลายน้ำ ไม่ต้องสมัครสมาชิก ฟรี 3 ครั้งต่อวัน"
  }
},
{
  "@type": "Question",
  "name": "ลบพื้นหลังรูปสินค้า Shopee / Lazada ได้ไหม?",
  "acceptedAnswer": {
    "@type": "Answer",
    "text": "ได้เลย — GenLabs เหมาะสำหรับรูปสินค้า Shopee และ Lazada AI ลบพื้นหลังอัตโนมัติ PNG โปร่งใส พร้อมลิสต์สินค้า ฟรี 3 ครั้ง/วัน"
  }
}
```

---

## 🟡 MEDIUM IMPACT — Implement Second

### Change 6 — H2 Section Renames

**File:** `views/bgremove-tool.html`

| Current (Thai span) | Current (English span) | New (Thai span) | New (English span) |
|---|---|---|---|
| `วิธีลบพื้นหลังรูปภาพ` | `How It Works` | `วิธีลบพื้นหลังรูปภาพด้วย AI` | `How to Remove Background with AI` |
| `เหมาะสำหรับทุกธุรกิจ` | `Perfect for Every Business` | `ลบพื้นหลังรูปสินค้า — Shopee, Lazada และโซเชียลมีเดีย` | `Perfect for Shopee, Lazada & Social Media` |

---

### Change 7 — Add New H2 Section: Online Free

**File:** `views/bgremove-tool.html`
**Where:** Add a new content section after the "How It Works" steps section and before the use-cases grid.

New H2 (bilingual):
```html
<h2>
  <span class="lang-th-text">ตัดพื้นหลังฟรี ออนไลน์ ไม่ต้องติดตั้ง</span>
  <span class="lang-en-text hidden">Free Online Background Cutter — No Installation</span>
</h2>
```

Supporting copy (Thai span):
```
ไม่ต้อง Photoshop ไม่ต้องติดตั้งโปรแกรม เพียงเปิดเบราว์เซอร์ อัปโหลดรูป และ AI จะลบพื้นหลังอัตโนมัติ รองรับ PNG, JPG, WebP ทำได้บนมือถือและคอมพิวเตอร์
```

---

### Change 8 — Meta Keywords (Expanded)

**File:** `views/bgremove-tool.html`
**Line:** ~9 (the hardcoded `<meta name="keywords">` tag)

```
CURRENT:
ลบพื้นหลังรูปภาพ, เปลี่ยนพื้นหลังรูปภาพ, ลบพื้นหลัง AI, remove background, ลบพื้นหลังรูปสินค้า, ลบฉากหลังรูป, background remover, GenLabs

NEW:
ลบพื้นหลัง, ตัดพื้นหลัง, ลบพื้นหลังฟรี, ตัดพื้นหลังฟรี, ลบพื้นหลังรูปภาพ, ตัดรูปภาพ, ลบพื้นหลัง png, เปลี่ยนพื้นหลังรูปภาพ, ลบพื้นหลัง AI, remove background, remove background free, background remover, ลบพื้นหลังออนไลน์, ai background remover, GenLabs
```

Note: Meta keywords have minimal SEO impact on Google but help Bing/Yahoo and provide anchor language for other on-page elements. Worth updating while touching the file.

---

## 🟢 LONG-TERM — Plan for Next Sprint

### Change 9 — OG Title Tag Update

**File:** `views/bgremove-tool.html`
**Find:** `<meta property="og:title">` or equivalent OG title token

Check if OG title is hardcoded in the template or injected via a token. If hardcoded:

```
CURRENT (Thai):
(check current value in template)

NEW (Thai):
ลบพื้นหลังรูปภาพฟรี | ตัดพื้นหลัง AI อัตโนมัติ — GenLabs
```

If OG title is injected from i18nMeta.js, add a separate `ogTitle` key alongside the existing `title` key for Thai.

---

### Change 10 — Sitemap lastmod Update

**File:** `server.js`
**Lines:** ~6955–6957 (the background-remover sitemap entry)

```
CURRENT:
lastmod: '2026-04-01'

NEW:
lastmod: '2026-04-06'
```

Update this date each time you deploy SEO changes. It signals to crawlers that the page has been updated and should be re-indexed.

---

### Change 11 — HowTo Schema Update (Bonus)

**File:** `views/bgremove-tool.html`
**Lines:** HowTo JSON-LD block (existing structured data)

After deploying the new H2 sections, update the HowTo schema step names to match the new Thai H2 headings. This keeps schema consistent with visible page content (a ranking signal).

---

## Implementation Order

Run these in sequence across 2 deployments:

**Deployment 1 — Highest impact (ship first):**
1. Change 1 — Title tag Thai (`i18nMeta.js`)
2. Change 2 — Meta description Thai (`i18nMeta.js`)
3. Change 3 — H1 Thai span (`bgremove-tool.html`)
4. Change 4 — Sub-headline body copy Thai (`bgremove-tool.html`)
5. Change 5 — 4 new FAQ items + JSON-LD update (`bgremove-tool.html`)
6. Change 10 — Sitemap lastmod (`server.js`)

**Deployment 2 — Medium impact (next sprint):**
7. Change 6 — H2 renames (`bgremove-tool.html`)
8. Change 7 — New H2 section (`bgremove-tool.html`)
9. Change 8 — Meta keywords (`bgremove-tool.html`)
10. Change 9 — OG title (`bgremove-tool.html` or `i18nMeta.js`)
11. Change 11 — HowTo schema update (`bgremove-tool.html`)

---

## What Does NOT Need to Change

- **Thai URL structure** — `genlabs.in.th/tools/background-remover` already IS the Thai URL. No new route needed. The bare path = Thai. `/th/` already redirects to bare path.
- **Hreflang** — Already configured dynamically via `hreflangTags()` in `server/i18nRouting.js`. Points to Thai (bare) and English (`/en/`). x-default = Thai. No change needed.
- **English page** — The English title/meta/body is already correct for the English-language search market. English terms are SD 69-83 — not the primary opportunity. Leave the English copy as-is.
- **URL routing** — Single route handler serves both languages via `req.lang`. No new routes needed for the existing tool page.

---

## Keyword Opportunity Summary

The changes above collectively target:

| Keyword | Volume | SD | CPC | Current Status |
|---|---|---|---|---|
| ลบพื้นหลัง | 368,000/mo | 37 | ฿5.87 | Partially targeted (in H1 Thai) |
| ตัดพื้นหลัง | 90,500/mo | 35 | ฿7.18 | NOT currently in H1 or title |
| ลบพื้นหลังฟรี | 40,500/mo | 37 | ฿2.28 | Not in title (เปลี่ยนพื้นหลัง used instead) |
| ตัดรูปภาพพื้นหลัง | 6,600/mo | 34 | ฿9.46 | Not targeted |
| ลบพื้นหลัง png | 5,400/mo | 37 | ฿5.87 | In keywords meta only |
| ตัดพื้นหลัง ฟรี | 6,600/mo | 21 | ฿2.28 | Not targeted |

Total additional addressable volume from these changes: **~500K+/mo**

---

## Related Notes

- [[intelligence/market/background-removal-seo]]
- [[intelligence/market/briefings/marketing-background-removal]]
- [[projects/website/background-removal-landing-pages-brief]]
- [[raw-knowledge/seo/background-removal-keyword-research-2026-04-06]]
