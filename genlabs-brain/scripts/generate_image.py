#!/usr/bin/env python3
"""
GenLabs Image Generator — fal.ai nano-banana-2

Usage:
  python scripts/generate_image.py --post-id B-001 --prompt "..." --ratio 3:4
  python scripts/generate_image.py --post-id B-001 --prompt-file outputs/prompts/social-media/2026-03-27/B-001-prompt.md --ratio 3:4
  python scripts/generate_image.py --post-id article-slug --prompt "..." --ratio 16:9 --type article

Auth:
  API key is loaded automatically from .env at the vault root.
  .env is gitignored — never committed to GitHub.

Requirements:
  pip install -r scripts/requirements.txt
"""

import argparse
import json
import os
import sys
import requests
from datetime import datetime
from pathlib import Path
import re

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

RATIO_DIMENSIONS = {
    "1:1":  {"width": 1024, "height": 1024},
    "3:4":  {"width": 768,  "height": 1024},
    "9:16": {"width": 576,  "height": 1024},
    "16:9": {"width": 1024, "height": 576},
}

# Orientation prefix injected into every prompt before the API call.
# The thinking model infers output dimensions from the prompt — this locks the frame.
RATIO_ORIENTATION_PREFIX = {
    "3:4":  "PORTRAIT FRAME 3:4 — vertical orientation, taller than wide. All composition elements must fit within a tall portrait frame. ",
    "9:16": "PORTRAIT FRAME 9:16 — vertical orientation, tall and narrow. All composition elements must fill a tall vertical frame top to bottom. ",
    "16:9": "LANDSCAPE FRAME 16:9 — horizontal orientation, wider than tall. All composition elements must fit within a wide landscape frame. ",
    "1:1":  "SQUARE FRAME 1:1 — equal width and height. ",
}

RATIO_SLUG = {
    "1:1":  "1x1",
    "3:4":  "3x4",
    "9:16": "9x16",
    "16:9": "16x9",
}

VAULT_ROOT = Path(__file__).parent.parent


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def resolve_category(post_id: str) -> str:
    """Map post ID prefix to category folder name."""
    prefix = post_id[0].upper()
    if prefix not in CATEGORY_MAP:
        # For non-batch IDs (e.g. article slugs), use 'general'
        return "general"
    return CATEGORY_MAP[prefix]


def get_next_version(output_dir: Path, post_id: str, ratio_slug: str, slide: int | None = None) -> int:
    """Return the next version number for this post_id + ratio combination.

    For carousel slides, pass slide=N to version against that specific slide's files only.
    """
    if slide is not None:
        existing = list(output_dir.glob(f"{post_id}-s{slide:02d}-{ratio_slug}-v*.png"))
    else:
        existing = list(output_dir.glob(f"{post_id}-{ratio_slug}-v*.png"))
    return len(existing) + 1


def parse_frontmatter(content: str) -> tuple[dict[str, str], str]:
    """Extract simple YAML frontmatter key/value pairs from a markdown file."""
    if not content.startswith("---"):
        return {}, content.strip()

    parts = content.split("---", 2)
    if len(parts) < 3:
        return {}, content.strip()

    frontmatter_text = parts[1]
    body = parts[2].strip()
    frontmatter = {}

    for raw_line in frontmatter_text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        frontmatter[key.strip()] = value.strip().strip("\"'")

    return frontmatter, body


def extract_json_prompt(body: str) -> tuple[str, str] | None:
    """If body contains a ```json ... ``` block, parse it and return (prompt, negative_prompt).

    Returns None if no JSON block is found, allowing fallback to plain-text mode.
    """
    match = re.search(r"```json\s*(\{.*?\})\s*```", body, re.DOTALL)
    if not match:
        return None
    try:
        data = json.loads(match.group(1))
    except json.JSONDecodeError as e:
        print(f"Warning: JSON block found but failed to parse — {e}")
        print("Falling back to plain-text prompt body.")
        return None
    prompt = data.get("prompt", "").strip()
    negative_prompt = data.get("negative_prompt", "").strip()
    if not prompt:
        print("Warning: JSON block parsed but 'prompt' field is empty. Falling back to plain-text body.")
        return None
    return prompt, negative_prompt


