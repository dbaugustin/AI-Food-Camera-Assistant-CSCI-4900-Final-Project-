# Evaluation run 1: all 10 photos in ONE request ("batch")

Prompt: "there are ten meals in /fatfs/meal_photos Use food_nutrition on them and give the full table, dont log anything"
Model: claude-haiku-4-5 via ESP-Claw `inspect_image`.

Ground truth for identification = what is actually on the plate (checked by eye from the original photos).
No official nutrition exists for these home/cafeteria meals, so calories are NOT scored for accuracy here.

| Meal | Actually on the plate | Skill identified | ID result | Skill kcal |
|---|---|---|---|---|
| 1 (food.webp) | chicken, yellow rice, lettuce, Mediterranean white sauce (confirmed by owner) | beef, potato, greens, cauliflower, sauce + "egg noodles" | WRONG | 1310 |
| 2 | chicken sub, yogurt w/ pecans + honey, cola | sub, yogurt w/ granola, cola + pasta salad (neighbor's plate) | Correct, 1 background item | 1400 |
| 3 | burger, steak fries, pickle, ketchup, margarita, water | burger, fries, "jalapeno", ketchup, cocktail, water + bacon, bread roll (other plates) | Correct, 2 background items | 1374 |
| 4 | mac & cheese, seasoned chicken chunks | mac & cheese, "ground meat" | Partial (protein wrong) | 1350 |
| 5 | rigatoni, chicken, butternut squash, cream sauce | rigatoni, chicken, "yellow bell pepper", cream sauce | Correct (squash mislabeled) | 589 |
| 6 | rigatoni, chicken, spinach, sun-dried tomato, cream sauce | penne, chicken/pork, herbs, oil | Mostly correct (missed spinach, sauce) | 632 |
| 7 | rigatoni alfredo, chili flakes, parsley | "layered frosted cake" | WRONG | 1055 |
| 8 | farfalle, breaded chicken, peppers, cream sauce | farfalle, breaded protein, red pepper, oil | Correct | 913 |
| 9 | mac & cheese, fried chicken, mozzarella sticks + marinara, sprinkle donut | scrambled eggs, bacon, sausage, hash browns, donut | WRONG (only donut right) | 1500 |
| 10 | pizza slice, breadsticks, marinara, tomato soup + croutons, brownie/blondie/cookie, melon, smoothie | crepes, red bean paste, toast, croutons, cookies, melon, coffee/milk | Partial (pizza, soup, sauce wrong) | 1610 |

Meal-level identification: 5 correct or mostly correct, 2 partial, 3 wrong.
Background items from neighboring plates were counted in 2 of 10 meals.

## Consistency
Meal 1 was also analyzed alone earlier: 780 kcal. In this batch run: 1310 kcal (+68%), with an
extra "noodles" item and the potato doubled (230 -> 450 kcal). Same photo, same skill.
