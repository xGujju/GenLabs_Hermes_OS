---
title: GenLabs Marketing and Sales Skill Rewrite
date: 2026-04-03
type: design-spec
status: draft
tags: [design, skills, marketing, sales, copywriting, genlabs]
---

# GenLabs Marketing and Sales Skill Rewrite

## Objective

Rewrite the Marketing and Sales skill stack so GenLabs copy becomes meaningfully sharper, more consistent, and more commercial across hooks, captions, scripts, ads, DMs, on-image text, and other sales-facing formats.

The rewrite exists because the current skills can produce acceptable copy, but they do not consistently produce strong GenLabs-native persuasion. They route work and enforce tone, but they do not reliably enforce the deeper selling logic behind the best-performing copy.

This design treats the user's new Marketing and Copywriting Brief as the new source of truth, even when it overrides older vault pricing language, old offer framing, or previous avatar models.

## Problem Statement

The current stack has several structural weaknesses.

### Current failure patterns

1. Team skills behave like routing menus, not operating systems.
2. Specialist writing skills use helpful templates, but not a shared persuasion engine.
3. Older pricing and package language still appears in multiple skills.
4. Audience logic is inconsistent across skills and does not fully align to the new three-audience model.
5. Copy often explains GenLabs competently, but does not always sharpen pain precisely enough.
6. Skills do not consistently enforce the same order of persuasion: audience -> awareness -> pain -> mechanism -> value math -> dream outcome -> CTA.
7. Some outputs are too generic, too feature-led, or too dependent on broad marketing phrasing instead of specific Thai SMB lived experience.
8. Video writing can drift into overbuilt concepts instead of simple production with strong converting lines.

## Source of Truth Override

For this rewrite, the following rules replace older assumptions wherever they conflict.

### Commercial truth

1. The real entry package is `99 บาท`.
2. The derived value math is `10 บาทต่อภาพ` because the package yields 10 images for 99 baht.
3. `10 บาทต่อภาพ` is a valid selling line and should be used intentionally as value framing, not treated as an error.
4. Do not claim `30 seconds` unless Sway explicitly reintroduces that claim later.
5. Do not use `free try`, `free tools`, or related free-trial framing in the rewritten stack.

### Content truth

1. Core social content should be result-based.
2. The content should primarily show what the application can produce.
3. Video production should stay simple.
4. The persuasion burden should sit in the copy, headline, hook, structure, and on-screen text rather than complex filming.

## Goals

The rewritten system must:

1. Produce stronger direct-response copy without losing Thai naturalness.
2. Keep all marketing and sales outputs aligned to one commercial logic.
3. Make simple visual formats feel persuasive and outcome-led.
4. Improve consistency across hooks, captions, scripts, ads, DMs, and on-image text.
5. Make it harder for the system to fall back into generic AI SaaS copy.

## Non-Goals

This rewrite does not aim to:

1. Replace every workflow in the vault immediately.
2. Turn all content into long-form educational copy.
3. Depend on complex filming setups or high-production execution.
4. Preserve backward compatibility with outdated pricing or offer language.
5. Solve design, visual QA, or publishing workflows beyond the writing logic they depend on.

## Canonical Audience Model

All rewritten marketing and sales skills should use the new three-audience model as canonical.

1. `Audience A - Solo Seller`
   - Wants to look professional without cost, effort, or skill.
   - Fears wasting money on another disappointing tool.
   - Best register: casual, real, practical, daily-life language.
2. `Audience B - Small Brand Owner`
   - Wants predictable volume and quality without coordination overhead.
   - Fears inconsistency and losing brand aesthetic.
   - Best register: practical, business-minded, ROI-aware.
3. `Audience C - Marketing Manager / Growth Person`
   - Wants scalable, reliable content production that fits existing workflows.
   - Fears tools that look good in demos but fail in real usage.
   - Best register: efficient, workflow-aware, data-led, low-hype.

Older four-avatar systems can remain as secondary references if needed, but they should not override this three-audience foundation in the rewritten skills.

## Canonical Selling Logic

Every rewritten writing skill should inherit the same persuasion sequence.

### Mandatory sequence

1. Identify the audience type.
2. Identify the awareness stage.
3. Select one exact pain scene from the brief.
4. Select one result to demonstrate.
5. Select one mechanism line.
6. Translate the feature into pain removal.
7. Anchor value using `99 บาท` or `10 บาทต่อภาพ` against a current alternative.
8. Resolve into the dream outcome.
9. Close with one low-pressure action.

### Structural rule

The system should default to this pattern:

`Pain moment -> Mechanism -> Visible result -> Value math -> Soft CTA`

For longer copy, the visible result and dream outcome can be separated. For short-form copy, they may collapse into a single line.

## Canonical Pain Library

