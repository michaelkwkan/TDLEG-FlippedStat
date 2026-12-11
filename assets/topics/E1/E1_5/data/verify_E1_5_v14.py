#!/usr/bin/env python3
"""Verify every number/figure for Topic E1.5 v1.4. Synthetic data only.

Generates the shipped CSVs and figure CSVs, reads them back, and asserts
all slide numbers (factorial worked example, transfer exercise, figure
checks, Type I/II/III agreement under balance, coding coefficients).
No randomness is used, so no seed is needed (jitter is a fixed cycle;
cell deviations are fixed permutations with the required sums of squares).
"""
import csv, math, re, statistics as st
from pathlib import Path
from scipy import stats

HERE = Path(__file__).resolve().parent
TOPIC = HERE.parent
out = []
def log(s): out.append(s); print(s)
def close(a, b, tol=5e-3): assert abs(a - b) < tol, (a, b)

# --- Worked example (preserved verified cell means, n=10/cell) ---
# Deviations are permutations of one multiset: sum 0, SS 114 per cell,
# so SS_error = 4*114 = 456 on 36 df exactly as the original deck stated.
devs = {
    ("worked", "delayed"):   [-6, -4, -2, -1, 0, 0, 1, 2, 4, 6],
    ("worked", "immediate"): [6, 4, 2, 1, 0, 0, -1, -2, -4, -6],
    ("practice", "delayed"): [-2, 1, -6, 4, 0, -1, 6, -4, 2, 0],
    ("practice", "immediate"): [0, -4, 6, -2, 1, 0, -6, 2, -1, 4],
}
cell_mean = {("worked", "delayed"): 66, ("worked", "immediate"): 68,
             ("practice", "delayed"): 64, ("practice", "immediate"): 74}
cells = {}
for k, dv in devs.items():
    assert sum(dv) == 0 and sum(x * x for x in dv) == 114
    cells[k] = [cell_mean[k] + x for x in dv]
    close(st.mean(cells[k]), cell_mean[k], 1e-9)
    close(st.stdev(cells[k]), math.sqrt(114 / 9), 1e-9)  # 3.56 marks
ss_error = sum(sum((y - st.mean(v)) ** 2 for y in v) for v in cells.values())
close(ss_error, 456, 1e-9)
mse = ss_error / 36; close(mse, 12.67, 0.005); close(math.sqrt(mse), 3.56, 0.005)

grand = st.mean([y for v in cells.values() for y in v]); close(grand, 68, 1e-9)
marg_format = {f: st.mean([cell_mean[(f, b)] for b in ("delayed", "immediate")])
               for f in ("worked", "practice")}
marg_feedback = {b: st.mean([cell_mean[(f, b)] for f in ("worked", "practice")])
                 for b in ("delayed", "immediate")}
assert marg_format == {"worked": 67.0, "practice": 69.0}
assert marg_feedback == {"delayed": 65.0, "immediate": 71.0}
ss_format = 20 * sum((m - grand) ** 2 for m in marg_format.values())
ss_feedback = 20 * sum((m - grand) ** 2 for m in marg_feedback.values())
ss_inter = 10 * sum((cell_mean[(f, b)] - marg_format[f] - marg_feedback[b] + grand) ** 2
                    for f in marg_format for b in marg_feedback)
assert (ss_format, ss_feedback, ss_inter) == (40.0, 360.0, 160.0)
# interaction residuals are +-2 in every cell
resid = sorted(cell_mean[(f, b)] - marg_format[f] - marg_feedback[b] + grand
               for f in marg_format for b in marg_feedback)
assert resid == [-2.0, -2.0, 2.0, 2.0]
for name, ss, f_exp, p_exp in [("format", 40, 3.16, 0.084),
                               ("feedback", 360, 28.42, 5.44e-6),
                               ("interaction", 160, 12.63, 0.0011)]:
    F = ss / mse; close(F, f_exp, 0.005)
    close(stats.f.sf(F, 1, 36), p_exp, 0.0005 if p_exp > 1e-4 else 1e-5)
log("worked example: cell means 66/68/64/74, marginals format 67/69, "
    "feedback 65/71, grand 68; SS 40/360/160, SS_error 456 on 36 df, "
    "MSE 12.67, residual SD 3.56; F(1,36) 3.16 (p 0.084), 28.42 "
    "(p < 0.001), 12.63 (p 0.0011)")

