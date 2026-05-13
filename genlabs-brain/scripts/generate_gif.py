#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
"""
GenLabs Short Clip Generator — fal.ai nano-banana-2 + Kling 3.0

Lightweight version of generate_commercial.py for short lifestyle clips
(2–4 frames, 1–3 clips). Designed for CapCut text overlay format.

Reads Claude-generated briefs (brief.json, brief-phase1.json, brief-phase2.json)
and runs the full pipeline:
  Phase 1.5 — Character portrait generation (optional, if character_roster is set)
  Phase 2   — N sequential image generations via fal-ai/nano-banana-2 (2–4 frames)
  Phase 3   — N-1 parallel Kling clips via fal-ai/kling-video/v3/standard/image-to-video
  Phase 4   — R2 uploads + Airtable Commercials table write

Usage:
  python scripts/generate_gif.py --brief outputs/gifs/2026-04-06/GIF-20260406-001/brief.json

The brief folder must already contain:
  brief.json        — metadata, character roster, style anchor
  brief-phase1.json — 2–4 image prompts
  brief-phase2.json — animation_prompt (voiceover/music optional for this format)

Auth:
  FAL_KEY, CloudFlare_Access_ID, CloudFlare_Secret_Key, CloudFlare_EndPoint_URL,
  CloudFlare_Public_URL, Airtable_Token — all loaded from .env at vault root.
"""

import argparse
import json
import os
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

# Load .env from vault root (one level up from scripts/) — never committed to GitHub
_env_path = Path(__file__).parent.parent / ".env"
if _env_path.exists():
    for _line in _env_path.read_text().splitlines():
        _line = _line.strip()
        if _line and not _line.startswith("#") and "=" in _line:
            _k, _v = _line.split("=", 1)
            os.environ.setdefault(_k.strip(), _v.strip())

try:
    import fal_client
except ImportError:
    print("Error: fal-client not installed. Run: pip install -r scripts/requirements.txt")
    sys.exit(1)

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

IMAGE_WIDTH = 576
IMAGE_HEIGHT = 1024
ORIENTATION_PREFIX = (
    "PORTRAIT FRAME 9:16 — vertical orientation, tall and narrow. "
    "All composition elements must fill a tall vertical frame top to bottom. "
)

MAX_FRAMES = 4
MIN_FRAMES = 2

AIRTABLE_BASE_ID = "appyBRn0yYB5UufOu"
AIRTABLE_COMMERCIALS_TABLE = "tbleelpR88V6m1C1p"

VAULT_ROOT = Path(__file__).parent.parent


# ---------------------------------------------------------------------------
# R2 Upload
# ---------------------------------------------------------------------------

def upload_to_r2(local_path: Path, r2_key: str, content_type: str = "image/png") -> str | None:
    """Upload file to Cloudflare R2. Returns public URL or None on failure."""
    r2_access_key = os.environ.get("CloudFlare_Access_ID")
    r2_secret_key = os.environ.get("CloudFlare_Secret_Key")
    r2_endpoint = os.environ.get("CloudFlare_EndPoint_URL")
    r2_public_base = os.environ.get("CloudFlare_Public_URL", "").rstrip("/")
    r2_bucket = "genlabs"

    if not (r2_access_key and r2_secret_key and r2_endpoint):
        print("R2 credentials not found in .env — skipping upload")
        return None

    try:
        import boto3
        s3 = boto3.client(
            "s3",
            endpoint_url=r2_endpoint,
            aws_access_key_id=r2_access_key,
            aws_secret_access_key=r2_secret_key,
            region_name="auto",
        )
        s3.upload_file(
            str(local_path), r2_bucket, r2_key,
            ExtraArgs={"ContentType": content_type},
        )
        return f"{r2_public_base}/{r2_key}"
    except ImportError:
        print("Warning: boto3 not installed — skipping R2 upload (pip install boto3)")
        return None
    except Exception as e:
        print(f"Warning: R2 upload failed — {e}")
        return None


