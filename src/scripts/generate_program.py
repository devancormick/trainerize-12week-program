"""
Trainerize 12-Week Program Generator

Reads program and exercise data and generates formatted output
suitable for import into Trainerize or export as reports.
"""

import json
import os
import csv
from pathlib import Path


DATA_DIR = Path(__file__).parent.parent / "data"
OUTPUT_DIR = Path(__file__).parent.parent.parent / "output"


def load_json(filename: str) -> dict:
    filepath = DATA_DIR / filename
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def load_exercises() -> dict:
    data = load_json("exercises.json")
    return {ex["id"]: ex for ex in data["exercises"]}


def load_program() -> dict:
    return load_json("program.json")


def format_workout(workout: dict, exercises: dict, level: str = "intermediate") -> str:
    lines = []
    lines.append(f"=== {workout['name']} ===\n")

    for item in workout["exercises"]:
        ex_id = item["exercise_id"]
        ex = exercises.get(ex_id, {})
        name = ex.get("name", ex_id)

        if level == "beginner" and ex.get("beginner_alternative"):
            name = f"{name} (or {ex['beginner_alternative']})"
        elif level == "advanced" and ex.get("advanced_variation"):
            name = f"{name} [ADVANCED: {ex['advanced_variation']}]"

        lines.append(f"  {name}")
        lines.append(f"    Sets: {item['sets']}  |  Reps: {item['reps']}  |  Rest: {item['rest']}")

        cues = ex.get("coaching_cues", [])
        if cues:
            lines.append("    Coaching Cues:")
            for cue in cues:
                lines.append(f"      - {cue}")

        mistakes = ex.get("common_mistakes", [])
        if mistakes:
            lines.append("    Common Mistakes to Avoid:")
            for mistake in mistakes[:2]:
                lines.append(f"      ⚠ {mistake}")

        lines.append("")

    return "\n".join(lines)


def generate_week_report(week_data: dict, exercises: dict, level: str = "intermediate") -> str:
    report = []
    report.append(f"WEEK {week_data['week']} — {week_data['theme'].upper()}")
    report.append("=" * 50)
    report.append("")

    for workout in week_data.get("workouts", []):
        report.append(f"--- {workout['day']} ---")
        report.append(format_workout(workout, exercises, level))

    return "\n".join(report)


def export_csv(program_data: dict, exercises: dict, output_path: Path) -> None:
    rows = []
    for week in program_data.get("weeks", []):
        week_num = week["week"]
        for workout in week.get("workouts", []):
            for item in workout.get("exercises", []):
                ex = exercises.get(item["exercise_id"], {})
                rows.append({
                    "Week": week_num,
                    "Day": workout["day"],
                    "Workout": workout["name"],
                    "Exercise": ex.get("name", item["exercise_id"]),
                    "Muscle Groups": ", ".join(ex.get("muscle_groups", [])),
                    "Sets": item["sets"],
                    "Reps": item["reps"],
                    "Rest": item["rest"],
                    "Equipment": ex.get("equipment", ""),
                    "Video URL": ex.get("video_url", ""),
                })

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        if rows:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)

    print(f"CSV exported to: {output_path}")


def generate_phase_summary(program_data: dict) -> str:
    lines = []
    lines.append("12-WEEK PROGRAM PHASE SUMMARY")
    lines.append("=" * 50)
    lines.append("")

    for phase in program_data["program"]["phases"]:
        lines.append(f"PHASE {phase['id'][-1]}: {phase['name'].upper()}")
        lines.append(f"  Weeks:      {phase['weeks'][0]}–{phase['weeks'][-1]}")
        lines.append(f"  Focus:      {phase['focus']}")
        lines.append(f"  Frequency:  {phase['frequency']}")
        lines.append(f"  Intensity:  {phase['intensity']}")
        lines.append(f"  Rest:       {phase['rest_between_sets']}")
        lines.append("")

    return "\n".join(lines)


def main():
    print("Loading program data...")
    exercises = load_exercises()
    program_data = load_program()

    print(generate_phase_summary(program_data))

    for level in ["beginner", "intermediate", "advanced"]:
        print(f"\n{'='*60}")
        print(f"GENERATING PROGRAM — LEVEL: {level.upper()}")
        print(f"{'='*60}\n")

        for week in program_data.get("weeks", []):
            report = generate_week_report(week, exercises, level)
            print(report)

    csv_output = OUTPUT_DIR / "program_export.csv"
    export_csv(program_data, exercises, csv_output)

    print("\nProgram generation complete.")


if __name__ == "__main__":
    main()
