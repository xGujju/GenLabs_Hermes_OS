---
tags: [intelligence/research]
type: report
date: 2026-03-28
---

# Obsidian Graph Health Report

> Updated by Loop 7 every 3 days. Tracks orphaned notes, broken wikilinks, quick-reference drift, and missing connections.

## Orphaned Notes (0 inbound wikilinks)

| File Path | Status | Action |
|-----------|--------|--------|
| memory/sessions/2026-03-27-image-generation-system | Session file — expected orphan | Add link from memory/index Recent Sessions |
| outputs/prompts/* (20+ files) | Prompt files — expected orphans | No action — tracked via registry |
| CLAUDE.md, CLAUDE.local.md, README.md | Root files — not wikilinked by design | No action |

## Broken Wikilinks (target doesn't exist)

| Source File | Broken Link | Status |
|------------|-------------|--------|
| No real broken links found | — | Apparent "breaks" are example syntax in obsidian-markdown/obsidian-bases skill docs |

## Quick-Reference Drift

| Quick-Ref File | Last Updated | Full Note | Last Updated | Drift? |
|---------------|-------------|-----------|-------------|--------|
| brand-at-a-glance | 2026-03-27 | brand-strategy | 2026-03-25 | No — QR is newer |
| audience-at-a-glance | 2026-03-25 | audiences-index | 2026-03-25 | No — same date |
| growth-at-a-glance | 2026-03-25 | marketing-overview | 2026-03-25 | No — same date |
| intelligence-at-a-glance | 2026-03-25 | intelligence/index | 2026-03-25 | No — same date |

## Missing Connections (related but unlinked)

| Note A | Note B | Reason Related | Action |
|--------|--------|---------------|--------|
| references/sops/feedback-loops | references/sops/content-to-image-pipeline | Both SOPs reference qa-log and skills | Add cross-link |
| intelligence/content-performance/winning-copy | references/thai-hook-bank | Winners feed back into hook bank | Already linked |

**Last run:** 2026-03-28
**Verdict:** Vault graph is healthy. No broken links, no critical drift, no true orphans requiring action.

## Related notes
- [[references/vault-health]]
- [[projects/feedback-loops/loop-tracker]]