def load_prompt(args) -> tuple[str, str, dict[str, str]]:
    """Load prompt text, optional negative_prompt, and frontmatter from --prompt or --prompt-file.

    Returns: (prompt_text, negative_prompt, frontmatter_meta)
    - prompt_text: the final prompt string to send to fal.ai
    - negative_prompt: extracted from JSON block if present, else empty string
    - frontmatter_meta: YAML frontmatter key/value pairs from the .md file
    """
    if args.prompt:
        return args.prompt.strip(), "", {}
    if args.prompt_file:
        prompt_path = Path(args.prompt_file)
        if not prompt_path.exists():
            print(f"Error: prompt file not found: {prompt_path}")
            sys.exit(1)
        content = prompt_path.read_text(encoding="utf-8")
        frontmatter, body = parse_frontmatter(content)
        # Detect JSON block — new JSON prompt format
        json_result = extract_json_prompt(body)
        if json_result is not None:
            prompt_text, negative_prompt = json_result
            return prompt_text, negative_prompt, frontmatter
        # Fallback: plain-text body (backward compatible with old prompt files)
        return body, "", frontmatter
    print("Error: provide either --prompt or --prompt-file")
    sys.exit(1)


def load_tracker_row(post_id: str) -> dict[str, str] | None:
    """Return the matching post-tracker row metadata for a batch post."""
    tracker_path = VAULT_ROOT / "projects" / "500-posts" / "post-tracker.md"
    if not tracker_path.exists():
        return None

    pattern = re.compile(
        r"^\|\s*(?P<id>[A-Z]-\d{3})\s*\|\s*(?P<format>.*?)\s*\|\s*(?P<channel>.*?)\s*\|\s*"
        r"(?P<ratio>.*?)\s*\|\s*(?P<scheduled_date>.*?)\s*\|\s*(?P<time>.*?)\s*\|\s*"
        r"(?P<hashtags>.*?)\s*\|\s*(?P<status>.*?)\s*\|\s*(?P<image_file>.*?)\s*\|\s*"
        r"(?P<generated_date>.*?)\s*\|\s*(?P<notes>.*?)\s*\|$"
    )

    for line in tracker_path.read_text(encoding="utf-8").splitlines():
        match = pattern.match(line)
        if match and match.group("id") == post_id:
            return {key: value.strip() for key, value in match.groupdict().items()}

    return None


def validate_tracker_alignment(args, prompt_meta: dict[str, str]):
    """Block accidental generation against a non-matching canonical social-media spec."""
    if args.type != "social-media":
        return

    tracker_row = load_tracker_row(args.post_id)
    if tracker_row is None:
        return

    tracker_ratio = tracker_row["ratio"]
    prompt_ratio = prompt_meta.get("ratio")
    prompt_channel = prompt_meta.get("channel")
    tracker_channel = tracker_row["channel"]

    mismatch_messages = []

    if tracker_ratio and tracker_ratio != args.ratio:
        mismatch_messages.append(
            f"tracker ratio is {tracker_ratio}, but --ratio was {args.ratio}"
        )

    if prompt_ratio and prompt_ratio != args.ratio:
        mismatch_messages.append(
            f"prompt frontmatter ratio is {prompt_ratio}, but --ratio was {args.ratio}"
        )

    if prompt_channel and prompt_channel != tracker_channel:
        mismatch_messages.append(
            f"prompt frontmatter channel is {prompt_channel}, but tracker channel is {tracker_channel}"
        )

    if mismatch_messages and not args.allow_tracker_mismatch:
        print("Error: requested generation does not match the canonical post spec.")
        for message in mismatch_messages:
            print(f"  - {message}")
        print("Fix the tracker/prompt metadata first, or re-run with --allow-tracker-mismatch for an experimental variant.")
        print("If you use --allow-tracker-mismatch, do not mark the tracker row as image-ready unless the canonical spec is updated too.")
        sys.exit(1)

    if mismatch_messages:
        print("Warning: generating an explicit tracker mismatch variant.")
        for message in mismatch_messages:
            print(f"  - {message}")
        print("Reminder: log the asset in the registry, but keep the post-tracker row unchanged unless you update the canonical post spec.")
        print()


