---
{
  "name": "food_nutrition",
  "description": "Take a photo of food (or use an existing photo) and estimate its nutrition: calories, protein, carbs, fat. Use when the user asks what's in their meal, how many calories it has, or to log a meal.",
  "metadata": {
    "cap_groups": ["cap_lua", "cap_llm_inspect", "cap_files", "cap_im_tg"]
  }
}
---

# Food Nutrition Estimator

Use this skill when the user asks for nutrition, calories, or macros of food, or asks to log a meal.

## Workflow
1. If the user did not give an existing image path, activate `take_picture` and capture one photo named `meal.jpg`. If capture fails, report the error and stop.
2. Call `inspect_image` on the photo's absolute path with this prompt:
   "Identify every distinct food item in this image. For each item give: name, estimated portion (grams or common units like '1 cup'), and your confidence (high/medium/low). Note hidden items you cannot see but are likely (oil, butter, sauce, dressing). If there is no food, say NO_FOOD."
3. If the result is NO_FOOD, tell the user no food was detected and ask them to retake the photo with the food centered and well lit.
4. For each item, estimate calories (kcal), protein (g), carbs (g), and fat (g) using standard USDA-style reference values for that portion.
5. Reply in this format:

   **Meal estimate**
   | Item | Portion | kcal | Protein | Carbs | Fat |
   |---|---|---|---|---|---|
   | ... | ... | ... | ... | ... | ... |
   | **Total** | | **X** | **Xg** | **Xg** | **Xg** |

   Confidence: high/medium/low, with one short reason (e.g. "portion size hard to judge from above").
   One line: "Estimates from a photo; portions and hidden oils can shift totals by 20–30%."

6. If the user has a diet profile (`diet_profile.md` in the storage root, created by `diet_planner`), append one meal line to `meal_log.md` in the storage root (date, items, totals), then show progress for today: kcal eaten / daily target and protein eaten / target.
7. If the user corrects an item or portion, recompute and update the log entry.

## Rules
- Never claim exact values; always present them as estimates.
- Do not give medical advice. For medical conditions (diabetes, kidney disease, allergies), suggest checking with a doctor or dietitian.
