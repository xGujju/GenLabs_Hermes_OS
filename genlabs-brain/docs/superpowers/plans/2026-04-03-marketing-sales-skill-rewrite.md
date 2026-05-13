# Marketing and Sales Skill Rewrite Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Rebuild the GenLabs marketing and sales skill stack around the approved brief so hooks, captions, scripts, ads, and DMs share one stronger persuasion engine.

**Architecture:** First create one canonical vault reference for the new brief so rewritten skills can point to the same source of truth. Then rewrite the director skills (`marketing-team`, `sales-team`) to lock audience, awareness, pain, mechanism, and price framing before routing. Finally rewrite the high-impact execution skills to follow that shared logic and verify that banned claims and old framing are removed.

**Tech Stack:** Markdown skill files, vault reference notes, ripgrep verification, manual prompt-based QA

---

## File Map

### Create
- `references/sops/genlabs-marketing-copywriting-brief.md` - canonical in-vault version of the approved brief
- `docs/superpowers/evals/2026-04-03-marketing-sales-skill-rewrite-evals.md` - prompt bank and review rubric for manual skill QA

### Modify
- `.agents/skills/marketing-team/SKILL.md` - director logic for marketing requests
- `.agents/skills/sales-team/SKILL.md` - director logic for sales requests
- `.agents/skills/social-hook-writer/SKILL.md` - result-led hooks and headline strips
- `.agents/skills/social-caption-writer/SKILL.md` - result-led captions tied to visible outputs
- `.agents/skills/video-script-writer/SKILL.md` - simple shootable scripts with stronger conversion copy
- `.agents/skills/ad-copy-writer/SKILL.md` - ad logic using `99 บาท` package truth and `10 บาทต่อภาพ` value math
- `.agents/skills/dm-copywriter/SKILL.md` - discovery-first DMs using visible-result framing when appropriate
- `.agents/skills/sales-angle-writer/SKILL.md` - simplified angle selection tied to the new brief

### Reference
- `docs/superpowers/specs/2026-04-03-marketing-sales-skill-rewrite-design.md` - approved design spec

---

### Task 1: Create The Canonical Brief Note

**Files:**
- Create: `references/sops/genlabs-marketing-copywriting-brief.md`
- Reference: `docs/superpowers/specs/2026-04-03-marketing-sales-skill-rewrite-design.md`

- [ ] **Step 1: Create the note with the approved commercial rules at the top**

```md
---
title: GenLabs Marketing and Copywriting Brief
date: 2026-04-03
type: reference
status: active
tags: [marketing, sales, copywriting, genlabs]
---

# GenLabs Marketing and Copywriting Brief

## Hard Rules

1. Entry package truth: `99 บาท`
2. Derived value math: `10 บาทต่อภาพ` from 10 images for 99 baht
3. Do not claim `30 seconds`
4. Do not claim `free try`, `free tools`, or no-card trials
5. Core social content is result-based
6. Video ideas stay simple; copy must do the heavy selling
```

- [ ] **Step 2: Add the approved audience, pain, mechanism, and price sections from the brief**

```md
## Audience Types

### Audience A - Solo Seller
- Daily reality: doing content late at night, phone photos, Canva struggle
- Wants: to look professional without cost, effort, or skill
- Fears: wasting money on another tool that disappoints

### Audience B - Small Brand Owner
- Daily reality: designer delays, revision loops, campaign windows missed
- Wants: high volume with predictable quality
- Fears: off-brand inconsistency

### Audience C - Marketing Manager / Growth Person
- Daily reality: content calendars, deliverable chasing, throughput pressure
- Wants: reliable scalable output
- Fears: tools that demo well but fail in real workflows
```

- [ ] **Step 3: Verify the note contains the banned and required phrases exactly once in the hard rules**

Run: `rg -n "30 seconds|free try|free tools|99 บาท|10 บาทต่อภาพ" "references/sops/genlabs-marketing-copywriting-brief.md"`
Expected: one or more matches for `99 บาท` and `10 บาทต่อภาพ`, and the banned claims appear only inside the hard-rules prohibition lines

- [ ] **Step 4: Read the note and check it is usable as a canonical skill reference**

Run: `python - <<'PY'
from pathlib import Path
text = Path('references/sops/genlabs-marketing-copywriting-brief.md').read_text()
checks = ['Audience A - Solo Seller','Audience B - Small Brand Owner','Audience C - Marketing Manager / Growth Person','10 บาทต่อภาพ','99 บาท','Do not claim `30 seconds`']
missing = [c for c in checks if c not in text]
print('OK' if not missing else f'MISSING: {missing}')
PY`
Expected: `OK`

---

### Task 2: Rewrite The Team Director Skills

