---
tags: [intelligence/performance]
type: analysis
date: 2026-03-28
---

# Rejection Patterns Analysis

> Updated by Loop 1 every 3 days. Tracks QA rejection patterns across ALL output types and ALL skills.

## Root Cause Taxonomy

| Code | Category | Description |
|------|----------|-------------|
| prompt-vocab | Prompt Vocabulary | Wrong rendering/material terms in image prompts |
| layout-mismatch | Layout Mismatch | Composition doesn't match taxonomy type |
| thai-text | Thai Text | Robotic Thai, wrong register, broken glyphs, English where Thai expected |
| positioning | Positioning | GenLabs as product seller or client service business, not the creative service |
| density | Density | Too sparse, wallpaper-like, fewer than 3 content zones |
| label-leak | Label Leak | Structural labels rendered as visible text |
| brand-on-product | Brand on Product | GenLabs branding on client product |
| tone-drift | Tone Drift | Copy too formal/casual/corporate, AI-hype language |
| avatar-mismatch | Avatar Mismatch | Copy targets wrong avatar or wrong pain points |
| cta-weak | CTA Weak | CTA passive, unclear, or missing benefit tie |
| awareness-mismatch | Awareness Mismatch | Content pitched at wrong awareness stage |
| proof-gap | Proof Gap | Claims without proof, or wrong proof for avatar |
| offer-framing | Offer Framing | Plan described as credit tier instead of transformation |
| message-sequence | Message Sequence | Doesn't follow Pain → Speed → Output → Business Result |

## Pattern Log

| Date | Output Type | ID | Origin Skill | Root Cause | Description | Fix Applied | Skill Update Proposed |
|------|-------------|-----|-------------|------------|-------------|-------------|----------------------|
| 2026-03-27 | image-prompt | B-002 v1 | image-prompt-architect | positioning | Headline "ภาพพร้อมขายทุกชิ้น" positions GenLabs as product seller | Rewrote headline to "ได้ภาพโฆษณาพร้อมใช้ใน 1 session" — frames GenLabs as service | Added to brand-guardian Known Failure Patterns |
| 2026-03-27 | image-prompt | B-003 v1 | image-prompt-architect | label-leak | Structural section labels (TOP TITLE, LEFT HEADER, logo) rendered as visible text | Rewrote prompt with natural language — no structural markup | Added to image-prompt-architect Known Failure Patterns |
| 2026-03-27 | image-prompt | S-002 v1 | creative-director | brand-on-product | Protein powder jar had "GenLabs" on product label — looks like GenLabs is a supplement brand | Specified unbranded jar; GenLabs only on phone screen | Added to brand-guardian Known Failure Patterns |

## Trend Summary

**First run: 2026-03-28 — 3 rejections from 3 days of production**

Top patterns:
1. **Positioning violations (1/3)** — headline copy that makes GenLabs sound like a product seller. Root: image-prompt-architect using product-forward language instead of service-forward.
2. **Label leak (1/3)** — structural prompt labels rendered as visible text. Root: image-prompt-architect using markup format instead of natural scene description.
3. **Brand-on-product (1/3)** — GenLabs name appearing on client product. Root: creative-director not specifying "unbranded product" in visual direction.

**All 3 patterns are already seeded in the relevant skill Known Failure Patterns sections.**
**Sample size: 3 rejections out of ~15 generations = 80% pass rate across image pipeline.**

## Related notes
- [[projects/feedback-loops/loop-tracker]]
- [[intelligence/content-performance/qa-log]]
- [[intelligence/content-performance/skill-scorecard]]
- [[projects/image-generation/registry]]
