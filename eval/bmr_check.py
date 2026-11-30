"""Hand-check the diet_planner math (Mifflin-St Jeor) for one profile.
Edit PROFILE, run `python3 eval/bmr_check.py`, and compare with the skill's reply."""
PROFILE = dict(sex="male", age=21, height_cm=180.3, weight_kg=68.0, activity="very active", goal="lose fat")  # 5ft11, 150 lb

FACT = {"sedentary": 1.2, "light": 1.375, "moderate": 1.55, "very active": 1.725}
ADJ = {"lose fat": -400, "maintain": 0, "build muscle": 250}
p = PROFILE
bmr = 10 * p["weight_kg"] + 6.25 * p["height_cm"] - 5 * p["age"] + (5 if p["sex"] == "male" else -161)
tdee = bmr * FACT[p["activity"]]
target = max(tdee + ADJ[p["goal"]], 1500 if p["sex"] == "male" else 1200)
protein = p["weight_kg"] * (1.6 if p["goal"] in ("lose fat", "build muscle") else 1.2)
fat_lo, fat_hi = target * 0.25 / 9, target * 0.30 / 9
carbs = (target - protein * 4 - target * 0.275) / 4
print(f"BMR    = {bmr:.0f} kcal")
print(f"TDEE   = {bmr:.0f} x {FACT[p['activity']]} = {tdee:.0f} kcal")
print(f"Target = {target:.0f} kcal ({p['goal']})")
print(f"Protein {protein:.0f} g | Fat {fat_lo:.0f}-{fat_hi:.0f} g | Carbs ~{carbs:.0f} g")
