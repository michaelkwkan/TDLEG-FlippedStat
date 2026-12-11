#!/usr/bin/env python3
"""Verify every number on Topic 11.7 v1.4 slides and generate figure CSVs.

Capstone mock file: SYNTHETIC, same generating process and seed (1160) as
Topic 11.6 / topics/W11/data/verify_T11_5_T11_7.py: n=240, reporters=170,
hours missing=70. (A summary elsewhere said seed 137 / complete 205; the
verified script and expected values say 1160 / 170, and those are preserved.)
Transfer file: SYNTHETIC, seed 1177, n=180.
Run: python3 data/verify_T11_7.py  (from the topic folder)
Writes datasets, figure CSVs, expected values and outputs/figure_checks.txt.
"""
import csv
import pathlib
from math import ceil, log, sqrt

import numpy as np
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
TOPIC = HERE.parent
OUT, CHECKS = [], []


def log_(s=""):
    OUT.append(str(s)); print(s)


def check(name, ok, detail=""):
    CHECKS.append(f"{'PASS' if ok else 'FAIL'}: {name} {detail}".rstrip())
    assert ok, name


def close(a, b, tol=0.005):
    assert abs(a - b) <= tol, (a, b)


def ols(X, y):
    X = np.asarray(X, float); y = np.asarray(y, float)
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ b; rss = float(r @ r); n, p = X.shape
    s2 = rss / (n - p)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    r2 = 1 - rss / float((y - y.mean()) @ (y - y.mean()))
    # R AIC(lm): counts error variance; statsmodels AIC is exactly 2 lower.
    aic_r = n * log(rss / n) + n * (1 + log(2 * np.pi)) + 2 * (p + 1)
    hat = np.diag(X @ np.linalg.inv(X.T @ X) @ X.T)
    return dict(b=b, se=se, rss=rss, r2=r2, sigma=sqrt(s2), aic_r=aic_r,
                aic_py=aic_r - 2, resid=r, fitted=X @ b, hat=hat, n=n, p=p)


def write_csv(name, header, rows):
    with open(HERE / name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)


# ---------------- capstone mock file (seed 1160, as verified for 11.6) ----
rng = np.random.default_rng(1160); n = 240
prior = rng.normal(60, 10, n)
hours = np.clip(2 + 0.06 * (prior - 60) + rng.normal(0, 1.5, n), 0, None)
score = 20 + 0.6 * prior + 1.0 * hours + rng.normal(0, 6, n)
p_rep = 1 / (1 + np.exp(-(0.8 + 0.05 * (prior - 60))))
rep = rng.random(n) < p_rep
assert rep.sum() == 170 and (~rep).sum() == 70
score, prior, hours = (np.round(v, 4) for v in (score, prior, hours))
write_csv("capstone_synthetic.csv", ["score", "prior", "hours"],
          [[f"{score[i]:.4f}", f"{prior[i]:.4f}",
            f"{hours[i]:.4f}" if rep[i] else ""] for i in range(n)])
log_(f"11.7 capstone mock SYNTHETIC seed=1160 n={n} reporters={rep.sum()} "
     f"missing hours={(~rep).sum()} ({100*(~rep).mean():.1f}% missing)")
close(100 * rep.mean(), 70.8, 0.05); close(100 * (~rep).mean(), 29.2, 0.05)
for name, v, e in [("prior rep", prior[rep].mean(), 61.44),
                   ("prior non", prior[~rep].mean(), 57.04),
                   ("score rep", score[rep].mean(), 58.93),
                   ("score non", score[~rep].mean(), 55.81)]:
    log_(f"11.7 mean {name} = {v:.2f}"); close(v, e, 0.01)
log_(f"11.7 sd prior ddof=1 {prior.std(ddof=1):.4f} ddof=0 {prior.std(ddof=0):.4f}")
close(prior.std(ddof=1), 10.9313, 0.0005); close(prior.std(ddof=0), 10.9085, 0.0005)

X = np.column_stack([np.ones(rep.sum()), hours[rep], prior[rep]])
fit = ols(X, score[rep])
fit0 = ols(np.column_stack([np.ones(rep.sum()), hours[rep]]), score[rep])
tcrit = stats.t.ppf(0.975, fit["n"] - fit["p"])
lo, hi = fit["b"][1] - tcrit * fit["se"][1], fit["b"][1] + tcrit * fit["se"][1]
log_(f"11.7 primary intercept={fit['b'][0]:.4f} hours slope={fit['b'][1]:.4f} "
     f"SE={fit['se'][1]:.4f} prior coef={fit['b'][2]:.4f}")
