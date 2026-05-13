#!/usr/bin/env python3
"""
Tests for compress_recording.py

Run: py -3 scripts/test_compress_recording.py
"""

import sys
import unittest
from pathlib import Path

# Add scripts dir to path so we can import compress_recording
sys.path.insert(0, str(Path(__file__).parent))


class TestBuildFfmpegFilterGraph(unittest.TestCase):
    """Tests for the FFmpeg filter_complex string builder."""

    def setUp(self):
        from compress_recording import build_filter_graph
        self.build_filter_graph = build_filter_graph

    def test_single_keep_segment_no_speedup(self):
        """One segment, no speed-up: should trim and re-encode with setpts=1."""
        segments = [
            {"video_start_sec": 0.0, "video_end_sec": 30.0, "speed": 1.0},
        ]
        result = self.build_filter_graph(segments)
        self.assertIn("trim=start=0.0:end=30.0", result)
        self.assertIn("setpts=PTS-STARTPTS", result)
        self.assertIn("setpts=1.0*PTS", result)
        self.assertIn("concat=n=1", result)

    def test_two_segments_second_spedup(self):
        """Two segments: first normal, second 2.5x speed-up."""
        segments = [
            {"video_start_sec": 0.0, "video_end_sec": 37.0, "speed": 1.0},
            {"video_start_sec": 105.0, "video_end_sec": 273.0, "speed": 2.5},
        ]
        result = self.build_filter_graph(segments)
        # Both trims present
        self.assertIn("trim=start=0.0:end=37.0", result)
        self.assertIn("trim=start=105.0:end=273.0", result)
        # PTS reset present for both segments
        self.assertIn("setpts=PTS-STARTPTS", result)
        # Speed-up on second segment
        self.assertIn("setpts=0.4*PTS", result)  # 1/2.5 = 0.4
        # Normal speed on first
        self.assertIn("setpts=1.0*PTS", result)
        # concat joining 2 segments
        self.assertIn("concat=n=2", result)

    def test_speed_factor_reciprocal(self):
        """setpts value must be 1/speed (reciprocal)."""
        segments = [
            {"video_start_sec": 100.0, "video_end_sec": 200.0, "speed": 3.0},
        ]
        result = self.build_filter_graph(segments)
        # 1/3.0 = 0.333...
        self.assertIn("setpts=0.33", result)

    def test_no_segments_raises(self):
        """Empty segments should raise ValueError."""
        with self.assertRaises(ValueError):
            self.build_filter_graph([])


