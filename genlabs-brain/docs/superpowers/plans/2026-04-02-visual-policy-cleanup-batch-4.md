# Visual Policy Cleanup Batch 4 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Remove the remaining legacy visual-policy wording from SOPs and add explicit variation-memory append reminders to image-generating workflows that still lack them.

**Architecture:** This batch is a documentation-and-governance cleanup, not a product-code change. Update the remaining SOP language to the current production-class and `meta.text_mode` model, then add one short operational line in each uncovered image workflow so prompt-route logging happens consistently.

**Tech Stack:** Markdown docs, workflow specs, `rg` verification, git diff

---

## File Map

**Modify:**
- `references/sops/feature-distribution-pipeline.md` — remove legacy `aesthetic` routing wording from feature-image rules
- `references/sops/content-to-image-pipeline.md` — replace old mode language with current structured JSON / production-class language
- `.claude/workflows/founder-publisher.md` — add explicit variation-memory append reminder after image generation path
- `.claude/workflows/blog-writer.md` — add explicit variation-memory append reminder for generated blog cover route
- `.claude/workflows/single-platform-publisher.md` — add explicit variation-memory append reminder for the generated social route

**Reference only:**
- `.claude/workflows/cross-platform-publisher.md`
- `.claude/workflows/carousel-publisher.md`
- `projects/image-generation/variation-memory.md`
- `references/json-prompt-schema.md`

---

### Task 1: Normalize Remaining SOP Wording

**Files:**
- Modify: `references/sops/feature-distribution-pipeline.md:156-160`
- Modify: `references/sops/content-to-image-pipeline.md:250-254`
- Reference: `references/json-prompt-schema.md`

- [ ] **Step 1: Confirm the current stale wording before editing**

Run:

```powershell
rg -n "aesthetic|Aesthetic Mode|Infographic Mode" "references/sops/feature-distribution-pipeline.md" "references/sops/content-to-image-pipeline.md"
```

Expected: matches for the legacy mode wording in both files.

- [ ] **Step 2: Update `feature-distribution-pipeline.md` to current routing language**

Replace the Stage 3d rule block with this exact content:

```md
**Rules:**
- Social announcement: 4:5 (feed) or 9:16 (Reels/Stories)
- Blog cover: 16:9 (handled by the blog pipeline Stage 6 cover rules)
- Route the final prompt through the current production-class system: use the visual spec to choose the correct `meta.post_type`, then set `meta.text_mode` to `text-rendered-in-image`, `text-rendered-in-image-minimal`, or `graphics-only-no-text` based on the actual brief rather than legacy mode labels.
```

- [ ] **Step 3: Update `content-to-image-pipeline.md` handoff section to current JSON-prompt language**

Replace the Step 7 bullets with this exact content:

```md
**Step 7:** `image-prompt-architect` — writes the structured JSON prompt
- Routes through the current production-class system (`meta.post_type`) instead of legacy mode labels
- Uses `meta.text_mode` to lock the typography path: `text-rendered-in-image`, `text-rendered-in-image-minimal`, or `graphics-only-no-text`
- Uses [[references/prompt-vocabulary]] for rendering language
- Uses [[references/json-prompt-schema]] for JSON structure
```

- [ ] **Step 4: Verify the stale SOP wording is gone**

Run:

```powershell
rg -n "aesthetic|Aesthetic Mode|Infographic Mode" "references/sops/feature-distribution-pipeline.md" "references/sops/content-to-image-pipeline.md"
```

Expected: no matches.

- [ ] **Step 5: Review the diff for only the intended SOP changes**

Run:

```powershell
git diff -- "references/sops/feature-distribution-pipeline.md" "references/sops/content-to-image-pipeline.md"
```

Expected: only the Stage 3d rules and Step 7 handoff wording changed.

---

### Task 2: Add Explicit Variation-Memory Reminders To Remaining Image Workflows

**Files:**
- Modify: `.claude/workflows/founder-publisher.md:47-54`
- Modify: `.claude/workflows/blog-writer.md:52-56`
- Modify: `.claude/workflows/single-platform-publisher.md:46-50`
- Reference: `.claude/workflows/cross-platform-publisher.md:111-115`
- Reference: `.claude/workflows/carousel-publisher.md:152-156`
- Reference: `projects/image-generation/variation-memory.md`

