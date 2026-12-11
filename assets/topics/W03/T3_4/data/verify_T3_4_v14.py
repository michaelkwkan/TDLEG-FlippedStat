"""Assert every number in Topic 3.4 v1.4 (run from topic folder)."""
import csv, statistics as st
import numpy as np
from matplotlib.cbook import boxplot_stats


def q_inc(x, p):  # inclusive / R type 7 / numpy linear: h=(n-1)p+1
    return float(np.percentile(x, 100 * p, method="linear"))


def q_exc(x, p):  # exclusive / R type 6 / numpy weibull: h=(n+1)p
    return float(np.percentile(x, 100 * p, method="weibull"))


def fences(x, q=q_inc):
    q1, q3 = q(x, 0.25), q(x, 0.75)
    iqr = q3 - q1
    return q1, st.median(x), q3, iqr, q1 - 1.5 * iqr, q3 + 1.5 * iqr


# --- journeys (MTR / bus), shipped CSV
j = list(csv.DictReader(open("data/journeys_synthetic.csv")))
mtr = [int(r["time_min"]) for r in j if r["mode"] == "MTR"]
bus = [int(r["time_min"]) for r in j if r["mode"] == "bus"]
assert mtr == [32, 34, 35, 36, 36, 37, 38, 38, 39, 40, 42, 55]
assert bus == [38, 42, 45, 47, 49, 50, 52, 54, 57, 60, 65, 78]
assert fences(mtr) == (35.75, 37.5, 39.25, 3.5, 30.5, 44.5)
assert fences(bus) == (46.5, 51.0, 57.75, 11.25, 29.625, 74.625)
assert q_inc(mtr, 0.9) == 41.8 and q_inc(bus, 0.9) == 64.5
assert (q_exc(mtr, 0.25), q_exc(mtr, 0.75)) == (35.25, 39.75)
assert (q_exc(bus, 0.25), q_exc(bus, 0.75)) == (45.5, 59.25)
assert st.median(bus) - st.median(mtr) == 13.5
assert round(11.25 / 3.5, 2) == 3.21 and 46.5 - 39.25 == 7.25
assert st.median(bus) > 44.5  # bus median beyond MTR upper fence
for x, out in [(mtr, [55.0]), (bus, [78.0])]:  # matplotlib = linear quartiles
    b = boxplot_stats(x)[0]
    assert list(b["fliers"]) == out and (b["q1"], b["q3"]) == (q_inc(x, .25), q_inc(x, .75))

# --- sleep, shipped CSV (60 rows, 4 missing: 3 blank + 1 "unknown")
s = list(csv.DictReader(open("data/sleep_synthetic.csv")))
sleep = [float(r["sleep_hours"]) for r in s if r["sleep_hours"] not in ("", "unknown")]
assert len(s) == 60 and len(sleep) == 56
q1, med, q3, iqr, lo, hi = fences(sleep)
assert (min(sleep), q1, med, max(sleep)) == (5.2, 6.4, 7.0, 9.0)
assert abs(q3 - 7.425) < 1e-9 and abs(iqr - 1.025) < 1e-9
assert abs(lo - 4.8625) < 1e-9 and abs(hi - 8.9625) < 1e-9
assert abs(q_inc(sleep, 0.9) - 7.85) < 1e-9
b = boxplot_stats(sleep)[0]
assert (b["whislo"], b["whishi"], list(b["fliers"])) == (5.2, 8.7, [9.0])
# R boxplot.stats hinges for sleep (from verbatim R output): Q3=7.45,
# IQR=1.05, upper fence 9.025, so 9.0 is NOT flagged by R's boxplot.
assert abs((7.45 + 1.5 * (7.45 - 6.4)) - 9.025) < 1e-9 and 9.0 < 9.025

# --- small examples, shipped CSV
rows = list(csv.DictReader(open("data/small_examples.csv")))
def ds(name): return [int(r["value"]) for r in rows if r["dataset"] == name]
x = ds("quartile_example")
assert x == [1, 2, 3, 3, 5, 6, 7, 9]
assert (q_inc(x, .25), st.median(x), q_inc(x, .75)) == (2.75, 4.0, 6.25)
assert (q_exc(x, .25), q_exc(x, .75)) == (2.25, 6.75)
assert (st.median(x[:4]), st.median(x[4:])) == (2.5, 6.5)  # median of halves
assert (sum(v < 3 for v in x) + 0.5 * sum(v == 3 for v in x)) / len(x) == 0.375
box = ds("boxplot_example")
assert fences(box) == (5.0, 7.0, 9.25, 4.25, -1.375, 15.625)
var = ds("robustness_variant")
assert round(st.mean(box), 2) == 8.25 and round(st.mean(var), 2) == 7.17
assert st.median(box) == st.median(var) == 7
assert fences(var)[3] == fences(box)[3] == 4.25
assert round(st.stdev(box), 2) == 5.86 and round(st.stdev(var), 2) == 2.98

# --- exercises (separate data from worked examples)
ex = ds("exercise_quartiles")
assert ex == [4, 6, 7, 8, 10]
assert (st.median(ex[:2]), st.median(ex[3:])) == (5.0, 9.0)      # halves
assert (q_inc(ex, .25), q_inc(ex, .75)) == (6.0, 8.0)           # inclusive
assert (q_exc(ex, .25), q_exc(ex, .75)) == (5.0, 9.0)           # exclusive
e = list(csv.DictReader(open("data/exercise_summary.csv")))[0]
iqr = float(e["q3"]) - float(e["q1"])
assert iqr == 27.25
assert float(e["q1"]) - 1.5 * iqr == -8.375
assert float(e["q3"]) + 1.5 * iqr == 100.625

# --- verbatim outputs contain the headline numbers
r = open("outputs/position_boxplot_r.txt").read()
p = open("outputs/position_boxplot_python.txt").read()
for needle in ["35.75", "44.5", "74.625", "8.9625", "37.5"]:
    assert needle in r and needle in p, needle
assert "sleep boxplot.stats: 5.2 6.4 7 7.45 9" in r  # R: 9.0 not out

# --- figure protocol: plotted points match shipped data / outputs
import glob, os
figs = sorted(glob.glob("data/fig_*.csv"))
assert len(figs) == 34, figs
widths = []
for i in range(1, 6):
    rows = list(csv.DictReader(open(f"data/fig_percentile_seg{i}.csv")))
    xs = [float(r["x"]) for r in rows]
    widths.append(max(xs) - min(xs))
assert widths == [25, 25, 25, 15, 10] and sum(widths) == 100
inc = list(csv.DictReader(open("data/fig_inclusive.csv")))
assert [float(r["y"]) for r in inc] == x  # plotted points = shipped data
for name, want in [("exclusive", [2.25, 4.0, 6.75]),
                   ("halves", [2.5, 4.0, 6.5]),
                   ("inclusive", [2.75, 4.0, 6.25])]:
    rows = list(csv.DictReader(open(f"data/fig_conv_{name}.csv")))
    assert [float(r["x"]) for r in rows] == want
    assert [r["label"] for r in rows] == [f"{v:g}" for v in want]
for name, out in [("fig_box_example_out", 25.0), ("fig_sleep_out", 9.0),
                  ("fig_journey_mtr_out", 55.0), ("fig_journey_bus_out", 78.0)]:
    rows = list(csv.DictReader(open(f"data/{name}.csv")))
    assert [float(r["x"]) for r in rows] == [out]
assert "figure CSVs written" in p
print("ALL CHECKS PASSED: Topic 3.4 v1.4")
