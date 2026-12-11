#!/usr/bin/env python3
"""Assert every number in Topic 3.2 style v1.4 (Part A + Part B).

Data: shipped CSVs in this folder (synthetic teaching data extracted exactly
from the W01/W02 synthetic files and the existing slides). Writes
T3_2_v14_expected_values.txt next to this script.
"""
import csv, math, os, re, statistics as st
from collections import Counter
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
out = []
def log(s=""):
    out.append(s); print(s)
def close(a, b, tol=5e-4):
    assert abs(a - b) < tol, (a, b)
def rows(fn):
    return list(csv.DictReader(open(os.path.join(HERE, fn))))
def bins(data, edges, right_closed=False):
    if right_closed:  # R hist() default (a, a+w], lowest value included
        return [sum(lo < x <= hi for x in data) + (sum(x == edges[0] for x in data) if i == 0 else 0)
                for i, (lo, hi) in enumerate(zip(edges, edges[1:]))]
    return [sum(lo <= x < hi for x in data) for lo, hi in zip(edges, edges[1:])]
def skew(v):
    m = st.mean(v)
    return (sum((x - m) ** 3 for x in v) / len(v)) / (sum((x - m) ** 2 for x in v) / len(v)) ** 1.5

# ---- sleep: 60 rows, blank/unknown missing, n = 56 ----
sleep_rows = rows("sleep_synthetic.csv")
assert len(sleep_rows) == 60
missing = [r for r in sleep_rows if r["sleep_hours"] in ("", "unknown")]
sleep = [float(r["sleep_hours"]) for r in sleep_rows if r["sleep_hours"] not in ("", "unknown")]
assert len(missing) == 4 and len(sleep) == 56
close(st.mean(sleep), 6.91, 0.005); assert st.median(sleep) == 7.0
assert min(sleep) == 5.2 and max(sleep) == 9.0
b1 = bins(sleep, [5, 6, 7, 8, 9, 10]); assert b1 == [7, 19, 25, 4, 1]
b05 = bins(sleep, [5 + 0.5 * i for i in range(10)])
assert b05 == [3, 4, 9, 10, 16, 9, 3, 1, 1]
dens1 = [c / 56 for c in b1]
assert [round(d, 4) for d in dens1] == [0.125, 0.3393, 0.4464, 0.0714, 0.0179]
close(sum(dens1), 1.0, 1e-12)                      # density areas sum to 1
close(max(c / 28 for c in b05), 0.571, 5e-4)       # width-0.5 peak density
assert Counter(sleep).most_common(1) == [(7.0, 6)]  # dotplot tallest stack
close(math.sqrt(56), 7.48, 0.005)
log(f"sleep rows=60 missing=4 n=56 mean={st.mean(sleep):.2f} median=7.0 "
    f"counts1={b1} counts0.5={b05} density1={[round(d,4) for d in dens1]} stack6@7.0")

# unequal bins [5,6,7,8,10): wide last bin area = 5/56
cnt = bins(sleep, [5, 6, 7, 8, 10]); assert cnt == [7, 19, 25, 5]
close(5 / (56 * 2), 0.0446, 5e-5); close(5 / (56 * 2) * 2, 5 / 56, 1e-12)

# ---- package defaults (Part B comparison) ----
# R hist(x): Sturges classes then pretty breaks 5..9 by 0.5, right-closed
assert math.ceil(math.log2(56)) + 1 == 7           # Sturges classes
r_def = bins(sleep, [5 + 0.5 * i for i in range(9)], right_closed=True)
assert r_def == [3, 5, 10, 14, 13, 7, 2, 2], r_def  # 8 bins, not 7
# Freedman-Diaconis: width 2*IQR/n^(1/3); type-7 quartiles 6.4, 7.425
q = st.quantiles(sleep, n=4, method="inclusive")
# statistics 'inclusive' is type 7; verify quartiles directly
ss = sorted(sleep)
def quantile7(v, p):
    h = (len(v) - 1) * p; lo = math.floor(h)
    return v[lo] + (h - lo) * (v[min(lo + 1, len(v) - 1)] - v[lo])
assert quantile7(ss, 0.25) == 6.4 and abs(quantile7(ss, 0.75) - 7.425) < 1e-12
iqr = 7.425 - 6.4; assert abs(iqr - 1.025) < 1e-12
fd_width = 2 * iqr / 56 ** (1 / 3); close(fd_width, 0.54, 0.005)
assert math.ceil((max(sleep) - min(sleep)) / fd_width) == 8   # FD classes
# Python plt.hist(x): 10 bins over [5.2, 9.0], last bin closed both ends
edges10 = [5.2 + 0.38 * i for i in range(11)]
py_def = bins(sleep, edges10); py_def[-1] += sum(x == 9.0 for x in sleep)
assert py_def == [3, 4, 6, 10, 9, 10, 8, 3, 1, 2], py_def
assert [round(e, 2) for e in edges10] == [5.2, 5.58, 5.96, 6.34, 6.72, 7.1,
                                          7.48, 7.86, 8.24, 8.62, 9.0]
