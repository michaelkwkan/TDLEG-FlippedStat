"""Figure data for Topic 2.2 (v1.4 figure protocol, Kan 2026-12-10 15:51).

Same computations as the slide numbers: reads the shipped data/*.csv files
(the survey numbers are those printed verbatim in outputs/import_check_*.txt
by code/import_check.py / .R; hospital and PM2.5 numbers are those asserted
in data/T2_2_v14_expected_values.txt) and writes data/fig_*.csv files that
content.tex plots with \\addplot table. No density, bar height or plotted
coordinate is hand-typed in the .tex. There is no density figure in this deck.
Run from this topic folder: python3 code/make_figures.py
"""
import csv, pathlib, statistics as s
from collections import Counter
D = pathlib.Path("data")

def rows(name):
    with open(D / name) as f:
        return list(csv.DictReader(f))

def write(name, header, data):
    with open(D / name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(data)
    print("wrote", name, data)

survey = rows("w02_survey_synthetic.csv")
assert len(survey) == 60
sleep_ok = [r for r in survey if r["sleep_hours"] not in ("", "unknown")]
comm = [int(r["commute_min"]) for r in survey]
valid = [x for x in comm if x != -99]
both = sum(1 for r in survey
           if r["sleep_hours"] not in ("", "unknown") and int(r["commute_min"]) != -99)

# F1 (fs22-5) usable-n bars: nested counts, not a partition (54 <= 56 <= 60)
write("fig_usable_n.csv", ["count", "row"],
      [[both, 1], [len(sleep_ok), 2], [len(survey), 3]])

# F2 (fs22-8) faculty partition, order as printed in outputs/import_check_python.txt
order = ["Arts", "Business", "Social Science", "Engineering", "Medicine", "Science"]
fac = Counter(r["faculty"] for r in survey)
assert set(fac) == set(order) and sum(fac.values()) == 60
write("fig_faculty_counts.csv", ["category", "count"],
      [[i + 1, fac[name]] for i, name in enumerate(order)])

# F3 (fs22-11) year / satisfaction partitions as stacked segments.
# Row 2 = year (4 segments), row 1 = satisfaction (5 segments); each row sums to 60.
yr = Counter(int(r["year"]) for r in survey)
sat = Counter(int(r["satisfaction_1to5"]) for r in survey)
year_counts = [yr[k] for k in (1, 2, 3, 4)]
sat_counts = [sat[k] for k in range(1, 6)]
assert sum(year_counts) == 60 and sum(sat_counts) == 60
for i in range(5):
    # pgfplots stacked plots need equal coordinate counts: year has no 5th
    # segment, so seg5 carries a 0 with an empty label for the year row.
    year_seg = year_counts[i] if i < len(year_counts) else 0
    seg = [[sat_counts[i], 1, sat_counts[i]],
           [year_seg, 2, year_seg if year_seg else ""]]
    write(f"fig_partition_seg{i + 1}.csv", ["count", "row", "label"], seg)
write("fig_partition_total_line.csv", ["x", "y"], [[len(survey), 0.35], [len(survey), 2.65]])

# F4 (fs22-21) problem cells: blank / unknown / -99, summing to 6 of 360 cells
blank = sum(r["sleep_hours"] == "" for r in survey)
unknown = sum(r["sleep_hours"] == "unknown" for r in survey)
sentinel = sum(x == -99 for x in comm)
assert blank + unknown + sentinel == 6
write("fig_problem_cells.csv", ["count", "row"],
      [[blank, 1], [unknown, 2], [sentinel, 3]])

# F5 (fs22-29) commute strip: every valid value in file order, deterministic
# vertical jitter cycle (display only; x values are the shipped data exactly),
# the two -99 codes, and the two mean lines (rounded as annotated / in outputs).
jitter = [1.82, 2.0, 2.18]
write("fig_commute_valid.csv", ["commute_min", "y"],
      [[x, jitter[i % 3]] for i, x in enumerate(valid)])
write("fig_commute_sentinel.csv", ["commute_min", "y"],
      [[-99, 0.85], [-99, 1.15]])
assert sentinel == 2 and len(valid) == 58
write("fig_commute_mean_valid.csv", ["x", "y"],
      [[round(s.mean(valid), 2), 0.4], [round(s.mean(valid), 2), 2.35]])
write("fig_commute_mean_wrong.csv", ["x", "y"],
      [[round(s.mean(comm), 2), 0.4], [round(s.mean(comm), 2), 2.35]])

# F6 (fs22-32) hospital systolic means: correct (999 recoded) vs codes kept
h = [int(r["systolic_mmhg"]) for r in rows("hospital_bp_synthetic.csv")]
hv = [x for x in h if x != 999]
assert len(h) == 40 and len(hv) == 38
write("fig_hospital_correct.csv", ["x", "mean_mmhg", "label"],
      [[1, round(s.mean(hv), 2), f"{s.mean(hv):.1f}"]])
write("fig_hospital_kept.csv", ["x", "mean_mmhg", "label"],
      [[2, round(s.mean(h), 2), f"{s.mean(h):.2f}"]])

# F7 (fs22-38) Sha Tin PM2.5 means: codes kept / zero-filled / correct
a = [int(r["pm25_ug_m3"]) for r in rows("sha_tin_pm25_synthetic.csv")]
av = [x for x in a if x != -999]
assert len(a) == 24 and len(av) == 20
write("fig_pm25_kept.csv", ["x", "mean_pm25", "label"],
      [[1, round(s.mean(a), 2), f"{s.mean(a):.1f}"]])
write("fig_pm25_zero.csv", ["x", "mean_pm25", "label"],
      [[2, round(sum(av) / len(a), 2), f"{sum(av) / len(a):.1f}"]])
write("fig_pm25_correct.csv", ["x", "mean_pm25", "label"],
      [[3, round(s.mean(av), 2), f"{s.mean(av):.1f}"]])

print("figure data written; slide numbers recomputed from shipped CSVs")