- [ ] **Step 1: Confirm which workflows still lack the append reminder**

Run:

```powershell
rg -n "variation-memory\.md" ".claude/workflows/founder-publisher.md" ".claude/workflows/blog-writer.md" ".claude/workflows/single-platform-publisher.md"
```

Expected: no matches.

- [ ] **Step 2: Add the founder workflow reminder directly after image generation**

Insert this exact line after the `generate_image.py` step in `.claude/workflows/founder-publisher.md`:

```md
  - Append 1 concise row to `projects/image-generation/variation-memory.md` now: founder post type, concept family, structure, temperature, proof modules, and the break-from-recent note.
```

- [ ] **Step 3: Add the blog workflow reminder directly after cover generation**

Insert this exact line after the `generate_image.py` step in `.claude/workflows/blog-writer.md`:

```md
  - Append 1 concise row to `projects/image-generation/variation-memory.md` now: blog-cover post type, concept family, structure, temperature, proof modules, and the break-from-recent note.
```

- [ ] **Step 4: Add the single-platform workflow reminder directly after image generation**

Insert this exact line after the `generate_image.py` step in `.claude/workflows/single-platform-publisher.md`:

```md
  - Append 1 concise row to `projects/image-generation/variation-memory.md` now: platform, post type, concept family, structure, temperature, proof modules, and the break-from-recent note.
```

- [ ] **Step 5: Verify all three workflows now carry the reminder**

Run:

```powershell
rg -n "Append 1 concise row to `projects/image-generation/variation-memory.md` now" ".claude/workflows/founder-publisher.md" ".claude/workflows/blog-writer.md" ".claude/workflows/single-platform-publisher.md"
```

Expected: one match in each file.

- [ ] **Step 6: Review the workflow diffs for placement and wording**

Run:

```powershell
git diff -- ".claude/workflows/founder-publisher.md" ".claude/workflows/blog-writer.md" ".claude/workflows/single-platform-publisher.md"
```

Expected: each diff adds one short operational line immediately after the image-generation step.

---

### Task 3: Final Batch Verification

**Files:**
- Verify: `references/sops/feature-distribution-pipeline.md`
- Verify: `references/sops/content-to-image-pipeline.md`
- Verify: `.claude/workflows/founder-publisher.md`
- Verify: `.claude/workflows/blog-writer.md`
- Verify: `.claude/workflows/single-platform-publisher.md`

- [ ] **Step 1: Re-scan for remaining legacy visual wording in all SOPs**

Run:

```powershell
rg -n "aesthetic|Aesthetic Mode|Infographic Mode" references/sops
```

Expected: no matches in the two edited files. If other SOP matches remain, check whether they are intentional and note them before expanding scope.

- [ ] **Step 2: Re-scan all workflows for variation-memory coverage**

Run:

```powershell
rg -n "variation-memory\.md" .claude/workflows
```

Expected: matches in `cross-platform-publisher.md`, `carousel-publisher.md`, and the three newly updated workflows. Investigate any other image-generating workflow that still appears uncovered before declaring the batch complete.

- [ ] **Step 3: Review the final combined diff**

Run:

```powershell
git diff -- "references/sops/feature-distribution-pipeline.md" "references/sops/content-to-image-pipeline.md" ".claude/workflows/founder-publisher.md" ".claude/workflows/blog-writer.md" ".claude/workflows/single-platform-publisher.md"
```

Expected: five documentation-only edits aligned with the current visual system.

- [ ] **Step 4: Commit the batch**

Run:

```powershell
git add "references/sops/feature-distribution-pipeline.md" "references/sops/content-to-image-pipeline.md" ".claude/workflows/founder-publisher.md" ".claude/workflows/blog-writer.md" ".claude/workflows/single-platform-publisher.md"
git commit -m "docs: align visual policy wording and workflow reminders"
```

Expected: one docs-only commit containing the SOP normalization and workflow reminder additions.
