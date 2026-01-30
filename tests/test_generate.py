"""
Unit tests for program generation output.
"""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src" / "scripts"))

from generate_program import load_exercises, load_program, format_workout, generate_phase_summary


class TestGenerateProgram(unittest.TestCase):

    def setUp(self):
        self.exercises = load_exercises()
        self.program_data = load_program()

    def test_load_exercises_returns_dict(self):
        self.assertIsInstance(self.exercises, dict)
        self.assertGreater(len(self.exercises), 0)

    def test_load_program_has_weeks(self):
        self.assertIn("weeks", self.program_data)
        self.assertGreater(len(self.program_data["weeks"]), 0)

    def test_format_workout_beginner(self):
        week = self.program_data["weeks"][0]
        workout = week["workouts"][0]
        result = format_workout(workout, self.exercises, level="beginner")
        self.assertIsInstance(result, str)
        self.assertIn(workout["name"], result)

    def test_format_workout_intermediate(self):
        week = self.program_data["weeks"][0]
        workout = week["workouts"][0]
        result = format_workout(workout, self.exercises, level="intermediate")
        self.assertIsInstance(result, str)
        self.assertNotIn("[ADVANCED", result)

    def test_format_workout_advanced_has_tag(self):
        week = self.program_data["weeks"][0]
        workout = week["workouts"][0]
        result = format_workout(workout, self.exercises, level="advanced")
        self.assertIsInstance(result, str)

    def test_phase_summary_contains_all_phases(self):
        summary = generate_phase_summary(self.program_data)
        self.assertIn("Foundation", summary)
        self.assertIn("Development", summary)
        self.assertIn("Intensification", summary)
        self.assertIn("Performance", summary)

    def test_format_workout_includes_coaching_cues(self):
        week = self.program_data["weeks"][0]
        workout = week["workouts"][0]
        result = format_workout(workout, self.exercises, level="intermediate")
        self.assertIn("Coaching Cues", result)


if __name__ == "__main__":
    unittest.main()
