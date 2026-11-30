"""Score the food_nutrition skill against nutrition labels.

Fill eval/results.csv with one row per photo (label values already scaled to the
portion actually photographed; use run=1, run=2 for repeat photos), then run:
    python3 eval/score.py
Prints a per-item table, mean absolute % error (MAPE) per nutrient, and
run-to-run consistency when an item has more than one run.
"""
import csv, statistics, sys
from collections import defaultdict

path = sys.argv[1] if len(sys.argv) > 1 else "eval/results.csv"
rows = list(csv.DictReader(open(path)))
if not rows:
    sys.exit("results.csv has no rows yet")

NUT = [("kcal", "kcal"), ("protein_g", "protein"), ("carbs_g", "carbs"), ("fat_g", "fat")]

def pct_err(pred, true):
    true, pred = float(true), float(pred)
    return None if true == 0 else (pred - true) / true * 100

print(f"{'item':24} {'run':>3} {'label kcal':>10} {'pred kcal':>9} {'kcal err%':>9}  notes")
errs = defaultdict(list)
for r in rows:
    for key, name in NUT:
        e = pct_err(r[f"pred_{key}"], r[f"label_{key}"])
        if e is not None:
            errs[name].append(abs(e))
    e = pct_err(r["pred_kcal"], r["label_kcal"])
    print(f"{r['item'][:24]:24} {r['run']:>3} {float(r['label_kcal']):10.0f} {float(r['pred_kcal']):9.0f} "
          f"{'n/a' if e is None else f'{e:+.0f}':>9}  {r['notes']}")

print("\nMean absolute % error (n = photos with a nonzero label value)")
for _, name in NUT:
    v = errs[name]
    if v:
        print(f"  {name:8} {statistics.mean(v):6.1f}%   median {statistics.median(v):5.1f}%   n={len(v)}")

by_item = defaultdict(list)
for r in rows:
    by_item[r["item"]].append(float(r["pred_kcal"]))
reps = {k: v for k, v in by_item.items() if len(v) > 1}
if reps:
    print("\nConsistency (same item, repeat runs): kcal spread as % of mean")
    for k, v in reps.items():
        m = statistics.mean(v)
        print(f"  {k:24} runs={len(v)}  {min(v):.0f}-{max(v):.0f} kcal  spread {((max(v)-min(v))/m*100 if m else 0):.0f}%")