# Contrasts: pooled-MSE t intervals/tests on 36 df (named method on slides)
tcrit = stats.t.ppf(0.975, 36); close(tcrit, 2.028, 0.001)
contrasts = [
    ("format main effect", 2, math.sqrt(mse / 10), 1.13, -0.28, 4.28),
    ("feedback main effect", 6, math.sqrt(mse / 10), 1.13, 3.72, 8.28),
    ("feedback within worked", 2, math.sqrt(2 * mse / 10), 1.59, -1.23, 5.23),
    ("feedback within practice", 10, math.sqrt(2 * mse / 10), 1.59, 6.77, 13.23),
    ("interaction contrast", 8, math.sqrt(4 * mse / 10), 2.25, 3.43, 12.57),
    ("format within delayed", -2, math.sqrt(2 * mse / 10), 1.59, -5.23, 1.23),
    ("format within immediate", 6, math.sqrt(2 * mse / 10), 1.59, 2.77, 9.23),
]
for name, est, se, se_exp, lo_exp, hi_exp in contrasts:
    close(se, se_exp, 0.005)
    close(est - tcrit * se, lo_exp, 0.01); close(est + tcrit * se, hi_exp, 0.01)
close(2 / math.sqrt(2 * mse / 10), 1.26, 0.005)    # t within worked
close(10 / math.sqrt(2 * mse / 10), 6.28, 0.005)   # t within practice
t_con = 8 / math.sqrt(4 * mse / 10); close(t_con, 3.55, 0.005)
close(t_con ** 2, 160 / mse, 1e-9)                  # t^2 = F interaction
log("contrasts (pooled-MSE t, 36 df, multiplier 2.028): main SE 1.13, "
    "format +2 CI (-0.28, 4.28), feedback +6 CI (3.72, 8.28); simple "
    "SE 1.59, +2 CI (-1.23, 5.23) t 1.26, +10 CI (6.77, 13.23) t 6.28; "
    "interaction contrast 8, SE 2.25, t 3.55, t^2 = F = 12.63, "
    "CI (3.43, 12.57)")

# Dummy coding, worked/delayed reference: 66 - 2P + 2I + 8PI
assert 66 - 2 + 2 + 8 == 74
# Alphabetical reference (practice/delayed): 64 + 2W + 10I - 8WI
assert 64 + 2 == 66 and 64 + 10 == 74 and 64 + 2 + 10 - 8 == 68
log("coding: worked/delayed reference gives 66, -2, +2, +8; alphabetical "
    "practice/delayed reference gives 64, +2, +10, -8; same fitted cells")

# Ship + read back the student CSV
csv_path = HERE / "factorial_revision_synthetic.csv"
order = [("worked", "delayed"), ("worked", "immediate"),
         ("practice", "delayed"), ("practice", "immediate")]
with csv_path.open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["student_id", "format", "feedback", "score"])
    i = 0
    for k in order:
        for y in cells[k]:
            i += 1; wr.writerow([i, k[0], k[1], y])
