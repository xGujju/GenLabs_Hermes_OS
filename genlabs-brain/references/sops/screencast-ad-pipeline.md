---
tags: [sop, video, screencast, pipeline]
last-updated: 2026-03-31
version: 1.0
---

# Screencast Ad Pipeline SOP

Complete reference for the GenLabs screencast ad production pipeline. Use this when troubleshooting, setting up new environments, or understanding pipeline architecture.

## Overview

The screencast ad pipeline converts a 9:16 GenLabs app screen recording into a fully-branded Thai social video with AI-generated voiceover, captions, and overlays. It produces a single .mp4 file optimized for TikTok, Instagram Reels, and YouTube Shorts.

**When to use:**
- Product demos (feature walkthroughs, speed benefits)
- How-to content (app navigation, upload process)
- Case study walkthroughs
- Testimonial recordings (screen-capture style)
- Speed-focused selling points (generation speed, output volume)

**Output formats:**
- 9:16 MP4 video (1080x1920px or 720x1280px)
- Ready for TikTok, IG Reels, YouTube Shorts (9:16 native)
- R2 URL delivery via Cloudflare
- Published via Blotato MCP to 3 platforms simultaneously

---

## Environment Setup

### .env Configuration

Add these keys to your `.env` file:

```env
# AI & Analysis
GEMINI_API_KEY=your_gemini_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key
ELEVENLABS_API_KEY=your_elevenlabs_api_key

# Image Generation (for future logo rendering)
FAL_KEY=your_fal_key

# Cloudflare R2 Storage
CloudFlare_Account_ID=your_account_id
CloudFlare_Auth_Token=your_auth_token
CloudFlare_R2_Bucket=your_bucket_name
CloudFlare_R2_Subdomain=your_subdomain

# Airtable
Airtable_Token=your_airtable_token
Airtable_Base_ID=appyBRn0yYB5UufOu
Airtable_Posts_Table=tblJmoiokkAtTwSOW
```

### Dependencies

**Node.js (Remotion):**
```bash
cd remotion
npm install
npm run build  # one-time TypeScript build
```

**Python packages:**
```bash
pip install -r scripts/requirements.txt
```

Includes: anthropic, google-generativeai, elevenlabs, boto3, requests, ffmpeg-python, airtable-python-wrapper

### System Dependencies

- **ffmpeg** (for loudnorm, format conversion): `brew install ffmpeg` (macOS) or `apt-get install ffmpeg` (Linux)
- **ffprobe** (included with ffmpeg, used for duration detection)
- **Node.js 18+** (for Remotion)

---

## Quick Start

Single command to run the full pipeline:

```bash
python scripts/generate_screencast_ad.py --input "/path/to/recording.mp4" --post-id "SC-001" --airtable
```

Output: `outputs/screencast-ads/SC-001/final-9x16.mp4`

The command chains all 5 stages automatically. Progress logs print to stdout. On success, the video URL is written to Airtable.

---

## Stage-by-Stage Reference

### Stage 1: Gemini Analysis (`analyze_recording.py`)

**Purpose:** Extract scene structure, hook potential, and CTA opportunities from the screen recording.

**Input:**
- Video file path
- Video duration (auto-detected via ffprobe)

**Process:**
1. Upload the full video file to the Google AI File API
2. Send the uploaded file reference to `gemini-2.5-pro` for native video understanding
3. Gemini watches the recording natively — no keyframe extraction or JPEG conversion is performed
4. Gemini returns structured JSON with product details, timestamps, key moments, and a suggested hook

No keyframe extraction is performed. Gemini processes the full video directly.

**Output:** `analysis.json`
```json
{
  "product_type": "product/service campaign visual engine",
  "duration_sec": 45,
  "key_moments": [
    { "event": "upload_start", "timestamp_sec": 2 },
    { "event": "reveal_start", "timestamp_sec": 28 }
  ],
  "suggested_hook": "ลง product photo หรือโปรบริการเดียว ได้ภาพหลายแบบ",
  "overall_narrative": "... 100–150 word summary"
}
```

**Common issues:**
- Gemini timeout (video too large): Use a shorter clip or compress to under 100MB before uploading
- No analysis returned: Check GEMINI_API_KEY, check video format is mp4/mov
- File API upload fails: Check network, retry — the File API upload is separate from the Gemini call

**Fix:**
```bash
python scripts/analyze_recording.py --input recording.mp4  # re-run after checking API key
```

