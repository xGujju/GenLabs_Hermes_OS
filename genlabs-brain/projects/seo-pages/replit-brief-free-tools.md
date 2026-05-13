---
tags: [project, brief, handoff]
type: handoff-brief
status: active
date: 2026-04-06
target: replit-production
---

# Replit Production Brief — Free Tools Growth Strategy

> Comprehensive build brief for the GenLabs Replit repo. Covers infrastructure, SEO, design system, copy, routes, APIs, rate limiting, and QA. Hand this entire doc to the Replit side — it is the single source of truth for the build.

**Repo:** `c:\Projects\GenLabs\` (separate from Brain vault)
**Stack:** Node.js + Express + vanilla JS + Sharp + FAL.ai
**Deployment:** Replit (single-process)
**Domain:** genlabs.in.th
**Languages:** Thai-first bilingual (Thai + English)

---

## 0. Executive Summary

Build **6 free tool landing pages** + **1 free tools hub page** and **optimize the existing background remover page** for Thai SEO. Total addressable Thai search volume captured: **~520,000+/month**.

Strategic reason: every free tool is an organic traffic funnel into GenLabs Starter ฿99. The biggest wins:
- `บีบอัดรูปภาพ` — SD 2 (easiest rank in entire keyword bank), 4,400/mo
- `แปลงไฟล์รูป` — SD 5, 1,900/mo
- `ลบพื้นหลัง` — 368,000/mo (existing page needs 10 SEO changes)

**Build order:**
1. Phase 0 — Shared infra (rate limiter refactor, i18nMeta, sitemap)
2. Background Remover SEO optimization (parallel with Phase 0)
3. P1 Image Compressor
4. P2 File Format Converter
5. P3 Photo Enhancer
6. P4 Watermark Remover (pre-gated on FAL inpainting QA)
7. P5 AI Image Generator
8. P6 AI Photo Editor
9. `/tools` hub page

---

## 1. Shared Infrastructure (Phase 0 — Day 1)

### 1.1 Rate Limiter Refactor

**Current state:** `_publicToolUsage` Map in `server.js` lines ~339–371 is hard-wired to bg-remover only.

**Required change:** Generalize to support N tools, each with independent daily counters.

```js
// server.js — replace existing _publicToolUsage
const _publicToolUsage = new Map();
// Key format: `${toolName}::${ip}::${fingerprint}`
// Value: { count, firstUseAt, lastUseAt }

const TOOL_LIMITS = {
  'bg-remove': 3,
  'compress': 5,
  'convert': 5,
  'enhance': 2,
  'watermark': 2,
  'ai-gen': 1,
  'ai-edit': 1,
};

