---
tags: [spec, carousel, airtable]
date: 2026-04-02
status: approved
---

# Carousel Airtable Slide Fields — Design Spec

## Context

Carousels currently store all slide R2 URLs as newline-separated text in a single `Slide URLs` field (`fldMHlDqQg72tK2Tq`). This means only Slide 1 is visible as an image thumbnail in Airtable (via the `Image Preview` gallery field). Slides 2–N are invisible during review — you have to copy-paste URLs to see them.

The fix: add 6 dedicated URL fields (`Slide 1 URL` through `Slide 6 URL`) so every slide renders as a visual thumbnail directly in Airtable. Max slide count is also hard-capped at 6 across all skills and workflows.

---

## 1. Airtable Schema Changes

**Table:** Posts (`tblJmoiokkAtTwSOW`) in base `appyBRn0yYB5UufOu`

Add 6 new URL fields via Airtable MCP (`mcp__airtable__create_field`):

| Field Name | Type | Purpose |
|---|---|---|
| `Slide 1 URL` | URL | Banner/hook slide — always populated for carousels |
| `Slide 2 URL` | URL | Supporting point 2 |
| `Slide 3 URL` | URL | Supporting point 3 |
| `Slide 4 URL` | URL | Supporting point 4 (optional) |
| `Slide 5 URL` | URL | Supporting point 5 (optional) |
| `Slide 6 URL` | URL | CTA close slide (optional) |

**Deprecation:** The existing `Slide URLs` text field (`fldMHlDqQg72tK2Tq`) is kept but no longer written to by new runs. Existing records with data in it are unaffected.

**Note:** `Slide 1 URL` and `Image Preview` (`fldQNb6Fd264KXutx`) receive the same R2 URL — `Image Preview` remains the gallery cover field and is unchanged.

---

## 2. `generate_image.py` Changes

**File:** `scripts/generate_image.py`

When `--slide N` is passed, after a successful generation the script writes the R2 URL to the corresponding `Slide N URL` Airtable field immediately (not batched).

Field ID mapping (to be filled in after Airtable fields are created):

```python
SLIDE_FIELD_IDS = {
    1: "fld...",  # Slide 1 URL
    2: "fld...",  # Slide 2 URL
    3: "fld...",  # Slide 3 URL
    4: "fld...",  # Slide 4 URL
    5: "fld...",  # Slide 5 URL
    6: "fld...",  # Slide 6 URL
}
```

**Behavior per slide number:**
- `--slide 1` → writes to `Slide 1 URL` field + `Image Preview` field (Image Preview behavior unchanged)
- `--slide 2` through `--slide 6` → writes to corresponding `Slide N URL` field only
- No `--slide` flag → non-carousel post, no change to existing behavior

**Removed:** The old batch-write to `fldMHlDqQg72tK2Tq` (Slide URLs text field) is removed from the script's carousel path.

**Max slide guard:** If `--slide N` is passed with N > 6, the script exits with an error: `"Max 6 slides per carousel. Got --slide {N}."`.

---

## 3. carousel-publisher Workflow Changes

**File:** `.claude/workflows/carousel-publisher.md`

### Pre-flight checklist update
- Change `min 3, max 6` rule to explicitly state `HARD MAX: 6 slides`

### Step 5 update
Each `generate_image.py --slide N` call writes directly to its `Slide N URL` field — no manual URL collection needed.

### Step 6 update
Replace:
> "Collect all SLIDE N URL lines printed by each generate_image.py run. Write all slide URLs to Airtable in ONE MCP call: Field fldMHlDqQg72tK2Tq (Slide URLs)..."

With:
> "Confirm Slide 1 URL through Slide N URL fields are populated in Airtable (each generate_image.py call writes its own field automatically). Set Status → image-review only after all N slide fields are populated."

### Step 12 + 13 update
Build `mediaUrls` array for Blotato by reading `Slide 1 URL` through `Slide N URL` fields in order (skip empty fields). Example:
```
mediaUrls: [slide1_url, slide2_url, slide3_url, ...]
```

---

## 4. Max-6 Rule Propagation

The following files get the max-6 rule added or made explicit:

| File | Change |
|---|---|
| `carousel-publisher.md` | Pre-flight: "HARD MAX: 6 slides" |
| `CLAUDE.md` Mandatory QA Gates carousel section | Add: "Max 6 slides per carousel — generate_image.py will error if --slide N > 6" |
| `.claude/skills/format-architect/SKILL.md` | Add max-6 constraint to carousel layout rules |
| `.claude/skills/video-script-writer/SKILL.md` | Add note: carousel scripts max 6 frames |

---

## 5. Verification

1. **Create fields:** Run `mcp__airtable__create_field` 6 times → confirm 6 new fields appear in Airtable Posts table
2. **Test generation:** Run `generate_image.py --slide 1` on a test post → confirm `Slide 1 URL` + `Image Preview` both populated in Airtable
3. **Test slides 2–6:** Run `--slide 2` through `--slide 6` → confirm each field populated independently
4. **Test guard:** Run `--slide 7` → confirm script exits with error
5. **Visual review:** Open Airtable Posts table in gallery view → confirm all 6 slide thumbnails render as images
6. **Blotato test (next session):** After Airtable fields confirmed working, test `blotato_create_post` with `mediaUrls` array built from the 6 fields