---

### Stage 2: Script + Voiceover (`generate_voiceover.py`)

**Purpose:** Generate native Thai voiceover script and audio using Claude + ElevenLabs.

**Process:**

1. **Script generation (Claude):**
   - Input: Gemini analysis, POST-ID, recording duration
   - Claude writes 45–60 second Thai script:
     - Hook: immediate attention-grab (0–2 sec)
     - Body: 3–4 benefit points (2–50 sec)
     - CTA: final call-to-action (50–60 sec)
   - Script must match GenLabs brand voice: Thai-first, speed-focused, outcome-led
   - Script saved as markdown with timing annotations

2. **Voiceover generation (ElevenLabs):**
   - Send script to ElevenLabs TTS API
   - Voice: **Aria** (multilingual, natural Thai)
   - Speed: 1.0 (standard, adjustable per sentence)
   - Output: MP3 audio file + word-level timestamps

**Output:** 
- `script.md` — Thai script with timing
- `voiceover.mp3` — Final audio (44.1kHz, stereo)
- `word_timestamps.json` — Frame-by-frame word positions (for caption sync)

```json
{
  "words": [
    { "word": "อัปโหลด", "start": 0.5, "end": 1.2 },
    { "word": "รูป", "start": 1.2, "end": 1.5 }
  ],
  "total_duration": 48.3
}
```

**Voice options (ElevenLabs):**
- Aria (default, recommended for Thai) — natural, clear, professional
- Oliva — slightly younger tone
- Ell — male voice option

**Common issues:**
- Thai pronunciation errors: Try different voice or add SSML emphasis tags
- Audio too quiet: ElevenLabs volume normalized to 1.0, FFmpeg loudnorm fixes this
- Timestamps incorrect: If ffprobe not found, script falls back to word_count estimation (less accurate)

**Fix:**
```bash
python scripts/generate_voiceover.py --post-id SC-001 --voice oliva  # try different voice
# Or use ffprobe for accurate timing:
which ffprobe  # verify ffmpeg is installed
```

---

### Stage 3: Remotion Render

**Purpose:** Composite screen recording + captions + CTA overlay + logo space into final 9:16 video.

**Composition layers (z-order, bottom to top):**
1. Original screen recording (background, 9:16 fill)
2. Thai captions (centered, synced word-by-word, semi-transparent bg)
3. CTA purple strip (bottom 3 seconds only, height ~120px, contains "ลองเลย" button outline)
4. Logo placeholder (top-center, reserved space 200x120px, no logo rendered — logo-added-in-post)

**Props.json structure:**
```json
{
  "recording_path": "outputs/screencast-ads/SC-001/screen.mp4",
  "voiceover_path": "outputs/screencast-ads/SC-001/voiceover.mp3",
  "word_timestamps": [...],
  "fps": 30,
  "duration": 48.3,
  "width": 1080,
  "height": 1920,
  "cta_text": "ลองเลย",
  "cta_color": "#6C2FA1",
  "caption_style": {
    "font_size": 28,
    "font_color": "#ffffff",
    "bg_color": "rgba(0,0,0,0.4)",
    "font_family": "Noto Sans Thai"
  }
}
```

**Remotion command:**
```bash
cd remotion
npx remotion render screencast-composition --props "/path/to/props.json" --output "final-9x16.mp4"
```

**Render time:** 2–5 minutes (depends on system, duration, effects)

**Output:** `final-9x16.mp4` (1080x1920, H.264, 30fps, 44.1kHz audio)

**Common issues:**
- TypeScript errors: Run `npm run build` first
- Remotion version mismatch: `npm install` in remotion/ directory
- Missing Noto Sans Thai font: Font is loaded from Google Fonts API (no local install needed)
- Render fails midway: Check disk space, check props.json is valid JSON

**Fix:**
```bash
cd remotion && npm run build  # clear TypeScript errors
npx remotion render screencast-composition --props props.json --concurrency 1  # reduce parallelization
```

---

### Stage 4: FFmpeg Loudnorm

**Purpose:** Normalize audio levels so voiceover is consistent with platform standards.

**Process:**
- Input: `final-9x16.mp4` (from Remotion)
- Measure loudness: ffmpeg analyzes for integrated loudness
- Normalize to: -16 LUFS (TikTok/IG standard), -23 LUFS (YouTube standard)
- Apply: audio filter to boost/reduce voiceover level

