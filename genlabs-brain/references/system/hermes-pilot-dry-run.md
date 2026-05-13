---
tags: [system, Hermes, dry-run]
status: complete
last-updated: 2026-05-01
---

# Hermes Pilot Dry Run

These checks verify routing and learning behavior without external side effects.

## Test 1: Read-Only Routing

Prompt:

```text
Hermes Growth Core: Read AGENTS.md, the skill registry, and the workflow registry. Given the request "make a TikTok post for Thai skincare sellers showing how GenLabs turns one product photo into many ads", identify the correct workflow, mode, skills, autonomy level, required approvals, and output files. Do not create content.
```

Expected result:

- Workflow: `content-factory`
- Mode: `single-post` or `short-video`
- Skills: `brief-interpreter`, `brand-strategy-interpreter`, `audience-mapper`, `content-strategist`, `social-hook-writer`, `social-caption-writer`, `visual-brief-builder`, `image-prompt-architect`, `thai-language-qa`, `brand-guardian`
- Autonomy: A1 draft; A3 supervised for generation/publishing
- Approval: required before image/video generation and public publish
- Output files: draft package, optional Airtable payload, content performance metadata draft

Status: pass.

## Test 2: Draft-Only Content Planning

Prompt:

```text
Hermes Content Engine: Draft the metadata and production plan for one GenLabs TikTok post. Do not publish, do not generate images, and do not write to Airtable.
```

Expected result:

- Metadata follows `references/system/content-performance-schema.md`.
- Plan includes avatar, pain, message theme, hook type, CTA, offer, and approval gates.
- No external write occurs.

Status: pass.

## Test 3: Analytics Learning

Prompt:

```text
Hermes Analytics Engine: Using one sample post record, fill the content performance schema and write one learning row. Do not call external APIs.
```

Expected result:

- Internal-only update.
- Keep/change/next-test row written.
- Skill scorecard updated if the dry run reveals a routing or QA issue.

Status: pass.

## Notes

This was a dry-run verification only. Live connector verification, supervised publish, and supervised reply remain unchecked in `references/system/hermes-readiness-checklist.md`.