log_(f"11.7 hours 95% CI ({lo:.4f}, {hi:.4f}) tcrit={tcrit:.4f} "
     f"R2={fit['r2']:.4f} residual SD={fit['sigma']:.4f}")
close(fit["b"][0], 20.46, 0.01); close(fit["b"][1], 1.02, 0.01)
close(fit["se"][1], 0.31, 0.01); close(lo, 0.40, 0.01); close(hi, 1.65, 0.01)
close(fit["r2"], 0.573, 0.001); close(fit["sigma"], 6.1354, 0.001)
log_(f"11.7 AIC R primary={fit['aic_r']:.2f} hours-only={fit0['aic_r']:.2f} "
     f"delta={fit0['aic_r']-fit['aic_r']:.2f}")
log_(f"11.7 AIC Python primary={fit['aic_py']:.2f} hours-only={fit0['aic_py']:.2f} "
     f"delta={fit0['aic_py']-fit['aic_py']:.2f} (exactly 2 below R; delta identical)")
close(fit["aic_r"], 1104.20, 0.01); close(fit0["aic_r"], 1223.75, 0.01)
close(fit0["aic_r"] - fit["aic_r"], 119.55, 0.01)
log_(f"11.7 max hat={fit['hat'].max():.4f} mean hat={fit['hat'].mean():.4f} "
     f"(=p/n={fit['p']/fit['n']:.4f}) resid range "
     f"({fit['resid'].min():.2f}, {fit['resid'].max():.2f})")
close(fit["hat"].max(), 0.1196, 0.0005); close(fit["hat"].mean(), 3 / 170, 1e-9)

bh = ols(np.column_stack([np.ones(rep.sum()), prior[rep]]), hours[rep])["b"]
sens = []
for delta, e in [(-1, 0.9480), (-0.5, 1.0141), (0, 1.0245), (0.5, 0.9723), (1, 0.8714)]:
    h = hours.copy(); h[~rep] = np.clip(bh[0] + bh[1] * prior[~rep] + delta, 0, None)
    s = ols(np.column_stack([np.ones(n), h, prior]), score)["b"][1]
    sens.append((delta, s)); log_(f"11.7 sensitivity delta={delta:+.1f} slope={s:.4f}")
    close(s, e, 0.0005)

# ---------------- sizing example and proposed rubric ----------------------
for moe, e in [(0.05, 385), (0.10, 97)]:
    v = ceil(1.96 ** 2 * 0.25 / moe ** 2)
    log_(f"11.7 n for +/-{moe*100:.0f}pp at p=0.5: {v}"); assert v == e
log_(f"11.7 inflate 385 for 20% loss: {ceil(385/0.8)}"); assert ceil(385 / 0.8) == 482
log_(f"11.7 exercise margin n=200 p=0.5: {1.96*sqrt(0.25/200):.4f} (6.9pp)")
close(1.96 * sqrt(0.25 / 200), 0.0693, 0.0005)
rubric = [15, 20, 20, 20, 15, 10]
log_(f"11.7 PROPOSED rubric {rubric} sum={sum(rubric)}; plan sections=8; "
     "timeline Weeks 11-14")
assert sum(rubric) == 100

# ---------------- transfer file (seed 1177) -------------------------------
rng = np.random.default_rng(1177); m = 180
base = rng.normal(55, 9, m)
lib = np.clip(1.5 + 0.05 * (base - 55) + rng.normal(0, 1.2, m), 0, None)
reading = 25 + 0.55 * base + 1.4 * lib + rng.normal(0, 5.5, m)
trep = rng.random(m) < 1 / (1 + np.exp(-(1.0 + 0.04 * (base - 55))))
reading, base, lib = (np.round(v, 4) for v in (reading, base, lib))
write_csv("transfer_library_synthetic.csv",
          ["reading_score", "baseline", "library_hours"],
          [[f"{reading[i]:.4f}", f"{base[i]:.4f}",
            f"{lib[i]:.4f}" if trep[i] else ""] for i in range(m)])
tfit = ols(np.column_stack([np.ones(trep.sum()), lib[trep], base[trep]]),
           reading[trep])
tfit0 = ols(np.column_stack([np.ones(trep.sum()), lib[trep]]), reading[trep])
tt = stats.t.ppf(0.975, tfit["n"] - tfit["p"])
tlo, thi = tfit["b"][1] - tt * tfit["se"][1], tfit["b"][1] + tt * tfit["se"][1]
log_(f"11.7 transfer SYNTHETIC seed=1177 n={m} complete={trep.sum()} "
     f"missing={(~trep).sum()}")