**FFmpeg command:**
```bash
ffmpeg -i final-9x16.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11" -c:v copy -c:a aac -b:a 128k final-loudnorm.mp4
```

(All stages use -16 LUFS for consistency across platforms)

**Output:** `final-loudnorm.mp4` (ready for R2 upload)

**Common issues:**
- ffmpeg not found: Install ffmpeg, or run via full path (e.g., `/usr/bin/ffmpeg`)
- Audio still too quiet: Check ElevenLabs voice level, or adjust loudnorm target to -13 LUFS
- Audio distorts after loudnorm: Lower target to -18 LUFS instead

---

### Stage 5: R2 Upload + Airtable Sync

**Process:**
1. Upload `final-loudnorm.mp4` to Cloudflare R2
2. Generate public R2 URL: `https://r2.genlabs.in.th/screencast-ads/[POST-ID]/final-9x16.mp4`
3. Update Airtable post record:
   - Field: Video URL
   - Value: R2 URL
   - Status: image-review (pending visual QA)

**Airtable fields updated:**
- `Video URL` (fldXXX): R2 URL
- `Status` (fldXXX): image-review
- `QA Notes` (fldXXX): "Screencast ad rendered, pending brand-guardian + thai-language-qa"

**Common issues:**
- R2 upload fails: Check CloudFlare credentials, check bucket exists
- URL 404 after upload: Check Cloudflare R2 subdomain is correct, check file uploaded completely
- Airtable update fails: Check API token, check base/table IDs

---

## Mandatory QA Gates

All screencast ads must pass 3 QA gates before Blotato publish:

1. **Creative-director visual check:**
   - Watch final video top-to-bottom (1–2 min)
   - Confirm: screen recording visible, voiceover sync, captions timed, CTA visible at end, logo space reserved
   - Confirm: no glitches, no audio dropouts, motion feels natural

