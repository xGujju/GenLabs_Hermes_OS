---
tags: [reference]
type: index
date: 2026-04-06
---

# Raw Knowledge

> Permanent vault folder for storing every piece of external data Sway brings in — unprocessed, verbatim, exactly as received. No interpretation. No summarization. The raw source always lives here so it can be retrieved, re-analyzed, or re-processed in future sessions.

## Why This Folder Exists

When research, keyword data, customer feedback, or market reports enter the vault, they are processed into intelligence notes in `intelligence/`. Those notes involve curation, prioritization, and interpretation — which means information is inevitably compressed or omitted. This folder preserves the original.

If a future session needs to re-analyze data with a different lens, this is where to look. Nothing here gets edited after it is written.

## Conventions

### Subfolder Structure

| Subfolder | What goes here |
|---|---|
| `seo/` | Keyword research reports, Ubersuggest exports, SERP analysis |
| `market-research/` | Industry reports, survey results, third-party research |
| `competitor/` | Competitor content, pricing pages, ads, landing pages saved verbatim |
| `customer-feedback/` | Direct customer messages, reviews, support transcripts |
| `ad-data/` | Ad performance exports, campaign reports, platform analytics |
| `platform-data/` | Social platform data, algorithm updates, API responses |

### Filename Format

```
[topic]-[YYYY-MM-DD].md
```

Examples:
- `background-removal-keyword-research-2026-04-06.md`
- `competitor-remove-bg-pricing-2026-04-15.md`
- `customer-feedback-shopee-sellers-2026-05-01.md`

### Required Frontmatter

```yaml
---
tags: [raw-knowledge, <source-type>]
type: raw-input
source: <where it came from — ubersuggest, google ads, customer DM, etc.>
received: YYYY-MM-DD
topic: <slug describing the content>
processed-into:
  - <path to derived intelligence note>
  - <path to briefing file>
  - <etc.>
---
```

The `processed-into:` field is the link between raw data and the intelligence notes derived from it. Always fill it in when processing occurs.

## Raw Files Index

| File | Source | Received | Processed Into |
|---|---|---|---|
| [seo/background-removal-keyword-research-2026-04-06.md](seo/background-removal-keyword-research-2026-04-06.md) | Ubersuggest | 2026-04-06 | background-removal-seo, keyword-bank, marketing briefing, sales briefing |

## Related Notes

- [[intelligence/market/index]]
- [[sources/intake/intake-protocol]]
