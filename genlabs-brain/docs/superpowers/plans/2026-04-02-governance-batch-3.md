# Governance Batch 3 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Align the remaining governance layer with the redesigned visual system by updating the image-generation SOP and `CLAUDE.md`, adding an operational variation-memory artifact, and tightening the brand/QA skills around the new reference-grade visual standard.

**Architecture:** Treat this batch as three independent governance domains: pipeline governance, anti-repetition memory, and quality/brand review skills. Each domain gets its own implementation track, then one integration verification pass checks terminology and rule alignment.

**Tech Stack:** Markdown SOPs, Markdown governance docs, Markdown skills, Markdown project trackers

---

### Task 1: SOP and CLAUDE Governance Alignment

**Files:**
- Modify: `references/sops/image-generation-workflow.md`
- Modify: `CLAUDE.md`

- [ ] Update prompt schema examples and text-mode language to the current canonical set.
- [ ] Remove stale assumptions about composited text being the normal path.
- [ ] Update image-generation steps and QA gate wording so they align with the current JSON prompt pipeline and in-image text policy.
- [ ] Keep mandatory QA gates intact while aligning terminology.

### Task 2: Variation Memory System

**Files:**
- Create: `projects/image-generation/variation-memory.md`
- Modify: `.claude/skills/image-prompt-architect/SKILL.md`
- Modify: `.claude/workflows/cross-platform-publisher.md`
- Modify: `.claude/workflows/carousel-publisher.md`

- [ ] Create a lightweight variation-memory registry for recent concept families, structures, temperatures, and proof modules.
- [ ] Define how prompt-writing should read from it and record to it.
- [ ] Wire the main social workflows to consult variation memory before prompt generation.
- [ ] Keep the system lightweight and operational, not over-engineered.

### Task 3: QA and Brand Skill Audit + Fixes

**Files:**
- Modify: `.claude/skills/brand-guardian/SKILL.md`
- Modify: `.claude/skills/thai-language-qa/SKILL.md`
- Modify: `.claude/skills/brand-strategy-interpreter/SKILL.md`
- Create: `references/visual-qa-rubric.md`

- [ ] Tighten `brand-guardian` around reference-grade visual review, repetition fatigue, trust signals, and one-to-many proof.
- [ ] Expand `thai-language-qa` so it explicitly covers in-image Thai text review, not just copy blocks.
- [ ] Check `brand-strategy-interpreter` for drift against the new visual/product-proof framing and update if needed.
- [ ] Create a reusable visual QA rubric the workflows and review skills can reference.

### Task 4: Integration Review

**Files:**
- Review: `references/sops/image-generation-workflow.md`
- Review: `CLAUDE.md`
- Review: `projects/image-generation/variation-memory.md`
- Review: `.claude/skills/brand-guardian/SKILL.md`
- Review: `.claude/skills/thai-language-qa/SKILL.md`
- Review: `.claude/skills/brand-strategy-interpreter/SKILL.md`
- Review: `references/visual-qa-rubric.md`

- [ ] Verify governance terminology matches the active schema and workflow stack.
- [ ] Verify variation memory is lightweight but usable.
- [ ] Verify QA skills and rubric reinforce the top-1% reference standard rather than generic brand review.
