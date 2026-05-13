---
tags: [intelligence]
type: index
status: canonical
date: 2026-03-25
---

# Intelligence Index

> The intelligence layer is where external knowledge lives — market observations, customer signals, research outputs, and content performance data. It feeds the strategy and growth layers with real-world input over time.

## What Lives Here

| Subfolder | What It Holds |
|---|---|
| `market/` | Competitor notes, category trends, market observations, web research outputs |
| `customers/` | Customer pain points, testimonials, feedback, usage patterns |
| `content-performance/` | Content results — reach, engagement, conversion data (feeds when advertising starts) |
| `research/` | Processed outputs from NotebookLM — briefing docs, mind maps, reports extracted to vault notes |
| `product/` | Product feature snapshots synced from FEATURES.md — feeds [[references/sops/feature-distribution-pipeline]] |

## How to Add New Intelligence

**For rich media sources (PDFs, video, audio, Google Docs):**
See [[sources/intake/intake-protocol]] — NotebookLM path.

**For text-based sources (articles, copy, strategy docs):**
See [[sources/intake/intake-protocol]] — direct vault path.

**For autonomous market research:**
Claude runs `notebooklm source add-research "query"` and saves extracted output to `intelligence/market/`.

**For content performance data:**
Use `intelligence/content-performance/_template` — log each piece of content that goes out.

## NotebookLM Registry

Track all active notebooks at [[sources/notebooklm-registry]].

## Related notes
- [[quick-reference/intelligence-at-a-glance]]
- [[sources/intake/intake-protocol]]
- [[sources/notebooklm-registry]]
- [[sources/source-map]]
- [[intelligence/product/features-snapshot]]
- [[memory/index]]
- [[brand/master-index]]
