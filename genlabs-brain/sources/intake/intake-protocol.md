---
tags: [source/intake, sop]
type: sop
status: canonical
date: 2026-03-25
---

# Source Intake Protocol

> How new information enters the GenLabs Brain. Every new source — PDF, Doc, URL, video, audio — follows one of two paths depending on type.

## Authentication Prerequisite

Before using the NotebookLM path, run once:
```
notebooklm login
```
This opens Google OAuth in the browser. Required once per session environment. Verify with `notebooklm status`.

---

## Two Intake Paths

### Path A — NotebookLM (Rich Media)

**Use for:** PDFs, Google Docs, YouTube videos, audio files, web pages with significant depth

**Steps:**
1. Create or select a notebook: `notebooklm create "Topic Name"` or `notebooklm use <notebook_id>`
2. Add the source: `notebooklm source add ./file.pdf` or `notebooklm source add "https://..."`
3. Wait for processing: `notebooklm source list --json` (status must be READY)
4. Extract value — choose output type:
   - Summary: `notebooklm ask "Summarize the key points relevant to GenLabs"`
   - Briefing doc: `notebooklm generate report --format briefing-doc`
   - Mind map: `notebooklm generate mind-map`
5. Download markdown output: `notebooklm download report ./output.md`
6. Save to vault: place in `intelligence/research/` as a new note using [[sources/intake/_template]]
7. Update [[sources/notebooklm-registry]] — log notebook ID, source added, artifact generated
8. Add wikilinks from the new note to relevant strategy or intelligence notes

---

### Path B — Direct Vault (Text-Based Sources)

**Use for:** Short articles, copy references, strategy docs, example content, research notes written directly

**Steps:**
1. Create a new note in the relevant folder using [[sources/intake/_template]]
2. Paste or write the content
3. Add frontmatter, tags, and wikilinks
4. Link back to `[[sources/source-map]]` if it's a significant source document

---

## Autonomous Market Research

To populate `intelligence/market/` without a specific source:
```
notebooklm source add-research "Thai SME social media advertising 2025"
notebooklm source add-research "query" --mode deep --no-wait   # for deeper research
```
Then generate a briefing doc and save to `intelligence/research/`.

---

## Language Settings for NotebookLM

| Use case | Language setting |
|---|---|
| Customer-facing artifacts (podcasts, slides for Sway to share) | Thai: `notebooklm language set th` |
| Internal research and analysis | English: `notebooklm language set en` (default) |
| Per-command override | `notebooklm generate audio --language th` |

---

## Download Landing Zones

| Artifact type | Where it goes |
|---|---|
| Reports / briefing docs (.md) | `intelligence/research/` as vault note |
| Mind maps (.json) | `intelligence/research/` — extract key points to note |
| Audio overviews (.mp3) | `sources/media/` |
| Videos (.mp4) | `sources/media/` |
| Slide decks (.pdf / .pptx) | `sources/media/` |
| Data tables (.csv) | `intelligence/research/` |

---

## After Every Intake Session

- Update [[sources/notebooklm-registry]] with any new notebooks or artifacts
- Add wikilinks from new notes to relevant vault notes
- If the source reveals new customer language or market signal, copy key phrases to [[intelligence/customers/index]] or [[intelligence/market/index]]

## Related notes
- [[sources/notebooklm-registry]]
- [[sources/intake/_template]]
- [[references/sops/notebooklm-to-vault]]
- [[intelligence/index]]
- [[intelligence/research/index]]
- [[sources/source-map]]