function checkRateLimit(toolName, ip, fingerprint) {
  const key = `${toolName}::${ip}::${fingerprint}`;
  const limit = TOOL_LIMITS[toolName] || 1;
  const now = Date.now();
  const ONE_DAY = 24 * 60 * 60 * 1000;
  const entry = _publicToolUsage.get(key);

  if (!entry || now - entry.firstUseAt > ONE_DAY) {
    _publicToolUsage.set(key, { count: 1, firstUseAt: now, lastUseAt: now });
    return { allowed: true, remaining: limit - 1, resetAt: now + ONE_DAY };
  }
  if (entry.count >= limit) {
    return { allowed: false, remaining: 0, resetAt: entry.firstUseAt + ONE_DAY };
  }
  entry.count += 1;
  entry.lastUseAt = now;
  return { allowed: true, remaining: limit - entry.count, resetAt: entry.firstUseAt + ONE_DAY };
}
```

**Cleanup job:** Add a setInterval running every hour to prune entries older than 24h (keep memory bounded).

**Response headers** (set on every public tool endpoint):
```
X-RateLimit-Limit: <limit>
X-RateLimit-Remaining: <remaining>
X-RateLimit-Reset: <unix-ms>
```

**Gate response** when blocked (HTTP 429):
```json
{
  "error": "daily_limit_reached",
  "message_th": "ใช้ครบโควตาวันนี้แล้ว สมัครฟรีเพื่อใช้ต่อ หรืออัพเกรด Starter ฿99",
  "message_en": "Daily limit reached. Sign up free to continue or upgrade to Starter ฿99",
  "resetAt": 1712534400000,
  "signupUrl": "/login",
  "upgradeUrl": "/pricing"
}
```

### 1.2 i18nMeta Additions

In `server/i18nMeta.js`, add entries for all 7 new routes. Format matches existing bg-remove entry.

```js
// Add these keys to i18nMeta.js
'/tools': {
  th: {
    title: 'เครื่องมือแต่งรูปฟรี จาก GenLabs | ลบพื้นหลัง บีบอัดรูป แปลงไฟล์',
    description: 'เครื่องมือ AI ฟรี สำหรับแบรนด์ไทย ลบพื้นหลัง บีบอัดรูป แปลงไฟล์ แก้ภาพเบลอ สร้างรูป AI ใช้ได้ทันทีไม่ต้องสมัคร',
    keywords: 'เครื่องมือแต่งรูป, เครื่องมือฟรี, ลบพื้นหลัง, บีบอัดรูปภาพ, แปลงไฟล์รูป, สร้างรูป ai',
  },
  en: {
    title: 'Free AI Image Tools | GenLabs',
    description: 'Free AI tools for Thai brands: background remover, image compressor, format converter, blur fix, AI image generator. No signup required.',
    keywords: 'free image tools, background remover, image compressor, file converter, ai image',
  },
},
'/tools/image-compressor': {
  th: {
    title: 'บีบอัดรูปภาพ ฟรี ไม่เสียคุณภาพ | Image Compressor | GenLabs',
    description: 'บีบอัดรูปภาพ JPG PNG WebP ออนไลน์ ฟรี ไม่เสียคุณภาพ เลือกขนาดได้ 100KB 200KB 500KB 1MB ใช้ได้ทันทีไม่ต้องสมัคร',
    keywords: 'บีบอัดรูปภาพ, บีบอัดรูป ไม่เสียคุณภาพ, บีบอัดรูป ออนไลน์, compress image thai, image compressor free',
  },
  en: {
    title: 'Free Image Compressor — Compress JPG PNG WebP | GenLabs',
    description: 'Free online image compressor. Compress JPG, PNG, WebP images without losing quality. Target 100KB, 200KB, 500KB, 1MB. No signup.',
    keywords: 'image compressor, compress image online, compress jpg, compress png, free image compressor',
  },
},
'/tools/image-converter': {
  th: {
    title: 'แปลงไฟล์รูปภาพ ฟรี HEIC JPG PNG WebP PDF | File Converter | GenLabs',
    description: 'แปลงไฟล์รูปภาพออนไลน์ฟรี รองรับ HEIC JPG PNG WebP PDF แปลงจาก iPhone ได้ ใช้ได้ทันทีไม่ต้องสมัคร',
    keywords: 'แปลงไฟล์รูป, แปลง heic เป็น jpg, แปลง png เป็น jpg, convert image thai, heic converter',
  },
  en: {
    title: 'Free Image Converter — HEIC JPG PNG WebP PDF | GenLabs',
    description: 'Free online image format converter. HEIC to JPG, PNG to JPG, WebP, PDF. iPhone HEIC supported. No signup required.',
    keywords: 'image converter, heic to jpg, png to jpg, file format converter, free converter',
  },
},
'/tools/enhance-photo': {
  th: {
    title: 'แก้ภาพเบลอ ด้วย AI ฟรี | Photo Enhancer | GenLabs',
    description: 'แก้ภาพเบลอ ทำภาพเก่าให้ชัด ด้วย AI ฟรี อัพสเกล 2 เท่า ใช้ได้ทันที 2 รูปต่อวัน',
    keywords: 'แก้ภาพเบลอ, ทำให้รูปชัด, แก้รูปเบลอ ai, photo enhancer, upscale image',
  },
  en: {
    title: 'Free AI Photo Enhancer — Fix Blurry Images | GenLabs',
    description: 'Fix blurry photos with AI. Free online photo enhancer. Sharpen old images, 2x upscale. No signup.',
    keywords: 'photo enhancer, fix blurry image, ai upscaler, sharpen photo, image enhancer',
  },
},
'/tools/watermark-remover': {
  th: {
    title: 'ลบลายน้ำรูปภาพ ฟรี ด้วย AI | Watermark Remover | GenLabs',
    description: 'ลบลายน้ำจากรูปภาพของคุณเอง ด้วย AI ฟรี วาดพื้นที่ลายน้ำ แล้วให้ AI ลบให้ ใช้กับรูปของคุณเองเท่านั้น',
    keywords: 'ลบลายน้ำรูป, ลบลายน้ำ ai, watermark remover, remove watermark',
  },
  en: {
    title: 'Free AI Watermark Remover | GenLabs',
    description: 'Remove watermarks from your own photos with AI. Paint over the watermark, AI erases it. Own content only.',
    keywords: 'watermark remover, remove watermark ai, erase watermark, ai inpainting',
  },
},
'/tools/ai-image-generator': {
  th: {
    title: 'สร้างรูป AI ฟรี ภาษาไทย | AI Image Generator | GenLabs',
    description: 'สร้างรูปภาพด้วย AI ฟรี พิมพ์คำสั่งภาษาไทย เลือกสไตล์ ได้รูปคุณภาพสูง ใช้ได้ทันที 1 รูปต่อวัน',
    keywords: 'สร้างรูป ai, ai สร้างภาพ, ai สร้างรูป, ai image generator, ai สร้างภาพ ภาษาไทย',
  },
  en: {
    title: 'Free AI Image Generator | Thai Language | GenLabs',
    description: 'Generate AI images free. Thai language prompts supported. 5 featured styles. No signup. 1 free generation per day.',
    keywords: 'ai image generator, free ai image, ai art generator, text to image',
  },
},
'/tools/ai-photo-editor': {
  th: {
    title: 'แต่งรูป AI ฟรี ภาษาไทย | AI Photo Editor | GenLabs',
    description: 'แต่งรูปด้วย AI ฟรี อัพโหลดรูป + พิมพ์คำสั่งภาษาไทย AI แต่งให้ทันที 1 รูปต่อวัน',
    keywords: 'แต่งรูป ai, แต่งรูปด้วย ai, ai photo editor, แต่งรูปออนไลน์',
  },
  en: {
    title: 'Free AI Photo Editor — Thai Language | GenLabs',
    description: 'Edit photos with AI using Thai language instructions. Upload + prompt + download. 1 free edit per day.',
    keywords: 'ai photo editor, edit photo ai, ai image editor, free photo editor',
  },
},
```

**Also update existing `/bgremove` entry** (see section 2 below — 10 SEO changes).

### 1.3 Sitemap Additions

In the sitemap handler (around `server.js` lines 6910–6965), add these to `staticPages`:

```js
const staticPages = [
  // ... existing entries
  { path: '/tools', priority: 0.85, changefreq: 'weekly' },
  { path: '/tools/image-compressor', priority: 0.9, changefreq: 'weekly' },
  { path: '/tools/image-converter', priority: 0.9, changefreq: 'weekly' },
  { path: '/tools/enhance-photo', priority: 0.85, changefreq: 'weekly' },
  { path: '/tools/watermark-remover', priority: 0.85, changefreq: 'weekly' },
  { path: '/tools/ai-image-generator', priority: 0.85, changefreq: 'weekly' },
  { path: '/tools/ai-photo-editor', priority: 0.85, changefreq: 'weekly' },
];
```

Both Thai (`/th/tools/...`) and English URLs must appear with proper hreflang in the sitemap `<xhtml:link>` entries (follow existing bg-remove pattern).

### 1.4 New NPM Dependencies

Add to `package.json`:
```json
{
  "heic-convert": "^2.1.0",
  "pdfkit": "^0.14.0"
}
```

Both are pure-JS (no native compile needed on Replit). Run `npm install heic-convert pdfkit`.

---

## 2. Background Remover SEO Optimization (10 Tasks — Day 1)

**Target keywords:**
- `ลบพื้นหลัง` — 368,000/mo, SD 37
- `ตัดพื้นหลัง` — 90,500/mo, SD 33
- `ลบพื้นหลังฟรี` — 40,500/mo, SD 37
- `ลบพื้นหลังรูปภาพ` — 22,200/mo, SD 37
- `ลบพื้นหลังภาพ` — 9,900/mo, SD 37

Files to edit: `views/bgremove-tool.html`, `server/i18nMeta.js`, `server.js` (hreflang + redirect verification).

### Task 1 — Thai H1

Replace current H1 with:
```html
<h1>ลบพื้นหลัง / ตัดพื้นหลังรูปภาพ ฟรี ด้วย AI</h1>
<p class="subhead-th">ลบพื้นหลังรูปสินค้า ตัดพื้นหลังคน ลบพื้นหลังออนไลน์ ใช้ได้ทันทีไม่ต้องสมัคร</p>
```

### Task 2 — Meta Title (Thai-first)

In `i18nMeta.js` `/bgremove` th entry:
```
title: 'ลบพื้นหลัง ตัดพื้นหลังรูปภาพ ฟรี | Background Remover | GenLabs'
```

### Task 3 — Bilingual Body Paragraph (40–60 words)

Insert below the hero tool, above the features section:
```html
<p class="intro-body-th">
  ลบพื้นหลังรูปภาพฟรีด้วย AI ไม่ต้องใช้ Photoshop อัพโหลดรูปสินค้า รูปคน รูปภาพใดๆ
  AI ตัดพื้นหลังออกให้อัตโนมัติ ได้ไฟล์ PNG พื้นหลังใส พร้อมเปลี่ยนพื้นหลังรูปภาพใหม่
  ใช้ฟรี ไม่ต้องสมัครสมาชิก ใช้ได้ 3 ครั้งต่อวัน