**Files:**
- Modify: `.agents/skills/marketing-team/SKILL.md`
- Modify: `.agents/skills/sales-team/SKILL.md`
- Reference: `references/sops/genlabs-marketing-copywriting-brief.md`

- [ ] **Step 1: Replace `marketing-team` menu behavior with director logic**

```md
## What this skill does

You are the Marketing Director for GenLabs.

Do not act like a menu of workflows. Act like the decision layer that locks the persuasion frame before routing any writing task.

For every request:
1. classify the output type
2. classify the content mode
3. identify audience type
4. identify awareness stage
5. select one pain scene
6. select one mechanism line
7. decide whether price framing is needed
8. route to the correct execution skill with that frame locked
```

- [ ] **Step 2: Add content-mode routing and rejection rules to `marketing-team`**

```md
## Content Modes

- `result-demo`
- `before-after`
- `greenscreen-demo`
- `ugc-direct`
- `carousel-transformation`
- `text-on-graphic`
- `headline-strip`

## Reject and rewrite if

- the setup is feature-only
- the setup uses generic AI hype
- the setup depends on `30 seconds` or `free try`
- the setup requires complicated filming when a simpler result-led format would work
```

- [ ] **Step 3: Replace `sales-team` menu behavior with conversion-director logic**

```md
## What this skill does

You are the Sales Director for GenLabs.

For every request:
1. classify the conversion context
2. identify audience type
3. identify awareness stage
4. choose the price story: `99 บาท` package or `10 บาทต่อภาพ`
5. choose one pain scene and one mechanism line
6. decide the right pressure level for the CTA
7. route to the correct execution skill with that frame locked
```

- [ ] **Step 4: Add shared hard rules to both team skills**

```md
## Hard Rules

- Never claim `30 seconds`
- Never claim `free try`, `free tools`, or no-card trials
- Never allow generic AI-first copy when a buyer-world opening is possible
- Never let `10 บาทต่อภาพ` appear without package truth or clear value math nearby
- Prefer result-based social content and simple production formats
```

- [ ] **Step 5: Verify banned claims are removed from both team skills**

Run: `rg -n "30 seconds|free try|free tools|Starter 99|ทดลองฟรี|no credit card" ".agents/skills/marketing-team/SKILL.md" ".agents/skills/sales-team/SKILL.md"`
Expected: no output, or only matches inside explicit prohibition sections

---

### Task 3: Rewrite Hook And Caption Skills

**Files:**
- Modify: `.agents/skills/social-hook-writer/SKILL.md`
- Modify: `.agents/skills/social-caption-writer/SKILL.md`
- Reference: `references/sops/genlabs-marketing-copywriting-brief.md`

- [ ] **Step 1: Rebuild `social-hook-writer` around result-led opening logic**

```md
## Core rule

Hooks are not just short lines. They must open from one of these:
- a sharp pain scene
- a visible result
- a before/after contrast
- a value reframe

Default pattern:
`Pain or result -> contrast or curiosity -> payoff`
```

- [ ] **Step 2: Add mode-aware hook categories to `social-hook-writer`**

```md
## Hook families

### Result-demo
- show what GenLabs produced

### Before-after
- contrast the original product image with the transformed outputs

### Headline-strip
- short overlay text for UGC subtitles, green-screen strips, and on-image banners

### Carousel-transformation
- slide-1 hooks that state the claim clearly and promise the payoff
```

- [ ] **Step 3: Rewrite `social-caption-writer` so it assumes the visual is doing part of the selling**

```md
## Caption structure

1. Hook the viewer based on what they just saw
2. Explain the result in buyer language
3. Reframe the value with `99 บาท` or `10 บาทต่อภาพ` when relevant
4. End with one soft CTA

Do not summarize the obvious visual. Add the selling meaning behind it.
```

- [ ] **Step 4: Add a banned-language block to both skills**

```md
## Never write

- `30 seconds`
- `free try`
- generic AI hype
- feature lists without pain
- vague praise like `professional quality` with no result or context
```

- [ ] **Step 5: Verify outdated claims and filler are gone**

Run: `rg -n "30 seconds|free try|free tools|professional quality|easy to use interface" ".agents/skills/social-hook-writer/SKILL.md" ".agents/skills/social-caption-writer/SKILL.md"`
Expected: no output, or only explicit prohibition matches

---

### Task 4: Rewrite The Video Script Skill For Simple Production

**Files:**
- Modify: `.agents/skills/video-script-writer/SKILL.md`
- Reference: `references/sops/genlabs-marketing-copywriting-brief.md`

- [ ] **Step 1: Replace old speed and free-trial assumptions with the new production rule**

