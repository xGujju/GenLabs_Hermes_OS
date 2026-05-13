#!/usr/bin/env python3
"""
GenLabs Screen Recording Compressor

Cuts dead zones and speeds up the reveal section of a screen recording,
producing a 30–45s edited clip ready for the screencast ad pipeline.

Uses local FFmpeg (installed via winget).

Usage:
  py -3 scripts/compress_recording.py --post-id SC-001

  The script reads analysis.json from the post output folder and the raw
  recording from User_Uploads/Videos/ScreenShare/.

Output:
  outputs/screencast-ads/{post_id}/recording_edited.mp4

Options:
  --reveal-speed FLOAT   Speed multiplier for the reveal section (default: 3.0)
  --input PATH           Override input recording path (default: auto-detect from folder)
  --dry-run              Print plan without running FFmpeg
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# .env loading
# ---------------------------------------------------------------------------

_env_path = Path(__file__).parent.parent / ".env"
if _env_path.exists():
    for _line in _env_path.read_text(encoding="utf-8").splitlines():
        _line = _line.strip()
        if _line and not _line.startswith("#") and "=" in _line:
            _k, _v = _line.split("=", 1)
            os.environ.setdefault(_k.strip(), _v.strip())

VAULT_ROOT = Path(__file__).parent.parent
UPLOAD_FOLDER = VAULT_ROOT / "User_Uploads" / "Videos" / "ScreenShare"

# Buffer to keep around dead zone edges (seconds)
DEAD_ZONE_BUFFER = 2.0
# Minimum dead zone length to bother cutting (seconds)
MIN_DEAD_SEC = 5.0
# Extra seconds to keep after generation_start before cutting (breathing space after button press)
GENERATION_BUFFER = 3.0


# ---------------------------------------------------------------------------
# Segment planning
# ---------------------------------------------------------------------------

def plan_segments(
    analysis: dict,
    reveal_speed: float = None,
    pre_speed: float = 1.5,
    min_image_sec: float = 2.5,
    max_speed: float = 4.0,
) -> list[dict]:
    """Compute video segments to keep, with speed annotations.

    Strategy:
    1. Cut dead zones identified by Gemini (minus edge buffers).
    2. Speed up pre-reveal section at pre_speed.
    3. Speed up reveal section — auto-calculated from output_count so each
       image gets at least min_image_sec on screen, capped at max_speed.
       Pass reveal_speed explicitly to override auto-calculation.

    Args:
        analysis: Parsed analysis.json dict.
        reveal_speed: Speed multiplier override. If None, auto-calculated from
                      output_count and min_image_sec.
        pre_speed: Speed multiplier for pre-reveal content (before reveal_start).
        min_image_sec: Minimum seconds each image should be visible (used when
                       reveal_speed is None).
        max_speed: Upper bound for auto-calculated reveal speed.

    Returns:
        List of dicts: {video_start_sec, video_end_sec, speed}
    """
    total = float(analysis.get("duration_sec", 60))
    static_segs = analysis.get("static_segments", [])
    key_moments = analysis.get("key_moments", [])

    # Find reveal_start and generation_start timestamps
    reveal_start = None
    generation_start = None
    for moment in key_moments:
        event = moment.get("event")
        if event == "reveal_start":
            reveal_start = float(moment.get("timestamp_sec", total))
        elif event == "generation_start":
            generation_start = float(moment.get("timestamp_sec", 0))

    # Auto-calculate reveal speed from image count if not overridden
    if reveal_speed is None:
        image_count = int(analysis.get("output_count", 0) or 0)
        reveal_duration = total - (reveal_start or total)
        reveal_speed = calc_reveal_speed(reveal_duration, image_count, min_image_sec, max_speed)

    # Build dead zone cut ranges (interior only, with buffer)
    # Cut start is pushed to at least generation_start + GENERATION_BUFFER so
    # the button press has breathing space before the jump cut.
    cuts = []
    for seg in static_segs:
        start = float(seg.get("start_sec", 0))
        end = float(seg.get("end_sec", 0))
        if end - start >= MIN_DEAD_SEC:
            cut_start = start + DEAD_ZONE_BUFFER
            if generation_start is not None:
                cut_start = max(cut_start, generation_start + GENERATION_BUFFER)
            cut_end = end - DEAD_ZONE_BUFFER
            if cut_end > cut_start:
                cuts.append((cut_start, cut_end))
    cuts.sort()

    # Build keep ranges by removing cut intervals
    keep_ranges = _apply_cuts(0.0, total, cuts)

    # Assign speed to each keep range.
    # A range is "reveal" if it ends after reveal_start (overlaps or follows).
    segments = []
    for (range_start, range_end) in keep_ranges:
        if reveal_start is not None and range_end > reveal_start:
            if range_start < reveal_start:
                # Range straddles reveal_start: split into pre-reveal + reveal
                segments.append({
                    "video_start_sec": range_start,
                    "video_end_sec": reveal_start,
                    "speed": pre_speed,
                })
                segments.append({
                    "video_start_sec": reveal_start,
                    "video_end_sec": range_end,
                    "speed": reveal_speed,
                })
            else:
                segments.append({
                    "video_start_sec": range_start,
                    "video_end_sec": range_end,
                    "speed": reveal_speed,
                })
        else:
            segments.append({
                "video_start_sec": range_start,
                "video_end_sec": range_end,
                "speed": pre_speed,
            })

    return segments


def _apply_cuts(start: float, end: float, cuts: list[tuple]) -> list[tuple]:
    """Remove cut intervals from [start, end], returning surviving ranges."""
    if not cuts:
        return [(start, end)]

    ranges = []
    cursor = start
    for cut_start, cut_end in cuts:
        if cut_start > cursor:
            ranges.append((cursor, cut_start))
        cursor = max(cursor, cut_end)
    if cursor < end:
        ranges.append((cursor, end))

    return ranges if ranges else [(start, end)]


# ---------------------------------------------------------------------------
# Reveal speed calculator
# ---------------------------------------------------------------------------

def calc_reveal_speed(
    reveal_duration: float,
    image_count: int,
    min_image_sec: float = 2.5,
    max_speed: float = 4.0,
) -> float:
    """Calculate the reveal playback speed so each image gets at least min_image_sec on screen.

    Formula: max_speed = reveal_duration / (image_count * min_image_sec)
    Clamped to [1.0, max_speed].

    Args:
        reveal_duration: Length of the reveal section in seconds.
        image_count: Number of generated images shown in the reveal.
        min_image_sec: Minimum seconds each image should be visible at output speed.
        max_speed: Upper bound — never speed up faster than this.

    Returns:
        Speed multiplier (float >= 1.0).
    """
    if not image_count or image_count <= 0:
        return max_speed
    speed = reveal_duration / (image_count * min_image_sec)
    return max(1.0, min(speed, max_speed))


# ---------------------------------------------------------------------------
# FFmpeg filter graph builder
# ---------------------------------------------------------------------------

def build_filter_graph(segments: list[dict]) -> str:
    """Build an FFmpeg filter_complex string for trimming + speed change.

    Each segment is: trim → setpts → scale (for speed) → labelled stream.
    All segments are concatenated at the end.

    Args:
        segments: List of {video_start_sec, video_end_sec, speed} dicts.

    Returns:
        filter_complex string suitable for ffmpeg -filter_complex "..."

    Raises:
        ValueError: If segments list is empty.
    """
    if not segments:
        raise ValueError("segments must not be empty")

    parts = []
    labels = []

    for i, seg in enumerate(segments):
        start = seg["video_start_sec"]
        end = seg["video_end_sec"]
        speed = float(seg["speed"])
        setpts_val = round(1.0 / speed, 3)

        label = f"v{i}"
        # trim → reset PTS to 0 → apply speed multiplier → normalize fps
        # setpts=PTS-STARTPTS is mandatory after trim to zero the timestamps
        # before the speed setpts is applied
        parts.append(
            f"[0:v]trim=start={start}:end={end},"
            f"setpts=PTS-STARTPTS,"
            f"setpts={setpts_val}*PTS,"
            f"fps=fps=30[{label}]"
        )
        labels.append(f"[{label}]")

    # Concatenate all video streams
    concat_inputs = "".join(labels)
    n = len(segments)
    parts.append(f"{concat_inputs}concat=n={n}:v=1:a=0[outv]")

    return ";".join(parts)


# ---------------------------------------------------------------------------
# Duration estimator
# ---------------------------------------------------------------------------

def estimate_output_duration(segments: list[dict]) -> float:
    """Estimate output duration in seconds given the segment plan."""
    return sum(
        (s["video_end_sec"] - s["video_start_sec"]) / s["speed"]
        for s in segments
    )


def solve_min_image_sec_for_target(
    analysis: dict,
    target_sec: float,
    pre_speed: float = 1.5,
    max_speed: float = 4.0,
    tolerance: float = 0.5,
) -> tuple[float, float]:
    """Binary search for min_image_sec that makes estimate_output_duration() hit target_sec.

    Args:
        analysis: Analysis JSON dict (duration_sec, output_count, static_segments, key_moments).
        target_sec: Desired output duration in seconds.
        pre_speed: Speed for pre-reveal section (default 1.5).
        max_speed: Upper bound on reveal speed (default 4.0).
        tolerance: Acceptable deviation from target in seconds (default 0.5).

    Returns:
        (min_image_sec, estimated_sec) — best values found.
    """
    lo, hi = 0.5, 10.0
    best_mis = lo
    best_est = 0.0

    for _ in range(50):  # binary search, 50 iterations is more than enough
        mid = (lo + hi) / 2.0
        segs = plan_segments(analysis, pre_speed=pre_speed, min_image_sec=mid, max_speed=max_speed)
        est = estimate_output_duration(segs)
        best_mis = mid
        best_est = est

        if abs(est - target_sec) <= tolerance:
            break

        if est < target_sec:
            lo = mid   # output too short → increase min_image_sec (slower reveal)
        else:
            hi = mid   # output too long → decrease min_image_sec (faster reveal)

    return (float(best_mis), float(best_est))


# ---------------------------------------------------------------------------
# Local FFmpeg execution
# ---------------------------------------------------------------------------

FFMPEG_PATH = (
    r"C:\Users\USER\AppData\Local\Microsoft\WinGet\Packages"
    r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
    r"\ffmpeg-8.1-full_build\bin\ffmpeg.exe"
)


def find_ffmpeg() -> str:
    """Return FFmpeg binary path — installed location or PATH fallback."""
    if Path(FFMPEG_PATH).exists():
        return FFMPEG_PATH
    # Fallback: hope it's on PATH
    return "ffmpeg"


def compress_via_ffmpeg(input_path: Path, filter_graph: str, output_path: Path) -> None:
    """Run FFmpeg locally to trim + speed up the recording."""
    ffmpeg = find_ffmpeg()

    cmd = [
        ffmpeg,
        "-y",                        # overwrite output without prompt
        "-i", str(input_path),
        "-filter_complex", filter_graph,
        "-map", "[outv]",
        "-c:v", "libx264",
        "-crf", "18",
        "-preset", "fast",
        "-an",                       # no audio (voiceover added later)
        str(output_path),
    ]

    print(f"Running FFmpeg...")
    print(f"Output: {output_path.name}")
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"FFmpeg stderr:\n{result.stderr[-2000:]}")
        print(f"Error: FFmpeg failed (exit {result.returncode})")
        sys.exit(1)

    print(f"Saved: {output_path}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Compress a GenLabs screen recording: cut dead zones + speed up reveal"
    )
    parser.add_argument("--post-id", required=True, help="Post ID (e.g. SC-001)")
    parser.add_argument(
        "--reveal-speed", type=float, default=None,
        help="Speed multiplier for reveal section (default: auto from --min-image-sec)"
    )
    parser.add_argument(
        "--min-image-sec", type=float, default=2.5,
        help="Minimum seconds each generated image stays on screen (default: 2.5)"
    )
    parser.add_argument(
        "--max-speed", type=float, default=4.0,
        help="Maximum reveal speed cap when auto-calculating (default: 4.0)"
    )
    parser.add_argument(
        "--pre-speed", type=float, default=1.5,
        help="Speed multiplier for pre-reveal section (default: 1.5)"
    )
    parser.add_argument(
        "--target-duration", type=float, default=None,
        help="Solve for min-image-sec that produces this output duration (seconds); writes cut_duration_sec to analysis.json"
    )
    parser.add_argument(
        "--input", default=None,
        help="Override input recording path (default: auto-detect from upload folder)"
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Print compression plan only — do not run FFmpeg"
    )
    return parser.parse_args(argv)


def find_input_recording(post_id: str) -> Path | None:
    """Auto-detect recording file for a post ID from the upload folder.

    Tries several naming conventions in order:
      1. SC-002_Raw.mp4  (post-id based, preferred)
      2. ScreenShare_02_Raw.mp4  (legacy numbered naming)
      3. First .mp4 in the folder (fallback)
    """
    # Convention 1: SC-002_Raw.mp4
    candidate = UPLOAD_FOLDER / f"{post_id}_Raw.mp4"
    if candidate.exists():
        return candidate

    # Convention 2: ScreenShare_02_Raw.mp4
    try:
        num = int(post_id.split("-")[1])
        candidate = UPLOAD_FOLDER / f"ScreenShare_{num:02d}_Raw.mp4"
        if candidate.exists():
            return candidate
    except (IndexError, ValueError):
        pass

    # Fallback: first .mp4 in upload folder
    mp4s = sorted(UPLOAD_FOLDER.glob("*.mp4"))
    return mp4s[0] if mp4s else None


def main():
    args = parse_args()
    post_id = args.post_id

    output_dir = VAULT_ROOT / "outputs" / "screencast-ads" / post_id
    analysis_path = output_dir / f"{post_id}_Analysis.json"

    if not analysis_path.exists():
        print(f"Error: {post_id}_Analysis.json not found at {analysis_path}")
        print(f"Run Gemini analysis first: py -3 scripts/analyze_recording.py --input path/to/file.mp4 --post-id {post_id}")
        sys.exit(1)

    analysis = json.loads(analysis_path.read_text(encoding="utf-8"))

    # If --target-duration given, solve for min_image_sec and write cut_duration_sec back
    if args.target_duration is not None:
        min_image_sec, estimated = solve_min_image_sec_for_target(
            analysis,
            target_sec=args.target_duration,
            pre_speed=args.pre_speed,
            max_speed=args.max_speed,
        )
        print(f"[target-duration] {args.target_duration}s target -> min_image_sec={min_image_sec:.3f}s, estimated={estimated:.1f}s")
        args.min_image_sec = min_image_sec
        analysis["cut_duration_sec"] = round(estimated, 2)
        analysis_path.write_text(json.dumps(analysis, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[target-duration] Wrote cut_duration_sec={analysis['cut_duration_sec']} to {analysis_path.name}")

    # Resolve input recording
    if args.input:
        input_path = Path(args.input).resolve()
    else:
        input_path = find_input_recording(post_id)

    if not input_path or not input_path.exists():
        print(f"Error: Could not find input recording for {post_id}")
        print(f"Place it in {UPLOAD_FOLDER} or pass --input path/to/file.mp4")
        sys.exit(1)

    # Plan segments
    segments = plan_segments(
        analysis,
        reveal_speed=args.reveal_speed,
        pre_speed=args.pre_speed,
        min_image_sec=args.min_image_sec,
        max_speed=args.max_speed,
    )
    estimated_sec = estimate_output_duration(segments)

    reveal_segs = [s for s in segments if s["speed"] != args.pre_speed]
    actual_reveal_speed = reveal_segs[0]["speed"] if reveal_segs else "n/a"

    print(f"\nCompression plan for {post_id}")
    print(f"Input:          {input_path.name} ({analysis.get('duration_sec', '?')}s)")
    print(f"Images:         {analysis.get('output_count', '?')}")
    print(f"Pre speed:      {args.pre_speed}x")
    print(f"Reveal speed:   {actual_reveal_speed:.3g}x  (min {args.min_image_sec}s/image, cap {args.max_speed}x)")
    print(f"Segments:       {len(segments)}")
    for i, seg in enumerate(segments):
        dur_in = seg['video_end_sec'] - seg['video_start_sec']
        dur_out = dur_in / seg['speed']
        print(f"  [{i+1}] {seg['video_start_sec']:.1f}s-{seg['video_end_sec']:.1f}s  "
              f"speed={seg['speed']:.3g}x  ({dur_in:.1f}s -> {dur_out:.1f}s)")
    print(f"Estimated output: {estimated_sec:.1f}s")

    if args.dry_run:
        print("\n[dry-run] Stopping here — pass without --dry-run to execute.")
        return

    # Build filter graph
    filter_graph = build_filter_graph(segments)
    print(f"\nFilter graph:\n{filter_graph}\n")

    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{post_id}_Edit.mp4"

    compress_via_ffmpeg(input_path, filter_graph, output_path)

    print(f"\nDone.")
    print(f"Output: {output_path.relative_to(VAULT_ROOT)}")
    print(f"Duration: ~{estimated_sec:.1f}s (estimated)")


if __name__ == "__main__":
    main()
