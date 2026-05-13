---
tags: [project/feedback-loops]
type: tracker
status: active
date: 2026-03-28
---

# Feedback Loop Tracker

> Checked at the start of every session by vault intelligence protocol Step 8. Any loop 3+ days overdue gets flagged for execution.

## Active Loops

| Loop | Name | Frequency | Last Run | Next Due | Status |
|------|------|-----------|----------|----------|--------|
| L1 | QA Rejection → Skill Improvement | 3 days | 2026-03-28 | 2026-03-31 | done |
| L2 | Approved Output → Example Library | 3 days | 2026-03-28 | 2026-03-31 | done |
| L5 | Session Decisions → CLAUDE.md Refinement | 3 days | 2026-03-28 | 2026-03-31 | done |
| L6 | Cross-Skill Output Grading | continuous | 2026-03-28 | — | active |
| L7 | Obsidian Graph → Missing Connections | 3 days | 2026-03-28 | 2026-03-31 | done |
| L9 | Content Vocabulary Evolution | 3 days | 2026-03-28 | 2026-03-31 | done |
| L10 | NotebookLM Strategy Advisor | 3 days | 2026-03-28 | 2026-03-31 | done |

## NotebookLM Source Budget

| Metric | Value |
|--------|-------|
| Total capacity | 300 |
| Current sources | ~76 |
| Remaining budget | ~224 |
| Max add per cycle | 3 |
| Projected 3-month total | ~92 new |

## How to Update

After running any loop:
1. Set `Last Run` to today's date
2. Set `Next Due` to today + frequency
3. Set `Status` to `done` (resets to `pending` when next due)
4. Update source budget if Loop 2 or 9 added sources

## Related notes
- [[references/sops/feedback-loops]]
- [[intelligence/content-performance/rejection-patterns]]
- [[intelligence/content-performance/skill-scorecard]]
- [[intelligence/content-performance/vocab-performance]]
- [[intelligence/content-performance/winning-copy]]