class TestPlanSegments(unittest.TestCase):
    """Tests for the segment planning logic (cuts + speed assignment)."""

    def setUp(self):
        from compress_recording import plan_segments
        self.plan_segments = plan_segments

    def test_generation_buffer_kept_after_button_press(self):
        """Dead zone cut must not start until GENERATION_BUFFER seconds after generation_start."""
        from compress_recording import GENERATION_BUFFER
        analysis = {
            "duration_sec": 200.0,
            "static_segments": [{"start_sec": 10.0, "end_sec": 100.0}],
            "key_moments": [
                {"timestamp_sec": 0.0, "event": "recording_start"},
                {"timestamp_sec": 10.0, "event": "generation_start"},
                {"timestamp_sec": 100.0, "event": "reveal_start"},
                {"timestamp_sec": 200.0, "event": "recording_end"},
            ],
        }
        segments = self.plan_segments(analysis, reveal_speed=4.0)
        # The first segment must extend at least GENERATION_BUFFER seconds past generation_start (10s)
        first_seg_end = segments[0]["video_end_sec"]
        self.assertGreaterEqual(
            first_seg_end,
            10.0 + GENERATION_BUFFER,
            f"First segment ends at {first_seg_end}s — should keep at least {GENERATION_BUFFER}s buffer after generation_start at 10s"
        )

    def test_sc001_analysis_produces_correct_cuts(self):
        """SC-001 analysis: 273s video, static 37-104s, reveal 105-273s sped up."""
        analysis = {
            "duration_sec": 273.0,
            "static_segments": [{"start_sec": 37.0, "end_sec": 104.0}],
            "key_moments": [
                {"timestamp_sec": 0.0, "event": "recording_start"},
                {"timestamp_sec": 105.0, "event": "reveal_start"},
                {"timestamp_sec": 273.0, "event": "recording_end"},
            ],
        }
        segments = self.plan_segments(analysis, reveal_speed=2.5)

        # Must be at least 2 segments (pre-generation + reveal)
        self.assertGreaterEqual(len(segments), 2)

        # All segments must have video_start_sec, video_end_sec, speed
        for seg in segments:
            self.assertIn("video_start_sec", seg)
            self.assertIn("video_end_sec", seg)
            self.assertIn("speed", seg)
            self.assertGreater(seg["video_end_sec"], seg["video_start_sec"])

        # Dead zone (37-104) must not appear in any segment's range
        for seg in segments:
            start, end = seg["video_start_sec"], seg["video_end_sec"]
            # No segment should overlap with the dead zone core (39-102 with 2s buffer)
            self.assertFalse(
                start < 100 and end > 40,
                f"Segment {start}-{end} overlaps with dead zone 37-104"
            )

        # Reveal section (from reveal_start=105s onward) must be sped up
        reveal_segs = [s for s in segments if s["video_start_sec"] >= 105.0]
        self.assertTrue(len(reveal_segs) > 0, "No reveal segment found")
        for seg in reveal_segs:
            self.assertGreater(seg["speed"], 1.0, "Reveal segment should be sped up")

    def test_estimated_output_duration_under_90s_at_4x(self):
        """SC-001 at 4x reveal speed should compress to under 90 seconds (dead zone removed)."""
        analysis = {
            "duration_sec": 273.0,
            "static_segments": [{"start_sec": 37.0, "end_sec": 104.0}],
            "key_moments": [
                {"timestamp_sec": 0.0, "event": "recording_start"},
                {"timestamp_sec": 105.0, "event": "reveal_start"},
                {"timestamp_sec": 273.0, "event": "recording_end"},
            ],
        }
        segments = self.plan_segments(analysis, reveal_speed=4.0)
        total_out = sum(
            (s["video_end_sec"] - s["video_start_sec"]) / s["speed"]
            for s in segments
        )
        self.assertLess(total_out, 90.0, f"Output duration {total_out:.1f}s exceeds 90s")

    def test_no_static_segments_no_dead_cut(self):
        """No static segments: only speed-up on reveal, no dead cuts."""
        analysis = {
            "duration_sec": 90.0,
            "static_segments": [],
            "key_moments": [
                {"timestamp_sec": 0.0, "event": "recording_start"},
                {"timestamp_sec": 30.0, "event": "reveal_start"},
                {"timestamp_sec": 90.0, "event": "recording_end"},
            ],
        }
        segments = self.plan_segments(analysis, reveal_speed=2.5)
        # Should still produce at least one segment
        self.assertGreaterEqual(len(segments), 1)
        # Total input coverage should be 90s
        total_in = sum(s["video_end_sec"] - s["video_start_sec"] for s in segments)
        self.assertAlmostEqual(total_in, 90.0, delta=5.0)


class TestCalcRevealSpeed(unittest.TestCase):
    """Tests for auto reveal speed calculation from image count."""

    def setUp(self):
        from compress_recording import calc_reveal_speed
        self.calc = calc_reveal_speed

    def test_each_image_gets_min_sec(self):
        """Speed must be slow enough that reveal_duration / speed / image_count >= min_image_sec."""
        # 60s reveal, 10 images, 2.5s min → max speed = 60 / (10 * 2.5) = 2.4x
        speed = self.calc(reveal_duration=60.0, image_count=10, min_image_sec=2.5)
        output_per_image = 60.0 / speed / 10
        self.assertGreaterEqual(output_per_image, 2.5)

    def test_capped_at_max_speed(self):
        """Speed must never exceed max_speed even with few images in long reveal."""
        # 300s reveal, 2 images, 2s min → uncapped = 75x, should cap at 4x
        speed = self.calc(reveal_duration=300.0, image_count=2, min_image_sec=2.0, max_speed=4.0)
        self.assertEqual(speed, 4.0)

    def test_zero_image_count_falls_back_to_max(self):
        """Zero or missing image count should return max_speed (safe fallback)."""
        speed = self.calc(reveal_duration=60.0, image_count=0, min_image_sec=2.5, max_speed=4.0)
        self.assertEqual(speed, 4.0)

    def test_sc002_example(self):
        """SC-002: 52.8s reveal, 10 images, 2.5s min → speed ~2.1x, each image ~2.5s."""
        speed = self.calc(reveal_duration=52.8, image_count=10, min_image_sec=2.5)
        output_per_image = 52.8 / speed / 10
        self.assertAlmostEqual(output_per_image, 2.5, delta=0.01)
        self.assertLessEqual(speed, 4.0)

    def test_plan_segments_uses_calc_when_no_reveal_speed_override(self):
        """plan_segments with min_image_sec set should auto-calc reveal speed from output_count."""
        analysis = {
            "duration_sec": 200.0,
            "output_count": 10,
            "static_segments": [{"start_sec": 20.0, "end_sec": 100.0}],
            "key_moments": [
                {"timestamp_sec": 0.0, "event": "recording_start"},
                {"timestamp_sec": 15.0, "event": "generation_start"},
                {"timestamp_sec": 100.0, "event": "reveal_start"},
                {"timestamp_sec": 200.0, "event": "recording_end"},
            ],
        }
        from compress_recording import plan_segments
        segments = plan_segments(analysis, min_image_sec=2.5)
        reveal_segs = [s for s in segments if s["video_start_sec"] >= 100.0]
        self.assertTrue(len(reveal_segs) > 0)
        reveal_speed = reveal_segs[0]["speed"]
        reveal_duration = sum(s["video_end_sec"] - s["video_start_sec"] for s in reveal_segs)
        output_per_image = reveal_duration / reveal_speed / 10
        self.assertGreaterEqual(output_per_image, 2.5)


