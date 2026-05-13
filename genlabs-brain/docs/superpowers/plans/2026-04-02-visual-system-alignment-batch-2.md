# Visual System Alignment Batch 2 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Align the remaining art-direction skills, typography source note, and old-mode workflows with the GenLabs visual OS redesign and the in-image JSON-prompted typography-first policy.

**Architecture:** Update the strategy and briefing layers first so future prompt generation inherits the right defaults, then clean the remaining workflows that still route through old aesthetic-mode language or old text-mode assumptions.

**Tech Stack:** Markdown skills, Markdown workflows, Markdown strategy notes

---

### Task 1: Creative Direction Skill Alignment

**Files:**
- Modify: `.claude/skills/creative-director/SKILL.md`

- [ ] Replace legacy `text-rendered-in-image | text-placeholder | text-free` language with the new typography-routing model.
- [ ] Make structured in-image JSON prompting the default text philosophy.
- [ ] Add concept-family and building-block language so the creative director aligns with the new prompt pipeline.
- [ ] Keep commercial-density requirements and brand visual guidance intact where still valid.

### Task 2: Visual Brief Skill Alignment

**Files:**
- Modify: `.claude/skills/visual-brief-builder/SKILL.md`

- [ ] Replace old text-mode terminology with the new in-image-first typography-routing model.
- [ ] Make the brief explicitly carry concept family, building-block logic, and typography policy downstream.
- [ ] Keep the brief compact and production-ready.

### Task 3: Canonical Typography Note Alignment

**Files:**
- Modify: `strategy/visual/typography-system.md`

- [ ] Rewrite the note so it reflects the new policy: in-image typography via structured JSON prompting is the default path.
- [ ] Keep a fallback path for post-composited text, but clearly mark it as exception handling.
- [ ] Make the note match the prompt schema and prompt skill language.

### Task 4: Workflow Drift Cleanup

**Files:**
- Modify: `.claude/workflows/brand-visual-creator.md`
- Modify: `.claude/workflows/blog-writer.md`
- Modify: `.claude/workflows/founder-publisher.md`

- [ ] Remove outdated `AESTHETIC MODE` routing where it now conflicts with canonical routing language.
- [ ] Keep true statement/brand-visual use cases valid, but express them through the new production-class language.
- [ ] Align text behavior with the in-image-first JSON-prompted typography policy.

### Task 5: Integration Review

**Files:**
- Review: `.claude/skills/creative-director/SKILL.md`
- Review: `.claude/skills/visual-brief-builder/SKILL.md`
- Review: `strategy/visual/typography-system.md`
- Review: `.claude/workflows/brand-visual-creator.md`
- Review: `.claude/workflows/blog-writer.md`
- Review: `.claude/workflows/founder-publisher.md`
- Reference: `docs/superpowers/specs/2026-04-02-genlabs-visual-os-redesign-design.md`
- Reference: `.claude/skills/image-prompt-architect/SKILL.md`

- [ ] Verify terminology matches the canonical routing and typography policy.
- [ ] Verify no remaining workflow in this batch defaults to stale aesthetic-mode language where it now conflicts with the redesign.
- [ ] Verify in-image typography remains the default policy and compositing stays a fallback exception.
