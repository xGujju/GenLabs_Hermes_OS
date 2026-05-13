#!/usr/bin/env python3
"""
Tests for generate_voiceover.py

Run: py -3 scripts/test_generate_voiceover.py
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))


class TestSystemPromptContainsSellPoints(unittest.TestCase):
    """SYSTEM_PROMPT must prime Claude with GenLabs selling points."""

    def setUp(self):
        from generate_voiceover import SYSTEM_PROMPT
        self.prompt = SYSTEM_PROMPT

    def test_system_prompt_includes_speed_selling_point(self):
        """SYSTEM_PROMPT must mention speed as a selling point."""
        self.assertIn("speed", self.prompt.lower())

    def test_system_prompt_includes_price_or_cost_selling_point(self):
        """SYSTEM_PROMPT must mention price or cost (affordability angle)."""
        has_price = any(
            kw in self.prompt.lower()
            for kw in ["price", "cost", "affordable", "ราคา", "฿99", "cheaper"]
        )
        self.assertTrue(
            has_price,
            "SYSTEM_PROMPT must reference price/cost selling point"
        )

    def test_system_prompt_includes_no_design_skill_selling_point(self):
        """SYSTEM_PROMPT must mention no designer / no skill needed."""
        has_no_designer = any(
            kw in self.prompt.lower()
            for kw in ["no designer", "no design", "no skill", "without a designer", "ไม่ต้องจ้าง", "ไม่ต้องมีทักษะ"]
        )
        self.assertTrue(
            has_no_designer,
            "SYSTEM_PROMPT must mention no designer/no design skill needed"
        )

    def test_system_prompt_includes_quality_selling_point(self):
        """SYSTEM_PROMPT must mention visual quality / professional output."""
        has_quality = any(
            kw in self.prompt.lower()
            for kw in ["quality", "professional", "studio", "beautiful", "สวยงาม", "คุณภาพ"]
        )
        self.assertTrue(
            has_quality,
            "SYSTEM_PROMPT must reference quality / professional output selling point"
        )


class TestRevealSegmentPromptInstructions(unittest.TestCase):
    """build_user_prompt must instruct Claude to sell during the reveal."""

    def setUp(self):
        from generate_voiceover import build_user_prompt  # noqa: F401
        self.build = build_user_prompt

    def _make_analysis(self):
        return {
            "duration_sec": 33.0,
            "cut_duration_sec": 33.0,
            "product_type": "supplement bottle",
            "output_count": 10,
            "key_moments": [
                {"timestamp_sec": 0.0, "event": "recording_start"},
                {"timestamp_sec": 20.0, "event": "reveal_start"},
                {"timestamp_sec": 33.0, "event": "recording_end"},
            ],
            "static_segments": [],
            "suggested_hook": "ไม่ต้องจ้างช่างภาพ",
            "category": "supplements",
        }

    def test_reveal_instruction_mentions_visual_quality(self):
        """User prompt reveal segment must instruct to comment on visual quality/beauty."""
        prompt = self.build(self._make_analysis())
        has_quality = any(
            kw in prompt.lower()
            for kw in ["quality", "beautiful", "look", "gorgeous", "สวย", "สวยงาม"]
        )
        self.assertTrue(
            has_quality,
            "User prompt must instruct reveal segment to comment on visual quality"
        )

    def test_reveal_instruction_mentions_price_or_value(self):
        """User prompt reveal segment must reference price or affordability."""
        prompt = self.build(self._make_analysis())
        has_price = any(
            kw in prompt.lower()
            for kw in ["price", "cost", "affordable", "cheap", "฿", "value", "ราคา"]
        )
        self.assertTrue(
            has_price,
            "User prompt must instruct reveal segment to mention price/value"
        )

    def test_reveal_instruction_mentions_ease_or_no_skill(self):
        """User prompt reveal segment must reference ease of use / no designer needed."""
        prompt = self.build(self._make_analysis())
        has_ease = any(
            kw in prompt.lower()
            for kw in ["click", "simple", "easy", "no designer", "no design", "ง่าย", "แค่คลิก", "ไม่ต้อง"]
        )
        self.assertTrue(
            has_ease,
            "User prompt must instruct reveal segment to mention ease of use"
        )

    def test_reveal_instruction_uses_reveal_start_timestamp(self):
        """User prompt must include reveal_start timestamp so reveal narration is timed correctly."""
        prompt = self.build(self._make_analysis())
        # reveal_start is at 20s in our test analysis
        self.assertIn("20", prompt)

    def test_user_prompt_includes_selling_points_block(self):
        """User prompt must contain a dedicated selling points / key messages block."""
        prompt = self.build(self._make_analysis())
        has_block = any(
            kw in prompt.lower()
            for kw in ["selling point", "key message", "talking point", "emphasize"]
        )
        self.assertTrue(
            has_block,
            "User prompt must contain an explicit selling points block for Claude to follow"
        )


class TestLoadAnalysisFileNaming(unittest.TestCase):
    """load_analysis must look for {post_id}_Analysis.json, not analysis.json."""

    def test_load_analysis_uses_post_id_filename(self):
        """load_analysis(output_dir, post_id) should look for SC-002_Analysis.json."""
        import inspect
        from generate_voiceover import load_analysis
        sig = inspect.signature(load_analysis)
        params = list(sig.parameters.keys())
        self.assertIn(
            "post_id",
            params,
            "load_analysis must accept post_id parameter to build correct filename"
        )


class TestSystemPromptConversationalTone(unittest.TestCase):
    """SYSTEM_PROMPT must instruct TikTok-style conversational delivery, not bullet-point marketing copy."""

    def setUp(self):
        from generate_voiceover import SYSTEM_PROMPT
        self.prompt = SYSTEM_PROMPT

    def test_system_prompt_specifies_tiktok_conversational_style(self):
        """SYSTEM_PROMPT must specify TikTok-native or conversational/spoken style."""
        has_conversational = any(
            kw in self.prompt.lower()
            for kw in ["tiktok", "conversational", "spoken", "natural speech", "talking", "speak"]
        )
        self.assertTrue(
            has_conversational,
            "SYSTEM_PROMPT must specify TikTok/conversational/spoken style — not formal voiceover copy"
        )

    def test_system_prompt_bans_bullet_point_narration(self):
        """SYSTEM_PROMPT must explicitly ban bullet-point or list-style narration."""
        has_ban = any(
            kw in self.prompt.lower()
            for kw in ["bullet", "not a list", "don't list", "no list", "no bullet", "avoid list"]
        )
        self.assertTrue(
            has_ban,
            "SYSTEM_PROMPT must ban bullet-point / list-style narration"
        )

    def test_system_prompt_instructs_pain_first(self):
        """SYSTEM_PROMPT must instruct opening with a real pain or struggle."""
        has_pain = any(
            kw in self.prompt.lower()
            for kw in ["pain", "struggle", "problem they have", "real problem", "lived", "day-to-day"]
        )
        self.assertTrue(
            has_pain,
            "SYSTEM_PROMPT must instruct pain-first opening — a real struggle the audience has"
        )


class TestHookSegmentInstructions(unittest.TestCase):
    """build_user_prompt hook segment must reference specific real pains, not generic pain."""

    def setUp(self):
        from generate_voiceover import build_user_prompt
        self.build = build_user_prompt

    def _make_analysis(self):
        return {
            "duration_sec": 33.0,
            "cut_duration_sec": 33.0,
            "product_type": "supplement bottle",
            "output_count": 10,
            "key_moments": [
                {"timestamp_sec": 0.0, "event": "recording_start"},
                {"timestamp_sec": 20.0, "event": "reveal_start"},
                {"timestamp_sec": 33.0, "event": "recording_end"},
            ],
            "static_segments": [],
            "suggested_hook": "ไม่ต้องจ้างช่างภาพ",
            "category": "supplements",
        }

    def test_hook_instruction_references_real_pain(self):
        """Hook instruction must reference specific real pains like photographer cost or competitor comparison."""
        prompt = self.build(self._make_analysis())
        has_real_pain = any(
            kw in prompt.lower()
            for kw in ["photographer", "expensive", "competitor", "ช่าง", "คู่แข่ง", "prompt ai", "จ้างช่าง"]
        )
        self.assertTrue(
            has_real_pain,
            "build_user_prompt hook instruction must reference specific real pains (photographer cost, competitor, etc.)"
        )

    def test_hook_instruction_bans_greeting(self):
        """Hook instruction must ban 'สวัสดี' / formal greeting openings."""
        prompt = self.build(self._make_analysis())
        has_ban = any(
            kw in prompt.lower()
            for kw in ["no greeting", "สวัสดี", "no intro", "no opening greeting", "don't start with"]
        )
        self.assertTrue(
            has_ban,
            "build_user_prompt hook instruction must ban formal greeting / สวัสดี opening"
        )


class TestContextAwarePainLanguage(unittest.TestCase):
    """SYSTEM_PROMPT and build_user_prompt must use context-correct pain language.

    Pain framing must match what the product actually does — for a visual AI tool,
    the pain is about designers/design work, not photographers (photographers apply
    only when the product is physical product photography, not AI-generated graphics).
    Scripts must not assume the wrong profession.
    """

    def setUp(self):
        from generate_voiceover import SYSTEM_PROMPT, build_user_prompt
        self.prompt = SYSTEM_PROMPT
        self.build = build_user_prompt

    def _make_analysis(self):
        return {
            "duration_sec": 33.0,
            "cut_duration_sec": 33.0,
            "product_type": "supplement bottle",
            "output_count": 10,
            "key_moments": [
                {"timestamp_sec": 0.0, "event": "recording_start"},
                {"timestamp_sec": 20.0, "event": "reveal_start"},
                {"timestamp_sec": 33.0, "event": "recording_end"},
            ],
            "static_segments": [],
            "suggested_hook": "ไม่ต้องจ้างนักออกแบบ",
            "category": "supplements",
        }

    def test_system_prompt_includes_designer_not_just_photographer(self):
        """SYSTEM_PROMPT must mention 'designer' as a pain reference, not only photographer.

        GenLabs generates AI visuals — the relevant profession to replace is a designer,
        not just a photographer. Both may appear but designer must be present.
        """
        has_designer = any(
            kw in self.prompt.lower()
            for kw in ["designer", "design skill", "no designer", "ไม่ต้องจ้างนักออกแบบ", "ออกแบบ"]
        )
        self.assertTrue(
            has_designer,
            "SYSTEM_PROMPT must reference designer/design skill as a pain point — GenLabs replaces design work, not just photography"
        )

    def test_system_prompt_bans_english_format_jargon_in_reveal(self):
        """SYSTEM_PROMPT must instruct against listing English format names (Motion/Action/Flash Sale).

        Thai audiences don't understand English format category names. Scripts must describe
        outputs in plain conversational Thai, not list product feature names in English.
        """
        has_ban = any(
            kw in self.prompt.lower()
            for kw in ["don't list", "no english", "plain thai", "avoid listing", "no format names",
                       "ภาษาไทย", "อย่าใช้", "ไม่ต้องบอกชื่อ", "describe", "plain language"]
        )
        self.assertTrue(
            has_ban,
            "SYSTEM_PROMPT must ban listing English format names (Motion/Action/Flash Sale) — describe outputs in plain Thai instead"
        )

    def test_system_prompt_bans_ui_copy_as_reaction(self):
        """SYSTEM_PROMPT must instruct against reading UI text aloud as a reaction.

        Saying 'Ads Ready!' is reading the app's UI copy, not a genuine human reaction.
        The script must react like a person seeing fast beautiful results, not narrate the UI.
        """
        has_ban = any(
            kw in self.prompt.lower()
            for kw in ["don't read", "no ui", "not the ui", "don't narrate", "human reaction",
                       "real reaction", "don't copy", "app text", "interface text", "screen text",
                       "genuine reaction", "natural reaction"]
        )
        self.assertTrue(
            has_ban,
            "SYSTEM_PROMPT must ban reading UI copy aloud — react like a real person, not a screen reader"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
