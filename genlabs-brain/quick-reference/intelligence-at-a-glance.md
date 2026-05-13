---
tags: [quick-reference, intelligence]
type: quick-reference
status: canonical
date: 2026-03-25
---

# Intelligence at a Glance

> Compressed summary for fast Claude lookups. For full detail, follow related notes.

## What the Intelligence Layer Is

The fourth vault layer — below brand/, strategy/, growth/. Holds external knowledge: market signals, customer data, research extracts, and content performance. Feeds the strategy and growth layers with real-world input.

## Folder Map

| Folder | What it holds | When to read |
|---|---|---|
| `intelligence/market/` | Competitor notes, category trends, Thai market signals | Before content strategy, campaign planning, messaging work |
| `intelligence/customers/` | Pain points, testimonials, customer language | Before copy tasks, hook writing, messaging refinement |
| `intelligence/content-performance/` | What content went out and what happened | Before planning next campaign or format decision |
| `intelligence/research/` | NotebookLM briefing docs, mind map extracts, research summaries | Before deep strategy work, when source material was processed |

## How New Intelligence Enters the Vault

Two paths — see [[sources/intake/intake-protocol]] for full process:

**NotebookLM path** — for PDFs, Docs, video, audio, web research
1. Add source to NotebookLM
2. Generate artifact (briefing doc, mind map, report)
3. Download → save to `intelligence/research/`
4. Update [[sources/notebooklm-registry]]

**Direct vault path** — for text-based sources, quick observations
1. Create note in relevant `intelligence/` subfolder
2. Use [[sources/intake/_template]]

## Autonomous Market Research

Claude can run: `notebooklm source add-research "topic"` to populate `intelligence/market/` from web research without a specific source.

## NotebookLM Registry

All active notebooks tracked at [[sources/notebooklm-registry]].

## Binary Artifacts (audio, video, slides)

Go to `sources/media/` — not in intelligence/. A vault note in `intelligence/research/` references the file.

## Language Defaults

- Internal research: English (default)
- Customer-facing artifacts: Thai (`notebooklm language set th`)

## Related notes
- [[intelligence/index]]
- [[sources/intake/intake-protocol]]
- [[sources/notebooklm-registry]]
- [[references/sops/notebooklm-to-vault]]
- [[quick-reference/brand-at-a-glance]]
- [[quick-reference/audience-at-a-glance]]
- [[quick-reference/growth-at-a-glance]]
