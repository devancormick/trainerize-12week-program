# Trainerize 12-Week Custom Fitness Program

A comprehensive 12-week fitness program built for the Trainerize platform. The program is structured across four progressive phases, tailored for beginner, intermediate, and advanced fitness levels.

## Overview

This project delivers a fully designed 12-week training program with detailed workout plans, exercise coaching cues, motivational content, and fitness-level adaptations — all deployed within Trainerize.

## Features

- 12 weeks of structured workouts across 4 progressive phases
- Multi-level support: Beginner, Intermediate, Advanced
- Detailed exercise descriptions with coaching cues and common mistake callouts
- Weekly motivational messages and phase intro content
- Graphic assets for program branding
- Python data generation/export scripts for program management
- JavaScript and PHP utilities for Trainerize integration

## Project Structure

```
trainerize-12week-program/
├── src/
│   ├── data/             # Program data (exercises, weeks, phases)
│   ├── scripts/          # Python scripts for data generation
│   ├── api/              # PHP API utilities
│   └── assets/           # Graphic assets and images
├── content/
│   ├── exercises/        # Exercise descriptions and cues
│   ├── phases/           # Phase intro messages
│   └── weekly/           # Weekly motivational messages
├── tests/                # Test files
├── jd.md                 # Original job description
├── plan.md               # Project implementation plan
├── .gitignore
└── README.md
```

## Program Phases

| Phase | Weeks | Focus |
|-------|-------|-------|
| Foundation | 1–3 | Movement base, form, habit building |
| Development | 4–6 | Volume increase, training splits |
| Intensification | 7–9 | Peak intensity, progressive overload |
| Performance | 10–12 | Apply gains, benchmarks, tapering |

## Tech Stack

- **Python** — Program logic and data generation scripts
- **JavaScript** — Frontend utilities and Trainerize integration
- **PHP** — Backend API utilities
- **Graphic Design** — Program banners and phase assets

## Getting Started

```bash
git clone <repo-url>
cd trainerize-12week-program

pip install -r requirements.txt
npm install

python src/scripts/generate_program.py
```

## Usage

See [plan.md](plan.md) for detailed implementation steps and deliverables checklist.

## License

Private — All rights reserved.