```md
## Core principle

Keep the production simple.
The video idea should be easy to film.
The copy should do the heavy selling.

Prefer:
- app demo in the background
- before/after result reveal
- direct-to-camera explanation
- green-screen with visible outputs
```

- [ ] **Step 2: Add a mode table that maps to easy-to-film formats**

```md
## Video modes

| Mode | Use when | Production rule |
|---|---|---|
| `result-demo` | showing output power | screen or result reveal only |
| `greenscreen-demo` | Sway speaks with app behind | one clear spoken sales line per beat |
| `ugc-direct` | founder/operator delivery | direct camera, minimal edits |
| `before-after` | transformation proof | input -> output contrast |
```
```

- [ ] **Step 3: Update script structure to lead with pain or visible result, not setup fluff**

```md
## Default script shape

1. Open on pain or visible result
2. Show the simplest possible reveal
3. Reframe the value using `99 บาท` or `10 บาทต่อภาพ` if relevant
4. End with one CTA

Never open with a greeting.
Never make the script depend on `30 seconds`.
```

- [ ] **Step 4: Add explicit rejection rules for overproduced scripts**

```md
## Reject and simplify if

- the script needs too many shots
- the script needs too many props or scenes
- the spoken copy sounds written instead of spoken
- the message explains AI more than it shows business value
```

- [ ] **Step 5: Verify the file no longer contains banned claims and old starter framing artifacts**

Run: `rg -n "30 seconds|free try|free tools|under 1 minute|Starter 99 บาท|ลิงก์ในไบโอ ทดลองได้เลย" ".agents/skills/video-script-writer/SKILL.md"`
Expected: no output, or only prohibition matches after rewrite

---

### Task 5: Rewrite Ad, DM, And Sales-Angle Skills

**Files:**
- Modify: `.agents/skills/ad-copy-writer/SKILL.md`
- Modify: `.agents/skills/dm-copywriter/SKILL.md`
- Modify: `.agents/skills/sales-angle-writer/SKILL.md`
- Reference: `references/sops/genlabs-marketing-copywriting-brief.md`

- [ ] **Step 1: Rebuild `ad-copy-writer` around pain -> result -> economics**

```md
## Ad logic

Default paid pattern:
`Pattern interrupt -> sharpened pain -> visible result -> value math -> CTA`

Use `99 บาท` as package truth.
Use `10 บาทต่อภาพ` as derived value framing.
Do not use free-trial language.
Do not use `30 seconds`.
```

- [ ] **Step 2: Keep `dm-copywriter` discovery-first, but align it to the new brief**

```md
## DM rule

The first DM is still a conversation opener.
But the follow-up logic should use:
- one pain scene
- one relevant result
- one low-pressure bridge

Do not pitch price first.
Do not describe GenLabs as generic AI software.
```

- [ ] **Step 3: Simplify `sales-angle-writer` into an operational angle chooser**

```md
## Angle groups

- save money
- remove designer dependence
- increase content volume
- remove thinking effort
- fit Thai-market output
- make the brand look bigger

Choose one lead angle and one support angle at most.
```

- [ ] **Step 4: Add a shared banned-claims and value-framing block to all three files**

```md
## Hard rules

- No `30 seconds`
- No `free try`
- No unanchored `10 บาท`
- No generic AI-first lead
- No price claim without clear business context when price is doing the selling
```

- [ ] **Step 5: Verify all three files are aligned to the new commercial truth**

Run: `python - <<'PY'
from pathlib import Path
files = [
    Path('.agents/skills/ad-copy-writer/SKILL.md'),
    Path('.agents/skills/dm-copywriter/SKILL.md'),
    Path('.agents/skills/sales-angle-writer/SKILL.md'),
]
need_any = ['99 บาท', '10 บาทต่อภาพ']
banned = ['30 seconds', 'free try', 'free tools']
for file in files:
    text = file.read_text()
    print(file)
    print('HAS_PRICE_FRAME', any(x in text for x in need_any))
    print('BANNED_HITS', [x for x in banned if x in text and 'Do not' not in text and 'No `' not in text])
PY`
Expected: each file reports `HAS_PRICE_FRAME True`; `BANNED_HITS` should be empty or only part of explicit prohibition wording

---

### Task 6: Create The Evaluation Prompt Bank

**Files:**
- Create: `docs/superpowers/evals/2026-04-03-marketing-sales-skill-rewrite-evals.md`

- [ ] **Step 1: Create a manual eval file with realistic prompts for each rewritten skill**

```md
# Marketing And Sales Skill Rewrite Eval Set

## Prompt 1 - Hook
Write 5 hooks for a before/after carousel showing one plain product photo becoming many campaign graphics.

## Prompt 2 - Caption
Write a short caption for a result-demo post showing one upload becoming multiple ad visuals.

