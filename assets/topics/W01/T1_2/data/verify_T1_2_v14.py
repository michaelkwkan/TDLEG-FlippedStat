"""Assert every number in Topic 1.2 v1.4 (run from topic folder)."""
import csv, itertools, math, statistics as s

def load(path, col):
    rows = list(csv.DictReader(open(path)))
    vals = [float(r[col]) for r in rows if float(r[col]) != -99]
    return rows, vals

# --- Part B datasets shipped in data/ ---
rows, sleep = load("data/sleep_synthetic.csv", "sleep_h")
assert len(rows) == 13 and len(sleep) == 12  # 1 missing (-99) row
assert sleep == [5, 5.5, 6, 6, 6.5, 6.5, 7, 7, 7, 7.5, 8, 9]
assert sum(sleep) == 81 and s.mean(sleep) == 6.75 and s.median(sleep) == 6.75
assert max(sleep) - min(sleep) == 4
assert abs(s.stdev(sleep) - 1.0975178606954215) < 1e-12   # s, n-1 -> 1.10
assert abs(s.pstdev(sleep) - 1.050793351076541) < 1e-12   # numpy ddof=0 -> 1.05
assert [sum(lo <= v < lo + 1 for v in sleep) for lo in (5, 6, 7, 8, 9)] == [2, 4, 4, 1, 1]

rows, pm = load("data/pm25_synthetic.csv", "pm25_ug_m3")
assert len(rows) == 11 and len(pm) == 10  # 1 missing (-99) row
assert pm == [18, 22, 25, 28, 31, 34, 38, 42, 47, 55]
assert sum(pm) == 340 and s.mean(pm) == 34.0 and s.median(pm) == 32.5
assert max(pm) - min(pm) == 37
assert abs(s.stdev(pm) - 11.623730516108463) < 1e-12      # s, n-1 -> 11.62
assert abs(s.pstdev(pm) - 11.027239001672177) < 1e-12     # numpy ddof=0 -> 11.03
assert sum(v > 35 for v in pm) == 4 and 4 / 10 == 0.40

# --- Existing deck numbers ---
A, B = [6, 7, 7, 7, 8], [3, 5, 7, 9, 11]
assert s.mean(A) == s.mean(B) == 7
assert s.variance(A) == 0.5 and s.variance(B) == 10 and 10 / 0.5 == 20
assert abs(s.stdev(A) - 0.71) < 0.005 and abs(s.stdev(B) - 3.16) < 0.005
assert 30 / 120 == 0.25 and 120 - 30 == 90
pop = [2, 4, 6, 8]
assert s.mean(pop) == 5 and s.pvariance(pop) == 5
assert abs(s.pstdev(pop) - 2.24) < 0.005
means = [sum(c) / 2 for c in itertools.combinations(pop, 2)]
assert means == [3, 4, 5, 5, 6, 7] and s.mean(means) == 5
assert abs(s.pvariance(means) - 10 / 6) < 1e-12
assert abs(s.pstdev(means) - 1.29) < 0.005
assert sum(m == 5 for m in means) == 2
assert all(sum(v in c for c in itertools.combinations(pop, 2)) == 3 for v in pop)
pts = [(4.0, 82), (4.5, 68), (3.6, 56), (5.4, 66), (4.0, 53), (4.1, 58),
       (5.1, 70), (5.5, 54), (9.0, 64), (2.2, 48), (3.1, 54), (8.4, 33),
       (6.6, 60), (5.7, 62), (4.2, 65), (0.3, 70), (4.6, 57), (6.0, 63)]
xs, ys = [p[0] for p in pts], [p[1] for p in pts]
assert len(ys) == 18 and sum(ys) == 1083
assert abs(s.mean(ys) - 60.17) < 0.005 and s.median(ys) == 61.0
assert abs(s.stdev(ys) - 10.46) < 0.005
assert abs(s.stdev(ys) / math.sqrt(18) - 2.47) < 0.005
assert abs(s.correlation(xs, ys) - (-0.24)) < 0.005
assert 1083 / 20 == 54.15
# Exercises use separate data from the worked examples
assert s.mean([4, 6, 6, 8]) == 6 and abs(s.variance([4, 6, 6, 8]) - 8 / 3) < 1e-12
assert abs(s.stdev([4, 6, 6, 8]) - 1.63) < 0.005
ex_means = [sum(c) / 2 for c in itertools.combinations([1, 3, 5], 2)]
assert ex_means == [2, 3, 4] and s.mean(ex_means) == s.mean([1, 3, 5]) == 3
# Verbatim outputs shipped contain the headline numbers and versions
r_out = open("outputs/sleep_pm25_r.txt").read()
py_out = open("outputs/sleep_pm25_python.txt").read()
for needle in ["R version", "6.75", "1.097518", "34", "32.5", "11.62373", "4 of 10"]:
    assert needle in r_out, needle