The rewritten skills should treat the brief's pain bank as a selectable library, not loose inspiration.

Primary pains to operationalize:

1. Prompt barrier
2. Designer cost and revision cycle
3. Content volume drought
4. Creativity block in Canva
5. Thai aesthetic gap
6. Resize tax across platforms
7. Copywriting blank page
8. Solo operator burnout

Each execution skill should be taught to choose one pain, sharpen it into a concrete moment, and avoid blending too many pains into one short asset.

## Canonical Mechanism Library

Every persuasive output should include at least one mechanism line, explicit or implied.

1. `Zero prompt`: upload product photo, no prompt writing required.
2. `Thai market design`: outputs fit Thai market aesthetics and platforms.
3. `Complete asset in one upload`: image, copy, and platform-ready outputs come from one upload.

These mechanisms should be adapted to channel, but not replaced with generic AI language.

## Offer and Price Story

The price story must be rewritten consistently across the stack.

### Package truth

1. Package entry point: `99 บาท`.
2. Derived value frame: `ตกภาพละประมาณ 10 บาท`.

### Required price behavior

1. Never present `10 บาท` as a random cheapness claim.
2. When using `10 บาทต่อภาพ`, connect it back to the 99 baht package or equivalent math.
3. Always anchor value against a known alternative when price is central:
   - designer cost
   - photographer cost
   - Canva time cost
   - multi-platform resize labor
4. Avoid defending the price abstractly. Reframe the economics instead.

## Awareness Model

The rewritten system should use the brief's awareness framing.

1. `Problem aware`
   - Lead with daily pain.
2. `Solution aware`
   - Lead with why previous tools failed and why GenLabs is different.
3. `Product aware`
   - Lead with proof, permission to act, and risk-light action.

If a workflow still needs a broader awareness taxonomy, it can map into this simpler operating model, but these three stages should drive copy decisions by default.

## Content Mode System

Because GenLabs content spans many shapes, the rewritten skills need a shared content-mode layer before writing begins.

### Allowed content modes

1. `result-demo`
   - Show outputs the app can create.
2. `before-after`
   - Contrast the plain product input with upgraded outputs.
3. `greenscreen-demo`
   - Sway speaks while the product/app runs behind him.
4. `ugc-direct`
   - Simple direct-to-camera, founder-style or operator-style delivery.
5. `carousel-transformation`
   - One product to many outputs, styles, or platform variants.
6. `text-on-graphic`
   - Static post where the visual is supported by a strong on-image sales line.
7. `headline-strip`
   - Short, strong text intended for UGC overlays, green-screen subtitles, or graphic strips.

### Why this layer matters

The same commercial truth should be adaptable across multiple output types without flattening them into the same writing shape. Content mode decides how the persuasion appears, not whether it exists.

## Team Skill Redesign

### Marketing Team

`marketing-team` should stop acting as a simple department menu and become a marketing director skill.

It should:

1. Classify the request by content mode and output type.
2. Detect audience and awareness before routing.
3. Choose the dominant pain and mechanism.
4. Decide whether the request is result-led, explanation-led, or proof-led.
5. Route to the correct execution skill with that context locked.
6. Reject weak setups before generation if they are generic, feature-only, or misaligned to the product reality.

### Sales Team

`sales-team` should become a sales director skill rather than a list of available assets.

It should:

1. Classify the conversion context: ad, DM, pitch, product text, email, reply.
2. Detect audience and awareness.
3. Choose the price story: `99 บาท` package or `10 บาทต่อภาพ` value math.
4. Decide the right pressure level for the CTA.
5. Route to the right conversion skill with the persuasion frame locked.
6. Reject copy that feels pushy, generic, or detached from visible business value.

## Execution Skill Redesign

The first rewrite batch should cover these eight files.

1. `/.agents/skills/marketing-team/SKILL.md`
2. `/.agents/skills/sales-team/SKILL.md`
3. `/.agents/skills/social-hook-writer/SKILL.md`
4. `/.agents/skills/social-caption-writer/SKILL.md`
5. `/.agents/skills/video-script-writer/SKILL.md`
6. `/.agents/skills/ad-copy-writer/SKILL.md`
7. `/.agents/skills/dm-copywriter/SKILL.md`
8. `/.agents/skills/sales-angle-writer/SKILL.md`

### Social hook writer

Rewrite focus:

1. Result-led hooks
2. Before/after hooks
3. Pain-to-demo hooks
4. On-image and overlay-friendly hooks
5. Hooks that can work for carousels, UGC captions, subtitles, and text strips

### Social caption writer

Rewrite focus:

1. Short, converting captions built around what the viewer just saw
2. Result-first caption shapes
3. Stronger value framing and price anchoring when relevant
4. Less generic social filler

### Video script writer

Rewrite focus:

