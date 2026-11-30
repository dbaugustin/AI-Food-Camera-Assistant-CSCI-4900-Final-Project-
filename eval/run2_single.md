# Evaluation run 2: re-run one photo per request (fresh chat each)

| Meal | Actually on the plate | Single-run identification | Single kcal | Batch kcal | Earlier single kcal |
|---|---|---|---|---|---|
| 1 (food.webp) | chicken, yellow rice, lettuce, white sauce | beef, potato, cauliflower again (WRONG, no noodles this time) | 740 | 1310 | 780 |
| 7 | rigatoni alfredo | "layered cake" again, confidence medium | 1262 | 1055 | - |
| 9 | mac & cheese, fried chicken, mozzarella sticks, donut | eggs, bacon, sausage, hash patty, donut again, confidence HIGH | 1550 | 1500 | - |
| 10 | pizza, breadsticks, marinara, tomato soup + croutons, desserts, melon, smoothie | crepes, toast, brown sauce, croutons, cookies, "apple", smoothie, confidence medium | 1580 | 1610 | - |

## Findings
- Batching was not the cause of the wrong dishes: 1, 7, 9 and 10 were misidentified the same way alone.
  The errors are systematic, so re-running does not fix them.
- Batching DID hurt meal 1: alone it was 780 and 740 kcal (5% apart); in the batch it was 1310 with an invented item.
- When the dish is identified, repeat runs are stable: 9 and 10 moved 3% and 2%, meal 7 moved 18%.
- Confidence is poorly calibrated: meal 9 was wrong and reported "High" confidence.

## Fix (not implemented)
Let the user add a short text description ("rigatoni alfredo, ~2 cups") and use the photo only for portion size.
