"""
Validates the program JSON data for completeness and consistency.
Checks that all exercise IDs in program.json exist in exercises.json.
"""

import json
import sys
from pathlib import Path


DATA_DIR = Path(__file__).parent.parent / "data"


def load_json(filename: str) -> dict:
    filepath = DATA_DIR / filename
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def validate(exercises: dict, program_data: dict) -> list[str]:
    errors = []
    valid_ids = set(exercises.keys())

    for week in program_data.get("weeks", []):
        week_num = week.get("week")
        for workout in week.get("workouts", []):
            for item in workout.get("exercises", []):
                ex_id = item.get("exercise_id")
                if ex_id not in valid_ids:
                    errors.append(
                        f"Week {week_num} / {workout['day']} / {workout['name']}: "
                        f"Unknown exercise ID '{ex_id}'"
                    )
                if not item.get("sets"):
                    errors.append(
                        f"Week {week_num} / {workout['day']}: Missing 'sets' for {ex_id}"
                    )
                if not item.get("reps"):
                    errors.append(
                        f"Week {week_num} / {workout['day']}: Missing 'reps' for {ex_id}"
                    )

    return errors


def main():
    print("Loading data...")
    exercises_data = load_json("exercises.json")
    exercises = {ex["id"]: ex for ex in exercises_data["exercises"]}
    program_data = load_json("program.json")

    print(f"Loaded {len(exercises)} exercises.")
    weeks = program_data.get("weeks", [])
    print(f"Loaded {len(weeks)} weeks of program data.")

    errors = validate(exercises, program_data)

    if errors:
        print(f"\nValidation FAILED — {len(errors)} error(s) found:\n")
        for err in errors:
            print(f"  [ERROR] {err}")
        sys.exit(1)
    else:
        print("\nValidation PASSED — all exercise references are valid.")


if __name__ == "__main__":
    main()
