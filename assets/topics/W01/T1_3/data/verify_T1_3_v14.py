"""Assert every number in Topic 1.3 v1.4 (run from topic folder).

Row-level CSVs were generated deterministically: faculty counts
40/35/25 shuffled with random.Random(13); satisfaction counts
2/5/10/15/8 shuffled with random.Random(40). This script regenerates
both sequences and compares them with the shipped files.
"""
import csv
import random
import statistics as s
from collections import Counter

fac_rows = list(csv.DictReader(open("data/faculty_survey_synthetic.csv")))
fac = [r["faculty"] for r in fac_rows]
expected = ["Arts"] * 40 + ["Science"] * 35 + ["Medicine"] * 25
random.Random(13).shuffle(expected)
assert fac == expected and len(fac) == 100
assert Counter(fac) == {"Arts": 40, "Science": 35, "Medicine": 25}
codes = [int(r["faculty_code"]) for r in fac_rows]
assert s.mean(codes) == 1.85  # 185/100, the meaningless "mean faculty"
relabel = {"Arts": 3, "Science": 1, "Medicine": 2}
assert s.mean([relabel[f] for f in fac]) == 2.05  # 205/100 after relabelling
assert s.mode(fac) == "Arts"

sat_rows = list(csv.DictReader(open("data/satisfaction_synthetic.csv")))
sat = [int(r["satisfaction_code"]) for r in sat_rows]
expected_sat = [c for c, n in zip(range(1, 6), [2, 5, 10, 15, 8])
                for _ in range(n)]
random.Random(40).shuffle(expected_sat)
assert sat == expected_sat and len(sat) == 40
counts = [Counter(sat)[c] for c in range(1, 6)]
assert counts == [2, 5, 10, 15, 8]
assert [c / 40 for c in counts] == [0.05, 0.125, 0.25, 0.375, 0.2]
cum, run = [], 0
for c in counts:
    run += c
    cum.append(run / 40)
assert cum == [0.05, 0.175, 0.425, 0.8, 1.0]
assert next(c for c, p in zip(range(1, 6), cum) if p >= 0.5) == 4
assert s.mode(sat) == 4 and s.mean(sat) == 3.55  # 142/40
assert s.mean([{1: 1, 2: 2, 3: 3, 4: 4, 5: 10}[c] for c in sat]) == 4.55

small = {}
for r in csv.DictReader(open("data/small_examples_synthetic.csv")):
    small.setdefault((r["dataset"], r["variable"]), []).append(r["value"])
study = [float(v) for v in small[("study_time_min", "study_time")]]
assert s.mean(study) == 78 and s.mean(study) / 60 == 1.30
mixed = [float(v) for v in small[("mixed_unit_column", "study_time_mixed")]]
assert abs(s.mean(mixed) - 24.9) < 1e-12
modes = small[("sha_tin_journeys", "mode")]
times = [float(v) for v in small[("sha_tin_journeys", "travel_time_min")]]
comfort = [int(v) for v in small[("sha_tin_journeys", "comfort_1_to_5")]]
assert s.mode(modes) == "MTR" and Counter(modes)["MTR"] == 3
assert sum(times) == 296 and abs(s.mean(times) - 49.3333333333) < 1e-9
assert abs(max(times) / min(times) - 64 / 35) < 1e-12  # 1.83 to 2 d.p.
assert sorted(comfort) == [2, 3, 4, 4, 4, 5] and s.mode(comfort) == 4
group_b = [int(small[("satisfaction_group_b_counts", f"category_{c}")][0])
           for c in range(1, 6)]
assert group_b == [20, 10, 6, 3, 1] and sum(group_b) == 40
mean_b = sum(c * n for c, n in zip(range(1, 6), group_b)) / 40
assert mean_b == 1.875 and abs(3.55 / 1.875 - 1.89) < 0.005
temps = [float(v) for v in small[("exercise_temperatures_c", "temperature_c")]]
assert temps == [10, 20] and (20 * 9 / 5 + 32) / (10 * 9 / 5 + 32) == 68 / 50
assert abs(86 / 68 - 1.2647) < 0.00005  # temperature boundary frame

for f in ["outputs/scales_summaries_r.txt",
          "outputs/scales_summaries_python.txt"]:
    t = open(f).read()
    for needle in ["100", "40", "1.85", "2.05", "3.55", "4.55", "Arts",
                   "Satisfied"]:
        assert needle in t, (f, needle)
# Figure protocol: statistical figures plot script-generated CSVs only.
def fig(name):
    return list(csv.DictReader(open(f"data/{name}")))

fc = fig("fig_faculty_counts.csv")
assert [r["faculty"] for r in fc] == ["Arts", "Science", "Medicine"]
assert [int(r["count"]) for r in fc] == [40, 35, 25]
assert sum(int(r["count"]) for r in fc) == 100  # bars sum to n, one per category
sc = fig("fig_satisfaction_counts.csv")
assert [int(r["category"]) for r in sc] == [1, 2, 3, 4, 5]
assert [int(r["count"]) for r in sc] == counts
assert sum(int(r["count"]) for r in sc) == 40
assert [int(r["highlight"]) for r in sc] == [0, 0, 0, 15, 0]  # median/mode bar
st = fig("fig_sha_tin_times.csv")
assert [float(r["travel_time_min"]) for r in st] == times  # points match data
assert all(abs(float(r["mean_min"]) - 296 / 6) < 0.001 for r in st)
sg = fig("fig_satisfaction_groups.csv")
assert [int(r["group_a"]) for r in sg] == counts
assert [int(r["group_b"]) for r in sg] == group_b
assert sum(int(r["group_a"]) for r in sg) == 40
assert sum(int(r["group_b"]) for r in sg) == 40
mu = fig("fig_mixed_unit.csv")
assert sorted(float(r["value"]) for r in mu) == sorted(mixed)
mm = fig("fig_mixed_mean.csv")
assert abs(float(mm[0]["value"]) - 24.9) < 1e-9  # annotation matches data
tex = open("content.tex").read()
assert "coordinates {" not in tex  # no hand-typed bar heights/coordinates
for name in ["fig_faculty_counts", "fig_satisfaction_counts",
             "fig_sha_tin_times", "fig_satisfaction_groups",
             "fig_mixed_unit", "fig_mixed_mean"]:
    assert f"data/{name}.csv" in tex, name
print("FIGURE CHECKS PASSED: 5 statistical figures, script-generated CSVs")
print("ALL CHECKS PASSED: Topic 1.3 v1.4")