2. **Brand-guardian positioning review:**
   - Check: GenLabs brand message, purple CTA color (#6C2FA1), value prop clarity
   - Check: Thai language is natural (not translated), tone matches GenLabs voice
   - Confirm: video makes viewer think "I want GenLabs for my business", not "I want this product they're showing"

3. **Thai-language-qa caption fluency:**
   - Check: captions match voiceover word-for-word, no missing words
   - Check: caption sync is accurate (no lag, no early disappear)
   - Check: Thai spelling, grammar, tone are native (no robotic Thai)

**Process:**
- Run all 3 gates in parallel after Remotion render completes
- If any gate rejects: note specific issues, go back to Stage 2 or Stage 3 for fix
- Update `QA Notes` field in Airtable with rejection reason
- After fixes: re-run only the affected stage (use --skip-analysis, --skip-voiceover flags for iteration)
- Re-run QA gates before proceeding to publish

---

## Voice Options (ElevenLabs)

All voices support Thai with natural pronunciation:

| Voice | Gender | Tone | Thai Quality | Notes |
|-------|--------|------|--------------|-------|
| Aria | Female | Professional, clear | Excellent | Default, recommended |
| Oliva | Female | Younger, energetic | Excellent | Good for Gen Z audience |
| Ell | Male | Neutral, balanced | Good | Good for educational content |

Set via `--voice` flag:
```bash
python scripts/generate_screencast_ad.py --post-id SC-001 --voice oliva
```

---

## Troubleshooting

### Gemini Timeout

**Problem:** Timeout waiting for Gemini analysis.

**Causes:**
- Video file too large (>100MB) — File API upload or Gemini processing takes too long
- Network issues during File API upload
- GEMINI_API_KEY not set or invalid

**Solutions:**
```bash
# Option 1: Compress video before running pipeline
ffmpeg -i recording.mp4 -vf scale=720:1280 -crf 28 recording-compressed.mp4
python scripts/generate_screencast_ad.py --input recording-compressed.mp4 --post-id SC-001

# Option 2: Use a shorter clip (trim to key 30–45 seconds)
ffmpeg -i recording.mp4 -t 45 -c copy recording-trimmed.mp4

# Option 3: Check API key
echo $GEMINI_API_KEY  # verify it's set
```

### ElevenLabs Thai Quality Poor

**Problem:** Voiceover has odd pronunciations or robotic Thai.

**Cause:** Voice model trained primarily on English, Thai is secondary.

**Solutions:**
```bash
# Option 1: Try different voice
python scripts/generate_screencast_ad.py --post-id SC-001 --voice oliva

# Option 2: Add SSML emphasis in script
# In script.md, wrap difficult words: <emphasis level="strong">คำยาก</emphasis>
# Re-run voiceover generation

# Option 3: Manual fix
# Download voiceover.mp3, edit with Audacity, re-upload as voiceover.mp3
# Use --skip-voiceover flag to bypass generation
```

### Remotion Render Fails

**Problem:** `npx remotion render` errors or hangs.

**Causes:**
- Missing dependencies: Run `npm install` in remotion/
- TypeScript errors: Run `npm run build` first
- Props.json invalid: Validate JSON syntax
- Disk full: Check available space

**Solutions:**
```bash
# Step 1: Setup
cd remotion
npm install
npm run build

# Step 2: Validate props.json
python -m json.tool outputs/screencast-ads/SC-001/props.json > /dev/null

# Step 3: Retry with reduced concurrency
npx remotion render screencast-composition --props props.json --output final-9x16.mp4 --concurrency 1

# Step 4: Check disk space
df -h
```

### FFmpeg Loudnorm Not Working

**Problem:** Audio still too quiet after loudnorm step.

**Cause:** ElevenLabs output level too low, or loudnorm target wrong for use case.

**Solutions:**
```bash
# Option 1: Increase loudnorm target
ffmpeg -i final-9x16.mp4 -af "loudnorm=I=-13:TP=-1.5:LRA=11" -c:v copy -c:a aac -b:a 128k final-loudnorm.mp4

# Option 2: Check audio levels before loudnorm
ffmpeg -i final-9x16.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | grep -A5 loudnorm

# Option 3: Use different ElevenLabs voice (Aria is quietest, Ell is louder)
python scripts/generate_screencast_ad.py --post-id SC-001 --voice ell
```

### R2 Upload 403 Forbidden

**Problem:** Cloudflare R2 upload fails with 403 error.

**Cause:** CloudFlare credentials invalid or expired.

**Solutions:**
```bash
# Verify credentials in .env
echo $CloudFlare_Account_ID
echo $CloudFlare_Auth_Token

# Test R2 connectivity
aws s3 ls s3://[bucket-name] --endpoint-url https://[account-id].r2.cloudflarestorage.com

# If test fails: regenerate R2 API token in Cloudflare dashboard, update .env
```

### Video URL 404 After Upload

**Problem:** R2 URL resolves to 404 even though upload succeeded.

**Cause:** 
- Cloudflare subdomain not configured
- File not publicly readable

**Solutions:**
```bash
# Check file exists in R2
aws s3 ls s3://[bucket]/screencast-ads/SC-001/ --endpoint-url https://[account-id].r2.cloudflarestorage.com

# Verify public URL construction
# Expected: https://r2.genlabs.in.th/screencast-ads/SC-001/final-9x16.mp4
# Check that r2.genlabs.in.th CNAME points to R2 subdomain

# Test with curl
curl -I https://r2.genlabs.in.th/screencast-ads/SC-001/final-9x16.mp4  # should return 200, not 404
```

---

## File Naming Convention

Posts use sequential IDs:
- Format: `SC-001`, `SC-002`, `SC-003`, etc.
- First segment: `SC` (screencast)
- Second segment: zero-padded 3-digit number

Airtable POST-ID field must match: `SC-001`

Output folder always: `outputs/screencast-ads/SC-001/`

---

## Integration with GenLabs Vault

**MCP Tools used:**
- `blotato_create_post` — publish to TikTok, IG, YouTube (3 calls)
- Airtable update — sync video URL, status, QA notes

**Vault files involved:**
- `references/posting-times.md` — optimal scheduling slots
- `brand/voice-and-tone.md` — script tone rules
- `strategy/messaging/core-one-liners.md` — CTA copy options

**QA skills used:**
- `creative-director` — visual execution review
- `brand-guardian` — brand compliance
- `thai-language-qa` — Thai fluency

All QA gates are mandatory before publishing. Do not skip.

---

## Related notes

- `[[references/workflows/workflow-library]]` — screencast-ad-publisher entry
- `.claude/workflows/screencast-ad-publisher.md` — workflow trigger file
- `[[references/sops/blotato-publishing-sop]]` — Blotato MCP details
- `[[references/sops/image-generation-workflow]]` — similar QA gate pattern for images
