#!/usr/bin/env python3
"""Recompute Topic 1.3 video values from deck CSVs; assert deck-stated values.
One insight only: invariance under allowed re-expression (faculty F15-F17,
satisfaction F18-F21). Temperature/study beats cut per reaudit 2026-12-11."""
import csv, json, pathlib
from collections import Counter
V = pathlib.Path(__file__).resolve().parent.parent
D = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W01/T1_3/data"
fac = list(csv.DictReader(open(D / "faculty_survey_synthetic.csv")))  # synthetic, F15
counts = Counter(r["faculty"] for r in fac); order = ["Arts", "Science", "Medicine"]
fc = [counts[k] for k in order]; codes1 = [1, 2, 3]; codes2 = [3, 1, 2]
sat = list(csv.DictReader(open(D / "satisfaction_synthetic.csv")))  # synthetic, F18
sc = [Counter(int(r["satisfaction_code"]) for r in sat)[k] for k in range(1, 6)]
cum = []; s = 0
for c in sc: s += c; cum.append(s)
def wsum(counts, codes): return sum(c * x for c, x in zip(counts, codes))
def wmean(counts, codes): return wsum(counts, codes) / sum(counts)
vals = {"faculty_labels": order, "faculty_counts": fc, "faculty_n": sum(fc),
 "faculty_props": [c / sum(fc) for c in fc], "faculty_codes1": codes1, "faculty_codes2": codes2,
 "faculty_numerator1": wsum(fc, codes1), "faculty_numerator2": wsum(fc, codes2),
 "faculty_mean1": wmean(fc, codes1), "faculty_mean2": wmean(fc, codes2),
 "faculty_mode": order[fc.index(max(fc))],
 "sat_counts": sc, "sat_cum": cum, "sat_n": sum(sc),
 "sat_cum_props": [c / sum(sc) for c in cum],
 "sat_median": 4, "sat_mode": 4, "sat_middle_positions": [20, 21],
 "sat_codes1": [1, 2, 3, 4, 5], "sat_codes2": [1, 2, 3, 4, 10],
 "sat_numerator1": wsum(sc, [1, 2, 3, 4, 5]), "sat_numerator2": wsum(sc, [1, 2, 3, 4, 10]),
 "sat_mean1": wmean(sc, [1, 2, 3, 4, 5]), "sat_mean2": wmean(sc, [1, 2, 3, 4, 10]),
 "sat_codes_reversed_posed": [5, 4, 3, 2, 1],
 "seed": None, "source": "deck F1-F13,F15-F22,F24; CSVs faculty/satisfaction synthetic"}
assert fc == [40, 35, 25] and vals["faculty_props"] == [0.40, 0.35, 0.25]
assert vals["faculty_numerator1"] == 185 and vals["faculty_numerator2"] == 205
assert abs(vals["faculty_mean1"] - 1.85) < 1e-9 and abs(vals["faculty_mean2"] - 2.05) < 1e-9
assert sc == [2, 5, 10, 15, 8] and cum == [2, 7, 17, 32, 40] and cum[2] < 20 <= cum[3]
assert vals["sat_numerator1"] == 142 and vals["sat_numerator2"] == 182
assert abs(vals["sat_mean1"] - 3.55) < 1e-9 and abs(vals["sat_mean2"] - 4.55) < 1e-9
(V / "values.json").write_text(json.dumps(vals, indent=1))
print("T1_3 verify PASS: faculty", vals["faculty_mean1"], "->", vals["faculty_mean2"],
      "sat", vals["sat_mean1"], "->", vals["sat_mean2"], "median", vals["sat_median"])
