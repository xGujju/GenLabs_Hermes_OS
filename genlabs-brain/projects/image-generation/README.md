---
tags: [project/image-generation]
status: active
date: 2026-03-27
---

# Image Generation Project

Tracks all images and videos generated through the GenLabs production pipeline. Image generation via fal.ai nano-banana-2; video conversion via fal.ai xai/grok-imagine-video. Every post is published as a 10-second video.

## What This Folder Contains

| File | Purpose |
|---|---|
| `registry.md` | Master log of every generated image — one row per file |
| `generation-log.md` | Daily session log — auto-appended by `scripts/generate_image.py` |
| `registry.base` | Obsidian Base view for this folder |

## Storage

Generated images live at:
```
outputs/images/
  social-media/YYYY-MM-DD/[category]/[POST-ID]-[RATIO]-v[N].png
  articles/YYYY-MM-DD/general/[slug]-[RATIO]-v[N].png
```

Generated videos live at:
```
outputs/videos/
  social-media/YYYY-MM-DD/[category]/[POST-ID]-[RATIO]-v[N].mp4
```

Prompts (text, git-tracked) live at:
```
outputs/prompts/
  social-media/YYYY-MM-DD/[POST-ID]-prompt.md
  articles/YYYY-MM-DD/[slug]-prompt.md
```

All files are committed to GitHub and uploaded to R2 for permanent public URLs.

## Naming Convention

`[POST-ID]-[RATIO]-v[VERSION].png`

| Ratio | Slug | Dimensions |
|---|---|---|
| 1:1 | `1x1` | 1024 × 1024 |
| 3:4 | `3x4` | 768 × 1024 |
| 9:16 | `9x16` | 576 × 1024 |
| 16:9 | `16x9` | 1024 × 576 |

Version increments automatically on every regeneration of the same post + ratio.

## Generation Setup

```bash
# Install dependencies (one time)
pip install -r scripts/requirements.txt

# API keys are in .env at vault root (gitignored)
# Both FAL_KEY and KIE_Key must be set

# Step 1: Generate image
python scripts/generate_image.py \
  --post-id B-001 \
  --prompt-file outputs/prompts/social-media/YYYY-MM-DD/B-001-prompt.md \
  --ratio 3:4

# Step 2: Convert image to 10-second video
python scripts/generate_video.py \
  --post-id B-001 \
  --image outputs/images/social-media/YYYY-MM-DD/beauty/B-001-3x4-v1.png \
  --ratio 3:4
```

## Model Config

**Image:**
- Model: fal-ai/nano-banana-2
- Thinking level: high (always)
- Resolution: 1K

**Video:**
- Model: fal.ai xai/grok-imagine-video
- Duration: 10 seconds (fixed)
- Prompt: locked — subtle ambient motion, loopable

## Full SOP

See [[references/sops/image-generation-workflow]] for the complete step-by-step production process.

## Related notes
- [[projects/500-posts/post-tracker]]
- [[projects/500-posts/README]]
- [[references/sops/image-generation-workflow]]
- [[memory/index]]
