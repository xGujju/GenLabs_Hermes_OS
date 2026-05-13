#!/usr/bin/env python3
"""
GenLabs Voiceover Generator

Reads analysis.json from the Gemini analysis step, generates a Thai voiceover
script via Claude API, then produces audio + word timestamps via ElevenLabs on fal.ai.

Usage:
  python scripts/generate_voiceover.py --post-id SC-001

Reads:  outputs/screencast-ads/{post_id}/analysis.json
Writes: outputs/screencast-ads/{post_id}/script.json
        outputs/screencast-ads/{post_id}/voiceover.mp3
        outputs/screencast-ads/{post_id}/word_timestamps.json

Auth:
  ANTHROPIC_API_KEY — Claude API (loaded from .env)
  FAL_KEY           — fal.ai / ElevenLabs TTS (loaded from .env)
"""

import argparse
import json
import os
import subprocess
import sys
import urllib.request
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
    import openai
except ImportError:
    print("Error: openai not installed. Run: pip install openai")
    sys.exit(1)

try:
    import fal_client
except ImportError:
    print("Error: fal-client not installed. Run: pip install fal-client")
    sys.exit(1)

VAULT_ROOT = Path(__file__).parent.parent

SYSTEM_PROMPT = """You are writing a TikTok-style Thai voiceover for a GenLabs screencast ad.

This is spoken conversation, not written copy. Write as if a real person is talking to a friend — casual, natural, energetic. The listener should feel like they are watching over someone's shoulder as they discover something genuinely useful.

Script style rules:
- Conversational and natural — sounds like real spoken Thai, not a corporate announcement
- Pain-first: open with a real struggle the audience has lived (day-to-day frustration with content, not abstract)
- No bullet-point narration — never list features one by one; weave them in as natural spoken reactions
- No robotic Thai, no formal connectors (ประการที่, นอกจากนี้), no numbered talking points
- Message flow: Pain → Speed → Output → Business Result — but told as a story, not a structure
- Don't list English format names (Motion, Action, Flash Sale, etc.) — Thai audiences don't understand these; describe outputs in plain Thai instead (e.g. "ได้หลายแบบเลย สวยมาก" not "ได้ทั้ง Motion ทั้ง Action")
- Don't read app UI text aloud as a reaction — "Ads Ready!" is a screen notification, not a human reaction; react like a real person seeing fast beautiful results appear, not a screen reader narrating interface text; genuine reaction examples: "โอ้โห เร็วมาก ออกมาแล้ว ดูสิ สวยมาก"
- Never use the ฿ symbol — TTS engines skip it and say bare numbers with no currency; always write "99 บาท" or "3,000 บาท" instead of "฿99" or "฿3,000"

GenLabs selling points — delivered as natural spoken reactions, not a list:
- Speed: create professional visuals in under 1 minute, no waiting days
- Quality: beautiful, studio-quality, professional output — looks expensive
- Price: starts at 99 บาท — cheaper than one product photoshoot (3,000–15,000 บาท)
- Simplicity: just upload and click — no designer needed, no design skill required
- Scale: one photo → 500+ creative styles, more visuals without more cost

You will receive a JSON analysis of a screen recording and write a voiceover script."""


def validate_env() -> None:
    """Check required env vars exist before doing any work."""
    missing = []
    if not os.environ.get("OpenRouter_Key"):
        missing.append("OpenRouter_Key")
    if not os.environ.get("FAL_KEY"):
        missing.append("FAL_KEY")

    if missing:
        print("Error: Missing required API keys in environment or .env file:")
        for key in missing:
            print(f"  {key}")
        print()
        print("Add them to your .env file at the vault root:")
        for key in missing:
            print(f"  {key}=your_key_here")
        print()
        print("Note: Script uses OpenRouter_Key to call claude-sonnet-4-6 via OpenRouter.")
        sys.exit(1)