</p>
<p class="intro-body-en">
  Free AI background remover. No Photoshop needed. Upload product photos, portraits, any image
  and AI removes the background automatically. Download transparent PNG. No signup, 3 free uses per day.
</p>
```

### Task 4 — Thai FAQ + FAQPage JSON-LD

Add 4 new Thai FAQ entries inside the existing FAQ section, and update the FAQPage JSON-LD schema to include them:

```html
<details>
  <summary>ลบพื้นหลังรูปสินค้าได้ไหม?</summary>
  <p>ได้ครับ AI ของ GenLabs ออกแบบมาสำหรับรูปสินค้าโดยเฉพาะ ตัดขอบสินค้าได้แม่นยำ เหมาะกับร้านค้าออนไลน์ Shopee Lazada TikTok Shop</p>
</details>
<details>
  <summary>ลบพื้นหลังฟรีจริงไหม? ต้องสมัครสมาชิกไหม?</summary>
  <p>ฟรีจริง ไม่ต้องสมัครสมาชิก ใช้ได้ 3 ครั้งต่อวัน ถ้าต้องใช้มากกว่านี้ สมัครฟรีเพื่อใช้ต่อได้</p>
</details>
<details>
  <summary>ตัดพื้นหลังรูปคน ได้ไหม? แม่นแค่ไหน?</summary>
  <p>ตัดได้ครับ AI จะแยกขอบผม ขอบเสื้อผ้าได้ละเอียด เหมาะกับรูปโปรไฟล์ รูปพนักงาน รูปโมเดล</p>
</details>
<details>
  <summary>ลบพื้นหลังแล้ว เปลี่ยนเป็นพื้นหลังใหม่ได้ไหม?</summary>
  <p>ได้ครับ หลังจากลบพื้นหลังเสร็จ คุณสามารถใช้ GenLabs สร้างพื้นหลังใหม่ได้ 500+ สไตล์ เริ่มต้น ฿99</p>
</details>
```

JSON-LD update:
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {"@type":"Question","name":"ลบพื้นหลังรูปสินค้าได้ไหม?","acceptedAnswer":{"@type":"Answer","text":"ได้ AI ของ GenLabs ออกแบบมาสำหรับรูปสินค้าโดยเฉพาะ..."}},
    {"@type":"Question","name":"ลบพื้นหลังฟรีจริงไหม?","acceptedAnswer":{"@type":"Answer","text":"ฟรีจริง ไม่ต้องสมัครสมาชิก ใช้ได้ 3 ครั้งต่อวัน..."}},
    {"@type":"Question","name":"ตัดพื้นหลังรูปคน แม่นแค่ไหน?","acceptedAnswer":{"@type":"Answer","text":"AI จะแยกขอบผม ขอบเสื้อผ้าได้ละเอียด..."}},
    {"@type":"Question","name":"ลบพื้นหลังแล้วเปลี่ยนพื้นหลังใหม่ได้ไหม?","acceptedAnswer":{"@type":"Answer","text":"ได้ GenLabs สร้างพื้นหลังใหม่ได้ 500+ สไตล์..."}}
  ]
}
</script>
```

### Task 5 — Bilingual Meta Description

```
description_th: 'ลบพื้นหลังรูปภาพ ฟรี ด้วย AI ตัดพื้นหลังสินค้า ลบพื้นหลังคน ได้ PNG พื้นหลังใส ใช้ออนไลน์ไม่ต้องสมัคร 3 ครั้งฟรีต่อวัน'
description_en: 'Free AI background remover. Cut out product backgrounds, remove backgrounds from people. Download transparent PNG. No signup, 3 free uses per day.'
```

### Task 6 — H2 Sections by Keyword Cluster

Add 4 H2 sections below the tool and above the FAQ, each targeting a keyword sub-cluster with 80-120 words:

```html
<h2>ลบพื้นหลังรูปสินค้า สำหรับร้านค้าออนไลน์</h2>
<h2>ลบพื้นหลังรูปคน และรูปโมเดล</h2>
<h2>เปลี่ยนพื้นหลังรูปภาพ จากสตูดิโอเป็นไลฟ์สไตล์</h2>
<h2>ลบพื้นหลังออนไลน์ ฟรี — ไม่ต้องโหลดโปรแกรม</h2>
```

Each H2 body must use the keyword naturally 2-3 times and link to 1 related blog article (after blog articles are written per Brain plan).

### Task 7 — Meta Keywords Tag

```html
<meta name="keywords" content="ลบพื้นหลัง, ตัดพื้นหลัง, ลบพื้นหลังรูปภาพ, ลบพื้นหลังรูปสินค้า, ลบพื้นหลังฟรี, เปลี่ยนพื้นหลังรูปภาพ, ai ลบพื้นหลัง, โปรแกรมลบพื้นหลัง, background remover, remove background free, ai background remover">
```

### Task 8 — Thai URL 301 Redirect Verification

Verify `server/i18nRouting.js` — `/th/bgremove` must **301** redirect to `/bgremove` (not 302). Check response:
```bash
curl -I https://genlabs.in.th/th/bgremove
# Expect: HTTP/2 301
# Expect: location: /bgremove
```

If 302, update the redirect status code to 301.

### Task 9 — Hreflang Verification

