#!/usr/bin/env python3
"""Verify every number and figure CSV for Topic 4.2 (style v1.4).

Recomputes slide numbers from data/study_hours_synthetic.csv and
data/small_examples.csv, checks that each fig_*.csv plotted with
\\addplot table matches the shipped data, and checks that annotated
values appear in the verbatim outputs. Writes the expected-values file.
Note: within-group correlations are computed on paired (hours, score)
rows; an earlier shared script sorted scores before correlating and
gave wrong within-group values, corrected in v1.4.
"""
import csv
import os
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
out = []


def p(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s)


def ranks(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


rows = list(csv.DictReader(open(os.path.join(HERE, "study_hours_synthetic.csv"))))
h = [float(r["study_hours"]) for r in rows]
s = [int(r["score"]) for r in rows]
p("n", len(rows), "missing", sum(r["study_hours"] == "" for r in rows),
  sum(r["score"] == "" for r in rows))
p("means hours %.4f score %.4f" % (st.mean(h), st.mean(s)),
  "sd ddof1 %.4f %.4f" % (st.stdev(h), st.stdev(s)),
  "sd ddof0 %.4f %.4f" % (st.pstdev(h), st.pstdev(s)))
r = st.correlation(h, s)
p("Pearson r %.4f r2 %.4f Spearman %.4f"
  % (r, r ** 2, st.correlation(ranks(h), ranks(s))))
assert abs(r - 0.4878) < 5e-5
mh, ms = st.mean(h), st.mean(s)
p("quadrants ++ -- +- -+",
  sum(x > mh and y > ms for x, y in zip(h, s)),
  sum(x < mh and y < ms for x, y in zip(h, s)),
  sum(x > mh and y < ms for x, y in zip(h, s)),
  sum(x < mh and y > ms for x, y in zip(h, s)))
for g in "ABC":
    pts = [(float(x["study_hours"]), int(x["score"]))
           for x in rows if x["group"] == g]
    p("group", g, "n", len(pts),
      "mean hours %.2f mean score %.2f r %.4f"
      % (st.mean([a for a, _ in pts]), st.mean([b for _, b in pts]),
         st.correlation([a for a, _ in pts], [b for _, b in pts])))
slope = st.covariance(h, s) / st.variance(h)
inter = ms - slope * mh
res = sorted((y - (inter + slope * x), x, y) for x, y in zip(h, s))
p("LS preview slope %.3f intercept %.2f residual min %.1f at %s max %.1f at %s"
  % (slope, inter, res[0][0], res[0][1:], res[-1][0], res[-1][1:]))
assert res[0][1:] == (1.2, 43) and res[-1][1:] == (7.2, 85)
pts = [(x, y) for x, y in zip(h, s) if (x, y) not in [(1.2, 43), (7.2, 85)]]
p("r without both extreme points %.4f n %d"
  % (st.correlation([a for a, _ in pts], [b for _, b in pts]), len(pts)))
p("r minutes/proportion %.4f r reversed %.4f"
  % (st.correlation([60 * x for x in h], [y / 100 for y in s]),
     st.correlation([-x for x in h], s)))
# Type-7 / linear quartiles (R quantile default, numpy linear)
def q7(v, prob):
    v = sorted(v)
    pos = (len(v) - 1) * prob
    lo = int(pos)
    return v[lo] + (pos - lo) * (v[min(lo + 1, len(v) - 1)] - v[lo])
p("quartiles hours", [q7(h, q) for q in (.25, .5, .75)],
  "score", [q7(s, q) for q in (.25, .5, .75)])

small = {}
for row in csv.DictReader(open(os.path.join(HERE, "small_examples.csv"))):
    small.setdefault(row["dataset"], []).append(
        (float(row["x"]), float(row["y"])))
for name in sorted(small):
    xs = [a for a, _ in small[name]]
    ys = [b for _, b in small[name]]
    line = f"small {name} n {len(xs)} meanx {st.mean(xs):.2f} meany {st.mean(ys):.2f}"
    if len(xs) > 2 and st.pstdev(xs) > 0 and st.pstdev(ys) > 0:
        line += " r %.4f spearman %.4f" % (
            st.correlation(xs, ys),
            st.correlation(ranks(xs), ranks(ys)))
    p(line)
ox = [a for a, _ in small["trio_outlier"]]
oy = [b for _, b in small["trio_outlier"]]
p("trio outlier with far point r %.4f without %.4f"
  % (st.correlation(ox + [14], oy + [16]), st.correlation(ox, oy)))
hx = [a for a, _ in small["hand"]]
hy = [b for _, b in small["hand"]]
p("hand sums dxdy", sum((a - 3) * (b - 4) for a, b in zip(hx, hy)),
  "dx2", sum((a - 3) ** 2 for a in hx), "dy2", sum((b - 4) ** 2 for b in hy))

# Figure CSVs match shipped data exactly (points plotted = data rows)
def fig(name):
    return [(float(r["x"]), float(r["y"])) for r in
            csv.DictReader(open(os.path.join(HERE, name)))]
assert fig("fig_scatter_all.csv") == list(zip(h, [float(v) for v in s]))
for g in "ABC":
    want = [(float(x["study_hours"]), float(x["score"]))
            for x in rows if x["group"] == g]
    assert fig(f"fig_scatter_group_{g}.csv") == want
for name, pts_ in small.items():
    assert fig(f"fig_{name}.csv") == pts_, name
assert fig("fig_scatter_mean_v.csv")[0][0] == round(mh, 4)
assert fig("fig_scatter_mean_h.csv")[0][1] == round(ms, 4)
p("figure CSVs: points match shipped data (scatter 45, groups 15+15+15,",
  "panels 8+8+8, parabola 21 + curve 41, trio 12+12+11+1)")

# Annotated values appear in verbatim outputs
for fn in ["scatter_correlation_r.txt", "scatter_correlation_python.txt"]:
    txt = open(os.path.join(HERE, "..", "outputs", fn)).read()
    for token in ["0.4878", "0.4005", "-0.0634", "0.6994", "0.6294",
                  "12 13 11 9", "0.3759"]:
        assert token in txt, (fn, token)
    p("outputs", fn, "contains annotated values; first line:",
      txt.splitlines()[0])
p("ALL CHECKS PASSED")
open(os.path.join(HERE, "T4_2_v14_expected_values.txt"), "w").write(
    "\n".join(out) + "\n")