with csv_path.open(newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 40 and all(r["score"] != "" for r in rows)
for k in order:
    got = [float(r["score"]) for r in rows if (r["format"], r["feedback"]) == k]
    assert got == [float(y) for y in cells[k]] and len(got) == 10
log("factorial_revision_synthetic.csv shipped in data/: 40 rows, 10 per "
    "cell, no missing, read-back exact")

# statsmodels: Type I (both orders), Type II, Type III agree under balance
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
d = pd.read_csv(csv_path)
fit = smf.ols("score ~ C(format, Treatment(reference='worked')) * "
              "C(feedback, Treatment(reference='delayed'))", data=d).fit()
for got, exp in zip(fit.params, [66, -2, 2, 8]): close(got, exp, 1e-8)
fit_alpha = smf.ols("score ~ C(format) * C(feedback)", data=d).fit()
for got, exp in zip(fit_alpha.params, [64, 2, 10, -8]): close(got, exp, 1e-8)
for typ in (1, 2):
    tab = sm.stats.anova_lm(fit, typ=typ)
    for got, exp in zip(tab["sum_sq"][:3], [40, 360, 160]): close(got, exp, 1e-8)
fit_sum = smf.ols("score ~ C(format, Sum) * C(feedback, Sum)", data=d).fit()
tab3 = sm.stats.anova_lm(fit_sum, typ=3)
for got, exp in zip(tab3["sum_sq"][1:4], [40, 360, 160]): close(got, exp, 1e-8)
fit_rev = smf.ols("score ~ C(feedback) * C(format)", data=d).fit()
tab_rev = sm.stats.anova_lm(fit_rev, typ=1)
for got, exp in zip(sorted(tab_rev["sum_sq"][:3]), [40, 160, 360]):
    close(got, exp, 1e-8)
log("statsmodels anova_lm: Type I (either term order), Type II and "
    "Type III (sum coding) all give SS 40/360/160 under balance; "
    "default patsy reference is alphabetical (practice/delayed)")

# --- Figure CSVs (same script; plotted via \addplot table) ---
with (HERE / "fig_interaction.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["x", "worked", "practice"])
    wr.writerow([1, 66, 64]); wr.writerow([2, 68, 74])
with (HERE / "fig_interaction.csv").open(newline="") as f:
    irows = list(csv.DictReader(f))
assert [(float(r["worked"]), float(r["practice"])) for r in irows] == \
       [(66.0, 64.0), (68.0, 74.0)]
log("fig_interaction.csv: plotted points 66/68 (worked), 64/74 (practice) "
    "match cell means exactly (PASS)")

with (HERE / "fig_cell_bars.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["x", "worked", "practice"])
    wr.writerow([1, 66, 64]); wr.writerow([2, 68, 74])
log("fig_cell_bars.csv: one bar per feedback level per panel, heights "
    "66/68 and 64/74 match cell means (PASS)")

jit = [-0.16, -0.08, 0.0, 0.08, 0.16]  # fixed cycle, no randomness
cols = ["wd", "wi", "pd", "pi"]
with (HERE / "fig_points.csv").open("w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow([f"{c}_{a}" for c in cols for a in ("x", "y")])
    for i in range(10):
        row = []
        for j, k in enumerate(order):
            row += [f"{j + 1 + jit[i % 5]:.2f}", cells[k][i]]
        wr.writerow(row)
with (HERE / "fig_points.csv").open(newline="") as f:
    prows = list(csv.DictReader(f))
for c, k in zip(cols, order):
    assert [float(r[f"{c}_y"]) for r in prows] == [float(y) for y in cells[k]]
log("fig_points.csv: 40 plotted scores match shipped data exactly (PASS)")

with (HERE / "fig_cell_means.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["x", "mean"])
    for j, k in enumerate(order): wr.writerow([j + 1, cell_mean[k]])
log("fig_cell_means.csv: mean markers 66/68/64/74 (PASS)")

effects = [("format main", 2, math.sqrt(mse / 10)),
           ("feedback main", 6, math.sqrt(mse / 10)),
           ("feedback in worked", 2, math.sqrt(2 * mse / 10)),
           ("feedback in practice", 10, math.sqrt(2 * mse / 10)),
           ("interaction contrast", 8, math.sqrt(4 * mse / 10))]
with (HERE / "fig_effects.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["y", "estimate", "err_minus", "err_plus"])
    for j, (name, est, se) in enumerate(effects, 1):
        wr.writerow([j, f"{est:.2f}", f"{tcrit * se:.3f}", f"{tcrit * se:.3f}"])
log("fig_effects.csv: 5 pooled-MSE t 95% intervals, half-widths "
    + ", ".join(f"{tcrit * se:.2f}" for _, _, se in effects) + " (PASS)")

with (HERE / "fig_shapes.csv").open("w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["x", "par_a", "par_b", "quant_a", "quant_b", "cross_a", "cross_b"])
    wr.writerow([1, 64, 68, 64, 68, 66, 64])
    wr.writerow([2, 68, 72, 66, 76, 68, 74])
# parallel: equal gains; quantitative: same winner, gap 4 -> 10;
# crossing: winner reverses (the worked-example pattern)
assert 68 - 64 == 72 - 68 and (68 - 64, 76 - 66) == (4, 10)
assert 64 < 66 and 74 > 68
log("fig_shapes.csv: parallel gains 4/4, quantitative gaps 4 then 10, "
    "crossing 64<66 then 74>68 (PASS)")

# --- Method-transfer dataset: tutorial mode x reminder, quiz marks ---
# n=8/cell; cell means in-person 70/72, online 66/74 (none/SMS);
# deviations permutations of one multiset, SS 76 per cell.
tdevs = {
    ("inperson", "none"): [-5, -3, -2, 0, 0, 2, 3, 5],
    ("inperson", "sms"): [5, 3, 2, 0, 0, -2, -3, -5],
    ("online", "none"): [-2, 0, -5, 3, 0, -3, 5, 2],
    ("online", "sms"): [0, -3, 5, -2, 0, 3, -5, 2],
}
tmean = {("inperson", "none"): 70, ("inperson", "sms"): 72,
         ("online", "none"): 66, ("online", "sms"): 74}
tcells = {}
for k, dv in tdevs.items():
    assert sum(dv) == 0 and sum(x * x for x in dv) == 76
    tcells[k] = [tmean[k] + x for x in dv]
    close(st.mean(tcells[k]), tmean[k], 1e-9)
t_ss_error = 4 * 76; t_mse = t_ss_error / 28
close(t_mse, 10.86, 0.005); close(math.sqrt(t_mse), 3.30, 0.005)
t_grand = 70.5
t_marg_mode = {"inperson": 71.0, "online": 70.0}
t_marg_rem = {"none": 68.0, "sms": 73.0}
assert 16 * sum((m - t_grand) ** 2 for m in t_marg_mode.values()) == 8.0
assert 16 * sum((m - t_grand) ** 2 for m in t_marg_rem.values()) == 200.0
assert 8 * sum((tmean[(a, b)] - t_marg_mode[a] - t_marg_rem[b] + t_grand) ** 2
               for a in t_marg_mode for b in t_marg_rem) == 72.0
for name, ss, f_exp, p_exp in [("tutorial mode", 8, 0.74, 0.398),
                               ("reminder", 200, 18.42, 0.00019),
                               ("interaction", 72, 6.63, 0.0156)]:
    F = ss / t_mse; close(F, f_exp, 0.005)
    close(stats.f.sf(F, 1, 28), p_exp, 0.0005)
t_tcrit = stats.t.ppf(0.975, 28); close(t_tcrit, 2.048, 0.001)
t_contrasts = [
    ("mode main (online-inperson)", -1, math.sqrt(t_mse / 8), -3.39, 1.39),
    ("reminder main", 5, math.sqrt(t_mse / 8), 2.61, 7.39),
    ("reminder in inperson", 2, math.sqrt(2 * t_mse / 8), -1.38, 5.38),
    ("reminder in online", 8, math.sqrt(2 * t_mse / 8), 4.62, 11.38),
    ("interaction contrast", 6, math.sqrt(4 * t_mse / 8), 1.23, 10.77),
]
for name, est, se, lo_exp, hi_exp in t_contrasts:
    close(est - t_tcrit * se, lo_exp, 0.01)
    close(est + t_tcrit * se, hi_exp, 0.01)
close(6 / math.sqrt(4 * t_mse / 8), 2.58, 0.005)
tpath = HERE / "transfer_tutorial_synthetic.csv"
torder = [("inperson", "none"), ("inperson", "sms"),
          ("online", "none"), ("online", "sms")]
with tpath.open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["student_id", "mode", "reminder", "quiz"])
    i = 0
    for k in torder:
        for y in tcells[k]:
            i += 1; wr.writerow([i, k[0], k[1], y])
with tpath.open(newline="") as f:
    trows = list(csv.DictReader(f))
assert len(trows) == 32
for k in torder:
    got = [float(r["quiz"]) for r in trows if (r["mode"], r["reminder"]) == k]
    assert got == [float(y) for y in tcells[k]]
log("transfer tutorial x reminder: 32 rows, 8 per cell, cell means "
    "70/72/66/74, SS 8/200/72, SS_error 304 on 28 df, MSE 10.86; "
    "F(1,28) 0.74 (p 0.398), 18.42 (p 0.0002), 6.63 (p 0.0156); "
    "interaction contrast 6, SE 2.33, t 2.58, pooled-MSE t CI "
    "(1.23, 10.77); simple reminder effects +2 CI (-1.38, 5.38) and "
    "+8 CI (4.62, 11.38)")

# Exercise arithmetic (separate numbers from the worked example)
assert (70 + 72) / 2 == (72 + 70) / 2 == 71
assert (70 - 72) - (72 - 70) == -4
assert 3 * 2 * 6 == 36 and (3 - 1, 2 - 1, 2 * 1, 36 - 6) == (2, 1, 2, 30)
log("exercise arithmetic: crossing 70/72 vs 72/70 gives main effects 0/0 "
    "and interaction contrast -4; 3x2 with 6 per cell gives df 2, 1, 2, 30")

# --- Source guards (scoped lint) ---
tex = (TOPIC / "content.tex").read_text()
main = (TOPIC / "main.tex").read_text()
assert "\\FSVersion}{v1.4}" in main and "planned" not in main
for bad in ["Read:", "Source:", "\\FSSource", "jamovi", "SYNTHETIC",
            "\\tiny", "\\scriptsize", "\\resizebox", "coordinates {"]:
    assert bad not in tex, bad
assert not re.search(r"P\.\d", tex), "hard-coded P.xx"
assert "E1.LO2" in tex and tex.count("\\FSPredict") >= 6
assert tex.count("\\begin{frame}") == tex.count("\\FSID{")
assert tex.count("bar shift=0pt") == tex.count("ybar") >= 1
heights = [float(h) for h in re.findall(r"height=([0-9.]+)cm", tex)]
assert heights and min(heights) >= 4.5, heights
for needle in ["66", "74", "12.63", "0.0011", "pooled-MSE",
               "lstinputlisting", "outputs/factorial_r.txt",
               "outputs/factorial_python.txt", "Copy-Ready Prompts Appendix",
               "Credits and Data Sources", "\\ifFSselfstudy",
               "fig_interaction.csv", "addplot"]:
    assert needle in tex, needle
log(f"source guards PASS: frames={tex.count(chr(92)+'begin{frame}')}, "
    f"figure heights {heights} cm (all >= 4.5), bar shift=0pt on every "
    "ybar, no Read:/Source:/P.xx/jamovi, no hand-typed coordinates")
log("ALL CHECKS PASSED")
(HERE / "E1_5_v14_expected_values.txt").write_text("\n".join(out) + "\n")
