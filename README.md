# AI Food Camera Assistant (CSCI 4900 Final Project)

An AI camera assistant on an **M5Stack AtomS3R-M12** (ESP32-S3, OV3660 camera) running **ESP-Claw**.
It photographs a meal, estimates calories and macros with a vision LLM, and builds and tracks a
diet plan against the user's goals. Everything is chatted through Telegram.

## Architecture
```
AtomS3R-M12 camera ──take_picture──▶ ESP-Claw agent loop ──inspect_image──▶ vision LLM (tool calling)
        ▲                                   │  skills: food_nutrition, diet_planner
        │                                   │  files: diet_profile.md, meal_log.md
   user (Telegram) ◀──────tg reply/image────┘
```
The skills are Markdown runtime skills, installed with ESP-Claw's `skill_creator`, so there's no firmware recompile.

## Repo layout
- `skills/food_nutrition/SKILL.md`: photo to itemized nutrition table, plus meal logging
- `skills/diet_planner/SKILL.md`: goals to BMR/TDEE targets, meal plan, and progress check
- `eval/results.csv`: one row per test photo (label values vs. assistant estimate)
- `eval/score.py`: per-item error, mean absolute % error, and repeat-run consistency
- `eval/bmr_check.py`: hand-check of the diet planner math

## Setup
1. Flash `firmware/esp-claw-atoms3r-m12.bin` from the
   [course ESP-Claw fork](https://github.com/Pervasive-Intelligence-Lab/esp-claw) at `0x0` (Chrome/Edge).
2. Join the board's AP and open `http://192.168.4.1/`. Set 2.4 GHz Wi-Fi, a Telegram bot token, and an
   OpenAI-compatible LLM with tool calling and vision. Turn **Supports Vision** on.
3. In Telegram, say: "Use skill_creator to create a new runtime skill with id `food_nutrition`. Use exactly
   this SKILL.md content:" and paste the file. Repeat for `diet_planner`.

## Evaluation
Photograph about 10 labeled foods, log each result in `eval/results.csv` (scale label values to the
portion photographed), then run `python3 eval/score.py`.
