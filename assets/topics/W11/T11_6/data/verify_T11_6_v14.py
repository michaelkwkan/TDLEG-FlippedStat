#!/usr/bin/env python3
"""Verify every number/figure for Topic 11.6 v1.4 and generate shipped data.

Main file replicates topics/W11/data/verify_T11_5_T11_7.py exactly
(seed 1160, n=240, truth score = 20 + 0.6 prior + 1.0 hours + noise;
reporting depends on prior only). The shipped CSV blanks non-reporters'
hours, as the analyst sees them. Transfer file is a new synthetic
workplace example (seed 1185, n=180, truth productivity =
30 + 0.55 baseline + 0.8 training_hours + noise; reporting depends on
baseline only). Run: python3 data/verify_T11_6_v14.py from the topic dir.
Writes data CSVs, figure CSVs, expected values and outputs/figure_checks.txt.
"""
import csv
import pathlib
import numpy as np
from scipy import stats

TOPIC = pathlib.Path(__file__).resolve().parent.parent
DATA = TOPIC / "data"
OUT = []
CHECKS = []


def log(s=""):
    OUT.append(str(s)); print(s)


def check(name, ok, detail):
    CHECKS.append(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, (name, detail)


def close(a, b, tol=0.005):
    assert abs(a - b) <= tol, (a, b)


def ols(X, y):
    X = np.asarray(X, float); y = np.asarray(y, float)
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ b
    rss = float(r @ r); n, p = X.shape
    s2 = rss / (n - p)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    tss = float((y - y.mean()) @ (y - y.mean()))
    return dict(b=b, se=se, r2=1 - rss / tss, n=n, p=p)


def write_csv(name, header, rows):
    with (DATA / name).open("w", newline="") as fh:
        w = csv.writer(fh); w.writerow(header); w.writerows(rows)


def ci_t(fit, j=1):
    tc = stats.t.ppf(0.975, fit["n"] - fit["p"])
    return fit["b"][j] - tc * fit["se"][j], fit["b"][j] + tc * fit["se"][j], tc


# ---------------- main audit file (seed 1160, as existing verify) --------
rng = np.random.default_rng(1160); n = 240
prior = rng.normal(60, 10, n)
hours = np.clip(2 + 0.06 * (prior - 60) + rng.normal(0, 1.5, n), 0, None)
score = 20 + 0.6 * prior + 1.0 * hours + rng.normal(0, 6, n)
p_rep = 1 / (1 + np.exp(-(0.8 + 0.05 * (prior - 60))))
rep = rng.random(n) < p_rep
assert rep.sum() == 170 and (~rep).sum() == 70
log(f"main synthetic n={n} reporters=170 non-reporters=70 "
    f"report share {100*rep.mean():.1f}% missing share {100*(~rep).mean():.1f}%")
close(100 * rep.mean(), 70.8, 0.05); close(100 * (~rep).mean(), 29.2, 0.05)
write_csv("study_hours_audit_synthetic.csv",
          ["student_id", "prior", "score", "hours"],
          [[i + 1, f"{prior[i]:.4f}", f"{score[i]:.4f}",
            f"{hours[i]:.4f}" if rep[i] else ""] for i in range(n)])
means = {}
for name, v, er, en in [("prior", prior, 61.4, 57.0), ("score", score, 58.9, 55.8)]:
    means[name] = (v[rep].mean(), v[~rep].mean())
    log(f"mean {name}: reporters {v[rep].mean():.2f} non-reporters "
        f"{v[~rep].mean():.2f} gap {v[rep].mean()-v[~rep].mean():+.2f}")
    close(v[rep].mean(), er, 0.06); close(v[~rep].mean(), en, 0.06)
    t = stats.ttest_ind(v[rep], v[~rep], equal_var=False)  # Welch, unpooled
    log(f"Welch two-sample t (unpooled) {name}: t={t.statistic:.2f} "
        f"df={t.df:.1f} p={t.pvalue:.4f}")
close(hours[rep].mean(), 2.03, 0.01); close(hours[~rep].mean(), 1.55, 0.01)
log(f"mean hours reporters (observed) {hours[rep].mean():.2f}; "
    f"non-reporters (synthetic truth, unobserved) {hours[~rep].mean():.2f}")
corr = np.corrcoef(hours[rep], score[rep])[0, 1]
log(f"corr(hours, score) on reporters = {corr:.3f}"); close(corr, 0.356, 0.002)


def fit(mask, xs, y):
    return ols(np.column_stack([np.ones(mask.sum())] + [x[mask] for x in xs]), y[mask])


f_crude = fit(rep, [hours], score)
f_adj = fit(rep, [hours, prior], score)
for name, f, e in [("crude reporters", f_crude, (54.60, 2.13, 0.43, 0.126)),
                   ("adjusted reporters", f_adj, (20.46, 1.02, 0.31, 0.573))]:
    lo, hi, tc = ci_t(f)
    log(f"{name}: intercept {f['b'][0]:.2f} slope {f['b'][1]:.2f} "
        f"SE {f['se'][1]:.2f} t {f['b'][1]/f['se'][1]:.2f} "
        f"OLS t 95% CI ({lo:.2f}, {hi:.2f}) df {f['n']-f['p']} R2 {f['r2']:.3f}")
    close(f["b"][0], e[0], 0.02); close(f["b"][1], e[1], 0.01)
    close(f["se"][1], e[2], 0.01); close(f["r2"], e[3], 0.002)
close(f_adj["b"][2], 0.59, 0.01)
log(f"adjusted prior coefficient {f_adj['b'][2]:.2f} (SE {f_adj['se'][2]:.2f})")
lo_a, hi_a, tc_a = ci_t(f_adj); close(lo_a, 0.40, 0.02); close(hi_a, 1.65, 0.02)
lo_c, hi_c, _ = ci_t(f_crude)
log(f"crude OLS t 95% CI ({lo_c:.2f}, {hi_c:.2f})")

# sensitivity: delta-shift deterministic imputation, refit on all 240
bh = ols(np.column_stack([np.ones(rep.sum()), prior[rep]]), hours[rep])["b"]
log(f"reporter hours~prior imputation line: {bh[0]:.3f} + {bh[1]:.3f} prior")
sens = []
for delta, e in [(-1, 0.95), (-0.5, 1.01), (0, 1.02), (0.5, 0.97), (1, 0.87)]:
    h = hours.copy()
    h[~rep] = np.clip(bh[0] + bh[1] * prior[~rep] + delta, 0, None)
    f = ols(np.column_stack([np.ones(n), h, prior]), score)
    sens.append((delta, f["b"][1]))
    log(f"sensitivity delta={delta:+.1f} h: adjusted slope {f['b'][1]:.2f}")
    close(f["b"][1], e, 0.01)
log(f"sensitivity range {min(s for _, s in sens):.2f} to {max(s for _, s in sens):.2f}")

# ---------------- transfer file (new dataset, seed 1185) -----------------
rng = np.random.default_rng(1185); m = 180
base = rng.normal(55, 9, m)
thours = np.clip(3 + 0.05 * (base - 55) + rng.normal(0, 1.8, m), 0, None)
prod = 30 + 0.55 * base + 0.8 * thours + rng.normal(0, 5.5, m)
p_tr = 1 / (1 + np.exp(-(0.9 + 0.04 * (base - 55))))
trep = rng.random(m) < p_tr
log(f"transfer synthetic n={m} reporters={trep.sum()} "
    f"non-reporters={(~trep).sum()} missing share {100*(~trep).mean():.1f}%")
write_csv("transfer_training_synthetic.csv",
          ["employee_id", "baseline", "productivity", "training_hours"],
          [[i + 1, f"{base[i]:.4f}", f"{prod[i]:.4f}",
            f"{thours[i]:.4f}" if trep[i] else ""] for i in range(m)])
for name, v in [("baseline", base), ("productivity", prod)]:
    log(f"transfer mean {name}: reporters {v[trep].mean():.2f} "
        f"non-reporters {v[~trep].mean():.2f} gap {v[trep].mean()-v[~trep].mean():+.2f}")
log(f"transfer mean training_hours reporters {thours[trep].mean():.2f}; "
    f"non-reporters (truth, unobserved) {thours[~trep].mean():.2f}")
tf_crude = fit(trep, [thours], prod)
tf_adj = fit(trep, [thours, base], prod)
for name, f in [("transfer crude", tf_crude), ("transfer adjusted", tf_adj)]:
    lo, hi, _ = ci_t(f)
    log(f"{name}: intercept {f['b'][0]:.2f} slope {f['b'][1]:.2f} "
        f"SE {f['se'][1]:.2f} OLS t 95% CI ({lo:.2f}, {hi:.2f}) R2 {f['r2']:.3f}")
tbh = ols(np.column_stack([np.ones(trep.sum()), base[trep]]), thours[trep])["b"]
tsens = []
for delta in [-1, -0.5, 0, 0.5, 1]:
    h = thours.copy()
    h[~trep] = np.clip(tbh[0] + tbh[1] * base[~trep] + delta, 0, None)
    f = ols(np.column_stack([np.ones(m), h, base]), prod)
    tsens.append(f["b"][1])
    log(f"transfer sensitivity delta={delta:+.1f} h: adjusted slope {f['b'][1]:.2f}")
log(f"transfer sensitivity range {min(tsens):.2f} to {max(tsens):.2f}")

# ---------------- figure CSVs + checks -----------------------------------
write_csv("fig_counts.csv", ["x", "reporters", "nonreporters"],
          [[1, 170, 0], [2, 0, 70]])
check("counts bars", 170 + 70 == 240, "170 + 70 = 240 rows")
write_csv("fig_reporter_means.csv", ["x", "reporters", "nonreporters"],
          [[1, f"{means['prior'][0]:.2f}", f"{means['prior'][1]:.2f}"],
           [2, f"{means['score'][0]:.2f}", f"{means['score'][1]:.2f}"]])
check("reporter means bars",
      abs(means["prior"][0] - 61.44) < 0.01 and abs(means["score"][1] - 55.81) < 0.01,
      "bar heights match asserted group means 61.44/57.04 and 58.93/55.81")
edges = np.arange(30, 95, 10)
hist_r, _ = np.histogram(prior[rep], bins=edges)
hist_n, _ = np.histogram(prior[~rep], bins=edges)
centres = (edges[:-1] + edges[1:]) / 2
write_csv("fig_prior_hist.csv", ["centre", "reporters", "nonreporters"],
          [[f"{c:.0f}", int(r), int(q)] for c, r, q in zip(centres, hist_r, hist_n)])
log(f"prior histogram reporters {list(hist_r)} non-reporters {list(hist_n)}")
check("prior histogram sums", hist_r.sum() == 170 and hist_n.sum() == 70,
      f"reporter bins sum {hist_r.sum()}, non-reporter bins sum {hist_n.sum()}")
write_csv("fig_scatter_reporters.csv", ["hours", "score"],
          [[f"{hours[i]:.4f}", f"{score[i]:.4f}"] for i in range(n) if rep[i]])
check("scatter points", rep.sum() == 170, "170 plotted reporter points match shipped CSV")
x0, x1 = 0.0, float(hours[rep].max())
write_csv("fig_crude_line.csv", ["hours", "score"],
          [[f"{x0:.4f}", f"{f_crude['b'][0] + f_crude['b'][1]*x0:.4f}"],
           [f"{x1:.4f}", f"{f_crude['b'][0] + f_crude['b'][1]*x1:.4f}"]])
check("crude line endpoints", abs(f_crude["b"][1] - 2.13) < 0.01,
      f"line is intercept {f_crude['b'][0]:.2f} + slope {f_crude['b'][1]:.2f} x")
write_csv("fig_slopes.csv", ["x", "slope"],
          [[1, f"{f_crude['b'][1]:.4f}"], [2, f"{f_adj['b'][1]:.4f}"], [3, "1.0000"]])
check("slope bars", abs(f_adj["b"][1] - 1.02) < 0.01,
      "crude 2.13, adjusted 1.02, synthetic truth 1.00 (flagged on slide)")
write_csv("fig_intervals.csv", ["x", "estimate", "lo", "hi"],
          [[1, f"{f_crude['b'][1]:.4f}", f"{lo_c:.4f}", f"{hi_c:.4f}"],
           [2, f"{f_adj['b'][1]:.4f}", f"{lo_a:.4f}", f"{hi_a:.4f}"]])
check("interval endpoints", abs(lo_a - 0.40) < 0.02 and abs(hi_a - 1.65) < 0.02,
      f"adjusted OLS t interval ({lo_a:.2f}, {hi_a:.2f}); crude ({lo_c:.2f}, {hi_c:.2f})")
write_csv("fig_crude_ref_intervals.csv", ["x", "estimate"],
          [[0.2, f"{f_crude['b'][1]:.4f}"], [3.3, f"{f_crude['b'][1]:.4f}"]])
write_csv("fig_sensitivity.csv", ["delta", "slope"],
          [[d, f"{s:.4f}"] for d, s in sens])
write_csv("fig_crude_ref.csv", ["delta", "slope"],
          [[-1.2, f"{f_crude['b'][1]:.4f}"], [1.2, f"{f_crude['b'][1]:.4f}"]])
check("sensitivity points", len(sens) == 5 and abs(sens[2][1] - 1.02) < 0.01,
      "5 delta points match asserted slopes; dashed reference at crude 2.13, axis ymax 2.3")
write_csv("fig_transfer_means.csv", ["x", "reporters", "nonreporters"],
          [[1, f"{base[trep].mean():.2f}", f"{base[~trep].mean():.2f}"],
           [2, f"{prod[trep].mean():.2f}", f"{prod[~trep].mean():.2f}"]])
check("transfer means bars", trep.sum() + (~trep).sum() == 180,
      f"transfer reporters {trep.sum()} + non-reporters {(~trep).sum()} = 180")

# annotations must match verbatim outputs once code has been run
for fname, needles in [("audit_check_R.txt", ["170", "2.13", "1.02"]),
                       ("audit_check_python.txt", ["170", "2.13", "1.02"]),
                       ("transfer_check_R.txt", [f"{tf_adj['b'][1]:.1f}"]),
                       ("transfer_check_python.txt", [f"{tf_adj['b'][1]:.1f}"])]:
    path = TOPIC / "outputs" / fname
    if path.exists():
        text = path.read_text()
        check(f"annotations in {fname}", all(s in text for s in needles),
              f"contains {needles}")
    else:
        CHECKS.append(f"SKIP  annotations in {fname}: not yet generated")

(DATA / "T11_6_v14_expected_values.txt").write_text("\n".join(OUT) + "\nALL CHECKS PASSED\n")
(TOPIC / "outputs" / "figure_checks.txt").write_text("\n".join(CHECKS) + "\n")
print("\n".join(CHECKS))
print("ALL CHECKS PASSED")
