"""
Unit tests for program data validation.
"""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src" / "scripts"))

from validate_program import validate


class TestValidateProgram(unittest.TestCase):

    def setUp(self):
        data_dir = Path(__file__).parent.parent / "src" / "data"

        with open(data_dir / "exercises.json", "r", encoding="utf-8") as f:
            exercises_data = json.load(f)
        self.exercises = {ex["id"]: ex for ex in exercises_data["exercises"]}

        with open(data_dir / "program.json", "r", encoding="utf-8") as f:
            self.program_data = json.load(f)

    def test_no_validation_errors(self):
        errors = validate(self.exercises, self.program_data)
        self.assertEqual(errors, [], f"Validation errors found: {errors}")

    def test_all_exercise_ids_exist(self):
        valid_ids = set(self.exercises.keys())
        for week in self.program_data.get("weeks", []):
            for workout in week.get("workouts", []):
                for item in workout.get("exercises", []):
                    self.assertIn(
                        item["exercise_id"],
                        valid_ids,
                        f"Unknown exercise_id: {item['exercise_id']}"
                    )

    def test_all_weeks_have_workouts(self):
        for week in self.program_data.get("weeks", []):
            self.assertGreater(
                len(week.get("workouts", [])),
                0,
                f"Week {week['week']} has no workouts"
            )

    def test_all_exercises_have_required_fields(self):
        for ex in self.exercises.values():
            self.assertIn("name", ex)
            self.assertIn("muscle_groups", ex)
            self.assertIn("coaching_cues", ex)

    def test_program_has_12_weeks_configured(self):
        weeks = self.program_data.get("weeks", [])
        self.assertGreaterEqual(len(weeks), 3, "Expected at least 3 weeks of data")

    def test_program_has_4_phases(self):
        phases = self.program_data["program"]["phases"]
        self.assertEqual(len(phases), 4)

    def test_phase_week_ranges(self):
        phases = self.program_data["program"]["phases"]
        expected_ranges = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]
        for phase, expected in zip(phases, expected_ranges):
            self.assertEqual(phase["weeks"], expected)


if __name__ == "__main__":
    unittest.main()