1. Easy-to-film structures only
2. Strong spoken selling lines
3. Simpler video ideas with stronger copy
4. Better handling of result-demo, greenscreen-demo, UGC-direct, and before-after modes
5. No dependency on `30 seconds` or free-trial claims

### Ad copy writer

Rewrite focus:

1. Visible result + pain + economics
2. Stronger package/value framing using `99 บาท` and `10 บาทต่อภาพ`
3. More concrete Thai SMB scenarios
4. Less abstract AI-ad language

### DM copywriter

Rewrite focus:

1. Keep first contact discovery-led
2. Use visible result framing as proof when appropriate
3. Introduce the commercial frame only after relevance is established
4. Stay human and low-pressure

### Sales angle writer

Rewrite focus:

1. Rebuild angles around the new brief's pain and mechanism structure
2. Make angle selection simpler and more operational
3. Align all angle outputs to the new package truth and result-based content strategy

## Writing Rules to Enforce Everywhere

Every rewritten skill should carry the same hard writing rules.

### Always do

1. Use specific Thai business reference points.
2. Use exact moments from the buyer's day.
3. Show or imply what the app can produce.
4. Make the copy feel like relief, not hype.
5. Use soft CTA language rather than hard-pressure closes.

### Never do

1. Do not claim `30 seconds`.
2. Do not claim `free try`, `free tools`, or no-card trials.
3. Do not lead with generic AI language.
4. Do not say cheap, affordable, or cost-effective without number context.
5. Do not say easy to use without showing why.
6. Do not write complicated scripts that are annoying to produce.
7. Do not use feature lists without a pain connection.
8. Do not let pricing appear disconnected from the package truth.

## Rejection Rules

The team skills and execution skills should reject or rewrite outputs that show these failure modes.

1. Wrong commercial claim: mentions free try, free tools, or 30 seconds.
2. Generic AI hype: vague future-of-AI, innovation, or revolution copy.
3. Feature pile: multiple features listed without one central pain.
4. Unanchored price: `10 บาท` or `99 บาท` used with no economic comparison where the price is doing the selling.
5. Wrong awareness lead: product-first copy aimed at problem-aware audiences.
6. Weak Thai: translated or stiff phrasing.
7. Overproduced script: too many shots, beats, or setup demands for normal execution.
8. Missing result proof: the copy talks around GenLabs instead of showing what it does.

## Shared Output Shape by Format

Each execution skill should vary its format but keep a common internal structure.

### Hooks and headlines

`Pain or result -> curiosity or contrast -> implied payoff`

### Captions

`Hook -> what they are seeing -> why it matters -> soft CTA`

### Video scripts

`Open on pain or visible result -> simple reveal/demo -> value reframe -> one CTA`

### DMs

`Specific observation -> one question -> relevance discovery -> later commercial bridge`

### Ads

`Pattern interrupt -> sharpened pain -> visible result -> value math -> CTA`

## Migration Plan

### Phase 1 - Rewrite team logic

1. Rewrite `marketing-team`.
2. Rewrite `sales-team`.
3. Lock the shared persuasion engine and rejection rules.

### Phase 2 - Rewrite high-impact execution skills

1. Rewrite hooks, captions, scripts, ads, DMs, and sales-angle skills.
2. Remove outdated price and offer lines.
3. Add content-mode handling.

### Phase 3 - Extend to adjacent conversion skills

1. `email-copywriter`
2. `product-description-writer`
3. `website-copywriter` if needed

## Verification

The rewrite is successful only if the new skills consistently do the following.

1. A social hook request returns result-led, pain-aware lines instead of generic motivational hooks.
2. A simple green-screen script request returns something easy to film with strong spoken sales copy.
3. An ad copy request uses `99 บาท` and `10 บาทต่อภาพ` correctly without inventing free-trial or 30-second claims.
4. A DM request stays conversational while still reflecting the new pain-and-result logic.
5. The same GenLabs product truth appears consistently across hook, caption, script, ad, and DM outputs.

## Evaluation Plan

After the rewrite, create a comparison set that tests old vs. new behavior on realistic prompts such as:

1. Hook for a before/after carousel showing one product becoming many ad graphics
2. Green-screen script with the app in the background
3. Short ad copy for solo sellers comparing designer cost to GenLabs value
4. Caption for a result-demo post
5. DM opener to a small beauty brand owner

Evaluation should judge:

1. pain precision
2. awareness match
3. strength of mechanism
4. value framing
5. Thai naturalness
6. simplicity of execution
7. commercial sharpness

## Implementation Notes

1. The new brief should be referenced directly from the rewritten skills or folded into a shared reference note that the skills treat as canonical.
2. Existing workflows can continue to call these skills, but they should inherit the new logic through the rewritten skill files.
3. No git commit is part of this design step unless Sway explicitly asks for one.
