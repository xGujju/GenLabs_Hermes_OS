---
tags: [intelligence, intelligence/market]
type: index
status: active
date: 2026-03-25
---

# Market Intelligence

> Competitor observations, category trends, Thai market signals, and web research outputs. Feed this folder to sharpen strategy and messaging over time.

## What Goes Here

- Competitor content observations (what's working in the market)
- Category trends (beauty, supplements, F&B, fashion, home, consumer tech in Thailand)
- Platform algorithm shifts relevant to GenLabs channels
- Web research extracts from NotebookLM `add-research` sessions
- Thai e-commerce and social commerce signals
- Relevant industry reports or summaries

## How to Add a Market Note

1. Use [[sources/intake/intake-protocol]] to process the source
2. Create a new note in this folder using [[sources/intake/_template]]
3. Tag: `intelligence/market`
4. Add wikilink back to this index

## Trigger for Autonomous Research

Claude can populate this folder automatically:
```
notebooklm source add-research "Thai SME social media advertising trends 2025"
```
Extracted output saves to `intelligence/research/` then moves or links here.

## Notes in This Folder

- [[intelligence/market/thai-seo-landscape]] — Thai AI image generation keyword landscape, competitive signals, content opportunity map (2026-03-29, Ubersuggest)
- [[intelligence/market/background-removal-seo]] — Thai background removal keyword landscape, 600K+ monthly searches, competitive signals, easy-win keywords (SD<30), blog pillar mapping, CPC ad targeting, 10 SEO page changes (2026-04-06, Ubersuggest)
- [[intelligence/market/free-tools-seo]] — 6 free tool opportunities (บีบอัดรูปภาพ SD 2 easiest rank + 5 more), funnel model, upsell architecture, cross-promotion strategy (2026-04-06, Ubersuggest)

## Team Briefings

Processed intelligence formatted for team consumption. Created when raw market data has clear team-specific implications. Each briefing translates data into actionable instructions for a specific function.

- [[intelligence/market/briefings/marketing-background-removal]] — marketing team briefing: blog priorities, SEO page changes, social hook language (2026-04-06)
- [[intelligence/market/briefings/sales-background-removal]] — sales team briefing: ad targeting stack, price framing by segment, copy direction (2026-04-06)
- [[intelligence/market/briefings/marketing-free-tools]] — marketing team briefing: 13 blog topics, social angles, positioning framework for free tool users (2026-04-06)
- [[intelligence/market/briefings/sales-free-tools]] — sales team briefing: free tool user profile, upsell ladder, 3 DM scripts, objection handling (2026-04-06)

## Related notes
- [[intelligence/index]]
- [[intelligence/research/index]]
- [[sources/notebooklm-registry]]
- [[sources/intake/intake-protocol]]
- [[strategy/audiences/audiences-index]]
- [[growth/marketing/marketing-overview]]