# ---------------------------------------------------------------------------
# Phase 1.5: Character Portrait Generation
# ---------------------------------------------------------------------------

def generate_portrait(
    char: dict,
    style_anchor: str,
    gif_id: str,
    portraits_dir: Path,
) -> tuple[str, Path | None, str | None]:
    """
    Generate a full-body portrait reference image for a character.
    Uses portrait_prompt from brief.json if present, otherwise builds from description fields.
    Returns: (char_name, local_path, r2_url)
    """
    char_name = char.get("name", "Unknown")
    char_slug = char_name.lower().replace(" ", "-")
    filename = f"{char_slug}-portrait.png"
    local_path = portraits_dir / filename
    r2_key = f"gifs/{gif_id}/characters/{filename}"

    portrait_prompt = char.get("portrait_prompt")
    if not portrait_prompt:
        age_build = char.get("age_build", "")
        face_hair = char.get("face_hair", "")
        clothing = char.get("clothing", "")
        distinctive = char.get("distinctive", "")
        portrait_prompt = (
            f"{style_anchor}. Full-body character portrait, 9:16 vertical framing, "
            f"clean neutral dark studio background, soft even frontal lighting. "
            f"{age_build}, {face_hair}, wearing {clothing}. {distinctive}. "
            f"Standing facing camera directly, neutral expression, arms relaxed at sides. "
            f"Full body visible from head to toe. All clothing details and facial features "
            f"clearly visible. Character visual reference sheet."
        )

    api_arguments: dict = {
        "prompt": ORIENTATION_PREFIX + portrait_prompt,
        "thinking_level": "high",
        "aspect_ratio": "9:16",
        "resolution": "1K",
        "num_images": 1,
    }

    try:
        result = fal_client.run("fal-ai/nano-banana-2", arguments=api_arguments)
        image_url = result["images"][0]["url"]
    except Exception as e:
        print(f"Error: portrait generation failed for {char_name} — {e}")
        return char_name, None, None

    try:
        resp = requests.get(image_url, timeout=120)
        resp.raise_for_status()
        local_path.write_bytes(resp.content)
    except Exception as e:
        print(f"Error: portrait download failed for {char_name} — {e}")
        return char_name, None, None

    r2_url = upload_to_r2(local_path, r2_key, content_type="image/png")
    return char_name, local_path, r2_url


# ---------------------------------------------------------------------------
# Phase 2: Image Generation
# ---------------------------------------------------------------------------

def generate_frame(
    frame: dict,
    char_refs: dict,
    gif_id: str,
    frames_dir: Path,
) -> tuple[int, Path | None, str | None]:
    """
    Generate a single frame image via fal-ai/nano-banana-2.

    char_refs: dict mapping character name → portrait r2_url
    Returns: (frame_number, local_path, r2_url)
    """
    frame_num = frame["number"]
    frame_num_str = f"{frame_num:02d}"
    scene_slug = frame["scene_title"].lower().replace(" ", "-")[:40]
    filename = f"{frame_num_str}-{scene_slug}.png"
    local_path = frames_dir / filename
    r2_key = f"gifs/{gif_id}/frames/{filename}"

    refs = []
    ref_acknowledgments = []
    characters_in_frame = frame.get("characters_in_frame", [])
    for char_name in characters_in_frame:
        ref_url = char_refs.get(char_name)
        if ref_url:
            refs.append(ref_url)
            ref_acknowledgments.append(
                f"A reference image for {char_name} is provided — match their exact face, hair, skin tone, clothing, and all physical details precisely as shown in the reference."
            )

    prompt_text = frame["prompt"]
    if ref_acknowledgments:
        prompt_text = prompt_text + " " + " ".join(ref_acknowledgments)

    if refs:
        api_arguments: dict = {
            "prompt": ORIENTATION_PREFIX + prompt_text,
            "image_urls": refs,
            "thinking_level": "high",
            "aspect_ratio": "9:16",
            "resolution": "1K",
            "num_images": 1,
        }
        model_endpoint = "fal-ai/nano-banana-2/edit"
    else:
        api_arguments: dict = {
            "prompt": ORIENTATION_PREFIX + prompt_text,
            "thinking_level": "high",
            "aspect_ratio": "9:16",
            "resolution": "1K",
            "num_images": 1,
        }
        model_endpoint = "fal-ai/nano-banana-2"

    try:
        result = fal_client.run(model_endpoint, arguments=api_arguments)
        image_url = result["images"][0]["url"]
    except Exception as e:
        print(f"Error: frame {frame_num_str} generation failed — {e}")
        return frame_num, None, None

    try:
        resp = requests.get(image_url, timeout=120)
        resp.raise_for_status()
        local_path.write_bytes(resp.content)
    except Exception as e:
        print(f"Error: frame {frame_num_str} download failed — {e}")
        return frame_num, None, None

    r2_url = upload_to_r2(local_path, r2_key, content_type="image/png")
    return frame_num, local_path, r2_url


