#!/usr/bin/env python3
"""Verify every number/figure for Topic E1.15 v1.4. Synthetic data only.

Generates the shipped CSVs and figure CSVs, reads them back, and asserts
all slide numbers (naive student-level, cluster-level, design effect,
randomisation inference, exercises, method transfer, figure checks).
No randomness is used, so no seed is needed. Student scores are
constructed deterministically so each class mean and the pooled
within-class SD (5 marks) match the stipulated lab values exactly.
"""
import csv, itertools, math, re, statistics as st
from pathlib import Path
from scipy import stats

HERE = Path(__file__).resolve().parent
TOPIC = HERE.parent
out = []
def log(s): out.append(s); print(s)
def close(a, b, tol=5e-3): assert abs(a - b) < tol, (a, b)

# --- Lab data (preserved verified values) ---
class_means = {"T1": ("new", 72.0), "T2": ("new", 68.0),
               "C1": ("control", 64.0), "C2": ("control", 60.0)}
dev = [-8, -5.5, -4, -1.5, 0, 0, 1.5, 4, 5.5, 8]
assert sum(dev) == 0 and abs(sum(x * x for x in dev) - 225) < 1e-9
rows = []
sid = 0
for k, (cid, (arm, mu)) in enumerate(class_means.items()):
    rot = dev[k:] + dev[:k]           # same spread, rotated order per class
    for d in rot:
        sid += 1
        rows.append([sid, cid, arm, mu + d])