Required tags in `<head>`:
```html
<link rel="alternate" hreflang="th" href="https://genlabs.in.th/bgremove">
<link rel="alternate" hreflang="en" href="https://genlabs.in.th/bgremove">
<link rel="alternate" hreflang="x-default" href="https://genlabs.in.th/bgremove">
```

### Task 10 — OG Tags Thai-first

```html
<meta property="og:title" content="ลบพื้นหลัง ตัดพื้นหลังรูปภาพ ฟรี | GenLabs">
<meta property="og:description" content="ลบพื้นหลังรูปภาพ ฟรี ด้วย AI ไม่ต้องสมัครสมาชิก 3 ครั้งฟรีต่อวัน">
<meta property="og:image" content="https://genlabs.in.th/assets/og/bgremove-th.jpg">
<meta property="og:locale" content="th_TH">
<meta property="og:locale:alternate" content="en_US">
```

OG image must be a new Thai creative — H1 text rendered in Thai on the image, 1200×630px.

---

## 3. Tool Pages — Universal Design System

All 6 tool pages share the same design system. Build one `tool-page.css` + `tool-page.js` and reuse across pages.

### 3.1 Page Layout (Required Sections in Order)

```
┌─────────────────────────────────────┐
│ Header (sticky) — GenLabs logo + nav │
├─────────────────────────────────────┤
│ HERO                                 │
│  - Thai H1 (primary keyword first)  │
│  - 1-sentence atomic answer          │
│  - CTA: "เริ่มใช้ฟรี" (scrolls to   │
│    tool below)                       │
├─────────────────────────────────────┤
│ TOOL EMBED                           │
│  - Working tool UI                   │
│  - Rate limit indicator              │
│  - Result preview + download         │
├─────────────────────────────────────┤
│ HOW IT WORKS (3 visual steps)        │
├─────────────────────────────────────┤
│ THAI BODY COPY (200-300 words)       │
│  - Keyword cluster used naturally    │
│  - H2 headings by sub-cluster        │
├─────────────────────────────────────┤
│ FREE VS PAID COMPARISON              │
│  - What free tool does               │
│  - What GenLabs full product does    │
├─────────────────────────────────────┤
│ FAQ (8+ Thai Q&As)                   │
│  - FAQPage JSON-LD schema            │
├─────────────────────────────────────┤
│ RELATED TOOLS (3-card grid)          │
├─────────────────────────────────────┤
│ MAIN PRODUCT CTA                     │
│  - Starter ฿99 offer card            │
│  - "เริ่มต้นใช้ GenLabs" button      │
├─────────────────────────────────────┤
│ Footer                               │
└─────────────────────────────────────┘
```

### 3.2 Design Tokens (match existing GenLabs site)

```css
:root {
  /* Primary palette */
  --gl-primary: #6366f1;      /* GenLabs indigo */
  --gl-primary-dark: #4f46e5;
  --gl-accent: #ec4899;       /* pink accent */
  --gl-dark: #0f172a;         /* bg dark */
  --gl-surface: #1e293b;      /* card bg */
  --gl-text: #f1f5f9;         /* primary text */
  --gl-text-muted: #94a3b8;
  --gl-border: rgba(148,163,184,0.15);

  /* Semantic */
  --gl-success: #10b981;
  --gl-warning: #f59e0b;
  --gl-error: #ef4444;

  /* Radius + shadow */
  --gl-radius: 12px;
  --gl-radius-lg: 20px;
  --gl-shadow: 0 20px 60px -20px rgba(99,102,241,0.35);

  /* Typography */
  --gl-font-th: 'LINE Seed Sans TH', 'Noto Sans Thai', system-ui, sans-serif;
  --gl-font-en: 'Inter', system-ui, sans-serif;
}
```

Use existing site fonts — do NOT introduce new font stacks.

### 3.3 Hero Section Spec

- **Background:** gradient `linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #312e81 100%)`
- **Max width:** 1200px centered, padding 80px 24px on desktop, 48px 16px mobile
- **H1:** font-size 48px desktop / 32px mobile, font-weight 700, line-height 1.15, color `--gl-text`, Thai font stack
- **Subhead:** font-size 18px desktop / 16px mobile, color `--gl-text-muted`, max-width 640px
- **Primary CTA button:** background `--gl-primary`, padding 16px 32px, border-radius `--gl-radius`, font-size 16px, font-weight 600
- **Atomic answer paragraph** (below H1): 1-2 sentences max, answers the search query directly in first 40 words

### 3.4 Tool Embed Section

**Card container:**
- Background `--gl-surface`
- Border 1px solid `--gl-border`
- Border-radius `--gl-radius-lg`
- Padding 32px desktop / 20px mobile
- Max-width 800px
- Box-shadow `--gl-shadow`

**Upload zone:**
- Drag-and-drop area with dashed border
- Accepted formats listed below
- Max file size: 10MB
- Click to browse fallback

**Rate limit indicator** (top-right of card):
```
ใช้ได้อีก 3/5 ครั้งวันนี้
```
- Color: `--gl-success` if >1 remaining, `--gl-warning` if 1, `--gl-error` if 0
- Reset countdown shown on hover

**Processing state:**
- Spinner + text: `กำลังประมวลผล...`
- Progress bar if measurable (compression % done)

**Result state:**
- Before/after split view (where applicable)
- Download button (primary CTA style)
- "ใช้อีกครั้ง" secondary button
- File size/dimensions displayed

**Error state:**
- Red banner with Thai error message + English fallback
- Retry button

**Daily limit reached state:**
- Gate modal overlaid on tool
- Copy: `ใช้ครบโควตาวันนี้แล้ว`
- 2 buttons: `สมัครฟรี → /login` (primary) | `Starter ฿99 → /pricing` (secondary)
- Countdown to reset

### 3.5 How It Works Section (3 steps)