class TestEstimateDuration(unittest.TestCase):
    """Tests for output duration estimator."""

    def setUp(self):
        from compress_recording import estimate_output_duration
        self.estimate = estimate_output_duration

    def test_sc001_estimate_reasonable(self):
        """SC-001 segments should estimate a positive number under 300s."""
        segments_4x = [
            {"video_start_sec": 0.0, "video_end_sec": 39.0, "speed": 1.0},
            {"video_start_sec": 102.0, "video_end_sec": 273.0, "speed": 4.0},
        ]
        dur = self.estimate(segments_4x)
        # 39 + 171/4 = 39 + 42.75 = 81.75 — still might be long, just check it's a positive number
        self.assertGreater(dur, 0)
        self.assertLess(dur, 300)


class TestSolveMinImageSecForTarget(unittest.TestCase):
    """Tests for the binary search solver that finds min_image_sec to hit a target duration."""

    SC002_ANALYSIS = {
        "duration_sec": 337.3,
        "output_count": 10,
        "static_segments": [{"start_sec": 7.5, "end_sec": 284.0}],
        "key_moments": [
            {"timestamp_sec": 0.0, "event": "recording_start"},
            {"timestamp_sec": 7.5, "event": "generation_start"},
            {"timestamp_sec": 284.5, "event": "reveal_start"},
            {"timestamp_sec": 337.3, "event": "recording_end"},
        ],
    }

    def setUp(self):
        from compress_recording import solve_min_image_sec_for_target
        self.solve = solve_min_image_sec_for_target

    def test_solve_min_image_sec_for_target_returns_tuple(self):
        """Function returns a 2-tuple of floats (min_image_sec, estimated_sec)."""
        result = self.solve(self.SC002_ANALYSIS, target_sec=30.0)
        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 2)
        self.assertIsInstance(result[0], float)
        self.assertIsInstance(result[1], float)

    def test_solve_min_image_sec_for_target_hits_within_tolerance(self):
        """estimated_sec must be within 0.5s of target_sec."""
        _, estimated = self.solve(self.SC002_ANALYSIS, target_sec=30.0)
        self.assertAlmostEqual(estimated, 30.0, delta=0.5)

    def test_solve_min_image_sec_for_target_sc002_33s(self):
        """SC-002 analysis targeting 30s returns valid min_image_sec in [0.5, 10.0]."""
        min_image_sec, estimated = self.solve(self.SC002_ANALYSIS, target_sec=30.0)
        self.assertGreaterEqual(min_image_sec, 0.5)
        self.assertLessEqual(min_image_sec, 10.0)
        self.assertGreater(estimated, 0.0)

    def test_target_duration_arg_accepted(self):
        """parse_args() accepts --target-duration and stores it as float."""
        from compress_recording import parse_args
        args = parse_args(["--post-id", "SC-002", "--target-duration", "30.0"])
        self.assertEqual(args.target_duration, 30.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