for needle in ["Python", "numpy", "pandas", "6.75", "1.050793351076541",
               "11.027239001672177", "4 of 10"]:
    assert needle in py_out, needle
# --- Figure protocol (v1.4): generate every statistical figure's CSV ---
# This script asserts the slide numbers above, so it is also the generator of
# the plotted data: content.tex must use \addplot table on these CSVs only
# (never hand-typed coordinates/bar heights). Re-run before compiling if a
# fig_*.csv is missing. Diagram/flowchart TikZ carries no data and stays.
from collections import Counter

def write_csv(name, header, rows):
    with open(f"data/{name}", "w", newline="") as f:
        w = csv.writer(f); w.writerow(header)
        for r in rows:
            w.writerow([f"{v:g}" if isinstance(v, float) else v for v in r])

def stacked(vals, base, step=1.0):
    seen, out = Counter(), []
    for v in vals:
        out.append((v, base + step * seen[v])); seen[v] += 1
    return out

def vline(x, y0, y1): return [(x, y0), (x, y1)]          # reference line
def hline(y, x0, x1): return [(x0, y), (x1, y)]
def shade(x0, x1, y0, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

# Source datasets for figures whose data were previously only in this script
write_csv("groups_ab_synthetic.csv", ["group", "sleep_h"],
          [("A", v) for v in A] + [("B", v) for v in B])
write_csv("tiny_population.csv", ["value"], [(v,) for v in pop])
write_csv("quiz_complete_synthetic.csv", ["study_h", "score"], pts)

# Fig 1: sleep dot plot (stacked) + range shading + mean/median line
write_csv("fig_sleep_dot.csv", ["x", "y"], stacked(sleep, 1))
write_csv("fig_sleep_dot_shade.csv", ["x", "y"], shade(min(sleep), max(sleep), 0, 3.75))
write_csv("fig_sleep_dot_mean.csv", ["x", "y"], vline(s.mean(sleep), 0, 3.75))
# Fig 2: sleep histogram (1-hour bins from 5) + mean/median line
hist = [(lo + 0.5, sum(lo <= v < lo + 1 for v in sleep)) for lo in (5, 6, 7, 8, 9)]
write_csv("fig_sleep_hist.csv", ["x", "count"], hist)
write_csv("fig_sleep_hist_mean.csv", ["x", "y"], vline(s.mean(sleep), 0, 4.9))
# Fig 3: groups A/B dot plots (A row y=2, B row y=1) + range shading + mean line
seen_a, a_pts = Counter(), []
for v in A:  # centre each stack on the row y=2
    a_pts.append((v, 2 + 0.22 * (seen_a[v] - (A.count(v) - 1) / 2)))
    seen_a[v] += 1
write_csv("fig_groups_a.csv", ["x", "y"], a_pts)
write_csv("fig_groups_b.csv", ["x", "y"], stacked(B, 1))
write_csv("fig_groups_a_shade.csv", ["x", "y"], shade(min(A), max(A), 1.62, 2.62))
write_csv("fig_groups_b_shade.csv", ["x", "y"], shade(min(B), max(B), 0.62, 1.38))
write_csv("fig_groups_mean.csv", ["x", "y"], vline(s.mean(A), 0.45, 2.65))
# Fig 4: proportion bar, 30 of 120 at least 7 h (stacked segments, row y=1)
write_csv("fig_proportion.csv", ["at_least_7h", "fewer_than_7h", "row"],
          [(30, 120 - 30, 1)])
# Fig 5: sampling distribution of x-bar (counts over the 6 samples) + mu hits
samp = sorted(Counter(means).items())
write_csv("fig_sampling_dist.csv", ["x", "count"], samp)
write_csv("fig_sampling_hit.csv", ["x", "count"],
          [(x, c) for x, c in samp if x == s.mean(pop)])
write_csv("fig_sampling_mu.csv", ["x", "y"], vline(s.mean(pop), 0, 2.55))
# Fig 6: PM2.5 bars in recorded order + mean line
write_csv("fig_pm25_bars.csv", ["morning", "pm25_ug_m3"],
          [(i + 1, v) for i, v in enumerate(pm)])
write_csv("fig_pm25_mean.csv", ["x", "y"], hline(s.mean(pm), 0.4, 10.6))
# Fig 7: quiz scatter (study hours vs score) + mean-score line
write_csv("fig_quiz_scatter.csv", ["study_h", "score"], pts)
write_csv("fig_quiz_mean.csv", ["x", "y"], hline(round(s.mean(ys), 2), 0, 10))

# --- Figure checks: re-read shipped CSVs and content.tex ---
def read_csv(name):
    return list(csv.DictReader(open(f"data/{name}")))

def pairs(name, cx="x", cy="y"):
    return [(float(r[cx]), float(r[cy])) for r in read_csv(name)]

tex = open("content.tex").read()
assert "coordinates {" not in tex and "coordinates{" not in tex, "hand-typed plot coordinates remain"
fig_files = ["fig_sleep_dot", "fig_sleep_dot_shade", "fig_sleep_dot_mean",
             "fig_sleep_hist", "fig_sleep_hist_mean", "fig_groups_a",
             "fig_groups_b", "fig_groups_a_shade", "fig_groups_b_shade",
             "fig_groups_mean", "fig_proportion", "fig_sampling_dist",
             "fig_sampling_hit", "fig_sampling_mu", "fig_pm25_bars",
             "fig_pm25_mean", "fig_quiz_scatter", "fig_quiz_mean"]
for name in fig_files:  # every generated CSV is plotted via \addplot table
    assert f"table" in tex and f"data/{name}.csv" in tex, name
assert "addlegendentry" not in tex  # no legends; labels sit inside axes

# Plotted points match shipped data (multisets / exact rows)
assert sorted(x for x, _ in pairs("fig_sleep_dot.csv")) == sorted(sleep)
assert [y for _, y in pairs("fig_sleep_dot.csv")] == \
       [y for _, y in stacked(sleep, 1)]
src_ab = read_csv("groups_ab_synthetic.csv")
assert sorted(x for x, _ in pairs("fig_groups_a.csv")) == \
       sorted(float(r["sleep_h"]) for r in src_ab if r["group"] == "A")
assert sorted(x for x, _ in pairs("fig_groups_b.csv")) == \
       sorted(float(r["sleep_h"]) for r in src_ab if r["group"] == "B")
assert pairs("fig_quiz_scatter.csv", "study_h", "score") == \
       [(float(r["study_h"]), float(r["score"]))
        for r in read_csv("quiz_complete_synthetic.csv")] == \
       [(float(x), float(y)) for x, y in pts]
assert pairs("fig_pm25_bars.csv", "morning", "pm25_ug_m3") == \
       [(float(i + 1), v) for i, v in enumerate(pm)]

# Bar counts sum to n, one bar per category
for name, n in [("fig_sleep_hist.csv", 12), ("fig_sampling_dist.csv", 6)]:
    bars = pairs(name, "x", "count")
    assert sum(c for _, c in bars) == n, name
    assert len({x for x, _ in bars}) == len(bars), name  # one bar/category
prop = read_csv("fig_proportion.csv")[0]
assert int(prop["at_least_7h"]) + int(prop["fewer_than_7h"]) == 120
assert pairs("fig_sampling_hit.csv", "x", "count") == [(5.0, 2.0)]
assert len(pairs("fig_pm25_bars.csv", "morning", "pm25_ug_m3")) == 10

# Reference lines / shading endpoints equal the computed summaries
assert pairs("fig_sleep_dot_mean.csv")[0][0] == s.mean(sleep) == s.median(sleep)
assert pairs("fig_sleep_hist_mean.csv")[0][0] == s.mean(sleep)
assert pairs("fig_groups_mean.csv")[0][0] == s.mean(A) == s.mean(B)
assert pairs("fig_sampling_mu.csv")[0][0] == s.mean(pop)
assert pairs("fig_pm25_mean.csv")[0][1] == s.mean(pm)
assert pairs("fig_quiz_mean.csv")[0][1] == round(s.mean(ys), 2)
assert [x for x, _ in pairs("fig_sleep_dot_shade.csv")] == [5, 9, 9, 5]
assert [x for x, _ in pairs("fig_groups_a_shade.csv")] == [6, 8, 8, 6]
assert [x for x, _ in pairs("fig_groups_b_shade.csv")] == [3, 11, 11, 3]

# Annotations on slides match computed values and outputs/*.txt
for needle in [r"mean $=$ median $=6.75$ h", "counts $2,4,4,1,1$",
               r"B ($s=3.16$)", r"A ($s=0.71$)", r"mean $=7$",
               r"$\hat p = 30/120 = 0.25$ (25\%)", "30 students",
               "90 students reported fewer than 7 h", r"$\mu=5$",
               r"2 hit $\mu$", r"mean $\bar x=34.0$",
               "4 of 10 above 35 (illustrative)", "mean score 60.17",
               r"$r\approx-0.24$"]:
    assert needle in tex, needle
for needle in ["6.75", "34", "32.5", "4 of 10"]:  # Part B figures vs outputs
    assert needle in r_out and needle in py_out, needle
assert f"{s.mean(sleep):.2f}" == "6.75" and f"{s.mean(pm):.1f}" == "34.0"
assert f"{s.median(pm):.1f}" == "32.5" and f"{s.mean(ys):.2f}" == "60.17"
assert f"{s.correlation(xs, ys):.2f}" == "-0.24"
print("FIGURE CHECKS PASSED: 7 statistical figures, "
      f"{len(fig_files)} fig CSVs generated + checked")
print("ALL CHECKS PASSED: Topic 1.2 v1.4")
