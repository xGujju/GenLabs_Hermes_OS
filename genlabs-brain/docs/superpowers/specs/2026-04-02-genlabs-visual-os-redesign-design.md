---
title: GenLabs Visual Operating System Redesign
date: 2026-04-02
type: design-spec
status: draft
tags: [design, visual-system, workflows, genlabs]
---

# GenLabs Visual Operating System Redesign

## Objective

Redesign the GenLabs visual generation system so social graphics consistently communicate top-tier product trust, match the quality bar of the approved reference graphics, and scale to 500+ outputs without collapsing into repetitive templates.

This redesign exists because GenLabs is itself a visual graphics engine. If GenLabs marketing visuals feel generic, repetitive, poorly typeset, or culturally shallow, the audience will infer that the product output is generic, repetitive, poorly typeset, or culturally shallow.

The system therefore needs to produce graphics that do two jobs at once:

1. Sell the GenLabs value proposition clearly.
2. Function as proof that GenLabs can generate elite-quality commercial visuals.

## Problem Statement

The current system has strong brand DNA in theory, but the production outputs show structural weaknesses that prevent reference-level quality.

### Current failure patterns

1. Repeated visual formula:
   dark background, orange or cyan glow, central object, glass cards, top headline, bottom CTA.
2. Weak one-to-many storytelling:
   many posts show a product and a few supporting cards, but not a true transformation engine.
3. Wrong prompt-mode routing:
   workflows route too many posts into aesthetic or statement-like logic instead of dense marketing or infographic logic.
4. Thai typography quality is unreliable:
   spelling, phrasing, glyph rendering, and hierarchy are not premium enough for a visual-first brand.
5. Seasonal adaptation is shallow:
   Songkran is being handled too much as a color swap rather than a cultural art-direction shift.
6. Product treatment is too plain:
   products often read as generic placeholders instead of premium, branded, commercially persuasive objects.
7. Variation rules are aspirational rather than operational:
   the system says to rotate structures and lenses, but it does not track or enforce those rotations in production.
8. QA is checking correctness more than desirability:
   the current gates catch some brand issues, but they do not reliably reject weak, repetitive, or low-trust visuals.

## Redesign Goals

The redesign must create a visual operating system with the following outcomes.

### Primary goals

1. Match the reference quality as closely as possible.
2. Produce graphics that look like finished campaign assets, not AI experiments.
3. Make every social graphic increase trust in GenLabs as a visual engine.
4. Preserve brand consistency while enabling large-scale variation.
5. Handle Thai-first typography and Thai cultural context at a premium standard.

### Success criteria

The redesigned system is successful only if the outputs:

1. Feel like top 1% creative-tech marketing assets.
2. Clearly communicate GenLabs value from the image alone.
3. Avoid visible template fatigue across a 50- to 500-post batch.
4. Keep premium visual discipline across categories and seasons.
5. Use Thai copy and typography in a way that feels intentional and publishable.

## Non-Goals

This redesign does not aim to:

1. Build a massive library of fixed templates.
2. Optimize solely for speed of prompt generation.
3. Keep all current workflows untouched for backward compatibility.
4. Force all text into post-production immediately.
5. Preserve low-quality patterns for the sake of workflow familiarity.

## Design Principles

The redesign should follow these principles.

1. **Concept before prompt**
   The system must choose the visual idea first, then translate it into a prompt.
2. **Building blocks over templates**
   Fresh outputs should be assembled from reusable branded elements rather than repeated page layouts.
3. **Message clarity over visual noise**
   Density is required, but every element must support the message.
4. **Premium restraint where useful**
   The system should allow intentional quiet space and controlled hierarchy when that improves the result.
5. **Thai-first quality is non-negotiable**
   If the model cannot render premium Thai text reliably, the workflow must escalate to placeholder or post-composited text.
6. **Seasonal work must change the world, not just the palette**
   Cultural events need emotional, compositional, and motion-language shifts.
7. **Variation must be stateful**
   The system needs memory of recently used structures and treatments.

## Reference Quality Read

The approved target references share a strong common visual system:

1. A clear one-to-many transformation story.
2. Dense but controlled commercial compositions.
3. Strong central system metaphor:
   funnel, hub-and-spoke, app explosion, output matrix, orbit, or transformation engine.
4. Premium material treatment:
   dark premium base, warm luminous energy, controlled highlights, believable volume.
5. Modular, repeated graphic elements with variety in arrangement.
6. Typography integrated into the composition as part of the design hierarchy.
7. Better product staging and clearer proof logic.

The redesign should treat these shared properties as canonical target behavior.

## Proposed System Architecture

Replace the current prompt-first behavior with a six-layer visual operating system.

### Layer 1: Message Intent Router

Every post must be explicitly classified before art direction begins.

Allowed production classes:

1. `statement-visual`
2. `dense-marketing-visual`
3. `infographic`
4. `comparison-before-after`
5. `product-showcase-system`
6. `seasonal-campaign-visual`
7. `output-grid-one-to-many`