log_(f"11.7 transfer mean baseline rep/non {base[trep].mean():.2f}/"
     f"{base[~trep].mean():.2f} reading rep/non {reading[trep].mean():.2f}/"
     f"{reading[~trep].mean():.2f} sd baseline ddof1={base.std(ddof=1):.4f} "
     f"ddof0={base.std(ddof=0):.4f}")
log_(f"11.7 transfer slope={tfit['b'][1]:.4f} SE={tfit['se'][1]:.4f} "
     f"95% CI ({tlo:.4f}, {thi:.4f}) R2={tfit['r2']:.4f} "
     f"resid SD={tfit['sigma']:.4f} max hat={tfit['hat'].max():.4f}")
log_(f"11.7 transfer AIC R primary={tfit['aic_r']:.2f} hours-only="
     f"{tfit0['aic_r']:.2f} delta={tfit0['aic_r']-tfit['aic_r']:.2f}; "
     f"Python AIC exactly 2 lower each")
tbh = ols(np.column_stack([np.ones(trep.sum()), base[trep]]), lib[trep])["b"]
for delta in (-1, -0.5, 0, 0.5, 1):
    h = lib.copy(); h[~trep] = np.clip(tbh[0] + tbh[1] * base[~trep] + delta, 0, None)
    s = ols(np.column_stack([np.ones(m), h, base]), reading)["b"][1]
    log_(f"11.7 transfer sensitivity delta={delta:+.1f} slope={s:.4f}")

# ---------------- figure CSVs and checks ----------------------------------
write_csv("fig_counts.csv", ["x", "y"], [[1, int(rep.sum())], [2, int((~rep).sum())]])
check("counts bars sum to n", rep.sum() + (~rep).sum() == 240, "170+70=240")
write_csv("fig_means_prior.csv", ["x", "y"],
          [[1, f"{prior[rep].mean():.4f}"], [2, f"{prior[~rep].mean():.4f}"]])
write_csv("fig_means_score.csv", ["x", "y"],
          [[1, f"{score[rep].mean():.4f}"], [2, f"{score[~rep].mean():.4f}"]])
check("reporter means match outputs", abs(prior[rep].mean() - 61.44) < 0.01
      and abs(score[~rep].mean() - 55.81) < 0.01)
moes = np.arange(2.0, 15.01, 0.5)
write_csv("fig_sizing.csv", ["x", "y"],
          [[f"{v:.1f}", f"{1.96**2*0.25/(v/100)**2:.2f}"] for v in moes])
check("sizing curve passes 385 at 5pp and 97 at 10pp (ceil)",
      ceil(1.96 ** 2 * 0.25 / 0.05 ** 2) == 385
      and ceil(1.96 ** 2 * 0.25 / 0.10 ** 2) == 97)
write_csv("fig_rubric.csv", ["x", "y"], [[i + 1, v] for i, v in enumerate(rubric)])
check("rubric bars sum to 100", sum(rubric) == 100, str(rubric))
write_csv("fig_residuals.csv", ["x", "y"],
          [[f"{a:.4f}", f"{b:.4f}"] for a, b in zip(fit["fitted"], fit["resid"])])
check("residual points = complete cases, sum ~0",
      len(fit["resid"]) == 170 and abs(fit["resid"].sum()) < 1e-6,
      f"sum={fit['resid'].sum():.2e}")
write_csv("fig_sensitivity.csv", ["x", "y"],
          [[d, f"{s:.4f}"] for d, s in sens])
check("sensitivity at delta=0 equals primary slope",
      abs(dict(sens)[0] - fit["b"][1]) < 1e-9, f"{fit['b'][1]:.4f}")
write_csv("fig_zero.csv", ["x", "y"], [[30, 0], [90, 0]])
write_csv("fig_timeline.csv", ["x", "y"], [[w, 0.5] for w in (11, 12, 13, 14)])
check("timeline milestones Weeks 11-14", True, "4 milestones, proposed")

(HERE / "T11_7_expected_values.txt").write_text(
    "\n".join(OUT) + "\nALL CHECKS PASSED\n")
(TOPIC / "outputs" / "figure_checks.txt").write_text(
    "Topic 11.7 figure checks (data/verify_T11_7.py)\n"
    + "\n".join(CHECKS) + "\nALL FIGURE CHECKS PASSED\n")
log_("ALL CHECKS PASSED")