def build_output_dir(post_id: str, output_dir_override: str | None) -> Path:
    if output_dir_override:
        return Path(output_dir_override)
    return VAULT_ROOT / "outputs" / "screencast-ads" / post_id


def load_analysis(output_dir: Path, post_id: str) -> dict:
    analysis_path = output_dir / f"{post_id}_Analysis.json"
    if not analysis_path.exists():
        print(f"Error: {post_id}_Analysis.json not found at {analysis_path}")
        print("Run analyze_recording.py first to generate the analysis.")
        sys.exit(1)
    return json.loads(analysis_path.read_text(encoding="utf-8"))


def build_user_prompt(analysis: dict) -> str:
    """Build the Claude user prompt for script generation."""
    full_duration_sec = float(analysis.get("duration_sec", 60))
    cut_duration_sec = float(analysis.get("cut_duration_sec", full_duration_sec))
    duration_sec = cut_duration_sec

    # Find reveal moment
    reveal_sec = duration_sec * 0.6
    key_moments = analysis.get("key_moments", [])
    for moment in key_moments:
        if moment.get("event") in ("reveal_start", "reveal", "results_appear"):
            reveal_sec = moment.get("timestamp_sec", reveal_sec)
            break

    return f"""Based on this screen recording analysis, write a Thai voiceover script for a GenLabs TikTok-style social video.

Analysis:
{json.dumps(analysis, ensure_ascii=False, indent=2)}

Requirements:
- Total duration: approximately {duration_sec:.0f} seconds (this is the edited video length after cutting dead/waiting time)
- Structure your script as 4 segments: hook, demo, reveal, cta
- Write as if speaking, not writing — natural pauses are fine; the script must feel like a real person talking, not a voiceover agency script
- Avoid: starting sentences with lists, formal connectors (ประการที่, นอกจากนี้), numbered talking points, bullet-point style delivery

hook (0s to ~5s):
- Must open with a specific, real pain the audience has lived — NOT a generic "เคยมีปัญหา..." opener
- Real pains to draw from: paying an expensive photographer every time / trying to prompt AI tools and the images don't come out beautiful / seeing competitors post every day while you fall behind / hiring a designer is too costly and slow
- No greeting — do NOT start with "สวัสดี" or any intro formality; cut straight to the pain
- Max 15 words, punchy

demo (~5s to {int(reveal_sec)}s):
- Narrate what's happening on screen as if you're watching over your own shoulder
- "ลองดูเลย... อัปโหลดรูปสินค้า... เลือกสไตล์... แค่คลิก... รอแป๊บนึง..."
- Make it feel effortless — the viewer should feel "I could do this"

reveal (starts at {int(reveal_sec)}s):
- Emotional payoff — react to each image appearing as if seeing it for the first time
- As each image fills the screen, drop one conversational selling reaction — spread them out naturally:
  (1) Visual quality: react with genuine surprise — สวยมากเลย / ดูดีมาก / ระดับโปรเลย / ภาพแบบนี้ดูแพงมาก
  (2) Speed + ease: แค่คลิกเดียว ก็ได้แล้ว / ไม่กี่วินาที / ไม่ต้องรอช่างภาพ
  (3) Affordability: ถ้าจ้างช่างภาพ ต้องจ่าย 3,000–15,000 บาทต่อครั้ง / 99 บาท แต่ได้ภาพแบบนี้
  (4) No designer needed: ไม่ต้องจ้างนักออกแบบ / ใครก็ทำได้ / ไม่ต้องมีทักษะอะไรเลย
- Do NOT list all four in sequence — weave them naturally across the reveal images

cta (last 5-6 seconds):
- Simple, warm close: "ลองได้เลยที่ genlabs.in.th เริ่มต้นแค่ 99 บาท"

Return ONLY valid JSON with this exact structure:
{{
  "segments": [
    {{"type": "hook", "start_sec": 0, "text": "Thai text here"}},
    {{"type": "demo", "start_sec": 5, "text": "Thai text here"}},
    {{"type": "reveal", "start_sec": {int(reveal_sec)}, "text": "Thai text here"}},
    {{"type": "cta", "start_sec": {int(duration_sec - 6)}, "text": "Thai text here"}}
  ],
  "full_text": "Complete Thai script as one string — all segments joined naturally"
}}

Rules:
- All text must be in Thai (can include product/platform names in English)
- hook must be punchy, max 15 words, NO สวัสดี or greeting
- full_text should flow naturally when spoken aloud
- Timing in start_sec must match the key_moments timestamps from the analysis"""


