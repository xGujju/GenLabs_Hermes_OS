---
tags: [sop]
date: 2026-03-28
---

# SOP: Feedback Loops

Master SOP for all 7 feedback loops. These loops make the GenLabs Brain compound — skills get smarter from their own outputs, NotebookLM gets better ground truth, CLAUDE.md evolves, and the vault stays healthy.

## Pre-Run Checklist

Before running any loop:
1. Read [[projects/feedback-loops/loop-tracker]] — check which loops are due
2. Verify NotebookLM auth: `notebooklm auth check`
3. Set notebook context: `notebooklm use 9945ea21-196a-4e91-881b-9503bd7620bb`

## NotebookLM Source Budget

- **Total capacity:** 300
- **Max add per cycle:** 3 sources
- **Living docs strategy:** Consolidate feedback data into single files updated in place (winning-copy.md, vocab-performance.md) — NOT one file per data point
- **Check current count:** `notebooklm source list 2>&1 | grep -c "ready"`
- **Cleanup trigger:** When approaching 250, archive older prompt sources superseded by better examples

---

## Loop 1: QA Rejection → Skill Improvement

**Frequency:** Every 3 days
**Scope:** ALL 23+ skills
**Budget:** Query only — 0 sources

### Data Sources
- `projects/image-generation/registry.md` — image rejections (qa-notes column)
- `intelligence/content-performance/qa-log.md` — ALL non-image rejections

### Procedure

1. Read registry.md — extract all rows where qa-result = rejected since last L1 run
2. Read qa-log.md — extract all rows where Verdict = Revise since last L1 run
3. Categorize each rejection by root cause:

| Code | Category |
|------|----------|
| prompt-vocab | Wrong rendering/material terms |
| layout-mismatch | Composition doesn't match taxonomy |
| thai-text | Robotic Thai, wrong register, broken glyphs |
| positioning | GenLabs as product seller or client service business |
| density | Too sparse, fewer than 3 content zones |
| label-leak | Structural labels rendered as visible text |
| brand-on-client-asset | GenLabs branding on client product, service offer, menu, listing, space, or treatment asset |
| tone-drift | Copy too formal/casual/corporate, AI-hype |
| avatar-mismatch | Wrong avatar or wrong pain points |
| cta-weak | CTA passive, unclear, or missing benefit |
| awareness-mismatch | Wrong awareness stage |
| proof-gap | Claims without proof |
| offer-framing | Plan as credit tier instead of transformation |
| message-sequence | Not Pain → Speed → Output → Business Result |

4. Send to NotebookLM:

```bash
notebooklm ask "Analyze these QA rejections across ALL GenLabs output types. Group by root cause and origin skill. For each pattern: (1) which skill is responsible, (2) what specific instruction should be added to that skill's SKILL.md to prevent recurrence, (3) whether this is a skill gap, vocabulary gap, or brand drift.

REJECTIONS:
[paste categorized rejection data]"
```

5. Update [[intelligence/content-performance/rejection-patterns]] with analysis
6. Propose additions to relevant skill SKILL.md files (any of the 23)
7. Update [[projects/feedback-loops/loop-tracker]] — set L1 Last Run = today

---

## Loop 2: Approved Output → Example Library → NLM Training

**Frequency:** Every 3 days
**Scope:** ALL approved outputs (images + copy)
**Budget:** Up to 3 image prompt sources + 1 living doc (first run only)

### Procedure

**Track A — Images:**
1. Read registry.md — extract approved rows without example notes yet
2. For each new approved image, create metadata note in `references/examples/`
3. Select top 3 diverse prompt files to add to NotebookLM (diversity over recency)
4. `notebooklm source add ./outputs/prompts/social-media/YYYY-MM-DD/[POST-ID]-prompt.md`
5. Update [[references/examples/examples-index]]

**Track B — Copy:**
1. Read qa-log.md — extract approved copy outputs
2. Read session notes for Sway-approved copy
3. Append winners to the appropriate section in [[intelligence/content-performance/winning-copy]]:
   - Winning Hooks, CTAs, Captions, Email Subject Lines, Ad Headlines, DM Openers, Sales Angles, Objection Reframes
