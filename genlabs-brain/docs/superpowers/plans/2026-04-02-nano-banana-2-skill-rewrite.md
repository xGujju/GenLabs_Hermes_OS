# Nano Banana 2 Skill Rewrite Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Rewrite the Nano Banana 2 skill so it supports GenLabs-style structured JSON prompting for premium social graphics instead of generic realism-oriented image generation.

**Architecture:** Replace the current realism-heavy skill with a GenLabs-first prompting system built around reusable JSON blocks, visual archetypes, composition rules, and explicit text/brand behavior. Update the bundled reference guide to match the new schema and examples.

**Tech Stack:** Markdown skill docs, JSON prompt design, GenLabs visual system

---

### Task 1: Rewrite the Skill Contract

**Files:**
- Modify: `.agents/skills/Nano-Banana-2/SKILL.md`

- [ ] Step 1: Replace realism-first overview with GenLabs-first overview
- [ ] Step 2: Define the canonical JSON schema for GenLabs social graphics
- [ ] Step 3: Add rules for visual archetypes, building blocks, text mode, logo mode, and quality guardrails
- [ ] Step 4: Add concrete usage guidance for one-to-many marketing visuals

### Task 2: Rewrite the Bundled Reference Guide

**Files:**
- Modify: `.agents/skills/Nano-Banana-2/master_prompt_reference.md`

- [ ] Step 1: Replace portrait/realism-oriented reference material with GenLabs-oriented JSON prompt reference
- [ ] Step 2: Add reusable global style block and composition archetypes
- [ ] Step 3: Add prompt examples based on approved reference directions
- [ ] Step 4: Add negative prompt and quality rules tuned for premium marketing assets

### Task 3: Final Consistency Review

**Files:**
- Review: `.agents/skills/Nano-Banana-2/SKILL.md`
- Review: `.agents/skills/Nano-Banana-2/master_prompt_reference.md`
- Reference: `docs/superpowers/specs/2026-04-02-genlabs-visual-os-redesign-design.md`

- [ ] Step 1: Verify both files use the same schema language
- [ ] Step 2: Verify both files align with the approved visual OS redesign direction
- [ ] Step 3: Remove references that would pull outputs back toward generic realism or portrait prompting
