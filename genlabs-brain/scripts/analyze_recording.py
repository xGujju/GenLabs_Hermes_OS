#!/usr/bin/env python3
"""
GenLabs Screen Recording Analyzer — Gemini 2.5 Pro

Analyzes a 9:16 screen recording of the GenLabs app to extract structured
metadata for driving the voiceover script and Remotion overlay timing.

Usage:
  python scripts/analyze_recording.py --input path/to/recording.mp4 --post-id SC-001

Output:
  outputs/screencast-ads/{post_id}/analysis.json

Auth:
  GEMINI_API_KEY loaded from .env at vault root.
  pip install google-generativeai
"""

import argparse
import json
import os
import sys
import time
from pathlib import Path

# .env loading (standard vault pattern)
_env_path = Path(__file__).parent.parent / ".env"
if _env_path.exists():
    for _line in _env_path.read_text().splitlines():
        _line = _line.strip()
        if _line and not _line.startswith("#") and "=" in _line:
            _k, _v = _line.split("=", 1)
            os.environ.setdefault(_k.strip(), _v.strip())

try:
    import google.generativeai as genai
except ImportError:
    print("Error: google-generativeai not installed. Run: pip install google-generativeai")
    sys.exit(1)

VAULT_ROOT = Path(__file__).parent.parent

ANALYSIS_PROMPT = """
You are analyzing a screen recording of the GenLabs AI image generation app.

GenLabs is a Thai AI product photography tool: users upload a product photo and
the AI generates 500+ creative styles (commercial, lifestyle, luxury, pop art, etc.)
automatically. The platform serves Thai brands and creators.

Watch this screen recording carefully and extract the following information as JSON.
Be precise about timestamps.

Return ONLY valid JSON with this exact structure:
{
  "product_type": "string — what product was uploaded (e.g. 'supplement bottle', 'food packaging', 'skincare cream', 'fashion item')",
  "product_detail": "string — specific detail about the product if visible (e.g. 'whey protein powder tub', 'Thai green curry paste jar')",
  "feature_shown": "string — what GenLabs feature is being demonstrated (usually 'AI product photography generation')",
  "output_count": "number — how many generated images are shown in the reveal section (estimate if exact count not visible)",
  "output_styles": ["array of style names visible, e.g. 'studio white', 'lifestyle outdoor', 'luxury dark'"],
  "key_moments": [
    {"timestamp_sec": 0.0, "event": "recording_start"},
    {"timestamp_sec": X.X, "event": "upload_start", "description": "user opens/starts upload"},
    {"timestamp_sec": X.X, "event": "generation_start", "description": "AI starts generating"},
    {"timestamp_sec": X.X, "event": "reveal_start", "description": "first generated images appear"},
    {"timestamp_sec": X.X, "event": "recording_end"}
  ],
  "static_segments": [
    {"start_sec": X.X, "end_sec": X.X, "reason": "ai_processing_wait"}
  ],
  "duration_sec": "number — total recording duration in seconds",
  "suggested_hook": "string — a raw Thai hook idea based on what was shown (pain point + GenLabs solution angle)",
  "category": "string — one of: beauty, supplements, food, fashion, home, tech"
}

Rules:
- All timestamps must be in seconds (float)
- If a moment is not visible, estimate based on context
- suggested_hook must be in Thai
- Be specific about product_type — never say just 'product'
- static_segments: list every time range (5+ seconds) where the screen is visually idle or barely changing
  (e.g. waiting for AI to process, blank transitions, loading spinners with no other activity)
- If there are no static segments, return an empty array: "static_segments": []
"""

REQUIRED_FIELDS = ["product_type", "key_moments", "suggested_hook", "category"]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Analyze a GenLabs screen recording with Gemini 2.5 Pro"
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to the screen recording file (mp4 or mov)",
    )
    parser.add_argument(
        "--post-id",
        required=True,
        help="Post ID for this screencast ad (e.g. SC-001)",
    )
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Output directory (default: outputs/screencast-ads/{post_id}/)",
    )
    return parser.parse_args()


def validate_inputs(input_path: Path):
    """Validate API key and input file."""
    if not os.environ.get("GEMINI_API_KEY"):
        print("Error: GEMINI_API_KEY not set.")
        print("Add GEMINI_API_KEY=your_key to the .env file at the vault root.")
        sys.exit(1)

    if not input_path.exists():
        print(f"Error: Input file not found: {input_path}")
        sys.exit(1)

    suffix = input_path.suffix.lower()
    if suffix not in (".mp4", ".mov"):
        print(f"Warning: Unexpected file format '{suffix}'. Expected .mp4 or .mov.")
        print("Proceeding — Gemini may still be able to process it.")