4. First run only: `notebooklm source add ./intelligence/content-performance/winning-copy.md`
5. After first run: file is already a source — NLM reads the updated version automatically on next query

6. Update source budget in [[projects/feedback-loops/loop-tracker]]
7. Set L2 Last Run = today

---

## Loop 5: Session Decisions → CLAUDE.md Refinement

**Frequency:** Every 3 days
**Scope:** Cross-cutting — all skills and rules
**Budget:** Query only — 0 sources
**Hard rule:** NEVER auto-write to CLAUDE.md. Propose only.

### Procedure

1. Read `decisions/log.md` — extract entries since last L5 run
2. Read current CLAUDE.md rules
3. Send to NotebookLM:

```bash
notebooklm ask "Compare these recent decisions against CLAUDE.md rules AND the 23 skill SKILL.md files. Find:
1. Unformalised patterns that should become CLAUDE.md rules
2. Defaults that keep getting overridden (the default should change)
3. Skill instructions that conflict with recent decisions
4. Decisions that apply to multiple skills and should be a shared rule
5. Implicit rules — decisions sharing a common principle that should be stated once

RECENT DECISIONS:
[paste new entries]"
```

4. Write proposals to [[intelligence/research/claude-md-refinement-proposals]]
5. Flag proposals to Sway for review
6. Set L5 Last Run = today

---

## Loop 6: Cross-Skill Output Grading (CONTINUOUS)

**Frequency:** Continuous — runs on EVERY QA pass
**Scope:** ALL 23+ skills
**Budget:** 0

### Procedure (per QA pass)

1. When brand-guardian or thai-language-qa reviews ANY output, the QA skill must include in its output:

```
**Output type:** [image-prompt / caption / hook / email / blog / ad-copy / dm / video-script / product-desc / website-copy / brief / offer-frame / sales-pitch / objection-response]
**Origin skill:** [the upstream skill that produced the failing element]
**Failure category:** [code from Loop 1 taxonomy]
```

2. Log to [[intelligence/content-performance/qa-log]] with all columns filled
3. Also tag registry.md qa-notes for image rejections

**Origin skill reference:**

| Output Type | Possible Origin Skills |
|---|---|
| image-prompt | image-prompt-architect, creative-director, visual-brief-builder, format-architect |
| caption | social-caption-writer, social-hook-writer |
| ad-copy | ad-copy-writer, sales-angle-writer |
| email | email-copywriter, email-strategist |
| blog | blog-writer, blog-strategist |
| website-copy | website-copywriter, website-copy-strategist |
| dm | dm-copywriter, sales-angle-writer |
| video-script | video-script-writer |
| product-desc | product-description-writer, offer-engineer |
| offer-frame | offer-engineer |
| objection-response | objection-handler |
| founder-content | founder-content-strategist |
| brief | content-strategist, audience-mapper, message-hierarchy-builder, brand-strategy-interpreter |

### Monthly Rollup (first L1 run of each month)

1. Read all qa-log.md + registry.md entries for the month
2. Calculate pass/fail per skill
3. Update [[intelligence/content-performance/skill-scorecard]]
4. Flag bottom 3 skills for priority review

---

## Loop 7: Obsidian Graph → Missing Connections

**Frequency:** Every 3 days
**Scope:** Full vault
**Budget:** 0 (grep/find only — no NLM)

### Procedure

1. Extract all wikilinks:
```bash
grep -roP '\[\[([^\]]+)\]\]' . --include="*.md" | sort | uniq -c | sort -rn
```

2. Extract all .md filenames:
```bash
find . -name "*.md" -not -path "./.obsidian/*" -not -path "./node_modules/*"
```

3. Compute:
   - **Orphaned notes** — .md files with 0 inbound wikilinks
   - **Broken links** — wikilinks pointing to non-existent files
   - **Related but unlinked** — notes in same folder with overlapping tags but no cross-reference

4. Quick-reference drift check:
```bash
git log -1 --format="%ai" -- quick-reference/brand-at-a-glance.md
git log -1 --format="%ai" -- brand/brand-strategy.md
# If full note is newer than quick-ref → flag drift
```

