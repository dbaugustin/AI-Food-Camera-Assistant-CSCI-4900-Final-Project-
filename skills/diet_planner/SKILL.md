---
{
  "name": "diet_planner",
  "description": "Set up or update the user's fitness/health goals and build a daily calorie and macro target plus a sample meal plan. Use when the user asks for a diet plan, calorie target, meal plan, or how they are doing against their goal.",
  "metadata": {
    "cap_groups": ["cap_files"]
  }
}
---

# Diet Planner

Use this skill when the user wants a diet plan, a calorie/macro target, meal ideas for a goal, or a progress check.

## Setup (if `diet_profile.md` does not exist in the storage root, or the user wants to change goals)
Ask briefly, in one message, for: goal (lose fat / maintain / build muscle / general health), age, sex, height, weight, activity level (sedentary / light / moderate / very active), dietary restrictions or allergies, and meals per day.

## Compute targets
1. BMR with Mifflin-St Jeor:
   - Male: 10 x kg + 6.25 x cm - 5 x age + 5
   - Female: 10 x kg + 6.25 x cm - 5 x age - 161
2. TDEE = BMR x activity factor (sedentary 1.2, light 1.375, moderate 1.55, very active 1.725).
3. Calorie target: lose fat = TDEE - 400; maintain = TDEE; build muscle = TDEE + 250.
   Never set a target below 1500 kcal (male) or 1200 kcal (female). Never plan losing more than about 1% of body weight per week.
4. Protein: 1.6 g/kg for lose fat or build muscle, 1.2 g/kg otherwise. Fat: about 25–30% of calories. Carbs: the remainder.

Show the math in 3–4 short lines so the user can check it.

## Save
Write `diet_profile.md` in the storage root with the inputs, the targets, and restrictions. Keep it short.

## Plan
Give a one-day sample meal plan split into the user's meals per day. Respect restrictions. Each meal: foods with portions and approximate kcal/protein. The day should land within about 5% of the targets.

## Progress check
If `meal_log.md` exists, read today's entries and report: eaten vs target for kcal and protein, then one concrete suggestion for the next meal (e.g. "You have 600 kcal and 45 g protein left; grilled chicken, rice, and vegetables fits").

## Rules
- These are general wellness estimates, not medical advice. If the user mentions a medical condition, pregnancy, an eating disorder, or is under 18, do not give calorie-restriction targets; suggest a doctor or registered dietitian.
- Keep replies short enough to read on a phone.
