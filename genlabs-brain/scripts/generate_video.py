#!/usr/bin/env python3
"""
GenLabs Video Generator — fal.ai xai/grok-imagine-video (image-to-video)

Converts a generated image into a 10-second loopable video using Grok Imagine Video via fal.ai.
Every post going to social media is published as a video, not a static image.

Usage:
  python scripts/generate_video.py --post-id B-001 --image outputs/images/social-media/2026-04-02/beauty/B-001-3x4-v1.png --ratio 3:4

  # Override category auto-detection
  python scripts/generate_video.py --post-id B-001 --image path/to/image.png --ratio 3:4 --category beauty

  # Bypass tracker mismatch validation
  python scripts/generate_video.py --post-id B-001 --image path/to/image.png --ratio 3:4 --allow-tracker-mismatch

Auth:
  FAL_KEY is loaded automatically from .env at the vault root.
  .env is gitignored — never committed to GitHub.

Requirements:
  pip install -r scripts/requirements.txt

API Notes (fal.ai — xai/grok-imagine-video/image-to-video):
  Model:   xai/grok-imagine-video/image-to-video
  Auth:    FAL_KEY environment variable (same key used by generate_image.py)
  Sync:    fal_client.subscribe() — blocks until complete, returns result dict
  Image:   Must be a public URL. Upload to R2 first.
  Output:  result["video"]["url"] — direct download URL
"""

import argparse
import os
import sys
import requests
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

CATEGORY_MAP = {
    "B": "beauty",
    "S": "supplements",
    "F": "food",
    "A": "fashion",
    "H": "home",
    "T": "tech",
}

RATIO_SLUG = {
    "3:4":  "3x4",
    "9:16": "9x16",
}

# Fixed video prompt — used for ALL posts.
VIDEO_PROMPT = (
    "Add subtle soft motion to the icons. "
    "Keep the animation clean, modern, and professional. "
    "Loopable. "
    "DO NOT CHANGE THE GRAPHICS OR CHANGE THE TEXT. "
    "NO STRONG ANIMATIONS OR FLIPPING ICONS."
)

VIDEO_DURATION = 10          # seconds — fixed for all posts
FAL_MODEL = "xai/grok-imagine-video/image-to-video"

VAULT_ROOT = Path(__file__).parent.parent


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def resolve_category(post_id: str) -> str:
    """Map post ID prefix to category folder name."""
    prefix = post_id[0].upper()
    return CATEGORY_MAP.get(prefix, "general")


def get_next_version(output_dir: Path, post_id: str, ratio_slug: str) -> int:
    """Return the next version number for this post_id + ratio combination."""
    existing = list(output_dir.glob(f"{post_id}-{ratio_slug}-v*.mp4"))
    return len(existing) + 1


def append_to_generation_log(entry: str):
    """Append a line to projects/image-generation/generation-log.md."""
    log_path = VAULT_ROOT / "projects" / "image-generation" / "generation-log.md"
    today = datetime.now().strftime("%Y-%m-%d")
    today_header = f"## {today}"

    if not log_path.exists():
        return

    content = log_path.read_text(encoding="utf-8")

    if today_header in content:
        insert_after = content.index(today_header) + len(today_header)
        content = content[:insert_after] + f"\n{entry}" + content[insert_after:]
    else:
        new_section = f"\n{today_header}\n{entry}\n"
        if "<!-- Entries appended below" in content:
            content = content.replace(
                "<!-- Entries appended below by generate_image.py -->",
                f"<!-- Entries appended below by generate_image.py -->{new_section}"
            )
        else:
            content += new_section

    log_path.write_text(content, encoding="utf-8")


# ---------------------------------------------------------------------------
# R2 Upload (used for both source images and final videos)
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
# fal.ai Grok Imagine Video
# ---------------------------------------------------------------------------