def generate_script(analysis: dict) -> dict:
    """Call Claude (via OpenRouter) to write the Thai voiceover script."""
    client = openai.OpenAI(
        api_key=os.environ["OpenRouter_Key"],
        base_url="https://openrouter.ai/api/v1",
        default_headers={"HTTP-Referer": "https://genlabs.in.th"},
    )

    user_prompt = build_user_prompt(analysis)

    print("Generating Thai script via OpenRouter (claude-sonnet-4-6)...")
    try:
        response = client.chat.completions.create(
            model="anthropic/claude-sonnet-4-6",
            max_tokens=2048,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
        )
    except openai.APIError as e:
        print(f"OpenRouter API error: {e}")
        sys.exit(1)

    raw_response = response.choices[0].message.content.strip()

    # Strip markdown fences if present
    if raw_response.startswith("```"):
        lines = raw_response.splitlines()
        # Drop first line (```json or ```) and last line (```)
        inner_lines = []
        in_block = False
        for line in lines:
            if line.startswith("```") and not in_block:
                in_block = True
                continue
            if line.startswith("```") and in_block:
                break
            if in_block:
                inner_lines.append(line)
        raw_response = "\n".join(inner_lines)

    try:
        script = json.loads(raw_response)
    except json.JSONDecodeError as e:
        print(f"JSON parse error from Claude response: {e}")
        print("Raw response:")
        sys.stdout.buffer.write(raw_response.encode("utf-8"))
        print()
        sys.exit(1)

    # Validate required fields
    required_keys = ["segments", "full_text"]
    for key in required_keys:
        if key not in script:
            print(f"Error: Claude response missing required field '{key}'")
            print("Raw response:")
            sys.stdout.buffer.write(raw_response.encode("utf-8"))
            print()
            sys.exit(1)

    if not isinstance(script["segments"], list) or len(script["segments"]) == 0:
        print("Error: Claude response 'segments' must be a non-empty list")
        sys.exit(1)

    return script


