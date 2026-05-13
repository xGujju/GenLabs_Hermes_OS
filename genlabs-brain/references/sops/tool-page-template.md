---
tags: [reference, sop]
type: sop
status: active
date: 2026-04-06
---

# Tool Page Template — SOP

> Standard structure and skill chain for writing GenLabs free tool landing pages. Extends [[references/sops/blog-production-pipeline]] and reuses `website-page-writer` patterns.

## When to Use

Any new free tool landing page at `/tools/{slug}` — image-compressor, image-converter, enhance-photo, watermark-remover, ai-image-generator, ai-photo-editor.

## Page Structure (Required Sections)

Every tool page MUST include all of the following, in this order:

1. **Thai H1** — primary keyword first (e.g. `บีบอัดรูปภาพ ฟรี — ไม่เสียคุณภาพ`)
2. **Atomic answer paragraph** — 1-2 sentences directly answering the search intent, above the fold
3. **Tool embed** — working tool UI with daily rate limit indicator
4. **How it works** — 3 visual steps
5. **Thai body copy** — 200-300 words natural Thai using primary + secondary keyword cluster
6. **Free vs Paid comparison** — what the free tool does vs GenLabs full capability
7. **FAQ** — 8+ Thai Q&As with FAQPage JSON-LD schema
8. **Signup gate copy** — what user sees after hitting daily limit
9. **Related tools** — 3-card grid linking to sibling free tools
10. **Main product CTA** — GenLabs full product pitch, Starter ฿99 offer

## Required Meta

- **Meta title format:** `{Thai keyword} ฟรี | {English gloss} | GenLabs`
- **Meta description:** bilingual, Thai first, 150-160 chars
- **Hreflang:** th, en, x-default all pointing at same URL
- **OG tags:** Thai title, Thai description, tool-specific OG image
- **JSON-LD:** WebApplication + HowTo + FAQPage schemas

## Skill Chain

1. `brainstorming` (mandatory)
2. `keyword-bank` — confirm target keyword cluster and volume/SD
3. `free-tools-seo` intelligence note — confirm funnel + upsell
4. `audience-mapper` — free-tool-user bucket
5. `website-copy-strategist`
6. `website-copywriter`
7. `thai-language-qa`
8. `brand-guardian`
9. Package output as JSON for the `website-page-writer` workflow to deploy

## Thai-First Rules

- Primary keyword in first 40 words of body copy
- H2s use cluster keywords (product bg removal, online bg removal, etc.)
- Never English-first headlines on Thai pages
- Thai FAQ questions written as users actually search (not translated from English)

## Upsell Rule

Every tool page ends with the same narrative arc:
`You just solved one problem. GenLabs solves the whole campaign. → Starter ฿99 one-time.`

Pricing mentioned on every tool page: `฿99 one-time • 10 credits • no subscription • credits never expire`

## Daily Rate Limits

Each tool has a configured daily limit based on API cost (see [[intelligence/market/free-tools-seo]]). Gate UI must show remaining uses and upsell after limit is hit.

## Cross-Promotion

Every tool page links to 3 other free tools in a `related_tools` grid. Goal: a single-session user tries 2+ tools.

## QA Checklist Before Publish

- [ ] Thai H1 leads with primary keyword
- [ ] Atomic answer in first 40 words
- [ ] Primary keyword density 1-2% (not stuffed)
- [ ] 8+ FAQ entries with schema
- [ ] Free vs Paid comparison present
- [ ] 3 related tool links working
- [ ] Starter ฿99 CTA present
- [ ] Hreflang verified
- [ ] OG image uploaded
- [ ] JSON-LD validates in Google Rich Results Test
- [ ] thai-language-qa passed
- [ ] brand-guardian passed

## Related notes
- [[references/sops/blog-production-pipeline]]
- [[references/keyword-bank]]
- [[intelligence/market/free-tools-seo]]
- [[intelligence/market/background-removal-seo]]
- [[references/workflows/workflow-library]]
