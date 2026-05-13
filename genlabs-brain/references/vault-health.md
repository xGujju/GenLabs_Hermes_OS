---
tags: [reference]
type: reference
status: canonical
last-checked: 2026-03-28
---

# Vault Health Checklist

Run this checklist as part of the vault intelligence protocol after significant pushes. Not a runtime check — a reference for what "vault health" means.

## Structural Integrity

- [ ] All `.md` files have YAML frontmatter with at least a `tags:` field
- [ ] No notes with `status: draft` older than 30 days without a review decision
- [ ] No broken wikilinks (links with no target file)
- [ ] `memory/index.md` last-updated date matches the most recent session file in `memory/sessions/`

## Navigation Integrity

- [ ] All skills listed in CLAUDE.md skills section match actual folders in `.claude/skills/`
- [ ] No skills in `.claude/skills/` that are NOT listed in CLAUDE.md
- [ ] Vault routing map in CLAUDE.md uses correct current file paths
- [ ] `brand/master-index.md` links resolve to existing files

## Content Integrity

- [ ] `brand/` notes — all canonical, no overlapping/duplicated content
- [ ] `strategy/` notes — all canonical, wikilinked back to brand/ foundations
- [ ] `growth/` notes — all canonical, wikilinked back to strategy/ and brand/
- [ ] `quick-reference/` notes — summaries reflect current state of full notes
- [ ] `context/` files — last-updated dates reflect current priorities and goals

## Growth Mechanisms

- [ ] `decisions/log.md` — at least one entry per significant work session
- [ ] `memory/sessions/` — at least one session file per meaningful git push
- [ ] `references/examples/` — growing as outputs are produced
- [ ] `references/sops/` — growing as workflows solidify and repeat
- [ ] `intelligence/` — growing as market, customer, and research notes are added
- [ ] `sources/notebooklm-registry.md` — updated after every NotebookLM session
- [ ] `sources/intake/` — intake SOP followed for all new source material

## Feedback Loop Health

- [ ] `projects/feedback-loops/loop-tracker.md` — no loops overdue by more than 6 days
- [ ] `intelligence/content-performance/skill-scorecard.md` — updated within current month
- [ ] `references/examples/examples-index.md` — growing (new examples since last check)
- [ ] `intelligence/content-performance/winning-copy.md` — growing (new winners since last check)
- [ ] All 23 skill SKILL.md files have feedback sections (Known Failure Patterns / Proven Winners / Proven Patterns / Calibration Log)
- [ ] `intelligence/content-performance/qa-log.md` — Origin Skill column filled for all rejections

## CLI Quick-Check Commands

Run these Obsidian CLI commands to automate the checks above. Requires Obsidian to be open.

```bash
# Structural Integrity
obsidian unresolved                    # Broken wikilinks (should be 0)
obsidian orphans                       # Notes with no incoming links
obsidian deadends                      # Notes with no outgoing links
obsidian properties total              # Total properties across vault
obsidian files ext=md total            # Total markdown files

# Navigation Integrity
obsidian files folder=.claude/skills total   # Skill folder count
obsidian backlinks file="master-index"       # Verify master-index links

# Tags and Tasks
obsidian tags counts sort=count        # Full tag inventory, sorted by usage
obsidian tasks todo                    # Open tasks across vault
obsidian tasks done                    # Completed tasks

# Base Views
obsidian bases                         # List all base files
obsidian base:query path="growth/content-calendar.base" format=json
obsidian base:query path="sources/sources.base" format=json
obsidian base:query path="intelligence/intelligence.base" format=json
obsidian base:query path="projects/500-posts/tracker.base" format=json
obsidian base:query path="projects/image-generation/registry.base" format=json

# Search
obsidian search query="status: draft" limit=20   # Find draft notes
```

## Known Issues (update as discovered)

| Issue | File | Status |
|---|---|---|
| No known issues as of 2026-03-25 (second pass) | — | — |

## Vault Health Log

| Date | Checked by | Issues found | Issues resolved |
|---|---|---|---|
| 2026-03-25 | Claude (initial build) | Broken link to sources/source-map (confirmed file exists), missing frontmatter on 5 files, category-subtype-map covered Beauty only, 13 skills undocumented, no memory system, no decision log entries | All resolved this session |
| 2026-03-25 | Claude (second pass) | 14 SKILL.md files + 3 evals.json files with broken Phase-1/2/3 paths; context/ files disconnected from Obsidian graph; brand-assets-logo.md missing frontmatter; memory/index.md inaccurate skills claim | All resolved same session |
| 2026-03-26 | Claude (Batch 01 review) | 5 posts with unverified % stats; 2 posts with conflicting category ranking claims; 2 posts on wrong channel for 16:9 ratio (IG→FB); 1 theme label wrong ("Save time"→"Speed"); 4 brief texts inconsistent with corrected headlines; 15+ posts missing CTAs; A-001 English style list in caption | All resolved same session |
