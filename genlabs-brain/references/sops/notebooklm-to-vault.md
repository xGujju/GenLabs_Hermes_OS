---
tags: [sop, reference]
type: sop
status: canonical
date: 2026-03-25
---

# SOP: NotebookLM → Vault

> Step-by-step process for taking a source through NotebookLM and landing the extracted knowledge as a vault note. Run this every time a meaningful source is processed.

## Prerequisites

- NotebookLM CLI installed: `pip install notebooklm-py`
- Authenticated: `notebooklm login` (once per environment)
- Verify: `notebooklm status` — should show your Google account

---

## Full Process

### Step 1 — Create or select a notebook

```bash
notebooklm create "Topic — YYYY-MM-DD"
# or
notebooklm use <notebook_id>
```

### Step 2 — Add source(s)

```bash
notebooklm source add ./document.pdf
notebooklm source add "https://article-url.com"
notebooklm source add "https://youtube.com/watch?v=..."
notebooklm source add-research "topic query"          # for web research
```

### Step 3 — Wait for processing

```bash
notebooklm source list --json
# All sources must show status: READY before generating
```

### Step 4 — Generate artifact

Choose based on use case:

| Need | Command |
|---|---|
| Structured summary | `notebooklm generate report --format briefing-doc` |
| Visual structure | `notebooklm generate mind-map` |
| Thai audio overview | `notebooklm generate audio --language th` |
| Presentation | `notebooklm generate slide-deck` |

Check status: `notebooklm artifact list`

### Step 5 — Download

```bash
notebooklm download report ./intelligence/research/YYYY-MM-DD-topic.md
notebooklm download mind-map ./intelligence/research/YYYY-MM-DD-topic-mindmap.json
notebooklm download audio ./sources/media/YYYY-MM-DD-topic.mp3
notebooklm download slide-deck ./sources/media/YYYY-MM-DD-topic.pdf
```

### Step 6 — Create vault note

For markdown outputs (reports, mind map extracts):
1. Open the downloaded file
2. Add YAML frontmatter using [[sources/intake/_template]]
3. Add wikilinks to related vault notes
4. Save to `intelligence/research/YYYY-MM-DD-topic.md`

For binary outputs (audio, video, slides):
1. File stays in `sources/media/`
2. Create a short vault note in `intelligence/research/` that references the file

### Step 7 — Update the registry

Open [[sources/notebooklm-registry]] and:
- Add the notebook if new (name, ID)
- Log the source added
- Log the artifact generated
- Link the new vault note

### Step 8 — Add wikilinks

From the new research note, add wikilinks to:
- Relevant strategy notes (`brand/`, `strategy/`, `growth/`)
- Relevant intelligence index (`intelligence/market/`, `intelligence/customers/`)
- Any quick-reference notes that should reflect this new knowledge

---

## Language Setting Reminder

```bash
notebooklm language set th    # Thai output
notebooklm language set en    # English output (default)
notebooklm language get       # Check current setting
```

Language is **global** — reset it between sessions if needed.

---

## Related notes
- [[sources/intake/intake-protocol]]
- [[sources/notebooklm-registry]]
- [[intelligence/research/index]]
- [[sources/intake/_template]]