def upload_recording(input_path: Path) -> object:
    """Upload the recording to Gemini File API and wait for processing."""
    print(f"Uploading {input_path.name} to Gemini File API...")
    video_file = genai.upload_file(path=str(input_path))

    print("Waiting for file processing...")
    while video_file.state.name == "PROCESSING":
        time.sleep(3)
        video_file = genai.get_file(video_file.name)

    if video_file.state.name == "FAILED":
        print(f"Error: File processing failed: {video_file.state.name}")
        sys.exit(1)

    print("File ready.")
    return video_file


def analyze_with_gemini(video_file: object) -> str:
    """Send the video to Gemini 2.5 Pro and return the raw response text."""
    print("Sending to Gemini 2.5 Pro for analysis...")
    model = genai.GenerativeModel("gemini-2.5-pro")
    try:
        response = model.generate_content(
            [video_file, ANALYSIS_PROMPT],
            request_options={"timeout": 120},
        )
    except Exception as e:
        if "timeout" in str(e).lower() or "deadline" in str(e).lower():
            print("Error: Request timed out.")
            print("The recording may be too long. Try a shorter clip, or retry.")
            sys.exit(1)
        raise
    return response.text


def extract_json(raw_text: str) -> dict:
    """Strip markdown fences and parse JSON from Gemini response."""
    text = raw_text.strip()

    # Strip markdown code fences if present
    if text.startswith("```"):
        lines = text.splitlines()
        # Drop the opening fence line (```json or ```)
        lines = lines[1:]
        # Drop the closing fence line
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines).strip()

    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        print(f"Error: Could not parse JSON from Gemini response. ({e})")
        print("\n--- Raw Gemini response ---")
        print(raw_text)
        print("--- End raw response ---")
        sys.exit(1)

    # Validate required fields
    missing = [f for f in REQUIRED_FIELDS if f not in data]
    if missing:
        print(f"Error: Response missing required fields: {missing}")
        print("\n--- Raw Gemini response ---")
        print(raw_text)
        print("--- End raw response ---")
        sys.exit(1)

    return data


def format_key_moments(key_moments: list) -> str:
    """Format key moments for the summary line."""
    labels = {
        "upload_start": "upload",
        "generation_start": "generate",
        "reveal_start": "reveal",
    }
    parts = []
    for moment in key_moments:
        event = moment.get("event", "")
        if event in labels:
            ts = moment.get("timestamp_sec", "?")
            parts.append(f"{labels[event]}@{ts}s")
    return "  ".join(parts) if parts else "n/a"


def print_summary(post_id: str, data: dict, output_path: Path):
    """Print a concise analysis summary."""
    product = data.get("product_type", "unknown")
    detail = data.get("product_detail", "")
    product_display = f"{product} ({detail})" if detail else product

    print()
    print("Analysis complete")
    print(f"Post ID:      {post_id}")
    print(f"Product:      {product_display}")
    print(f"Category:     {data.get('category', 'unknown')}")
    print(f"Duration:     {data.get('duration_sec', 'unknown')}s")
    print(f"Key moments:  {format_key_moments(data.get('key_moments', []))}")
    print(f"Output count: {data.get('output_count', 'unknown')} images")
    print(f"Saved:        {output_path.relative_to(VAULT_ROOT)}")


def main():
    args = parse_args()

    input_path = Path(args.input).resolve()
    post_id = args.post_id

    if args.output_dir:
        output_dir = Path(args.output_dir).resolve()
    else:
        output_dir = VAULT_ROOT / "outputs" / "screencast-ads" / post_id

    validate_inputs(input_path)

    genai.configure(api_key=os.environ["GEMINI_API_KEY"])

    output_dir.mkdir(parents=True, exist_ok=True)

    video_file = upload_recording(input_path)

    try:
        raw_text = analyze_with_gemini(video_file)
    finally:
        # Always clean up the uploaded file, even on failure
        try:
            genai.delete_file(video_file.name)
        except Exception:
            pass  # Best-effort cleanup

    data = extract_json(raw_text)

    output_path = output_dir / f"{post_id}_Analysis.json"
    output_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

    print_summary(post_id, data, output_path)


if __name__ == "__main__":
    main()
