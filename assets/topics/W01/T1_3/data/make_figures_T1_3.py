"""Generate figure CSVs for Topic 1.3 from the shipped synthetic data.

Every statistical figure in content.tex is plotted with \\addplot table
from one of these CSVs; no bar heights or coordinates are hand-typed.
Run from the topic folder: python3 data/make_figures_T1_3.py
"""
import csv
from collections import Counter

fac = [r["faculty"] for r in
       csv.DictReader(open("data/faculty_survey_synthetic.csv"))]
order = ["Arts", "Science", "Medicine"]
with open("data/fig_faculty_counts.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["faculty", "count"])
    for f in order:
        w.writerow([f, Counter(fac)[f]])

sat = [int(r["satisfaction_code"]) for r in
       csv.DictReader(open("data/satisfaction_synthetic.csv"))]
with open("data/fig_satisfaction_counts.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["category", "count", "highlight"])
    for c in range(1, 6):
        n = Counter(sat)[c]
        w.writerow([c, n, n if c == 4 else 0])

small = {}
for r in csv.DictReader(open("data/small_examples_synthetic.csv")):
    small.setdefault((r["dataset"], r["variable"]), []).append(r["value"])
times = [float(v) for v in small[("sha_tin_journeys", "travel_time_min")]]
mean_t = sum(times) / len(times)
with open("data/fig_sha_tin_times.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["journey", "travel_time_min", "mean_min"])
    for i, t in enumerate(times, 1):
        w.writerow([i, f"{t:g}", f"{mean_t:.3f}"])

group_b = [int(small[("satisfaction_group_b_counts", f"category_{c}")][0])
           for c in range(1, 6)]
with open("data/fig_satisfaction_groups.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["category", "group_a", "group_b"])
    for c in range(1, 6):
        w.writerow([c, Counter(sat)[c], group_b[c - 1]])

mixed = [float(v) for v in small[("mixed_unit_column", "study_time_mixed")]]
with open("data/fig_mixed_unit.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["value", "y"])
    for v in mixed:
        w.writerow([f"{v:g}", 1])
with open("data/fig_mixed_mean.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["value", "y"])
    w.writerow([f"{sum(mixed) / len(mixed):.1f}", 1])

print("figure CSVs written: fig_faculty_counts, fig_satisfaction_counts,")
print("fig_sha_tin_times, fig_satisfaction_groups, fig_mixed_unit, fig_mixed_mean")