def generate_audio(script: dict, voice: str, output_dir: Path) -> dict:
    """Call ElevenLabs via fal.ai, download MP3, save word timestamps."""
    full_text = script["full_text"]
    print(f"Generating audio via ElevenLabs (voice: {voice})...")

    try:
        result = fal_client.subscribe(
            "fal-ai/elevenlabs/tts/eleven-v3",
            arguments={
                "text": full_text,
                "voice": voice,
                "language_code": "th",
                "timestamps": True,
            },
            with_logs=True,
        )
    except Exception as e:
        print(f"fal.ai error: {e}")
        print("Check that FAL_KEY is correct and your fal.ai account has access to ElevenLabs.")
        sys.exit(1)

    # Download MP3
    audio_url = result["audio"]["url"]
    mp3_path = output_dir / "voiceover.mp3"
    print(f"Downloading audio from {audio_url}...")
    try:
        urllib.request.urlretrieve(audio_url, mp3_path)
    except Exception as e:
        print(f"Error downloading audio: {e}")
        sys.exit(1)

    # Save word timestamps
    word_timestamps = result.get("word_timestamps", [])
    timestamps_path = output_dir / "word_timestamps.json"
    timestamps_path.write_text(
        json.dumps(word_timestamps, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    return {"mp3_path": mp3_path, "word_timestamps": word_timestamps, "audio_url": audio_url}


FFPROBE_PATH = (
    r"C:\Users\USER\AppData\Local\Microsoft\WinGet\Packages"
    r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\ffmpeg-8.1-full_build\bin\ffprobe.exe"
)


def get_audio_duration(mp3_path: Path) -> float:
    """Get audio duration in seconds using ffprobe."""
    from pathlib import Path as _Path
    ffprobe = FFPROBE_PATH if _Path(FFPROBE_PATH).exists() else "ffprobe"
    try:
        result = subprocess.run(
            [
                ffprobe,
                "-v", "quiet",
                "-print_format", "json",
                "-show_format",
                str(mp3_path),
            ],
            capture_output=True,
            text=True,
        )
        data = json.loads(result.stdout)
        return float(data["format"]["duration"])
    except FileNotFoundError:
        return None
    except (json.JSONDecodeError, KeyError, ValueError):
        return None


def estimate_duration_from_timestamps(word_timestamps: list) -> float:
    """Fallback: estimate duration from last word end time."""
    if not word_timestamps:
        return 0.0
    last = word_timestamps[-1]
    return float(last.get("end", last.get("end_sec", 0.0)))


def count_words(script: dict) -> int:
    """Count words across all segment texts."""
    total = 0
    for segment in script.get("segments", []):
        text = segment.get("text", "")
        # Thai doesn't use spaces, count by characters / 3 as rough proxy
        # but also count space-separated tokens for mixed text
        tokens = text.split()
        total += len(tokens) if tokens else max(1, len(text) // 3)
    return total


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate Thai voiceover script + audio for a GenLabs screencast ad"
    )
    parser.add_argument("--post-id", required=True, help="Post ID, e.g. SC-001")
    parser.add_argument("--voice", default="Aria", help="ElevenLabs voice name (default: Aria)")
    parser.add_argument("--output-dir", help="Override output directory path")
    parser.add_argument("--skip-script", action="store_true",
                        help="Skip script generation — use existing script.json as-is")
    args = parser.parse_args()

    validate_env()

    output_dir = build_output_dir(args.post_id, args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    script_path = output_dir / "script.json"

    if args.skip_script:
        if not script_path.exists():
            print(f"Error: --skip-script requires an existing script.json at {script_path}")
            sys.exit(1)
        script = json.loads(script_path.read_text(encoding="utf-8"))
        print(f"Using existing script from {script_path}")
    else:
        # Step 1: Load analysis
        analysis = load_analysis(output_dir, args.post_id)

        # Step 2: Generate script via Claude
        script = generate_script(analysis)
        script_path.write_text(json.dumps(script, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Script saved to {script_path}")

    # Step 3: Generate audio via ElevenLabs on fal.ai
    audio_result = generate_audio(script, args.voice, output_dir)

    # Step 4: Measure audio duration
    mp3_path = audio_result["mp3_path"]
    duration = get_audio_duration(mp3_path)

    if duration is None:
        print("Warning: ffprobe not found — estimating duration from word timestamps")
        duration = estimate_duration_from_timestamps(audio_result["word_timestamps"])

    # Save duration
    duration_path = output_dir / "audio_duration.json"
    duration_path.write_text(
        json.dumps({"duration_sec": round(duration, 1)}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    word_count = count_words(script)
    segment_count = len(script.get("segments", []))

    print()
    print("Voiceover generation complete")
    print(f"Post ID:          {args.post_id}")
    print(f"Script:           {segment_count} segments, {word_count} words")
    print(f"Audio:            {mp3_path} ({duration:.1f}s)")
    print(f"Word timestamps:  {len(audio_result['word_timestamps'])} words with timing")
    print(f"Voice:            {args.voice} (ElevenLabs eleven-v3)")
    print(f"Script model:     anthropic/claude-sonnet-4-6 via OpenRouter")
    print(f"Saved:            {output_dir}/")


if __name__ == "__main__":
    main()
