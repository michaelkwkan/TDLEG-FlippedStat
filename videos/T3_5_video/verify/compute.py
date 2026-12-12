#!/usr/bin/env python3
"""Verify Topic 3.5 video values against deck CSVs/expected values (fs35 frames in crosswalk)."""
import csv, json, math, pathlib, statistics
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W03/T3_5"

def rows(name):
    with open(DECK / "data" / name) as f: return list(csv.DictReader(f))

# Synthetic score groups (fs35-1..4): median-of-halves IQR, as deck states.
g = rows("scores_synthetic.csv")
groups = {}
for name in ("group1", "group2"):
    x = sorted(float(r["score_marks"]) for r in g if r["group"] == name)
    q1, q3 = statistics.median(x[:2]), statistics.median(x[3:])
    groups[name] = {"values": x, "n": len(x), "mean": statistics.mean(x),
                    "range": max(x) - min(x), "q1_halves": q1, "q3_halves": q3,
                    "iqr_halves": q3 - q1, "s_n_1": statistics.stdev(x)}
assert groups["group1"]["values"] == [62, 64, 65, 66, 68]
assert groups["group2"]["values"] == [45, 55, 65, 75, 85]
assert (groups["group1"]["mean"], groups["group1"]["range"], groups["group1"]["iqr_halves"]) == (65, 6, 4)
assert (groups["group2"]["mean"], groups["group2"]["range"], groups["group2"]["iqr_halves"]) == (65, 40, 30)

# Eight values (fs35-5..11, fs35-30..32): deviations cancel, squares sum to 52.
x = [float(r["value"]) for r in rows("eight_values.csv")]
mean = statistics.mean(x)
devs = [v - mean for v in x]
squares = [d * d for d in devs]
eight = {"values": x, "n": len(x), "mean": mean, "deviations": devs, "squares": squares,
         "dev_sum": sum(devs), "ss": sum(squares),
         "s2_n_1": sum(squares) / 7, "s_n_1": statistics.stdev(x),
         "sigma2_n": sum(squares) / 8, "sigma_n": statistics.pstdev(x)}
assert x == [1, 2, 3, 3, 5, 6, 7, 9] and mean == 4.5
assert devs == [-3.5, -2.5, -1.5, -1.5, 0.5, 1.5, 2.5, 4.5] and sum(devs) == 0
assert squares == [12.25, 6.25, 2.25, 2.25, 0.25, 2.25, 6.25, 20.25] and sum(squares) == 52
assert round(eight["s2_n_1"], 2) == 7.43 and round(eight["s_n_1"], 2) == 2.73
assert eight["sigma2_n"] == 6.5 and round(eight["sigma_n"], 2) == 2.55
# Software-default trap (fs35-30..32): divide-by-n returns 2.55, ddof=1 returns s.
assert round(math.sqrt(sum(squares) / 8), 2) == 2.55
assert round(math.sqrt(sum(squares) / 7), 2) == 2.73

# n-1 correction size (fs35-18): sqrt(n/(n-1)) - 1, in percent.
correction = {str(n): (math.sqrt(n / (n - 1)) - 1) * 100 for n in (2, 4, 8, 20, 100)}
assert [round(correction[str(n)], 1) for n in (2, 4, 8, 20, 100)] == [41.4, 15.5, 6.9, 2.6, 0.5]

# Harder 68 -> 98 range-vs-IQR variant (fs35-predict-range) posed only, not computed.
vals = {"groups": groups, "eight": eight, "correction_pct": correction,
        "source": "deck fs35-predict-intro,1,2,3,4,predict-variance,5,6,7,8,9,10,11,16,17,18,30,31,32,predict-range; data/scores_synthetic.csv, eight_values.csv + T3_5_v14_expected_values.txt; synthetic labels preserved; gated exercises not read"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T3_5 verify PASS: groups R/IQR", groups["group1"]["range"], groups["group1"]["iqr_halves"],
      groups["group2"]["range"], groups["group2"]["iqr_halves"],
      "SS", eight["ss"], "s", round(eight["s_n_1"], 2), "sigma", round(eight["sigma_n"], 2),
      "correction8", round(correction["8"], 1))