This routing must become canonical across skills, schema, workflows, and QA.

### Layer 2: Creative Concept Selection

Each post must lock a single primary concept before prompt writing. Example concept families:

1. funnel
2. orbit
3. cascade
4. altar
5. generator-console
6. app-explosion
7. hub-and-spoke
8. split-transformation
9. card-galaxy
10. output-matrix

This prevents defaulting into one repeated pedestal-and-cards composition.

### Layer 3: Visual Building Block Library

Instead of choosing a template, the system assembles a composition from approved building blocks.

#### Structural architectures

1. hub-and-spoke
2. orbit ring
3. funnel
4. app explosion
5. altar stage
6. split transformation
7. diagonal cascade
8. generator core
9. output gallery wall
10. network lattice

#### Source objects

1. source product
2. upload card
3. source image window
4. source console
5. source app tile

#### Output systems

1. floating cards
2. stacked panels
3. framed thumbnails
4. portal windows
5. device screens
6. tile matrices
7. style clusters
8. orbiting variations

#### Routing systems

1. neon rails
2. branching streams
3. energy veins
4. export conduits
5. glowing pipes
6. water trails
7. beam networks

#### Material worlds

1. obsidian plus molten amber
2. charcoal plus luminous glass
3. navy plus cyan holographic
4. bright clean studio white plus warm accent
5. neutral editorial dark plus glass edge glow

#### Typography modes

1. extruded headline slab
2. crisp editorial overlay
3. floating metric chip
4. glass badge label
5. technical UI label
6. premium Thai hero headline

#### Proof modules

1. 500+ styles
2. 11,000+ visuals
3. under 1 minute
4. platform badges
5. ratio badges
6. cost-per-image chips
7. before/after deltas

#### Seasonal overlays

1. Songkran water energy
2. New Year light burst
3. gift-season warmth
4. sale urgency overlay
5. Thai commerce-event behavior

#### Product hero treatments

1. premium altar
2. floating technical display
3. handoff-to-platform transformation
4. batch-output showcase
5. category lineup cluster
6. styled-output comparison

### Layer 4: Variation Memory

The system must store recently used combinations so the next generation avoids repeating them.

Required tracked variables:

1. concept family
2. structural architecture
3. temperature
4. camera scale
5. motif family
6. typography mode
7. product treatment
8. seasonal behavior
9. proof module set
10. output-system pattern

The weekly planning and generation layers should both read and update this memory.

### Layer 5: Typography Policy Layer

The system should prefer in-image typography through structured JSON prompting.

The redesigned system must make an explicit typography decision per asset.

#### Typography modes by reliability

1. `text-rendered-in-image`
   Standard GenLabs path for in-image typography.
2. `text-rendered-in-image-minimal`
   Use when the visual intentionally needs very little copy inside the image.
3. `graphics-only-no-text`
   Use only when a no-text visual is explicitly desired.

#### Policy rules

1. In-image typography through structured JSON prompting is the default path for GenLabs visuals.
2. Exact pricing, CTA, and educational copy should still be attempted in-image first when the JSON prompt structure is strong enough.
3. No-text graphics are an exception path, not the standard operating mode.
4. Any output with spelling or glyph instability fails QA automatically.

### Layer 6: QA and Trust Layer

The QA system must evaluate desirability, trust, and reference-quality fit.

Every output should be reviewed against these questions:

1. Does this feel expensive?
2. Does this clearly communicate GenLabs?
3. Would this increase trust in the software?
4. Does it look reference-grade or AI-generic?
5. Does it repeat a recently used visual rhythm?
6. Is the product treatment premium enough?
7. Is the Thai quality publishable?
8. Does the seasonal execution feel culturally authentic when relevant?

## New Workflow Model

The current workflows should be reorganized around the new architecture.

### New generation sequence

1. Determine post type.
2. Determine commercial intent.
3. Select concept family.
4. Select building blocks.
5. Select typography policy.
6. Apply category and seasonal behavior.
7. Generate the visual prompt.
8. Generate the image.
9. Run trust-grade QA.
10. Escalate text to post-compositing only if the in-image JSON-prompted typography path cannot meet publishable quality.

### Production workflow requirements

All major social workflows should:

1. stop hardcoding aesthetic mode for standard social production
2. route explicitly by post type
3. share the same canonical mode taxonomy
4. expose concept family and building-block choices to QA
5. record visual-memory decisions for anti-repetition

## Seasonal Redesign Policy

Songkran exposed the weakness of color-only overrides.

The redesigned seasonal system must redefine the visual world, not just the accent hue.

### Songkran requirements

Songkran outputs must change all of the following:

1. **Base atmosphere**
   deep navy instead of standard black-heavy base
2. **Accent behavior**
   cyan and aqua replace warm orange as the primary energy language
3. **Motion language**
   flowing, splash-like, refreshing movement rather than heat, sparks, or fire
4. **Emotional register**
   playful, celebratory, lighter, less aggressive
5. **Selling register**
   softer commercial pressure, more freshness and readiness
