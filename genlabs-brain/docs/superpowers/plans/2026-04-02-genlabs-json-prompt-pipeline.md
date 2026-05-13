# GenLabs JSON Prompt Pipeline Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Integrate the new GenLabs-first structured JSON prompting model into the production prompt pipeline so the main workflows stop routing through the wrong visual mode and start using stronger scene architecture.

**Architecture:** Update the canonical prompt schema and prompt-writing skill first, then rewire the main generation workflows to call the correct modes and use the new routing language. Keep the changes minimal but aligned so the schema, skill, and workflows stop drifting apart.

**Tech Stack:** Markdown skills, Markdown workflows, JSON prompt schema

---

### Task 1: Canonical Schema Rewrite

**Files:**
- Modify: `references/json-prompt-schema.md`

- [ ] Replace the old minimal 4-field framing with the GenLabs JSON structure that includes intent, concept, composition, product logic, and text behavior.
- [ ] Normalize naming so the schema matches the new Nano Banana 2 skill language and the approved redesign spec.
- [ ] Remove outdated `Aesthetic Mode` wording and examples that encourage the wrong routing behavior.
- [ ] Keep the schema short enough to stay usable by prompt-writing skills.

### Task 2: Prompt Skill Alignment

**Files:**
- Modify: `.claude/skills/image-prompt-architect/SKILL.md`

- [ ] Update the skill so it can emit the new structured JSON shape instead of only the old prompt/settings/meta output.
- [ ] Replace or de-emphasize routing language that encourages default aesthetic-mode generation for standard social graphics.
- [ ] Add explicit instructions for concept family, building blocks, text handling policy, and seasonal overrides.
- [ ] Keep Dense Marketing Mode as the default for standard social assets.

### Task 3: Core Workflow Rewiring

**Files:**
- Modify: `.claude/workflows/cross-platform-publisher.md`
- Modify: `.claude/workflows/carousel-publisher.md`

- [ ] Rewrite the image-generation steps so they route by post type instead of hardcoding `AESTHETIC MODE`.
- [ ] Make cross-platform workflow require post-type classification and concept-family locking before prompt generation.
- [ ] Make carousel workflow distinguish slide-1/banner, middle-content, and CTA routing using the new structured prompt rules.
- [ ] Keep surrounding workflow logic intact unless needed for the new prompt-routing model.

### Task 4: Seasonal and Infographic Routing Fixes

**Files:**
- Modify: `.claude/workflows/seasonal-campaign-publisher.md`
- Modify: `.claude/workflows/infographic-creator.md`

- [ ] Rewrite seasonal workflow to treat seasonal behavior as a world override, not a simple aesthetic-mode palette swap.
- [ ] Rewrite infographic workflow so it uses the updated schema language and more explicit text-handling rules.
- [ ] Remove phrasing that conflicts with the new typography policy or the new Nano Banana 2 structured prompting model.
- [ ] Preserve mandatory QA gates while improving routing clarity.

### Task 5: Integration Review

**Files:**
- Review: `references/json-prompt-schema.md`
- Review: `.claude/skills/image-prompt-architect/SKILL.md`
- Review: `.claude/workflows/cross-platform-publisher.md`
- Review: `.claude/workflows/carousel-publisher.md`
- Review: `.claude/workflows/seasonal-campaign-publisher.md`
- Review: `.claude/workflows/infographic-creator.md`
- Reference: `.agents/skills/Nano-Banana-2/SKILL.md`
- Reference: `docs/superpowers/specs/2026-04-02-genlabs-visual-os-redesign-design.md`

- [ ] Verify the same routing language is used across schema, prompt skill, and workflows.
- [ ] Verify no major workflow still hardcodes `AESTHETIC MODE` for standard social production.
- [ ] Verify the updated files align with the redesigned typography and seasonal logic.
- [ ] Verify the new prompt pipeline remains understandable to future agents.