assert len(rows) == 40
with (HERE / "students_synthetic.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["student_id", "class_id", "arm", "score"])
    wr.writerows(rows)
with (HERE / "classes_synthetic.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["class_id", "arm", "n_students", "class_mean"])
    for cid, (arm, mu) in class_means.items(): wr.writerow([cid, arm, 10, f"{mu:.0f}"])

with (HERE / "students_synthetic.csv").open(newline="") as f:
    srows = list(csv.DictReader(f))
assert len(srows) == 40 and all(r["score"] != "" for r in srows)
by_class = {c: [float(r["score"]) for r in srows if r["class_id"] == c]
            for c in class_means}
for c, (arm, mu) in class_means.items():
    assert len(by_class[c]) == 10
    close(st.mean(by_class[c]), mu, 1e-9)
    close(st.stdev(by_class[c]), 5.0, 1e-9)          # within-class SD = 5 exactly
trt_s = [float(r["score"]) for r in srows if r["arm"] == "new"]
ctl_s = [float(r["score"]) for r in srows if r["arm"] == "control"]
close(st.mean(trt_s), 70.0); close(st.mean(ctl_s), 62.0)
diff = 8.0

# Naive student-level analyses (WRONG unit, shown only to be audited)
se_stip = 5 * math.sqrt(1 / 20 + 1 / 20); close(se_stip, 1.58, 0.01)
t_stip = diff / se_stip; close(t_stip, 5.06, 0.01)
p_stip = 2 * stats.t.sf(t_stip, 38); close(p_stip, 1.1e-5, 0.2e-5)
naive = stats.ttest_ind(trt_s, ctl_s, equal_var=True)   # pooled, on student rows
close(naive.statistic, 4.79, 0.01); assert naive.pvalue < 0.001
close(naive.df, 38.0)
naive_ci = (diff - stats.t.ppf(0.975, 38) * se_stip,
            diff + stats.t.ppf(0.975, 38) * se_stip)
close(naive_ci[0], 4.80, 0.01); close(naive_ci[1], 11.20, 0.01)
log(f"naive (stipulated within-class SD 5): diff 8, SE {se_stip:.2f}, "
    f"t {t_stip:.2f}, df 38, p {p_stip:.1e}, 95% CI ({naive_ci[0]:.2f}, {naive_ci[1]:.2f}) [WRONG UNIT]")
log(f"naive (pooled t on 40 student rows): t {naive.statistic:.2f}, df 38, "
    f"p {naive.pvalue:.1e} [WRONG UNIT]")

# Cluster-level analysis on the four class means (the randomised unit)
trt, ctl = [72.0, 68.0], [64.0, 60.0]
close(st.stdev(trt), math.sqrt(8), 1e-9); close(st.stdev(ctl), math.sqrt(8), 1e-9)
se_cl = math.sqrt(8) * math.sqrt(1 / 2 + 1 / 2); close(se_cl, 2.83, 0.01)
pool = stats.ttest_ind(trt, ctl, equal_var=True)
welch = stats.ttest_ind(trt, ctl, equal_var=False)
close(pool.statistic, 2.83, 0.01); close(pool.df, 2.0); close(pool.pvalue, 0.106, 0.001)
close(welch.statistic, pool.statistic, 1e-9)   # equal n and equal variance
close(welch.df, 2.0, 1e-9); close(welch.pvalue, pool.pvalue, 1e-9)
cl_ci = pool.confidence_interval()
close(cl_ci.low, -4.17, 0.01); close(cl_ci.high, 20.17, 0.01)
# ddof contrast quoted on defaults slide (class means, treated arm)
close(st.pstdev(trt), 2.0, 1e-9)
log(f"cluster pooled t on class means: diff 8, SE {se_cl:.2f}, t {pool.statistic:.2f}, "
    f"df 2, p {pool.pvalue:.3f}, 95% CI ({cl_ci.low:.2f}, {cl_ci.high:.2f}); "
    f"Welch identical (equal n, equal variance); treated class-mean SD "
    f"ddof=1 {st.stdev(trt):.2f} vs ddof=0 {st.pstdev(trt):.2f}")

# Design effect / effective n (m = 10, N = 40; ICC values are hypotheses)
de_rows = []
for rho in [0.0, 0.10, 0.25, 0.50]:
    de = 1 + 9 * rho; de_rows.append((rho, de, 40 / de))
for (rho, de, eff), want in zip(de_rows, [(0, 1.0, 40.0), (.1, 1.9, 21.1),
                                          (.25, 3.25, 12.3), (.5, 5.5, 7.3)]):
    close(de, want[1], 1e-9); close(eff, want[2], 0.05)
log("design effect m=10 N=40: " + "; ".join(
    f"ICC {r:.2f} DE {d:.2f} effective n {e:.1f}" for r, d, e in de_rows))

# Randomisation inference: all 6 assignments of 2 of 4 classes
vals = trt + ctl
diffs = sorted(sum(c) / 2 - (sum(vals) - sum(c)) / 2
               for c in itertools.combinations(vals, 2))
assert diffs == [-8.0, -4.0, 0.0, 0.0, 4.0, 8.0]
p_rand = sum(abs(x) >= 8 for x in diffs) / 6
close(p_rand, 1 / 3, 1e-12)
log(f"randomisation diffs {diffs}, two-sided p {p_rand:.3f} (minimum achievable)")

# Repeated-measures analogy (IMS2-adapted, credited on Credits slide only)
assert 50 * 10 == 500
log("repeated measures analogy: 50 subjects x 10 occasions = 500 measurements, 50 units")

# Exercises (separate data/numbers from the worked example)
de_ex = 1 + 24 * 0.08; close(de_ex, 2.92, 1e-9); close(100 / de_ex, 34.2, 0.05)
log(f"exercise clinics m=25 ICC 0.08: DE {de_ex:.2f}, effective n (N=100) {100/de_ex:.1f}")

# Method-transfer dataset: 6 reading centres randomised 3 vs 3
transfer = [("R1", "new", 12, 58), ("R2", "new", 12, 54), ("R3", "new", 12, 50),
            ("R4", "control", 12, 52), ("R5", "control", 12, 48), ("R6", "control", 12, 44)]
with (HERE / "transfer_centres_synthetic.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["centre_id", "arm", "n_students", "mean_gain"])
    wr.writerows(transfer)
t_trt = [58.0, 54.0, 50.0]; t_ctl = [52.0, 48.0, 44.0]
tp = stats.ttest_ind(t_trt, t_ctl, equal_var=True)
tw = stats.ttest_ind(t_trt, t_ctl, equal_var=False)
close(st.mean(t_trt) - st.mean(t_ctl), 6.0); close(st.stdev(t_trt), 4.0)
close(tp.statistic, 1.84, 0.01); close(tp.df, 4.0)
close(tw.statistic, tp.statistic, 1e-9); close(tw.df, 4.0, 1e-9)
tvals = t_trt + t_ctl
tdiffs = [sum(c) / 3 - (sum(tvals) - sum(c)) / 3
          for c in itertools.combinations(tvals, 3)]
assert len(tdiffs) == 20
tp_rand = sum(abs(x) >= 6 for x in tdiffs) / 20
log(f"transfer centres: means 54 vs 48, diff 6, pooled/Welch t {tp.statistic:.2f}, "
    f"df 4, p {tp.pvalue:.3f}; randomisation p {tp_rand:.2f} over 20 assignments "
    f"(minimum two-sided {2/20:.2f})")

# --- Figure CSVs (plotted with addplot table; checks automated here) ---
def write_csv(name, header, data):
    with (HERE / name).open("w", newline="") as f:
        wr = csv.writer(f); wr.writerow(header); wr.writerows(data)

# Fig 1: four class means, one category per series (bar shift=0pt in TeX)
write_csv("fig_class_means.csv", ["x", "mean"],
          [[i + 1, mu] for i, (arm, mu) in enumerate(class_means.values())])
write_csv("fig_arm_new.csv", ["x", "mean"], [[0.5, 70], [2.5, 70]])
write_csv("fig_arm_control.csv", ["x", "mean"], [[2.5, 62], [4.5, 62]])
fig1 = [float(r["mean"]) for r in csv.DictReader((HERE / "fig_class_means.csv").open())]
assert fig1 == [72.0, 68.0, 64.0, 60.0]
log("FIGURE class-means bars: 4 bars match shipped classes_synthetic.csv exactly PASS")

# Fig 2: effective n curve + marked hypothesis points
curve = [[f"{i/100:.2f}", f"{40/(1+9*i/100):.4f}"] for i in range(0, 51)]
write_csv("fig_icc_curve.csv", ["rho", "eff_n"], curve)
write_csv("fig_icc_points.csv", ["rho", "eff_n"],
          [[f"{r:.2f}", f"{e:.4f}"] for r, d, e in de_rows])
assert all(abs(40 / (1 + 9 * float(r)) - float(e)) < 1e-3 for r, e in curve)
log("FIGURE effective-n curve: 51 plotted points equal 40/(1+9 rho); "
    "marked points 40.0/21.1/12.3/7.3 match DE table PASS")

# Fig 3: randomisation distribution counts
counts = {d: diffs.count(d) for d in sorted(set(diffs))}
write_csv("fig_rand.csv", ["diff", "count"], [[int(d), c] for d, c in counts.items()])
assert sum(counts.values()) == 6
log(f"FIGURE randomisation bars: counts {counts} sum to 6 assignments PASS")

# Fig 4: naive vs cluster 95% CI for the same 8-mark difference
write_csv("fig_ci.csv", ["x", "diff", "lo", "hi"],
          [[1, 8, f"{naive_ci[0]:.2f}", f"{naive_ci[1]:.2f}"],
           [2, 8, f"{cl_ci.low:.2f}", f"{cl_ci.high:.2f}"]])
log(f"FIGURE CI comparison: naive ({naive_ci[0]:.2f}, {naive_ci[1]:.2f}) vs "
    f"cluster ({cl_ci.low:.2f}, {cl_ci.high:.2f}) match hand/output values PASS")

write_csv("fig_zero.csv", ["x", "y"], [[0.4, 0], [2.6, 0]])
log("FIGURE CI zero reference line shipped as fig_zero.csv PASS")

# --- Content guards (v1.4 lint) ---
tex = (TOPIC / "content.tex").read_text()
for bad in [r"Read:", r"\\FSSource", r"P\.\d", r"SYNTHETIC", r"planned",
            r"instructor to confirm", r"cap instructor"]:
    assert not re.search(bad, tex), bad
heights = [float(h) for h in re.findall(r"height=([\d.]+)cm", tex)]
assert heights and all(h >= 4.5 for h in heights), heights
assert tex.count("bar shift=0pt") >= 2
assert "coordinates" not in tex, "statistical figures must use addplot table"
log(f"content guards: no Read:/Source:/P.xx/SYNTHETIC/planned/instructor "
    f"placeholders; figure heights {heights} all >= 4.5cm; bar shift=0pt; "
    f"no hand-typed coordinates PASS")

# Verbatim outputs must carry the asserted numbers (if already generated)
for name, needles in [("classes_r.txt", ["t = 2.83", "p = 0.106", "0.333"]),
                      ("classes_python.txt", ["t = 2.83", "p = 0.106", "0.333"])]:
    p = TOPIC / "outputs" / name
    if p.exists():
        txt = p.read_text()
        for n in needles: assert n in txt, (name, n)
        log(f"outputs/{name}: carries asserted cluster/randomisation values PASS")

(HERE / "E1_15_v14_expected_values.txt").write_text("\n".join(out) + "\n")
log("ALL CHECKS PASS")