# ---------------------------------------------------------------------------
# Phase 3: Kling Video Generation
# ---------------------------------------------------------------------------

def generate_clip(
    clip_index: int,
    frame_a_url: str,
    frame_b_url: str,
    animation_prompt: str,
    gif_id: str,
    clips_dir: Path,
) -> tuple[int, Path | None, str | None]:
    """
    Generate one Kling clip from two consecutive frame URLs.
    Returns: (clip_index, local_path, r2_url)
    """
    clip_num = f"{clip_index:02d}-{clip_index + 1:02d}"
    filename = f"clip-{clip_num}.mp4"
    local_path = clips_dir / filename
    r2_key = f"gifs/{gif_id}/clips/{filename}"

    try:
        result = fal_client.subscribe(
            "fal-ai/kling-video/v3/standard/image-to-video",
            arguments={
                "start_image_url": frame_a_url,
                "end_image_url": frame_b_url,
                "prompt": animation_prompt,
                "duration": "5",
                "aspect_ratio": "9:16",
            },
            with_logs=True,
        )
        video_url = result.get("video", {}).get("url")
    except Exception as e:
        print(f"Warning: Kling clip {clip_num} failed — {e}")
        return clip_index, None, None

    if not video_url:
        print(f"Warning: Kling returned no URL for clip {clip_num}")
        return clip_index, None, None

    try:
        resp = requests.get(video_url, timeout=120)
        resp.raise_for_status()
        local_path.write_bytes(resp.content)
    except Exception as e:
        print(f"Warning: clip {clip_num} download failed — {e}")
        return clip_index, None, None

    r2_url = upload_to_r2(local_path, r2_key, content_type="video/mp4")
    return clip_index, local_path, r2_url


# ---------------------------------------------------------------------------
# Phase 4: Airtable Write
# ---------------------------------------------------------------------------