5. Check new feedback files are wikilinked into the graph

6. Update [[intelligence/research/graph-health-report]]
7. Update [[references/vault-health]] Known Issues if any found
8. Set L7 Last Run = today

---

## Loop 9: Content Vocabulary Evolution

**Frequency:** Every 3 days
**Scope:** 4 vocabulary tracks (image prompts, hooks, CTAs, sales language)
**Budget:** 1 source (first run only — vocab-performance.md updated in place)

### Procedure

**Track A — Image Prompt Vocabulary:**
1. Read all prompt files from `outputs/prompts/social-media/`
2. Cross-reference each prompt against registry.md qa-result
3. Count appearances of each term from [[references/prompt-vocabulary]] in approved vs rejected

**Track B — Hook Vocabulary:**
1. Read [[references/thai-hook-bank]] — list all hooks
2. Cross-reference against post-tracker to see which hooks were used
3. Note any engagement data if available

**Track C — CTA Vocabulary:**
1. Scan all copy outputs for CTA text (Thai action verbs)
2. Track which verbs appear in approved/high-performing copy

**Track D — Sales Language:**
1. Read [[strategy/messaging/sales-angles]] and [[strategy/messaging/objection-handling]]
2. Cross-reference against qa-log for sales copy performance

4. Send consolidated data to NotebookLM:

```bash
notebooklm ask "Analyze vocabulary performance across 4 tracks: image prompts, Thai hooks, CTAs, and sales language. For each track:
1. Which terms/phrases consistently appear in approved/high-performing outputs?
2. Which appear in rejected/low-performing outputs?
3. What gaps exist — effects we need but don't have vocabulary for?

Recommend: PROVEN (>80% hit, 3+ uses), WATCH (low sample), DEPRECATED (<50% hit, 3+ uses), NEW (suggested additions).

VOCAB DATA:
[paste consolidated table]"
```

5. Update [[intelligence/content-performance/vocab-performance]]
6. Propose updates to prompt-vocabulary.md, thai-hook-bank.md, sales-angles.md (do not auto-write)
7. First run only: `notebooklm source add ./intelligence/content-performance/vocab-performance.md`
8. Set L9 Last Run = today

---

## Loop 10: NotebookLM Strategy Advisor

**Frequency:** Every 3 days
**Scope:** ALL content channels (social, email, blog, ads, DMs, sales, offers)
**Budget:** Query only — 0 sources

### Procedure

1. Check recent production: read post-tracker, registry, qa-log
2. Identify what's been covered (categories, avatars, themes, formats, channels)
3. Run advisory queries:

```bash
notebooklm ask "Based on ALL GenLabs strategy sources:
1. Which of the 4 avatars have the least content targeting them across ALL channels?
2. Which message themes (speed, savings, scale, professionalism, ease) are underrepresented?
3. Which content formats from the 40-type taxonomy haven't been tried?
4. Which channels (social, email, blog, ads, DMs) have unrealized potential?
5. Suggest 5 specific content briefs for the most underserved areas."

notebooklm ask "Review the GenLabs Thai hook bank and sales angles:
1. Which hook types are overused?
2. Which are untested?
3. Which avatar-angle combinations haven't been tested?
4. Which objections might be emerging that we don't have reframes for?
5. Suggest 5 new hooks addressing unserved combinations."
```

4. Save insights to `intelligence/research/YYYY-MM-DD-strategy-advisory.md`
5. Feed actionable findings into next batch planning
6. Set L10 Last Run = today

---

## Related notes
- [[projects/feedback-loops/loop-tracker]]
- [[intelligence/content-performance/rejection-patterns]]
- [[intelligence/content-performance/skill-scorecard]]
- [[intelligence/content-performance/vocab-performance]]
- [[intelligence/content-performance/winning-copy]]
- [[intelligence/content-performance/qa-log]]
- [[intelligence/research/claude-md-refinement-proposals]]
- [[intelligence/research/graph-health-report]]
- [[references/examples/examples-index]]
- [[references/sops/content-to-image-pipeline]]
- [[references/sops/image-generation-workflow]]
- [[references/sops/notebooklm-verification]]
