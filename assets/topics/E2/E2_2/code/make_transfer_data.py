"""Deterministic synthetic transfer dataset (no randomness, no seed).
Margins asserted in verify_E2_2.py: 180 rows; junior/senior 90 each;
lunch_source junior 45/27/18, senior 30/36/24 (canteen/restaurant/home);
satisfaction counts 8/22/55/60/35; skipped_lunch 18 junior + 9 senior.
"""
import csv

rows = []
plan = [("junior", [("canteen", 45), ("restaurant", 27), ("home", 18)], 18),
        ("senior", [("canteen", 30), ("restaurant", 36), ("home", 24)], 9)]
sat_pool = [s for s, n in zip(range(1, 6), [8, 22, 55, 60, 35])
            for _ in range(n)]
# Interleave satisfaction deterministically so it is not sorted by cohort.
sat_pool = sat_pool[::2] + sat_pool[1::2]
i = 0
for cohort, sources, n_skip in plan:
    block = [src for src, n in sources for _ in range(n)]
    for j, src in enumerate(block):
        rows.append({"cohort": cohort, "lunch_source": src,
                     "satisfaction": sat_pool[i],
                     "skipped_lunch": 1 if j < n_skip else 0})
        i += 1
with open("data/transfer_canteen_synthetic.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
print("wrote", len(rows), "rows")