def append_to_generation_log(entry: str):
    """Append a line to projects/image-generation/generation-log.md."""
    log_path = VAULT_ROOT / "projects" / "image-generation" / "generation-log.md"
    today = datetime.now().strftime("%Y-%m-%d")
    today_header = f"## {today}"

    if not log_path.exists():
        return

    content = log_path.read_text(encoding="utf-8")

    if today_header in content:
        # Append under existing today section
        insert_after = content.index(today_header) + len(today_header)
        content = content[:insert_after] + f"\n{entry}" + content[insert_after:]
    else:
        # Add new today section before the closing comment
        new_section = f"\n{today_header}\n{entry}\n"
        if "<!-- Entries appended below" in content:
            content = content.replace("<!-- Entries appended below by generate_image.py -->",
                                      f"<!-- Entries appended below by generate_image.py -->{new_section}")
        else:
            content += new_section

    log_path.write_text(content, encoding="utf-8")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Generate image via fal.ai nano-banana-2")
    parser.add_argument("--post-id", required=True, help="Post ID (e.g. B-001) or article slug")
    parser.add_argument("--prompt", help="Image generation prompt text")
    parser.add_argument("--prompt-file", help="Path to .md file containing the prompt")
    parser.add_argument("--ratio", required=True, choices=["1:1", "3:4", "9:16", "16:9"],
                        help="Aspect ratio")
    parser.add_argument("--type", default="social-media", choices=["social-media", "article"],
                        help="Output type (default: social-media)")
    parser.add_argument("--allow-tracker-mismatch", action="store_true",
                        help="Allow experimental social-media variants that do not match post-tracker metadata")
    parser.add_argument("--category", default=None,
                        help="Category folder override (auto-detected from post ID prefix if omitted)")
    parser.add_argument("--airtable", action="store_true",
                        help="Auto-update Airtable record with image URL attachment")
    parser.add_argument("--version", type=int, default=None,
                        help="Force version number (skip auto-detection)")
    parser.add_argument("--allow-inline-prompt", action="store_true",
                        help="Allow --prompt without --prompt-file for social-media posts")
    parser.add_argument("--slide", type=int, default=None,
                        help="Carousel slide number (1-based). Changes filename to {POST-ID}-s{N:02d}-{ratio}-v{version}.png. "
                             "Slide 1 sets Image Preview in Airtable (main banner). All slides skip Image 3:4/9:16 URL fields.")
    parser.add_argument("--ref-image", action="append", dest="ref_images", metavar="PATH",
                        help="Local image file to pass as a reference to the model (can be repeated for multiple refs). "
                             "Example: --ref-image outputs/commercials/2026-04-04/COMM-20260404-001/Dress_reference.png")
    args = parser.parse_args()

    if args.slide is not None and not (1 <= args.slide <= 6):
        parser.error(f"--slide must be between 1 and 6. Got --slide {args.slide}.")

    # Early validation: W-prefix post IDs require --category
    if not args.category and args.post_id[0].upper() == "W":
        print("Error: Weekly plan post IDs (W-prefix) require --category flag.")
        print("  Example: --category beauty")
        sys.exit(1)

    # Load prompt and validate canonical metadata before hitting the API.
    prompt, negative_prompt, prompt_meta = load_prompt(args)
    validate_tracker_alignment(args, prompt_meta)
    prompt_for_airtable = json.dumps({"prompt": prompt, "negative_prompt": negative_prompt}, ensure_ascii=False, indent=2)

    # SOP Step 3 gate: social media posts must use --prompt-file
    if args.type == "social-media" and args.prompt and not args.prompt_file:
        if not args.allow_inline_prompt:
            print("Error: Social media posts require --prompt-file (save prompt before generation).")
            print("  Save to: outputs/prompts/social-media/YYYY-MM-DD/[POST-ID]-prompt.md")
            print("  Or add --allow-inline-prompt to bypass.")
            sys.exit(1)

    # Validate API key
    if not os.environ.get("FAL_KEY"):
        print("Error: FAL_KEY environment variable not set.")
        print("  export FAL_KEY=your_api_key_here")
        sys.exit(1)

    # Resolve paths
    today = datetime.now().strftime("%Y-%m-%d")
    category = args.category or resolve_category(args.post_id)
    ratio_slug = RATIO_SLUG[args.ratio]
    dimensions = RATIO_DIMENSIONS[args.ratio]

    output_dir = VAULT_ROOT / "outputs" / "images" / args.type / today / category
    output_dir.mkdir(parents=True, exist_ok=True)

    version = args.version if args.version is not None else get_next_version(output_dir, args.post_id, ratio_slug, slide=args.slide)
    if args.slide is not None:
        filename = f"{args.post_id}-s{args.slide:02d}-{ratio_slug}-v{version}.png"
    else:
        filename = f"{args.post_id}-{ratio_slug}-v{version}.png"
    output_path = output_dir / filename
    relative_path = output_path.relative_to(VAULT_ROOT)

    print(f"Generating: {args.post_id} | {args.ratio} | {args.type}")
    print(f"Output: {relative_path}")
    print(f"Model: fal-ai/nano-banana-2 | thinking: high | {dimensions['width']}x{dimensions['height']}")
    print(f"Prompt: {len(prompt)} chars")
    if negative_prompt:
        print(f"Negative prompt: {len(negative_prompt)} chars")
    else:
        print("Negative prompt: none")
    print()

    # ---------------------------------------------------------------------------
    # fal.ai API call
    # NOTE: Parameter names below match the nano-banana-2 API schema.
    # Verify at https://fal.ai/models/fal-ai/nano-banana-2 if the model updates.
    # ---------------------------------------------------------------------------

    # Prepend orientation instruction — nano-banana-2 thinking model infers
    # output dimensions from the prompt, so we lock the frame format explicitly.
    orientation_prefix = RATIO_ORIENTATION_PREFIX.get(args.ratio, "")
    prompt_with_orientation = orientation_prefix + prompt

    # Upload reference images to fal.ai CDN so the model can access them
    reference_image_urls = []
    if args.ref_images:
        print(f"Uploading {len(args.ref_images)} reference image(s) to fal.ai CDN...")
        for ref_path_str in args.ref_images:
            ref_path = Path(ref_path_str)
            if not ref_path.exists():
                print(f"Warning: ref-image not found, skipping: {ref_path_str}")
                continue
            try:
                ref_url = fal_client.upload_file(str(ref_path))
                reference_image_urls.append(ref_url)
                print(f"  Uploaded: {ref_path.name} -> {ref_url}")
            except Exception as e:
                print(f"  Warning: failed to upload ref-image {ref_path.name} — {e}")
        print()

    api_arguments: dict = {
        "prompt": prompt_with_orientation,
        "thinking_level": "high",
        "image_size": {
            "width": dimensions["width"],
            "height": dimensions["height"],
        },
        "num_images": 1,
    }
    if negative_prompt:
        api_arguments["negative_prompt"] = negative_prompt
    if reference_image_urls:
        api_arguments["reference_image_urls"] = reference_image_urls
        print(f"Reference images: {len(reference_image_urls)} passed to model")

    try:
        result = fal_client.run(
            "fal-ai/nano-banana-2",
            arguments=api_arguments,
        )
    except Exception as e:
        print(f"Error: fal.ai API call failed — {e}")
        sys.exit(1)

    # Extract image URL from result
    try:
        image_url = result["images"][0]["url"]
        fal_request_id = result.get("request_id", "unknown")
    except (KeyError, IndexError) as e:
        print(f"Error: unexpected API response format — {e}")
        print(f"Raw response: {result}")
        sys.exit(1)

    # Download image
    print(f"Downloading from: {image_url}")
    response = requests.get(image_url, timeout=60)
    response.raise_for_status()

    output_path.write_bytes(response.content)
    file_size_kb = output_path.stat().st_size // 1024
    print(f"Saved: {relative_path} ({file_size_kb} KB)")

    # ---------------------------------------------------------------------------
    # Upload to Cloudflare R2 (permanent public URL)
    # ---------------------------------------------------------------------------
    r2_public_url = None
    r2_access_key = os.environ.get("CloudFlare_Access_ID")
    r2_secret_key = os.environ.get("CloudFlare_Secret_Key")
    r2_endpoint = os.environ.get("CloudFlare_EndPoint_URL")
    r2_public_base = os.environ.get("CloudFlare_Public_URL", "").rstrip("/")
    r2_bucket = "genlabs"

    if r2_access_key and r2_secret_key and r2_endpoint:
        try:
            import boto3
            s3 = boto3.client(
                "s3",
                endpoint_url=r2_endpoint,
                aws_access_key_id=r2_access_key,
                aws_secret_access_key=r2_secret_key,
                region_name="auto",
            )
            r2_key = f"social-media/images/{today}/{category}/{filename}"
            s3.upload_file(
                str(output_path), r2_bucket, r2_key,
                ExtraArgs={"ContentType": "image/png"},
            )
            r2_public_url = f"{r2_public_base}/{r2_key}"
            print(f"R2 uploaded: {r2_public_url}")
        except ImportError:
            print("Warning: boto3 not installed — skipping R2 upload (pip install boto3)")
        except Exception as e:
            print(f"Warning: R2 upload failed — {e}")
    else:
        print("R2 credentials not found in .env — skipping upload")

    # Log to generation-log.md
    url_suffix = f" | r2: {r2_public_url}" if r2_public_url else ""
    log_entry = (
        f"- [{args.post_id}] {args.ratio} -> {filename} | "
        f"status: ok | fal-request-id: {fal_request_id}{url_suffix}"
    )
    append_to_generation_log(log_entry)

    print()
    print("Done.")
    print(f"  File:     {relative_path}")
    if r2_public_url:
        print(f"  R2 URL:   {r2_public_url}")
    print(f"  Request:  {fal_request_id}")
    print()
    print("Next steps:")
    print("  1. Review the image")
    if args.allow_tracker_mismatch and args.type == "social-media":
        print("  2. If approved: append to registry only; do not update post-tracker.md unless the canonical post spec now matches this asset")
    else:
        print("  2. If approved: update post-tracker.md status -> image, add filename + date")
    print("  3. Append row to projects/image-generation/registry.md")
    print("  4. git add outputs/ && git commit && git push")

    # ---------------------------------------------------------------------------
    # Airtable auto-update (optional — requires --airtable flag)
    # Uses R2 permanent URL for image attachment (not fal.ai temp URL)
    # ---------------------------------------------------------------------------
    # Print carousel slide URL prominently for easy collection after parallel runs
    if args.slide is not None and r2_public_url:
        print(f"\nSLIDE {args.slide} URL: {r2_public_url}")
        if args.slide == 1:
            print(
                "\nCAROUSEL: Slide 1 URL written to Airtable (Slide 1 URL field + Image Preview).\n"
                "  Slides 2-N must be generated before marking image-review.\n"
                "  Run with --slide 2, --slide 3, etc. (max --slide 6).\n"
                "  Each slide writes automatically to its own Slide N URL field in Airtable.\n"
                "  Set status=image-review only after ALL slide fields are populated."
            )

    if args.airtable:
        airtable_token = os.environ.get("Airtable_Token")
        if not airtable_token:
            print("\nWarning: Airtable_Token not found in .env — skipping Airtable update")
        elif not r2_public_url:
            print("\nWarning: No R2 URL available — skipping Airtable image attachment")
        else:
            base_id = "appyBRn0yYB5UufOu"
            table_id = "tblJmoiokkAtTwSOW"
            fld_image_preview = "fldQNb6Fd264KXutx"
            fld_image_file = "fldAMe9xVWvsp66r8"
            fld_status = "fldt77P1nKo7ex5yh"
            fld_generated_date = "fldXKNTihoNT0xOM1"
            fld_version = "fldyXKyxDGc5HYDVp"
            fld_json_prompt = "fldzSruJPvHtOaRXo"

            # Carousel slide-specific URL fields (Slide 1–6)
            SLIDE_FIELD_IDS = {
                1: "fldAmzRTgneFpz3Za",  # Slide 1 URL
                2: "fldb4GRzu69BhbGV1",  # Slide 2 URL
                3: "flds0rX09YFiwUGxy",  # Slide 3 URL
                4: "fldRsZ8CcFPSli5bf",  # Slide 4 URL
                5: "fldg8kHGsXPSHudOq",  # Slide 5 URL
                6: "fld5vxguCjGIyon41",  # Slide 6 URL
            }

            # Ratio-specific image URL fields — used for single-image posts only
            # Carousel slides never write to these fields (they use Slide URLs instead)
            image_url_fields = {
                "3:4": "fldqb4dLbH4hAfqzq",
                "9:16": "fldKK6QN7gKPvQl9n",
            }

            headers = {
                "Authorization": f"Bearer {airtable_token}",
                "Content-Type": "application/json",
            }
            search_url = f"https://api.airtable.com/v0/{base_id}/{table_id}"
            search_resp = requests.get(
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

                    if args.slide is not None:
                        # Carousel slide mode:
                        # - All slides: write R2 URL to the dedicated Slide N URL field
                        # - Slide 1 only: also set Image Preview (main banner / gallery cover)
                        # - Never write to Image 3:4/9:16 URL fields (those are for single-image posts)
                        update_data: dict = {
                            "fields": {
                                fld_image_file: filename,
                                fld_status: "generating",
                                fld_generated_date: today,
                                fld_version: version,
                                fld_json_prompt: prompt_for_airtable,
                            }
                        }
                        slide_field_id = SLIDE_FIELD_IDS.get(args.slide)
                        if slide_field_id:
                            update_data["fields"][slide_field_id] = r2_public_url
                        if args.slide == 1:
                            # Main banner — also set as the gallery preview/cover
                            update_data["fields"][fld_image_preview] = [{"url": r2_public_url, "filename": filename}]
                    else:
                        # Single-image post mode (original behavior)
                        update_data = {
                            "fields": {
                                fld_image_preview: [{"url": r2_public_url, "filename": filename}],
                                fld_image_file: filename,
                                fld_status: "generating",
                                fld_generated_date: today,
                                fld_version: version,
                                fld_json_prompt: prompt_for_airtable,
                            }
                        }
                        image_url_field = image_url_fields.get(args.ratio)
                        if image_url_field:
                            update_data["fields"][image_url_field] = r2_public_url

                    update_resp = requests.patch(update_url, headers=headers, json=update_data, timeout=30)
                    if update_resp.status_code == 200:
                        if args.slide is not None:
                            banner_note = " + Image Preview (banner)" if args.slide == 1 else ""
                            print(f"\nAirtable updated: {args.post_id} slide {args.slide}{banner_note} -> Slide {args.slide} URL + status=generating, version={version}")
                        else:
                            print(f"\nAirtable updated: {args.post_id} -> image attached via R2, status=generating, version={version}")
                    else:
                        print(f"\nWarning: Airtable update failed ({update_resp.status_code}): {update_resp.text}")
                else:
                    print(f"\nWarning: Post ID '{args.post_id}' not found in Airtable")
            else:
                print(f"\nWarning: Airtable search failed ({search_resp.status_code})")


if __name__ == "__main__":
    main()