## Prompt 3 - Video script
Write a simple green-screen script where the app is behind Sway and the copy does the selling.

## Prompt 4 - Ad
Write cold ad copy for solo sellers who normally use Canva and occasionally hire a designer.

## Prompt 5 - DM
Write a first DM to a small beauty brand owner who posts frequently but the content looks inconsistent.
```

- [ ] **Step 2: Add a scoring rubric tied to the approved spec**

```md
## Scoring Rubric

Score each output 1-5 on:
- pain precision
- awareness match
- mechanism clarity
- value framing
- Thai naturalness
- simplicity of execution
- commercial sharpness
```

- [ ] **Step 3: Verify the eval file covers every rewritten skill cluster**

Run: `python - <<'PY'
from pathlib import Path
text = Path('docs/superpowers/evals/2026-04-03-marketing-sales-skill-rewrite-evals.md').read_text()
checks = ['Prompt 1 - Hook','Prompt 2 - Caption','Prompt 3 - Video script','Prompt 4 - Ad','Prompt 5 - DM','Scoring Rubric']
missing = [c for c in checks if c not in text]
print('OK' if not missing else f'MISSING: {missing}')
PY`
Expected: `OK`

---

### Task 7: Run Final Verification Across The Rewrite

**Files:**
- Modify: `.agents/skills/marketing-team/SKILL.md`
- Modify: `.agents/skills/sales-team/SKILL.md`
- Modify: `.agents/skills/social-hook-writer/SKILL.md`
- Modify: `.agents/skills/social-caption-writer/SKILL.md`
- Modify: `.agents/skills/video-script-writer/SKILL.md`
- Modify: `.agents/skills/ad-copy-writer/SKILL.md`
- Modify: `.agents/skills/dm-copywriter/SKILL.md`
- Modify: `.agents/skills/sales-angle-writer/SKILL.md`
- Create: `references/sops/genlabs-marketing-copywriting-brief.md`
- Create: `docs/superpowers/evals/2026-04-03-marketing-sales-skill-rewrite-evals.md`

- [ ] **Step 1: Check for banned claims across all rewritten files**

Run: `rg -n "30 seconds|free try|free tools|no credit card|ทดลองฟรี" ".agents/skills" "references/sops/genlabs-marketing-copywriting-brief.md" | rg -v "Do not|Never|No `|ห้าม|ห้ามใช้"`
Expected: no output

- [ ] **Step 2: Check that price framing exists where it should**

Run: `rg -n "99 บาท|10 บาทต่อภาพ" ".agents/skills/marketing-team/SKILL.md" ".agents/skills/sales-team/SKILL.md" ".agents/skills/social-caption-writer/SKILL.md" ".agents/skills/video-script-writer/SKILL.md" ".agents/skills/ad-copy-writer/SKILL.md" ".agents/skills/sales-angle-writer/SKILL.md"`
Expected: matches in the relevant skills with no outdated `Starter 99` phrasing left over

- [ ] **Step 3: Check that each skill points back to the canonical brief or clearly embeds the same rules**

Run: `rg -n "genlabs-marketing-copywriting-brief|99 บาท|10 บาทต่อภาพ|result-based|simple production|pain scene|mechanism" ".agents/skills/marketing-team/SKILL.md" ".agents/skills/sales-team/SKILL.md" ".agents/skills/social-hook-writer/SKILL.md" ".agents/skills/social-caption-writer/SKILL.md" ".agents/skills/video-script-writer/SKILL.md" ".agents/skills/ad-copy-writer/SKILL.md" ".agents/skills/dm-copywriter/SKILL.md" ".agents/skills/sales-angle-writer/SKILL.md"`
Expected: every file shows some combination of the new shared logic

- [ ] **Step 4: Manually review with the eval prompt bank before calling the rewrite done**

```md
Use the prompts in `docs/superpowers/evals/2026-04-03-marketing-sales-skill-rewrite-evals.md`.
For each output, score:
- pain precision
- awareness match
- mechanism clarity
- value framing
- Thai naturalness
- simplicity of execution
- commercial sharpness
```

- [ ] **Step 5: Stop before committing unless Sway explicitly asks for a git commit**

```md
This repo rule overrides generic commit advice.
Do not create a commit during execution unless Sway explicitly requests one.
```

---

## Self-Review

- Spec coverage: this plan covers the canonical brief note, the two team director skills, the first batch of six high-impact execution skills, the content-mode rewrite, the hard-rule rewrite, and a manual eval bank.
- Placeholder scan: no TODO/TBD placeholders remain; every task includes exact file paths, snippets, and verification commands.
- Consistency: the plan consistently uses `99 บาท` as package truth and `10 บาทต่อภาพ` as derived value math, and consistently bans `30 seconds` and free-trial framing.