# bins='auto' = max(FD, Sturges) = 8 bins over the range
edges_auto = [5.2 + (9.0 - 5.2) / 8 * i for i in range(9)]
py_auto = bins(sleep, edges_auto); py_auto[-1] += sum(x == 9.0 for x in sleep)
assert py_auto == [5, 6, 10, 11, 13, 7, 2, 2], py_auto
log(f"defaults: R hist 8 pretty bins counts={r_def}; Python 10 bins counts={py_def}; "
    f"auto 8 bins counts={py_auto}; FD width={fd_width:.3f} IQR=1.025 Sturges=7 FD=8")

# ---- quiz: 20 rows, 2 blank, n = 18; stem-and-leaf ----
quiz_rows = rows("quiz_synthetic.csv"); assert len(quiz_rows) == 20
quiz = sorted(int(r["quiz_score"]) for r in quiz_rows if r["quiz_score"])
assert len(quiz) == 18 and quiz == [33, 48, 53, 54, 54, 56, 57, 58, 60, 62,
                                    63, 64, 65, 66, 68, 70, 70, 82]
close(st.mean(quiz), 60.17, 0.005); assert st.median(quiz) == 61
stems = {}
for v in quiz: stems.setdefault(v // 10, []).append(v % 10)
assert {s: "".join(map(str, l)) for s, l in stems.items()} == {
    3: "3", 4: "8", 5: "344678", 6: "0234568", 7: "00", 8: "2"}
log(f"quiz rows=20 missing=2 n=18 mean={st.mean(quiz):.2f} median=61 stems ok")

# ---- seedlings, counterexample, clinic, exercise commute ----
leaf = [int(r["leaf_length_mm"]) for r in rows("seedlings_synthetic.csv")]
assert leaf == [42, 45, 47, 51, 53, 53, 58, 61, 64, 66, 69, 72, 75, 81]
assert st.median(leaf) == 59.5; close(st.mean(leaf), 59.79, 0.005)
cx = [int(r["value"]) for r in rows("counterexample_synthetic.csv")]
assert cx == [5, 5, 5, 9, 9, 9, 9, 9, 9, 15]
assert st.mean(cx) == 8.4 and st.median(cx) == 9.0
clinic = rows("clinic_waits_grouped_synthetic.csv")
cc = [int(r["count"]) for r in clinic]; assert cc == [14, 16, 9, 5, 3, 1] and sum(cc) == 48
assert F(cc[0] + cc[1], 48) == F(5, 8) and F(cc[4] + cc[5], 48) == F(1, 12)
close(15 + (24 - 14) / 16 * 15, 24.4, 0.05)        # grouped median estimate
mids = [(int(r["bin_lo_min"]) + int(r["bin_hi_min"])) / 2 for r in clinic]
close(sum(m * c for m, c in zip(mids, cc)) / 48, 29.4, 0.05)
comm = rows("commute_exercise_grouped_synthetic.csv")
assert [int(r["count"]) for r in comm] == [12, 14, 17, 15]
dens_ex = [int(r["count"]) / (58 * (int(r["bin_hi_min"]) - int(r["bin_lo_min"])))
           for r in comm]
assert [round(d, 4) for d in dens_ex] == [0.0069, 0.0161, 0.0195, 0.0043]
log("seedlings median=59.5 mean=59.79; counterexample mean=8.4 median=9.0; "
    "clinic n=48 <=30min 62.5% >60min 8.33% med-est 24.4 mean-est 29.4; "
    f"exercise commute densities={[round(d,4) for d in dens_ex]}")

# ---- moment skewness + heavy tails ----
assert round(skew(sleep), 2) == 0.06
assert round(skew(quiz), 2) == -0.51
assert round(skew(cx), 2) == 0.75
tail_n = 0.5 * math.erfc(3 / math.sqrt(2)); tail_l = 0.5 * math.exp(-3 * math.sqrt(2))
close(tail_n, 0.0013, 5e-5); close(tail_l, 0.0072, 5e-5); assert tail_l / tail_n > 5
log(f"moment skewness sleep={skew(sleep):.2f} quiz={skew(quiz):.2f} "
    f"counterexample={skew(cx):.2f}; P(Z>3) normal={tail_n:.4f} Laplace={tail_l:.4f}")

# ---- verbatim outputs + slide hygiene ----
r_out = open(os.path.join(TOPIC, "outputs", "distribution_shapes_r.txt")).read()
py_out = open(os.path.join(TOPIC, "outputs", "distribution_shapes_python.txt")).read()
for token in ["rows: 60", "missing: 4", "valid n: 56", "7 19 25 4 1",
              "3 4 9 10 16 9 3 1 1", "nclass.FD: 8", "0.06 -0.51 0.75"]:
    assert token in r_out, token
for token in ["rows: 60", "missing: 4", "valid n: 56", "[7, 19, 25, 4, 1]",
              "[3, 4, 9, 10, 16, 9, 3, 1, 1]", "bins='auto' gives 8",
              "[0.06, -0.51, 0.75]"]:
    assert token in py_out, token
tex = open(os.path.join(TOPIC, "content.tex")).read()
assert not re.search(r"P\.\d", tex) and "SYNTHETIC" not in tex and "Read:" not in tex
assert tex.count(r"\FSPredict") == 8               # one per section (incl. Authentic AI Error Case)
assert tex.count("label=fs32") == tex.count(r"\begin{frame}")
log(f"outputs contain asserted tokens; frames={tex.count(chr(92)+'begin{frame}')} "
    "all labelled; no P.xx / SYNTHETIC / Read: in content.tex")

# ---- figure protocol: every statistical figure from script-written CSV ----
def prows(fn):
    return list(csv.DictReader(open(os.path.join(HERE, fn))))
def trapz(xs, ys):
    return sum((xs[i+1]-xs[i]) * (ys[i]+ys[i+1]) / 2 for i in range(len(xs)-1))
fig_checks = []
# histograms: bar counts sum to n, one bar per bin, density areas sum to 1
for fn, n in [("plot_sleep_hist_w1.csv", 56), ("plot_sleep_hist_w05.csv", 56),
              ("plot_sleep_unequal.csv", 56), ("plot_clinic_hist.csv", 48)]:
    pr = [r for r in prows(fn) if r["count"] != ""]
    assert sum(int(float(r["count"])) for r in pr) == n, fn
    if "hi" in pr[0] and pr[0]["hi"]:
        widths = [float(r["hi"]) - float(r["lo"]) for r in pr]
    else:
        widths = [float(r["bin_hi_min"]) - float(r["lo"]) for r in pr]
    area = sum(float(r["density"]) * w for r, w in zip(pr, widths))
    close(area, 1.0, 1e-9)
    fig_checks.append(f"{fn}: {len(pr)} bars, counts sum {n}, density area {area:.6f}")
# dotplots: plotted points match shipped data exactly
for fn, vals in [("plot_sleep_dotplot.csv", sleep), ("plot_quiz_dotplot.csv", quiz),
                 ("plot_counterexample_dotplot.csv", cx)]:
    pr = prows(fn)
    assert sorted(float(r["value"]) for r in pr) == sorted(float(v) for v in vals), fn
    assert max(int(r["stack"]) for r in pr) == max(Counter(vals).values())
    fig_checks.append(f"{fn}: {len(pr)} points match shipped data")
# curves: densities integrate to 1 (heavy tails truncated to [-4,4])
for fn, cols, tol in [("plot_modality_curves.csv", ["unimodal", "bimodal", "uniform"], 0.01),
                      ("plot_skew_curves.csv", ["right", "symmetric", "left"], 0.01),
                      ("plot_heavy_tails.csv", ["normal", "laplace"], 0.01)]:
    pr = prows(fn); xs = [float(r["x" if "x" in pr[0] else "z"]) for r in pr]
    for c in cols:
        integral = trapz(xs, [float(r[c]) for r in pr])
        assert abs(integral - 1) < tol, (fn, c, integral)
        fig_checks.append(f"{fn}:{c} integral {integral:.4f}")
shaded = prows("plot_heavy_tails_shaded.csv")
assert min(float(r["z"]) for r in shaded) == 3.0
fig_checks.append("plot_heavy_tails_shaded.csv: z>=3 subset")
# no hand-typed coordinates; annotations match outputs/CSV
assert "coordinates {" not in tex
assert tex.count("table[") == 18
for token in ["peak 0.446", "peak 0.571", "mean 8.4", "median 9.0"]:
    assert token in tex, token
close(max(dens1), 0.446, 5e-4); close(max(c / 28 for c in b05), 0.571, 5e-4)
assert "0.4464" in r_out and "counterexample mean: 8.4" in r_out
for line in fig_checks:
    log("FIGURE CHECK PASS " + line)
log("FIGURE CHECK PASS annotations peak 0.446/0.571, mean 8.4, median 9.0 match outputs")
log("ALL CHECKS PASSED")
with open(os.path.join(HERE, "T3_2_v14_expected_values.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
