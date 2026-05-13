#!/usr/bin/env python3
"""
GenLabs Screencast Ad Generator — Full Pipeline Orchestrator

Converts a 9:16 screen recording into a branded GenLabs social video with
Thai voiceover, word-synced captions, and GenLabs brand overlays.

Pipeline:
  1. Gemini 2.5 Pro analysis     → analysis.json
  2. Claude script + ElevenLabs  → script.json + voiceover.mp3 + word_timestamps.json
  3. Remotion render             → raw-9x16.mp4
  4. fal.ai FFmpeg loudnorm      → final-9x16.mp4
  5. Cloudflare R2 upload        → public URL
  6. Airtable update (optional)  → status = review

Usage:
  python scripts/generate_screencast_ad.py --input path/to/recording.mp4 --post-id SC-001
  python scripts/generate_screencast_ad.py --input recording.mp4 --post-id SC-001 --airtable
  python scripts/generate_screencast_ad.py --input recording.mp4 --post-id SC-001 --voice "Rachel"

Auth (all loaded from .env):
  GEMINI_API_KEY, ANTHROPIC_API_KEY, FAL_KEY
  CloudFlare_Access_ID, CloudFlare_Secret_Key, CloudFlare_EndPoint_URL, CloudFlare_Public_URL
  Airtable_Token (optional, only needed with --airtable)
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

# ---------------------------------------------------------------------------
# .env loading (standard vault pattern — same as generate_image.py / generate_video.py)
# ---------------------------------------------------------------------------

_env_path = Path(__file__).parent.parent / ".env"
if _env_path.exists():
    for _line in _env_path.read_text().splitlines():
        _line = _line.strip()
        if _line and not _line.startswith("#") and "=" in _line:
            _k, _v = _line.split("=", 1)
            os.environ.setdefault(_k.strip(), _v.strip())

VAULT_ROOT = Path(__file__).parent.parent


# ---------------------------------------------------------------------------
# Dead zone cutting
# ---------------------------------------------------------------------------

def compute_keep_segments(
    total_duration: float,
    static_segs: list[dict],
    min_dead_sec: float = 5.0,
    keep_buffer: float = 2.0,
) -> list[dict]:
    """Compute video keep-chunks by cutting static/dead segments.

    Args:
        total_duration: Full recording length in seconds.
        static_segs: List of {"start_sec": float, "end_sec": float} from Gemini.
        min_dead_sec: Only cut segments longer than this (avoids micro-cuts).
        keep_buffer: Seconds to retain at start+end of each cut for smooth context.

    Returns:
        List of {"video_start_sec", "video_end_sec", "output_start_sec"} dicts.
        If no cuts are made, returns a single segment covering the full video.
    """
    if not static_segs:
        return [{"video_start_sec": 0.0, "video_end_sec": total_duration, "output_start_sec": 0.0}]

    # Build cut ranges: only cut the interior of long static segments, keeping a buffer
    cuts = []
    for seg in static_segs:
        start = float(seg.get("start_sec", 0))
        end = float(seg.get("end_sec", 0))
        duration = end - start
        if duration >= min_dead_sec:
            cut_start = start + keep_buffer
            cut_end = end - keep_buffer
            if cut_end > cut_start:
                cuts.append((cut_start, cut_end))

    if not cuts:
        return [{"video_start_sec": 0.0, "video_end_sec": total_duration, "output_start_sec": 0.0}]

    # Sort cuts and build keep-chunks (gaps between cuts)
    cuts.sort()
    keep_chunks = []
    cursor = 0.0
    output_cursor = 0.0

    for cut_start, cut_end in cuts:
        if cut_start > cursor:
            keep_chunks.append({
                "video_start_sec": cursor,
                "video_end_sec": cut_start,
                "output_start_sec": output_cursor,
            })
            output_cursor += cut_start - cursor
        cursor = cut_end

    # Add final chunk after last cut
    if cursor < total_duration:
        keep_chunks.append({
            "video_start_sec": cursor,
            "video_end_sec": total_duration,
            "output_start_sec": output_cursor,
        })

    return keep_chunks if keep_chunks else [
        {"video_start_sec": 0.0, "video_end_sec": total_duration, "output_start_sec": 0.0}
    ]


# ---------------------------------------------------------------------------
# Stage runner
# ---------------------------------------------------------------------------

def run_stage(cmd: list[str], stage_name: str, cwd: str | None = None) -> None:
    """Run a subprocess stage. Exits with code 1 on failure."""
    print(f"\n{'=' * 50}")
    print(f"Stage: {stage_name}")
    print(f"{'=' * 50}")
    result = subprocess.run(cmd, check=False, cwd=cwd)
    if result.returncode != 0:
        print(f"\nError: {stage_name} failed (exit code {result.returncode})")
        sys.exit(1)


# ---------------------------------------------------------------------------
# R2 Upload (mirrors generate_video.py exactly)
# ---------------------------------------------------------------------------

def upload_to_r2(local_path: Path, r2_key: str, content_type: str = "video/mp4") -> str | None:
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
# Airtable update (mirrors generate_video.py pattern)
# ---------------------------------------------------------------------------

def update_airtable(post_id: str, r2_url: str) -> None:
    """Update Airtable record: Video 9:16 URL + status = review."""
    import requests as _requests

    airtable_token = os.environ.get("Airtable_Token")
    if not airtable_token:
        print("\nWarning: Airtable_Token not found in .env — skipping Airtable update")
        return

    base_id = "appyBRn0yYB5UufOu"
    table_id = "tblJmoiokkAtTwSOW"

    # Field IDs — sourced from generate_image.py and posts table schema
    video_916_field = "fldYEP20Z9JyuESqy"   # Video 9:16 URL (from generate_video.py)
    # NOTE: Confirm Status field ID from Airtable table schema
    # Run: python -c "import requests; ..."
    status_field = "fldt77P1nKo7ex5yh"  # TODO: replace with field ID fld... from tblJmoiokkAtTwSOW if different

    headers = {
        "Authorization": f"Bearer {airtable_token}",
        "Content-Type": "application/json",
    }

    # Find the record by Post ID
    search_url = f"https://api.airtable.com/v0/{base_id}/{table_id}"
    search_resp = _requests.get(
        search_url,
        headers=headers,
        params={"filterByFormula": f"{{Post ID}}='{post_id}'"},
        timeout=30,
    )

    if search_resp.status_code != 200:
        print(f"\nWarning: Airtable search failed ({search_resp.status_code})")
        return

    records = search_resp.json().get("records", [])
    if not records:
        print(f"\nWarning: Post ID '{post_id}' not found in Airtable")
        return

    record_id = records[0]["id"]
    update_url = f"https://api.airtable.com/v0/{base_id}/{table_id}/{record_id}"

    # Always write the R2 URL — that's the critical part
    # Status update is best-effort; wrap separately so a field ID mismatch doesn't lose the URL
    url_data = {"fields": {video_916_field: r2_url}}
    url_resp = _requests.patch(update_url, headers=headers, json=url_data, timeout=30)
    if url_resp.status_code == 200:
        print(f"\nAirtable updated: {post_id} → Video 9:16 URL set")
    else:
        print(f"\nWarning: Airtable URL update failed ({url_resp.status_code}): {url_resp.text}")

    # Status update — separate call so failure here doesn't lose the URL write above
    try:
        status_data = {"fields": {status_field: "review"}}
        status_resp = _requests.patch(update_url, headers=headers, json=status_data, timeout=30)
        if status_resp.status_code == 200:
            print(f"Airtable updated: {post_id} → status = review")
        else:
            print(f"Warning: Airtable status update failed ({status_resp.status_code}) — R2 URL was still saved")
    except Exception as e:
        print(f"Warning: Airtable status update error ({e}) — R2 URL was still saved")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="GenLabs Screencast Ad Pipeline — screen recording → branded social video"
    )
    parser.add_argument("--input", required=True, help="Path to 9:16 screen recording (mp4/mov)")
    parser.add_argument("--post-id", required=True, help="Post ID (e.g. SC-001)")
    parser.add_argument("--airtable", action="store_true",
                        help="Update Airtable with R2 URL and status=review")
    parser.add_argument("--voice", default="Aria",
                        help="ElevenLabs voice name (default: Aria)")
    parser.add_argument("--skip-analysis", action="store_true",
                        help="Skip Gemini analysis (use existing analysis.json)")
    parser.add_argument("--skip-voiceover", action="store_true",
                        help="Skip voiceover generation (use existing audio files)")
    args = parser.parse_args()

    # Validate input file
    input_path = Path(args.input).resolve()
    if not input_path.exists():
        print(f"Error: input recording not found: {input_path}")
        sys.exit(1)

    post_id = args.post_id
    output_dir = VAULT_ROOT / "outputs" / "screencast-ads" / post_id
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"\nGenLabs Screencast Ad Pipeline")
    print(f"Post ID:    {post_id}")
    print(f"Input:      {input_path}")
    print(f"Output dir: {output_dir.relative_to(VAULT_ROOT)}")
    print(f"Voice:      {args.voice}")

    # ------------------------------------------------------------------
    # Stage 1 — Gemini video analysis
    # ------------------------------------------------------------------
    if args.skip_analysis:
        print("\n[Stage 1] Skipping Gemini analysis (--skip-analysis)")
        analysis_path = output_dir / "analysis.json"
        if not analysis_path.exists():
            print(f"Error: --skip-analysis set but {analysis_path} does not exist")
            sys.exit(1)
    else:
        run_stage(
            [
                sys.executable,
                str(VAULT_ROOT / "scripts" / "analyze_recording.py"),
                "--input", str(input_path),
                "--post-id", post_id,
            ],
            "Gemini video analysis",
        )

    # ------------------------------------------------------------------
    # Stage 1b — Compute dead zone cuts from analysis
    # (done before voiceover so we can tell Claude the cut duration)
    # ------------------------------------------------------------------
    analysis = json.loads((output_dir / "analysis.json").read_text(encoding="utf-8"))
    total_video_duration = float(analysis.get("duration_sec", 60))
    static_segs = analysis.get("static_segments", [])
    video_segments = compute_keep_segments(total_video_duration, static_segs)
    cut_duration_sec = sum(
        seg["video_end_sec"] - seg["video_start_sec"] for seg in video_segments
    )

    cuts_made = len(video_segments) > 1 or (
        len(video_segments) == 1
        and video_segments[0]["video_start_sec"] != 0.0
    )
    if cuts_made:
        saved_sec = total_video_duration - cut_duration_sec
        print(f"\nDead zone cutting: {total_video_duration:.0f}s → {cut_duration_sec:.0f}s "
              f"(saved {saved_sec:.0f}s across {len(static_segs)} static segment(s))")
    else:
        print(f"\nNo dead zone cuts needed (recording: {total_video_duration:.0f}s)")

    # Write cut_duration_sec back into analysis so generate_voiceover.py can use it
    analysis["cut_duration_sec"] = round(cut_duration_sec, 2)
    (output_dir / "analysis.json").write_text(
        json.dumps(analysis, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # ------------------------------------------------------------------
    # Stage 2 — Script writing + voiceover generation
    # ------------------------------------------------------------------
    if args.skip_voiceover:
        print("\n[Stage 2] Skipping voiceover generation (--skip-voiceover)")
        for required_file in ("script.json", "voiceover.mp3", "word_timestamps.json", "audio_duration.json"):
            if not (output_dir / required_file).exists():
                print(f"Error: --skip-voiceover set but {output_dir / required_file} does not exist")
                sys.exit(1)
    else:
        run_stage(
            [
                sys.executable,
                str(VAULT_ROOT / "scripts" / "generate_voiceover.py"),
                "--post-id", post_id,
                "--voice", args.voice,
            ],
            "Script writing + voiceover generation",
        )

    # ------------------------------------------------------------------
    # Stage 3 — Build Remotion props.json
    # ------------------------------------------------------------------
    print(f"\n{'=' * 50}")
    print(f"Stage: Build Remotion props.json")
    print(f"{'=' * 50}")

    # Re-read analysis (voiceover stage may not modify it, but keep fresh)
    analysis = json.loads((output_dir / "analysis.json").read_text(encoding="utf-8"))
    script = json.loads((output_dir / "script.json").read_text(encoding="utf-8"))
    word_timestamps = json.loads((output_dir / "word_timestamps.json").read_text(encoding="utf-8"))
    audio_duration = json.loads((output_dir / "audio_duration.json").read_text(encoding="utf-8"))

    # Copy assets into remotion/public/ so staticFile() can resolve them
    remotion_public = VAULT_ROOT / "remotion" / "public"
    remotion_public.mkdir(parents=True, exist_ok=True)

    recording_dest = remotion_public / f"{post_id}-recording.mp4"
    voiceover_dest = remotion_public / f"{post_id}-voiceover.mp3"

    shutil.copy2(input_path, recording_dest)
    shutil.copy2(output_dir / "voiceover.mp3", voiceover_dest)
    print(f"Copied recording → remotion/public/{recording_dest.name}")
    print(f"Copied voiceover → remotion/public/{voiceover_dest.name}")

    props = {
        "videoSrc": f"{post_id}-recording.mp4",
        "audioSrc": f"{post_id}-voiceover.mp3",
        "wordTimestamps": word_timestamps,
        "segments": script.get("segments", []),
        "productType": analysis.get("product_type", ""),
        "audioDurationSec": audio_duration.get("duration_sec", 0),
        "videoSegments": video_segments,
    }

    props_path = output_dir / "props.json"
    props_path.write_text(json.dumps(props, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Props written to {props_path.relative_to(VAULT_ROOT)}")

    # ------------------------------------------------------------------
    # Stage 4 — Remotion render
    # ------------------------------------------------------------------
    raw_output = output_dir / "raw-9x16.mp4"
    remotion_dir = VAULT_ROOT / "remotion"

    run_stage(
        [
            "npx", "remotion", "render",
            "src/index.ts",
            "ScreenRecordingAd",
            "--props", str(props_path.resolve()),
            "--output", str(raw_output.resolve()),
            "--codec", "h264",
            "--crf", "18",
        ],
        "Remotion render",
        cwd=str(remotion_dir),
    )

    # ------------------------------------------------------------------
    # Stage 5 — fal.ai FFmpeg loudnorm
    # ------------------------------------------------------------------
    print(f"\n{'=' * 50}")
    print(f"Stage: fal.ai FFmpeg loudnorm")
    print(f"{'=' * 50}")

    try:
        import fal_client
    except ImportError:
        print("Error: fal-client not installed. Run: pip install fal-client")
        sys.exit(1)

    final_output = output_dir / "final-9x16.mp4"

    print("\nUploading raw video to fal.ai for loudnorm...")
    raw_url = fal_client.upload_file(str(raw_output))
    print(f"Uploaded: {raw_url}")

    result = fal_client.subscribe(
        "fal-ai/ffmpeg-api/loudnorm",
        arguments={
            "video_url": raw_url,
        },
        with_logs=True,
    )

    normalized_url = result["video"]["url"]
    print(f"\nDownloading loudnorm output from fal.ai...")
    urllib.request.urlretrieve(normalized_url, str(final_output))
    print(f"Saved: {final_output.relative_to(VAULT_ROOT)}")

    # ------------------------------------------------------------------
    # Stage 6 — Cloudflare R2 upload
    # ------------------------------------------------------------------
    print(f"\n{'=' * 50}")
    print(f"Stage: Cloudflare R2 upload")
    print(f"{'=' * 50}")

    object_key = f"screencast-ads/{post_id}/{post_id}-9x16.mp4"
    r2_url = upload_to_r2(final_output, object_key, content_type="video/mp4")

    if r2_url:
        print(f"R2 URL: {r2_url}")
    else:
        print("Warning: R2 upload failed — continuing without public URL")

    # ------------------------------------------------------------------
    # Stage 7 — Airtable update (optional)
    # ------------------------------------------------------------------
    airtable_updated = False
    if args.airtable:
        print(f"\n{'=' * 50}")
        print(f"Stage: Airtable update")
        print(f"{'=' * 50}")
        if r2_url:
            update_airtable(post_id, r2_url)
            airtable_updated = True
        else:
            print("Warning: No R2 URL — skipping Airtable update")

    # ------------------------------------------------------------------
    # Stage 8 — Clean up remotion/public/ temp files
    # ------------------------------------------------------------------
    recording_dest.unlink(missing_ok=True)
    voiceover_dest.unlink(missing_ok=True)
    print(f"\nCleaned up remotion/public/ temp files")

    # ------------------------------------------------------------------
    # Stage 9 — Final summary
    # ------------------------------------------------------------------
    duration_sec = audio_duration.get("duration_sec", 0)
    product_type = analysis.get("product_type", "unknown")

    print(f"\n{'=' * 60}")
    print(f"Screencast Ad Pipeline Complete")
    print(f"{'=' * 60}")
    print(f"Post ID:      {post_id}")
    print(f"Product:      {product_type}")
    print(f"Duration:     {duration_sec:.1f}s")
    print(f"Output:       {final_output.relative_to(VAULT_ROOT)}")
    if r2_url:
        print(f"R2 URL:       {r2_url}")
    if airtable_updated:
        print(f"Airtable:     Video 9:16 URL updated, status = review")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()