3-column grid desktop, stacked mobile. Each step:
- Number badge (1/2/3) — circle 48px, `--gl-primary` bg, white number
- Icon (24×24 SVG from Heroicons or Lucide — match site's existing icon system)
- Step title (Thai) — 18px, weight 600
- Step description (Thai) — 14px, `--gl-text-muted`

### 3.6 Thai Body Copy Section

- Max-width 720px centered
- H2: 28px desktop / 22px mobile, weight 700, margin-top 48px
- Body: 16px, line-height 1.75, Thai font stack
- Primary keyword density target: 1.5-2% (not stuffed)
- Include at least 1 internal link per H2 section to a related blog article

### 3.7 Free vs Paid Comparison

2-column card:

```
┌──────────────────┬──────────────────┐
│ เครื่องมือฟรี    │ GenLabs ฿99      │
├──────────────────┼──────────────────┤
│ ✓ ใช้ฟรี 5/วัน  │ ✓ 10 เครดิต      │
│ ✓ [feature]     │ ✓ 500+ สไตล์    │
│ ✓ [feature]     │ ✓ ทุกเครื่องมือ │
│ ✗ [limitation]  │ ✓ ไม่มีวันหมด   │
└──────────────────┴──────────────────┘
   [ใช้ฟรี]        [เริ่ม ฿99]
```

GenLabs column should be visually emphasized (glow border using `--gl-primary`).

### 3.8 FAQ Section

- `<details><summary>` accordion (native, no JS required)
- 8+ Q&As minimum per page
- Questions written as Thai users actually search (not translated)
- FAQPage JSON-LD schema in `<head>` mirroring the visible FAQ

### 3.9 Related Tools Section

3-card grid (2-col mobile). Each card:
- Tool icon (32×32)
- Tool name (Thai)
- 1-line description
- Monthly volume badge (e.g. `4.4K ค้นหา/เดือน`)
- Hover: lift 4px, glow
- Click → navigate to tool page

Each tool's 3 related tools are hard-coded per the cross-promotion matrix:
- **Compressor** → Converter, Enhance, BG Remover
- **Converter** → Compressor, BG Remover, AI Photo Editor
- **Enhance** → Compressor, Watermark Remover, AI Photo Editor
- **BG Remover** → AI Image Generator, Watermark Remover, AI Photo Editor
- **Watermark Remover** → BG Remover, Enhance, AI Photo Editor
- **AI Image Generator** → AI Photo Editor, BG Remover, Enhance
- **AI Photo Editor** → AI Image Generator, BG Remover, Enhance

### 3.10 Main Product CTA

Full-width section with gradient bg. 1-sentence pitch + Starter ฿99 pricing card + primary CTA.

```html
<section class="main-cta">
  <h2>แก้รูปเดียวได้แล้ว ต้องการสร้างทั้งแคมเปญมั้ย?</h2>
  <p>GenLabs สร้างรูปสินค้า 500+ สไตล์ จาก 1 รูป เริ่มต้น ฿99 เครดิตไม่มีวันหมด</p>
  <a href="/pricing" class="btn-primary-lg">เริ่มต้น ฿99 →</a>
</section>
```

---

## 4. Per-Tool Specifications

### 4.1 Image Compressor — P1 (Days 2-3)

**Route:** `GET /tools/image-compressor` → `views/compress-tool.html`
**API:** `POST /api/public/tools/compress`
**Tech:** 100% Sharp, binary search on quality
**API cost:** Free
**Daily limit:** 5

**UI controls:**
- File upload (JPG, PNG, WebP)
- Target mode toggle:
  - "ขนาดไฟล์": radio 100KB / 200KB / 500KB / 1MB / 2MB
  - "คุณภาพ": slider 50-95%
- Output format: JPG / PNG / WebP (default: same as input)
- Compress button

**Backend logic:**
```js
// POST /api/public/tools/compress
// multipart: image (file), targetKB (optional), targetQuality (optional), outputFormat
app.post('/api/public/tools/compress', upload.single('image'), async (req, res) => {
  const { ip, fingerprint } = getClientIdentity(req);
  const rate = checkRateLimit('compress', ip, fingerprint);
  if (!rate.allowed) return res.status(429).json(gateResponse(rate));

  const { targetKB, targetQuality, outputFormat = 'jpeg' } = req.body;
  const buffer = req.file.buffer;

  let result;
  if (targetKB) {
    // Binary search on quality to hit target size
    result = await compressToSize(buffer, parseInt(targetKB) * 1024, outputFormat);
  } else {
    result = await sharp(buffer).toFormat(outputFormat, { quality: parseInt(targetQuality || 80) }).toBuffer();
  }

  res.set({
    'Content-Type': `image/${outputFormat}`,
    'X-Original-Size': buffer.length,
    'X-Compressed-Size': result.length,
    'X-RateLimit-Remaining': rate.remaining,
  });
  res.send(result);
});

async function compressToSize(buffer, targetBytes, format) {
  let low = 10, high = 95, result = null;
  for (let i = 0; i < 8; i++) {
    const mid = Math.floor((low + high) / 2);
    const out = await sharp(buffer).toFormat(format, { quality: mid }).toBuffer();
    if (out.length <= targetBytes) {
      result = out;
      low = mid + 1;
    } else {
      high = mid - 1;
    }
  }
  return result || await sharp(buffer).toFormat(format, { quality: 10 }).toBuffer();
}
```

**Hero copy:**
- H1: `บีบอัดรูปภาพ ฟรี ไม่เสียคุณภาพ`
- Subhead: `JPG PNG WebP ออนไลน์ เลือกขนาดไฟล์ได้ ใช้ได้ทันทีไม่ต้องสมัคร`
- Atomic answer: `บีบอัดรูปภาพออนไลน์ฟรี เลือกขนาดปลายทาง 100KB ถึง 2MB หรือเลือกคุณภาพเป็น % ได้ รองรับ JPG PNG WebP ไม่เสียคุณภาพ ใช้ได้ 5 ครั้งต่อวัน`

**Body copy H2s:**
1. `บีบอัดรูปภาพ ไม่เสียคุณภาพ ทำได้ยังไง?`
2. `บีบอัดรูปสำหรับเว็บไซต์ และ Shopee/Lazada`
3. `JPG vs PNG vs WebP — เลือกยังไง`

### 4.2 File Format Converter — P2 (Days 4-5)

**Route:** `GET /tools/image-converter` → `views/convert-tool.html`
**API:** `POST /api/public/tools/convert`
**Tech:** Sharp + `heic-convert` + `pdfkit`
**API cost:** Free
**Daily limit:** 5
**Supported conversions:**
- Input: JPG, PNG, WebP, HEIC, HEIF
- Output: JPG, PNG, WebP, PDF

**UI controls:**
- File upload (all supported inputs)
- Output format dropdown
- Convert button

**Backend logic:**
```js
app.post('/api/public/tools/convert', upload.single('image'), async (req, res) => {
  const rate = checkRateLimit('convert', ...);
  if (!rate.allowed) return res.status(429).json(gateResponse(rate));

  const { outputFormat } = req.body;
  let buffer = req.file.buffer;
  const mime = req.file.mimetype;

  // HEIC decode
  if (mime === 'image/heic' || mime === 'image/heif' || req.file.originalname.toLowerCase().endsWith('.heic')) {
    const heicConvert = require('heic-convert');
    buffer = await heicConvert({ buffer, format: 'JPEG', quality: 0.92 });
  }

  let result, contentType;
  if (outputFormat === 'pdf') {
    result = await imageToPdf(buffer);
    contentType = 'application/pdf';
  } else {
    result = await sharp(buffer).toFormat(outputFormat).toBuffer();
    contentType = `image/${outputFormat === 'jpg' ? 'jpeg' : outputFormat}`;
  }
  res.set({ 'Content-Type': contentType, 'X-RateLimit-Remaining': rate.remaining });
  res.send(result);
});

async function imageToPdf(imageBuffer) {
  const PDFDocument = require('pdfkit');
  const meta = await sharp(imageBuffer).metadata();
  const doc = new PDFDocument({ size: [meta.width, meta.height] });
  const chunks = [];
  doc.on('data', c => chunks.push(c));
  doc.image(imageBuffer, 0, 0, { width: meta.width, height: meta.height });
  doc.end();
  return new Promise(resolve => doc.on('end', () => resolve(Buffer.concat(chunks))));
}
```

**Hero copy:**
- H1: `แปลงไฟล์รูปภาพ ฟรี HEIC JPG PNG WebP PDF`
- Atomic answer: `แปลงไฟล์รูปภาพออนไลน์ฟรี รองรับ HEIC (iPhone) JPG PNG WebP แปลงเป็น PDF ได้ ใช้ได้ 5 ครั้งต่อวัน`

### 4.3 Photo Enhancer — P3 (Days 6-7)

**Route:** `GET /tools/enhance-photo` → `views/enhance-tool.html`
**API:** `POST /api/public/tools/enhance`
**Tech:** Proxy to existing FAL `clarity-upscaler` endpoint
**API cost:** ~$0.03/use
**Daily limit:** 2 (AI mode), unlimited (Sharp sharpen-only fallback mode)

**UI controls:**
- File upload
- Mode toggle: `AI เพิ่มความคมชัด` (2/day limit) or `ลับคม พื้นฐาน` (unlimited, Sharp only)
- Optional 2x upscale checkbox (AI mode only)
- Enhance button

**Backend logic:**
```js
app.post('/api/public/tools/enhance', upload.single('image'), async (req, res) => {
  const { mode, upscale } = req.body;

  if (mode === 'sharpen-basic') {
    // Free unlimited fallback using Sharp
    const result = await sharp(req.file.buffer).sharpen({ sigma: 1.5 }).toBuffer();
    return res.set('Content-Type', 'image/jpeg').send(result);
  }

  // AI mode — rate limited
  const rate = checkRateLimit('enhance', ...);
  if (!rate.allowed) return res.status(429).json(gateResponse(rate));

  // Proxy to FAL clarity-upscaler (existing endpoint for authed users)
  const imageUrl = await uploadToR2Temp(req.file.buffer); // 1hr TTL
  const falResult = await callFal('fal-ai/clarity-upscaler', {
    image_url: imageUrl,
    scale: upscale === 'true' ? 2 : 1,
  });
  const resultBuffer = await fetchBuffer(falResult.image.url);
  res.set({ 'Content-Type': 'image/jpeg', 'X-RateLimit-Remaining': rate.remaining }).send(resultBuffer);
});
```

**Hero copy:**
- H1: `แก้ภาพเบลอ ด้วย AI ฟรี`
- Atomic answer: `แก้ภาพเบลอให้คม ทำภาพเก่าให้ชัด ด้วย AI ฟรี อัพสเกล 2 เท่า ใช้ได้ 2 ครั้งต่อวัน โหมดลับคมพื้นฐานใช้ได้ไม่จำกัด`

### 4.4 Watermark Remover — P4 (Days 8-10) ⚠️ PRE-REQUISITE

**Route:** `GET /tools/watermark-remover` → `views/watermark-tool.html`
**API:** `POST /api/public/tools/watermark-remove`
**Tech:** FAL `fal-ai/flux/inpainting` + canvas-based mask painting UI
**API cost:** ~$0.05/use
**Daily limit:** 2

**⚠️ Pre-flight QA gate (30 min) BEFORE coding:**
1. Upload 5 test images with various watermark types to FAL playground
2. Paint masks over watermarks
3. Evaluate inpainting quality on a 1-5 scale
4. If average < 3.5/5, DO NOT BUILD — try alternative (`fal-ai/lama` or `fal-ai/sdxl-inpainting`)
5. Document result in `projects/seo-pages/fal-inpainting-qa.md`

**UI complexity — this is the hardest frontend:**
- Canvas element overlaying uploaded image
- Brush tool: adjustable size (10-100px slider)
- Eraser tool: undo mask strokes
- Clear mask button
- Submit button: sends image + canvas mask (base64 PNG) to backend

**Backend logic:**
```js
app.post('/api/public/tools/watermark-remove', upload.fields([
  { name: 'image' }, { name: 'mask' }
]), async (req, res) => {
  const rate = checkRateLimit('watermark', ...);
  if (!rate.allowed) return res.status(429).json(gateResponse(rate));

  const imageUrl = await uploadToR2Temp(req.files.image[0].buffer);
  const maskUrl = await uploadToR2Temp(req.files.mask[0].buffer);

  const falResult = await callFal('fal-ai/flux/inpainting', {
    image_url: imageUrl,
    mask_url: maskUrl,
    prompt: 'clean background, seamless, natural texture',
    num_inference_steps: 28,
  });

  const buffer = await fetchBuffer(falResult.images[0].url);
  res.set({ 'Content-Type': 'image/jpeg', 'X-RateLimit-Remaining': rate.remaining }).send(buffer);
});
```

**Hero copy:**
- H1: `ลบลายน้ำรูปภาพ ฟรี ด้วย AI`
- Atomic answer: `ลบลายน้ำจากรูปของคุณเอง ด้วย AI ฟรี วาดทับลายน้ำ AI ลบให้อัตโนมัติ ใช้ได้ 2 ครั้งต่อวัน`
- **Legal disclaimer (required, prominent):** `ใช้กับรูปของคุณเองเท่านั้น ห้ามลบลายน้ำของรูปคนอื่น`

### 4.5 AI Image Generator — P5 (Days 11-13)

**Route:** `GET /tools/ai-image-generator` → `views/ai-gen-tool.html`
**API:** `POST /api/public/tools/ai-generate`
**Tech:** Simplified public wrapper over existing `fal-ai/nano-banana-2/edit`
**API cost:** ~$0.10/use
**Daily limit:** 1

**Restrictions (to protect API budget and showcase upgrade path):**
- 1 image at a time (paid = batch)
- 5 featured styles only (paid = 500+)
- 1:1 aspect ratio only (paid = all ratios)
- 1K resolution only (paid = up to 4K)
- Prompt in Thai or English
- Watermarked output "GenLabs Free" in bottom-right corner

**UI controls:**
- Thai prompt textarea (max 300 chars)
- Style picker (5 cards): Studio, Lifestyle, Flat Lay, Dramatic, Minimal
- Generate button

**Backend:**
```js
app.post('/api/public/tools/ai-generate', async (req, res) => {
  const rate = checkRateLimit('ai-gen', ...);
  if (!rate.allowed) return res.status(429).json(gateResponse(rate));

  const { prompt, style } = req.body;
  const enhancedPrompt = buildPublicPrompt(prompt, style); // pre-baked style modifiers

  const falResult = await callFal('fal-ai/nano-banana-2', {
    prompt: enhancedPrompt,
    image_size: 'square_hd', // 1024x1024
    num_images: 1,
  });

  let buffer = await fetchBuffer(falResult.images[0].url);
  buffer = await addFreeWatermark(buffer); // Sharp composite bottom-right corner

  res.set({ 'Content-Type': 'image/jpeg', 'X-RateLimit-Remaining': rate.remaining }).send(buffer);
});
```

**Hero copy:**
- H1: `สร้างรูป AI ฟรี ภาษาไทย`
- Atomic answer: `สร้างรูปภาพด้วย AI ฟรี พิมพ์คำสั่งภาษาไทย เลือก 5 สไตล์ ได้รูป 1K คุณภาพสูง ใช้ได้ 1 ครั้งต่อวัน`

### 4.6 AI Photo Editor — P6 (Days 14-15)

**Route:** `GET /tools/ai-photo-editor` → `views/ai-edit-tool.html`
**API:** `POST /api/public/tools/ai-edit`
**Tech:** `fal-ai/nano-banana-2/edit` img2img wrapper
**API cost:** ~$0.10/use
**Daily limit:** 1

**UI controls:**
- File upload (source image)
- Thai instruction textarea (max 300 chars) — placeholder: `เช่น "เปลี่ยนพื้นหลังเป็นชายหาด"`
- Edit button

**Backend:** Same pattern as ai-generate but with source image uploaded to R2 first, then passed as `image_url` to nano-banana-2/edit. Watermark applied.

**Hero copy:**
- H1: `แต่งรูป AI ฟรี ภาษาไทย`
- Atomic answer: `แต่งรูปด้วย AI ฟรี อัพโหลดรูป + พิมพ์คำสั่งภาษาไทย AI แต่งให้ทันที ใช้ได้ 1 ครั้งต่อวัน`

### 4.7 Free Tools Hub — Week 2

**Route:** `GET /tools` → `views/tools-hub.html`

**Layout:**
- Hero: `เครื่องมือแต่งรูปฟรี จาก GenLabs`
- Subhead: `เครื่องมือ AI ฟรีสำหรับแบรนด์ไทย ใช้ได้ทันที ไม่ต้องสมัครสมาชิก`
- Card grid (3-col desktop, 1-col mobile) — one card per live tool
- Each card: icon, tool name (Thai), 1-line description, monthly search volume badge, "ลองใช้ฟรี" button
- Below grid: upsell section promoting full GenLabs product

Cards appear only for tools with `enabled: true` — use a simple array in `server.js`:
```js
const FREE_TOOLS = [
  { slug: 'bgremove', enabled: true, icon: '...', titleTh: 'ลบพื้นหลัง', vol: '368K' },
  { slug: 'tools/image-compressor', enabled: false, icon: '...', titleTh: 'บีบอัดรูปภาพ', vol: '4.4K' },
  // ...
];
```

---

## 5. SEO — Cross-Page Requirements

### 5.1 JSON-LD Schemas (per tool page)

Every tool page must include 3 schemas in `<head>`:

**WebApplication:**
```json
{
  "@context": "https://schema.org",
  "@type": "WebApplication",
  "name": "GenLabs Image Compressor",
  "url": "https://genlabs.in.th/tools/image-compressor",
  "applicationCategory": "MultimediaApplication",
  "operatingSystem": "Web",
  "offers": { "@type": "Offer", "price": "0", "priceCurrency": "THB" },
  "inLanguage": ["th", "en"]
}
```

**HowTo** (3-step how-it-works):
```json
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "วิธีบีบอัดรูปภาพด้วย GenLabs",
  "step": [
    {"@type":"HowToStep","name":"อัพโหลดรูป","text":"เลือกไฟล์ JPG PNG หรือ WebP"},
    {"@type":"HowToStep","name":"เลือกขนาดเป้าหมาย","text":"เลือกขนาดไฟล์หรือคุณภาพ"},
    {"@type":"HowToStep","name":"ดาวน์โหลด","text":"ดาวน์โหลดไฟล์บีบอัดที่เสร็จแล้ว"}
  ]
}
```

**FAQPage** — mirror the visible FAQ section content.

### 5.2 Hreflang (every tool page)

```html
<link rel="alternate" hreflang="th" href="https://genlabs.in.th{path}">
<link rel="alternate" hreflang="en" href="https://genlabs.in.th{path}">
<link rel="alternate" hreflang="x-default" href="https://genlabs.in.th{path}">
```

Note: Thai and English share the same URL; language detection is via `Accept-Language` header and manual toggle. If `/th/{path}` is used, it must 301 to `/{path}`.

### 5.3 OG Images

One OG image per tool, 1200×630, rendered with the Thai H1 as the main visual element. Stored at:
- `/assets/og/image-compressor-th.jpg`
- `/assets/og/image-converter-th.jpg`
- ... etc

Use existing GenLabs brand creative style. Generate via the brain's image-prompt-architect workflow if new assets needed.

### 5.4 robots.txt

Verify `/tools` and `/tools/*` paths are not blocked. Add explicit allow if needed:
```
User-agent: *
Allow: /tools
Allow: /tools/*
```

### 5.5 llms.txt

Append to existing `llms.txt` a new "Free Tools" section listing all 6 tool pages with 1-line descriptions.

---

## 6. Copy Library (All Thai Copy Blocks)

All Thai copy for tool pages will be produced by the Brain side via the `website-page-writer` workflow using [[references/sops/tool-page-template]]. The Replit side should accept copy as JSON per the existing website-page-writer output format:

```json
{
  "slug": "image-compressor",
  "locale": "th",
  "meta": { "title": "...", "description": "...", "keywords": "..." },
  "hero": { "h1": "...", "subhead": "...", "atomic_answer": "...", "cta_label": "เริ่มใช้ฟรี" },
  "how_it_works": [
    { "step": 1, "title": "...", "description": "..." },
    { "step": 2, "title": "...", "description": "..." },
    { "step": 3, "title": "...", "description": "..." }
  ],
  "body_sections": [
    { "h2": "...", "body": "..." }
  ],
  "free_vs_paid": {
    "free_features": ["...", "..."],
    "paid_features": ["...", "..."]
  },
  "faqs": [
    { "q": "...", "a": "..." }
  ],
  "main_cta": { "headline": "...", "body": "...", "button": "..." }
}
```

Until Brain ships final copy, use placeholder Thai copy from the per-tool specs in section 4 above. Replace with JSON payloads when ready.

---

## 7. Cross-Tool Cross-Promotion

Global upsell card component — shown on every tool page after daily limit is hit:

```html
<div class="upsell-gate">
  <h3>ใช้ครบโควตาวันนี้แล้ว 😅</h3>
  <p>GenLabs มีแผน Starter ฿99 จ่ายครั้งเดียว ไม่ใช่ subscription</p>
  <ul>
    <li>✓ 10 เครดิต (ใช้ได้กับทุกเครื่องมือ)</li>
    <li>✓ 500+ สไตล์</li>
    <li>✓ ไม่จำกัดโควตารายวัน</li>
    <li>✓ เครดิตไม่มีวันหมด</li>
  </ul>
  <div class="buttons">
    <a href="/login" class="btn-secondary">สมัครฟรี</a>
    <a href="/pricing" class="btn-primary">Starter ฿99 →</a>
  </div>
</div>
```

---

## 8. Analytics & Tracking

**Events to fire** (via existing GA4 setup):

| Event | Trigger | Params |
|---|---|---|
| `tool_view` | page load | `tool_name` |
| `tool_upload` | file uploaded | `tool_name`, `file_size`, `file_type` |
| `tool_process_start` | user clicks action button | `tool_name` |
| `tool_process_success` | API returns 200 | `tool_name`, `duration_ms` |
| `tool_process_error` | API returns error | `tool_name`, `error_code` |
| `tool_download` | result downloaded | `tool_name` |
| `tool_gate_shown` | rate limit hit | `tool_name` |
| `tool_gate_signup_click` | signup button in gate clicked | `tool_name` |
| `tool_gate_pricing_click` | pricing button in gate clicked | `tool_name` |
| `related_tool_click` | related tool card clicked | `from_tool`, `to_tool` |

All events must include `locale` param (`th` or `en`).

---

## 9. Timeline

| Day | Work |
|---|---|
| 1 | Phase 0 infra (rate limiter + i18nMeta + sitemap + deps) in parallel with BG remover SEO 10 tasks |
| 2-3 | Image Compressor build + deploy |
| 4-5 | File Format Converter build + deploy |
| 6-7 | Photo Enhancer build + deploy |
| 8 | Watermark Remover FAL QA gate + decision |
| 8-10 | Watermark Remover build (if QA passes) |
| 10 | `/tools` hub page (first version with 3 live tools) |
| 11-13 | AI Image Generator build + deploy |
| 14-15 | AI Photo Editor build + deploy |
| 16 | `/tools` hub final version with all 6 tools |
| 17 | Search Console submission + performance review |

---

## 10. QA Checklist Before Each Tool Ships

- [ ] Thai H1 present with primary keyword first
- [ ] Atomic answer in first 40 words
- [ ] Rate limit works (test: 6th request returns 429)
- [ ] Gate response copy correct in Thai + English
- [ ] Result downloads correctly
- [ ] All 3 JSON-LD schemas validate in Google Rich Results Test
- [ ] Hreflang tags present
- [ ] Sitemap includes new URL
- [ ] OG image loads on Facebook debugger
- [ ] Mobile responsive at 375px width
- [ ] FAQ accordion works without JS
- [ ] Related tools links work
- [ ] Analytics events fire (verify in GA4 DebugView)
- [ ] Thai font renders correctly (no squares)
- [ ] Submit URL to Google Search Console
- [ ] Test from fresh browser (clear cookies) to verify rate limit logic

---

## 11. Post-Launch (After All Tools Live)

- Submit all 7 new URLs to Google Search Console for indexing
- Monitor impressions/clicks weekly for first month
- A/B test hero CTA copy after first 1K visitors per tool
- Add blog article cross-links as blog content goes live (per Brain blog content plan)
- Monitor API cost vs usage for Enhance/Watermark/AI tools — adjust daily limits if needed

---

## 12. Reference Files (Brain Vault)

For Thai copy source-of-truth and keyword context, the Replit side can read these files from the Brain vault (read-only):

- `references/keyword-bank.md` — all Thai keywords, volumes, SDs
- `intelligence/market/background-removal-seo.md` — BG remover strategy
- `intelligence/market/free-tools-seo.md` — free tools funnel model
- `references/sops/tool-page-template.md` — tool page section spec
- `projects/seo-pages/tracker.md` — live status tracker
- `growth/blog/blog-content-plan-free-tools.md` — blog articles to link to

---

## 13. What NOT to Do

- ❌ Do not use client-side only compression (HEIC support fails in Safari)
- ❌ Do not require signup for any tool — gate only AFTER daily limit
- ❌ Do not store uploaded images permanently (purge temp files within 1 hr)
- ❌ Do not use English-first headlines on any tool page
- ❌ Do not skip the Thai body copy section (SEO depends on it)
- ❌ Do not forget the watermark on free AI tool outputs
- ❌ Do not mix tools into one rate limiter counter (each tool has its own daily counter)
- ❌ Do not ship Watermark Remover without the FAL inpainting QA pass
- ❌ Do not use Tailwind if the existing site uses vanilla CSS (match existing patterns)
- ❌ Do not deploy tools without their JSON-LD schemas

---

**End of brief. Hand this entire document to the Replit production side as the single source of truth.**