def write_airtable_record(
    brief: dict,
    animation_prompt: str,
    gif_id: str,
    today: str,
    frame_r2_urls: list[str | None],
    clip_r2_urls: list[str | None],
    gif_dir: Path,
) -> str | None:
    """
    Create a new record in the Airtable Commercials table.
    Returns the record ID or None on failure.
    """
    airtable_token = os.environ.get("Airtable_Token")
    if not airtable_token:
        print("Warning: Airtable_Token not found in .env — skipping Airtable write")
        return None

    url = f"https://api.airtable.com/v0/{AIRTABLE_BASE_ID}/{AIRTABLE_COMMERCIALS_TABLE}"
    headers = {
        "Authorization": f"Bearer {airtable_token}",
        "Content-Type": "application/json",
    }

    fields = {
        "Commercial ID": gif_id,
        "Date": today,
        "Product Name": brief.get("product_name", ""),
        "Animation Style": brief.get("animation_style", ""),
        "Language": brief.get("language", "th"),
        "Storyline/Concept": brief.get("concept", ""),
        "Status": "complete",
        "Animation Prompt": animation_prompt,
        "Frame 01 URL": frame_r2_urls[0] if frame_r2_urls else None,
        "All Frame URLs": json.dumps(frame_r2_urls, ensure_ascii=False),
        "All Clip URLs": json.dumps(clip_r2_urls, ensure_ascii=False),
        "Local Output Path": str(gif_dir),
    }

    fields = {k: v for k, v in fields.items() if v is not None}

    try:
        resp = requests.post(url, headers=headers, json={"fields": fields}, timeout=30)
        if resp.status_code in (200, 201):
            record_id = resp.json().get("id")
            print(f"Airtable: record created — {record_id}")
            return record_id
        else:
            print(f"Warning: Airtable write failed ({resp.status_code}): {resp.text}")
            return None
    except Exception as e:
        print(f"Warning: Airtable request error — {e}")
        return None


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="GenLabs Short Clip Generator — nano-banana-2 frames + Kling 3.0 clips (2–4 frames)"
    )
    parser.add_argument(
        "--brief",
        required=True,
        help="Path to brief.json (e.g. outputs/gifs/2026-04-06/GIF-20260406-001/brief.json)",
    )
    parser.add_argument(
        "--portraits-only",
        action="store_true",
        help="Generate character portraits only (for approval before full run). Skips frames and clips.",
    )
    parser.add_argument(
        "--frames-only",
        action="store_true",
        help="Generate character portraits + all frames only. Skips Kling video clip generation.",
    )
    args = parser.parse_args()

    # ---------------------------------------------------------------------------
    # Phase 1: Load JSON inputs
    # ---------------------------------------------------------------------------
    brief_path = Path(args.brief)
    if not brief_path.exists():
        print(f"Error: brief.json not found: {brief_path}")
        sys.exit(1)

    brief_dir = brief_path.parent
    phase1_path = brief_dir / "brief-phase1.json"
    phase2_path = brief_dir / "brief-phase2.json"

    missing = []
    if not phase1_path.exists():
        missing.append(str(phase1_path))
    if not phase2_path.exists():
        missing.append(str(phase2_path))
    if missing:
        print("Error: required brief files are missing:")
        for m in missing:
            print(f"  {m}")
        sys.exit(1)

    try:
        brief = json.loads(brief_path.read_text(encoding="utf-8"))
        phase1 = json.loads(phase1_path.read_text(encoding="utf-8"))
        phase2 = json.loads(phase2_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"Error: failed to parse JSON brief — {e}")
        sys.exit(1)

    # Validate required fields
    required_brief_fields = ["commercial_id", "product_name", "concept", "animation_style", "language", "date"]
    for field in required_brief_fields:
        if field not in brief:
            print(f"Error: brief.json is missing required field: {field}")
            sys.exit(1)

    frames = phase1.get("image_prompts")
    if not frames or not (MIN_FRAMES <= len(frames) <= MAX_FRAMES):
        print(f"Error: brief-phase1.json must contain {MIN_FRAMES}–{MAX_FRAMES} image_prompts. Found: {len(frames) if frames else 0}")
        sys.exit(1)

    if "animation_prompt" not in phase2:
        print("Error: brief-phase2.json is missing required field: animation_prompt")
        sys.exit(1)

    if not os.environ.get("FAL_KEY"):
        print("Error: FAL_KEY environment variable not set.")
        print("  Add FAL_KEY=your_api_key to your .env file at the vault root.")
        sys.exit(1)

    gif_id = brief["commercial_id"]
    today = brief.get("date", datetime.now().strftime("%Y-%m-%d"))
    animation_prompt = phase2["animation_prompt"]
    num_frames = len(frames)
    num_clips = num_frames - 1

    character_roster = brief.get("character_roster", [])
    style_anchor = brief.get("style_anchor", "")

    gif_dir = brief_dir
    frames_dir = gif_dir / "frames"
    clips_dir = gif_dir / "clips"
    portraits_dir = gif_dir / "characters"
    frames_dir.mkdir(parents=True, exist_ok=True)
    clips_dir.mkdir(parents=True, exist_ok=True)
    portraits_dir.mkdir(parents=True, exist_ok=True)

    # Pre-load any existing character_ref_url from brief.json
    char_refs: dict[str, str] = {}
    for char in character_roster:
        char_name = char.get("name", "Unknown")
        pre_url = char.get("character_ref_url")
        if pre_url:
            char_refs[char_name] = pre_url
            print(f"Character ref pre-loaded: {char_name} → {pre_url}")

    print(f"Clip ID:    {gif_id}")
    print(f"Product:    {brief['product_name']}")
    print(f"Style:      {brief['animation_style']}")
    print(f"Frames:     {num_frames}")
    print(f"Clips:      {num_clips}")
    print(f"Characters: {len(character_roster)} ({', '.join(c['name'] for c in character_roster) if character_roster else 'none'})")
    print(f"Output:     {gif_dir}")
    print()

    # ---------------------------------------------------------------------------
    # Phase 1.5: Character Portrait Generation
    # ---------------------------------------------------------------------------
    if character_roster:
        print("=" * 60)
        print("PHASE 1.5 — Character Portrait Generation")
        print("=" * 60)
        for char in character_roster:
            char_name = char.get("name", "Unknown")
            if char_name in char_refs:
                print(f"[SKIP] {char_name} — portrait pre-loaded from character_ref_url")
                continue
            char_slug = char_name.lower().replace(" ", "-")
            existing_portrait = portraits_dir / f"{char_slug}-portrait.png"
            if existing_portrait.exists():
                print(f"[SKIP] {char_name} — portrait already exists locally, re-uploading...")
                r2_url = upload_to_r2(
                    existing_portrait,
                    f"gifs/{gif_id}/characters/{char_slug}-portrait.png",
                    content_type="image/png",
                )
                char_refs[char_name] = r2_url or ""
                print(f"         Portrait: {char_refs[char_name]}")
            else:
                print(f"Generating portrait: {char_name}...")
                name, local_path, r2_url = generate_portrait(char, style_anchor, gif_id, portraits_dir)
                if r2_url:
                    char_refs[char_name] = r2_url
                    print(f"         Portrait: {r2_url}")
                else:
                    print(f"         Warning: portrait failed for {char_name} — frames will generate without character reference")
        print()
        print("PORTRAIT URLS:")
        for char_name, url in char_refs.items():
            print(f"  {char_name}: {url}")
        print()

    if args.portraits_only:
        print("=" * 60)
        print("PORTRAITS COMPLETE — stopping here (--portraits-only mode).")
        print("Review the portrait URLs above. Once approved, re-run without --portraits-only.")
        print("=" * 60)
        return

    # ---------------------------------------------------------------------------
    # Phase 2: Image Generation (sequential)
    # ---------------------------------------------------------------------------
    print("=" * 60)
    print(f"PHASE 2 — Image Generation ({num_frames} frames, sequential)")
    print("=" * 60)

    frame_r2_urls: list[str | None] = [None] * num_frames
    sorted_frames = sorted(frames, key=lambda f: f["number"])

    for frame in sorted_frames:
        frame_num = frame["number"]
        scene_title = frame.get("scene_title", f"Frame {frame_num}")
        print(f"[{frame_num:02d}/{num_frames:02d}] Generating: {scene_title}...")

        _, local_path, r2_url = generate_frame(
            frame=frame,
            char_refs=char_refs,
            gif_id=gif_id,
            frames_dir=frames_dir,
        )

        if r2_url:
            frame_r2_urls[frame_num - 1] = r2_url
            print(f"         R2: {r2_url}")
        else:
            print(f"         Warning: frame {frame_num:02d} has no R2 URL — clip generation for this frame will be skipped")

    frames_generated = sum(1 for url in frame_r2_urls if url is not None)
    print()
    print(f"Phase 2 complete: {frames_generated}/{num_frames} frames generated successfully")
    print()

    if args.frames_only:
        print("=" * 60)
        print("FRAMES COMPLETE — stopping here (--frames-only mode).")
        print("Review the frame images above. Once approved, re-run without --frames-only.")
        print()
        print("Frame R2 URLs:")
        for i, url in enumerate(frame_r2_urls, 1):
            print(f"  Frame {i:02d}: {url or 'FAILED'}")
        print("=" * 60)
        return

    # ---------------------------------------------------------------------------
    # Phase 3: Kling Video Generation (N-1 clips, parallel)
    # ---------------------------------------------------------------------------
    print("=" * 60)
    print(f"PHASE 3 — Kling Video Generation ({num_clips} clips, parallel)")
    print("=" * 60)

    clip_r2_urls: list[str | None] = [None] * num_clips

    clips_to_run = []
    for i in range(num_clips):
        frame_a_url = frame_r2_urls[i]
        frame_b_url = frame_r2_urls[i + 1]
        if frame_a_url and frame_b_url:
            clips_to_run.append((i + 1, frame_a_url, frame_b_url))
        else:
            missing_frames = []
            if not frame_a_url:
                missing_frames.append(f"frame {i + 1}")
            if not frame_b_url:
                missing_frames.append(f"frame {i + 2}")
            print(f"Skipping clip {i + 1:02d}-{i + 2:02d}: missing {', '.join(missing_frames)}")

    print(f"Launching {len(clips_to_run)} Kling jobs in parallel...")
    print()

    with ThreadPoolExecutor(max_workers=num_clips) as executor:
        futures = {}
        for clip_index, frame_a_url, frame_b_url in clips_to_run:
            future = executor.submit(
                generate_clip,
                clip_index,
                frame_a_url,
                frame_b_url,
                animation_prompt,
                gif_id,
                clips_dir,
            )
            futures[future] = clip_index

        for future in as_completed(futures):
            clip_idx, local_path, r2_url = future.result()
            clip_r2_urls[clip_idx - 1] = r2_url
            status = r2_url or "FAILED"
            print(f"[{clip_idx:02d}/{num_clips:02d}] Clip complete: {status}")

    clips_generated = sum(1 for url in clip_r2_urls if url is not None)
    print()
    print(f"Phase 3 complete: {clips_generated}/{num_clips} clips generated successfully")
    print()

    # ---------------------------------------------------------------------------
    # Phase 4: Airtable Write
    # ---------------------------------------------------------------------------
    print("=" * 60)
    print("PHASE 4 — Airtable Commercials Table Write")
    print("=" * 60)

    record_id = write_airtable_record(
        brief=brief,
        animation_prompt=animation_prompt,
        gif_id=gif_id,
        today=today,
        frame_r2_urls=frame_r2_urls,
        clip_r2_urls=clip_r2_urls,
        gif_dir=gif_dir,
    )

    # ---------------------------------------------------------------------------
    # Final Summary
    # ---------------------------------------------------------------------------
    print()
    print("=" * 60)
    print(f"CLIP COMPLETE: {gif_id}")
    print("=" * 60)
    print(f"Frames:  {frames_generated}/{num_frames} images in {frames_dir}")
    print(f"Clips:   {clips_generated}/{num_clips} video clips in {clips_dir}")
    for char_name, ref_url in char_refs.items():
        print(f"Char ref ({char_name}): {ref_url}")
    if record_id:
        print(f"Airtable: record created — {record_id}")
    else:
        print("Airtable: write skipped or failed (check warnings above)")
    print()
    print("NEXT STEPS — CapCut Assembly:")
    print(f"  1. Import all {num_clips} clips into CapCut in order")
    print("  2. Add text overlay per clip (Thai text, bold white, center bottom)")
    print("  3. Trim each clip to ~10 seconds")
    print("  4. Add ambient sound or music if desired")
    print("  5. Export 1080p 30fps 9:16")
    print("=" * 60)


if __name__ == "__main__":
    main()