def generate_video(image_url: str, aspect_ratio: str) -> str:
    """Submit image-to-video job to fal.ai Grok Imagine. Returns video download URL."""
    print(f"Submitting to fal.ai ({FAL_MODEL})...")
    result = fal_client.subscribe(
        FAL_MODEL,
        arguments={
            "image_url": image_url,
            "prompt": VIDEO_PROMPT,
            "aspect_ratio": aspect_ratio,
            "duration": str(VIDEO_DURATION),
        },
        with_logs=True,
        on_queue_update=lambda update: print(f"  fal.ai status: {update}") if hasattr(update, "logs") else None,
    )
    video_url = result.get("video", {}).get("url")
    if not video_url:
        print(f"Error: fal.ai returned no video URL. Response: {result}")
        sys.exit(1)
    return video_url


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Generate 10-second video from image via fal.ai Grok Imagine")
    parser.add_argument("--post-id", required=True, help="Post ID (e.g. B-001)")
    parser.add_argument("--image", required=True, help="Path to the source image file")
    parser.add_argument("--ratio", required=True, choices=["3:4", "9:16"],
                        help="Aspect ratio of the source image")
    parser.add_argument("--category", default=None,
                        help="Category folder override (auto-detected from post ID prefix if omitted)")
    parser.add_argument("--allow-tracker-mismatch", action="store_true",
                        help="Allow generation even if post-tracker ratio does not match --ratio")
    parser.add_argument("--airtable", action="store_true",
                        help="Auto-update Airtable record with video URL")
    args = parser.parse_args()

    # Validate source image
    image_path = Path(args.image)
    if not image_path.exists():
        print(f"Error: image not found: {image_path}")
        sys.exit(1)

    # Validate fal.ai API key
    fal_key = os.environ.get("FAL_KEY")
    if not fal_key:
        print("Error: FAL_KEY environment variable not set.")
        print("  Add FAL_KEY=your_api_key to your .env file at the vault root.")
        sys.exit(1)

    # fal_client picks up FAL_KEY automatically from env
    os.environ["FAL_KEY"] = fal_key

    # Resolve paths
    today = datetime.now().strftime("%Y-%m-%d")
    category = args.category or resolve_category(args.post_id)
    ratio_slug = RATIO_SLUG[args.ratio]

    output_dir = VAULT_ROOT / "outputs" / "videos" / "social-media" / today / category
    output_dir.mkdir(parents=True, exist_ok=True)

    version = get_next_version(output_dir, args.post_id, ratio_slug)
    filename = f"{args.post_id}-{ratio_slug}-v{version}.mp4"
    output_path = output_dir / filename
    relative_path = output_path.relative_to(VAULT_ROOT)

    print(f"Generating video: {args.post_id} | {args.ratio} | {category}")
    print(f"Source image:     {image_path.relative_to(VAULT_ROOT) if image_path.is_absolute() else image_path}")
    print(f"Output:           {relative_path}")
    print(f"Model:            {FAL_MODEL} | duration: {VIDEO_DURATION}s")
    print()

    # Step 1: Upload source image to R2 (fal.ai requires a public URL)
    image_suffix = image_path.suffix.lower().lstrip(".")
    image_mime = "image/jpeg" if image_suffix in ("jpg", "jpeg") else f"image/{image_suffix}"
    image_r2_key = f"social-media/video-sources/{today}/{image_path.name}"

    print("Uploading source image to R2 (fal.ai requires a public URL)...")
    image_url = upload_to_r2(image_path, image_r2_key, content_type=image_mime)
    if not image_url:
        print("Error: failed to upload source image to R2. fal.ai requires a public image URL.")
        print("  Check your CloudFlare R2 credentials in .env")
        sys.exit(1)
    print(f"Image uploaded: {image_url}")
    print()

    # Step 2: Generate video via fal.ai Grok Imagine
    video_url = generate_video(image_url, aspect_ratio=args.ratio)
    print(f"Completed. Downloading from: {video_url}")
    print()

    # Step 3: Download video
    resp = requests.get(video_url, timeout=120)
    resp.raise_for_status()
    output_path.write_bytes(resp.content)
    file_size_mb = output_path.stat().st_size / (1024 * 1024)
    print(f"Saved: {relative_path} ({file_size_mb:.1f} MB)")

    # Step 4: Upload video to R2
    r2_key = f"social-media/videos/{today}/{filename}"
    r2_public_url = upload_to_r2(output_path, r2_key)
    if r2_public_url:
        print(f"R2 uploaded: {r2_public_url}")

    # Airtable update (optional — only when --airtable flag is passed)
    if args.airtable:
        airtable_token = os.environ.get("Airtable_Token")
        if not airtable_token:
            print("\nWarning: Airtable_Token not found in .env — skipping Airtable update")
        elif not r2_public_url:
            print("\nWarning: No R2 URL available — skipping Airtable video update")
        else:
            import requests as airtable_requests
            base_id = "appyBRn0yYB5UufOu"
            table_id = "tblJmoiokkAtTwSOW"
            # Field IDs for video URLs
            video_url_fields = {
                "3:4": "fldveu82QA3mnffXo",
                "9:16": "fldYEP20Z9JyuESqy",
            }

            headers = {
                "Authorization": f"Bearer {airtable_token}",
                "Content-Type": "application/json",
            }
            search_url = f"https://api.airtable.com/v0/{base_id}/{table_id}"
            search_resp = airtable_requests.get(
                search_url,
                headers=headers,
                params={"filterByFormula": f"{{Post ID}}='{args.post_id}'"},
                timeout=30,
            )
            if search_resp.status_code == 200:
                records = search_resp.json().get("records", [])
                if records:
                    record_id = records[0]["id"]
                    update_url = f"https://api.airtable.com/v0/{base_id}/{table_id}/{record_id}"
                    video_field = video_url_fields.get(args.ratio)
                    if video_field:
                        update_data = {
                            "fields": {
                                video_field: r2_public_url,
                            }
                        }
                        update_resp = airtable_requests.patch(update_url, headers=headers, json=update_data, timeout=30)
                        if update_resp.status_code == 200:
                            print(f"\nAirtable updated: {args.post_id} → Video {args.ratio} URL set")
                        else:
                            print(f"\nWarning: Airtable update failed ({update_resp.status_code}): {update_resp.text}")
                else:
                    print(f"\nWarning: Post ID '{args.post_id}' not found in Airtable")
            else:
                print(f"\nWarning: Airtable search failed ({search_resp.status_code})")

    # Log to generation-log.md
    url_suffix = f" | r2: {r2_public_url}" if r2_public_url else ""
    log_entry = (
        f"- [{args.post_id}] VIDEO {args.ratio} -> {filename} | "
        f"status: ok | fal-model: {FAL_MODEL}{url_suffix}"
    )
    append_to_generation_log(log_entry)

    # Summary
    print()
    print("Done.")
    print(f"  File:      {relative_path}")
    if r2_public_url:
        print(f"  R2 URL:    {r2_public_url}")
    print(f"  Model:     {FAL_MODEL}")
    print(f"  Duration:  {VIDEO_DURATION}s")
    print()
    print("Next steps:")
    print(f"  1. Update post-tracker.md — Video File: {filename}")
    print("  2. Use R2 URL in Blotato mediaUrls (video URL, not image URL)")
    print("  3. For Instagram: add \"mediaType\": \"reel\" to the Blotato payload")
    print("  4. git add outputs/videos/ && git commit && git push")


if __name__ == "__main__":
    main()
