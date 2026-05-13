---
tags: [source, intelligence]
type: registry
status: canonical
date: 2026-03-25
---

# NotebookLM Registry

> Tracks all active NotebookLM notebooks. Update after every session that creates, modifies, or generates from a notebook. This is how the vault knows what's in NotebookLM without opening the UI.

## How to Update This File

After every NotebookLM session:
1. Run `notebooklm list --json` to get current notebook IDs
2. Add any new notebooks to the table below
3. Update "Last activity" and "Artifacts generated" for existing notebooks
4. Link any new vault notes in "Linked vault notes"

---

## Active Notebooks

| Notebook name | Notebook ID | Sources | Artifacts generated | Last activity | Linked vault notes |
|---|---|---|---|---|---|
| GenLabs Brain | `9945ea21-196a-4e91-881b-9503bd7620bb` | ~70 files — full brand/, strategy/, growth/, references/, quick-reference/ vault sync. All brand-related vault files. Auto-synced via `scripts/sync_notebooklm.sh` and vault intelligence protocol Step 5b. | Briefing doc, mind map | 2026-03-28 | [[intelligence/research/2026-03-28-genlabs-brain-briefing]], [[intelligence/research/2026-03-28-genlabs-brain-mindmap]] |

---

## Artifact Types Reference

| Type | Command | Output format | Vault destination |
|---|---|---|---|
| Briefing doc | `generate report --format briefing-doc` | .md | `intelligence/research/` |
| Study guide | `generate report --format study-guide` | .md | `intelligence/research/` |
| Mind map | `generate mind-map` | .json | Extract to `intelligence/research/` |
| Audio overview | `generate audio` | .mp3 | `sources/media/` |
| Video | `generate video` | .mp4 | `sources/media/` |
| Slide deck | `generate slide-deck` | .pdf / .pptx | `sources/media/` |
| Data table | `generate data-table` | .csv | `intelligence/research/` |
| Quiz | `generate quiz` | .json | `sources/media/` |

---

## Archived Notebooks

*(Move rows here when a notebook is no longer active)*

---

## Related notes
- [[sources/intake/intake-protocol]]
- [[sources/source-map]]
- [[intelligence/research/index]]
- [[references/sops/notebooklm-to-vault]]