6. **Compositional rhythm**
   more dynamic curves, circulation, and festive movement
7. **Thai cultural fit**
   should feel like Songkran for Thai viewers without becoming tacky or tourist-generic

This pattern should be applied to all future seasonal events.

## Product Treatment Policy

The product is not allowed to look like a weak placeholder.

### Product treatment requirements

1. Products must be art-directed as premium commercial objects.
2. The system must distinguish between:
   - GenLabs platform visualization
   - client product visualization
   - abstract proof object
3. When showing client products, the visual treatment must feel branded, intentional, and category-correct.
4. When showing abstract demo products, the treatment must still look premium and purposeful.
5. Product staging must be selected deliberately:
   altar, transformation stream, output comparison, lineup, or system handoff.

## Visual QA Standard: Top 1%

The redesigned system should reject any image that fails any of the following tests.

1. Looks like a repeated template rather than a designed composition.
2. Feels like cheap AI art instead of premium campaign work.
3. Does not communicate the one-to-many GenLabs mechanism.
4. Uses weak Thai or low-confidence bilingual phrasing.
5. Uses a generic or plain product object with low commercial value.
6. Applies a seasonal event only as a palette change.
7. Has weak hierarchy, weak proof logic, or weak trust-building clarity.
8. Would look visibly weaker than the approved references in a social feed.

## Phased Execution Blueprint

### Phase 1: Visual Operating System Rewrite

Goal:
Create the canonical design logic used by all downstream workflows.

Deliverables:

1. canonical mode taxonomy
2. concept-family library
3. building-block taxonomy
4. typography in-image-first policy with exception handling
5. seasonal world behavior model
6. trust-grade QA rubric

Primary files likely affected:

1. `.claude/skills/image-prompt-architect/SKILL.md`
2. `.claude/skills/creative-director/SKILL.md`
3. `.claude/skills/visual-brief-builder/SKILL.md`
4. `references/json-prompt-schema.md`
5. `strategy/visual/typography-system.md`
6. seasonal skill and workflow files

### Phase 2: Workflow Rewiring

Goal:
Move production workflows onto the new operating system.

Deliverables:

1. cross-platform post-type routing
2. carousel slide-type routing
3. seasonal override integration
4. unified infographic production path
5. pre-generation architecture selection step

Primary files likely affected:

1. `.claude/workflows/cross-platform-publisher.md`
2. `.claude/workflows/carousel-publisher.md`
3. `.claude/workflows/seasonal-campaign-publisher.md`
4. `.claude/workflows/infographic-creator.md`
5. `.claude/workflows/notebooklm-infographic-publisher.md`

### Phase 3: Quality Hardening

Goal:
Prevent low-trust outputs from shipping.

Deliverables:

1. reference-match review rubric
2. repetition-fatigue test
3. Thai escalation rules
4. product treatment check
5. seasonal authenticity check
6. cheap-AI-look rejection gate

### Phase 4: Scale and Memory

Goal:
Enable 500+ outputs without visual decay.

Deliverables:

1. variation memory schema
2. reuse-history logic
3. building-block rotation rules
4. example library of approved winners
5. planning-layer integration for anti-repetition

## File Rewrite Priority

Highest-leverage rewrite order:

1. `image-prompt-architect`
2. `json-prompt-schema`
3. `creative-director`
4. `visual-brief-builder`
5. `typography-system`
6. `cross-platform-publisher`
7. `carousel-publisher`
8. seasonal skill and workflow files
9. infographic workflow files
10. image generation SOP and QA references

## Risks

### Risk 1: Too much rigidity kills variation

Mitigation:
Use building blocks and tracked variables, not static templates.

### Risk 2: AI Thai rendering still fails

Mitigation:
Make composited text a first-class path rather than a fallback after failure.

### Risk 3: Seasonal systems drift away from the brand

Mitigation:
Require event-specific behavior while preserving shared GenLabs structural DNA.

### Risk 4: Workflow complexity slows execution

Mitigation:
Concentrate complexity in the upstream art-direction and routing layers so production remains straightforward once inputs are resolved.

## Acceptance Criteria

The redesign is ready for implementation planning only when the following are true:

1. A canonical routing language is approved.
2. The building-block library structure is approved.
3. The typography policy is approved.
4. The seasonal redesign direction is approved.
5. The phased rewrite order is approved.
6. The quality bar is accepted as a hard gate rather than a nice-to-have.

## Recommendation

Proceed with a full visual operating system redesign.

Do not patch the current system in place as the primary strategy.

Reason:
The current failures are systemic, not cosmetic. GenLabs needs a composition engine, a concept engine, and a typography policy that all align with the visual standard shown in the approved references. Without that redesign, prompt tuning will continue to produce inconsistent or low-trust outputs.

## Next Step

After this spec is approved, create the implementation plan in phases:

1. rewrite the visual intelligence layer
2. rewrite the workflow routing layer
3. harden QA and typography handling
4. add variation memory and example-backed calibration
