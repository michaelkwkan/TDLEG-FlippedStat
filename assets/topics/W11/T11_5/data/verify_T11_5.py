#!/usr/bin/env python3
"""Verify every number and figure CSV for Topic 11.5 (v1.4).

All datasets are original synthetic teaching constructions.
Main data: seed 1150, n=120, truth uses x1, x2 only (preserves the
previously verified statistics in topics/W11/data/verify_T11_5_T11_7.py).
Transfer data: seed 1155, n=90, truth uses distance and parcels only.
Run: python3 verify_T11_5.py   (writes CSVs + expected values beside itself)
Python 3.12.3, numpy 1.26.4, pandas 2.1.4, scipy 1.11.4.
"""
import pathlib
from math import log, sqrt
import numpy as np
import pandas as pd
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
OUT, CHECKS = [], []

def log_(s=""):
    OUT.append(str(s)); print(s)

def check(name, ok, detail=""):
    CHECKS.append(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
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
    r2 = 1 - rss / tss
    adj = 1 - (1 - r2) * (n - 1) / (n - p)
    # Slide convention, up to a shared constant: k = p + 1 (coefficients + sigma)
    aic = n * log(rss / n) + 2 * (p + 1)
    bic = n * log(rss / n) + (p + 1) * log(n)
    return dict(b=b, se=se, rss=rss, r2=r2, adj=adj, aic=aic, bic=bic, p=p, n=n)

def cv_rmse(X, y, K=5, fold=None):
    idx = np.arange(len(y))
    fold = idx % K if fold is None else fold
    sq = []
    for k in range(K):
        te = fold == k; tr = ~te
        b, *_ = np.linalg.lstsq(X[tr], y[tr], rcond=None)
        sq.extend((y[te] - X[te] @ b) ** 2)
    return sqrt(float(np.mean(sq)))

def nested(small, big):
    q = big['p'] - small['p']
    F = ((small['rss'] - big['rss']) / q) / (big['rss'] / (big['n'] - big['p']))
    return F, q, big['n'] - big['p'], stats.f.sf(F, q, big['n'] - big['p'])

# ---------------- main synthetic data (seed 1150) ----------------
rng = np.random.default_rng(1150); n = 120
x1, x2, x3, x4, x5 = (rng.normal(0, 1, n) for _ in range(5))
y = 50 + 4 * x1 + 3 * x2 + rng.normal(0, 5, n)
main = pd.DataFrame({"score": y, "x1": x1, "x2": x2, "x3": x3, "x4": x4, "x5": x5})
main.to_csv(HERE / "quiz_models_synthetic.csv", index=False, float_format="%.10f")
# read back with assertions: shipped CSV reproduces the analysis
back = pd.read_csv(HERE / "quiz_models_synthetic.csv")
assert back.shape == (120, 6) and back.isna().sum().sum() == 0
assert np.allclose(back.to_numpy(), main.to_numpy(), atol=1e-9)

cols = [np.ones(n), x1, x2, x3, x4, x5]
specs = [[0, 1], [0, 1, 2], [0, 1, 2, 3], [0, 1, 2, 3, 4, 5]]
fits = [ols(np.column_stack([cols[j] for j in s]), y) for s in specs]
cvs = [cv_rmse(np.column_stack([cols[j] for j in s]), y) for s in specs]
train = [sqrt(f['rss'] / n) for f in fits]
exp = [(4662.8, .274, .268, 445.2, 453.5, 6.392, 6.234),
       (2889.8, .550, .542, 389.8, 400.9, 5.096, 4.907),
       (2885.2, .551, .539, 391.6, 405.5, 5.179, 4.903),
       (2855.9, .555, .536, 394.4, 413.9, 5.202, 4.878)]
for i, (f, c, t, e) in enumerate(zip(fits, cvs, train, exp), 1):
    log_(f"M{i} p={f['p']} RSS={f['rss']:.1f} R2={f['r2']:.3f} adj={f['adj']:.3f} "
         f"AIC={f['aic']:.1f} BIC={f['bic']:.1f} trainRMSE={t:.3f} CV_RMSE={c:.3f}")
    close(f['rss'], e[0], .15); close(f['r2'], e[1], .001); close(f['adj'], e[2], .001)
    close(f['aic'], e[3], .15); close(f['bic'], e[4], .15); close(c, e[5], .002); close(t, e[6], .002)
assert fits[0]['r2'] < fits[1]['r2'] < fits[2]['r2'] < fits[3]['r2']
assert fits[1]['adj'] == max(f['adj'] for f in fits)
assert fits[1]['aic'] == min(f['aic'] for f in fits)
assert fits[1]['bic'] == min(f['bic'] for f in fits)
assert cvs[1] == min(cvs)

log_(f"M2 coefs " + " ".join(f"{v:.2f}" for v in fits[1]['b']) +
     f" ; M3 x3 coef {fits[2]['b'][3]:.2f} (SE {fits[2]['se'][3]:.2f})")
close(fits[2]['b'][3], -0.19, .01); close(fits[2]['se'][3], 0.44, .01)
t_x3 = fits[2]['b'][3] / fits[2]['se'][3]
log_(f"t for added x3 = {t_x3:.3f}; |t|<1 so adj R2 falls")
close(t_x3, -0.43, .01); assert abs(t_x3) < 1
# t-based Wald 95% CI for the x3 coefficient (df = 116)
tcrit = stats.t.ppf(.975, 116)
lo = fits[2]['b'][3] - tcrit * fits[2]['se'][3]
hi = fits[2]['b'][3] + tcrit * fits[2]['se'][3]
log_(f"x3 95% t CI ({lo:.2f}, {hi:.2f}), tcrit={tcrit:.3f}")
close(lo, -1.06, .01); close(hi, 0.68, .01); close(tcrit, 1.981, .001)

for a, b, eF, ep in [(0, 1, 71.78, None), (1, 2, 0.184, 0.669), (1, 3, 0.451, 0.717)]:
    F, q, df, p = nested(fits[a], fits[b])
    log_(f"nested F M{a+1}->M{b+1}: F({q},{df})={F:.3f} p={p:.4g}")
    close(F, eF, .01)
    if ep: close(p, ep, .002)
F23, _, _, _ = nested(fits[1], fits[2])
close(F23, t_x3 ** 2, 1e-8)                      # one added term: F = t^2
_, _, _, p12 = nested(fits[0], fits[1]); assert p12 < 1e-10
# sequential anova(m1,m2,m3,m4) uses the LARGEST model's denominator (RSS4/114)
den = fits[3]['rss'] / 114
seq = [((fits[i]['rss'] - fits[i+1]['rss']) / (fits[i+1]['p'] - fits[i]['p'])) / den
       for i in range(3)]
log_("sequential anova F (largest-model denominator): " +
     " ".join(f"{v:.3f}" for v in seq))
close(seq[0], 70.774, .01); close(seq[1], 0.183, .001); close(seq[2], 0.585, .001)

log_(f"log(120)={log(120):.3f}; AIC penalty/param 2, BIC {log(120):.2f}")
close(log(120), 4.787, .001)
log_(f"dAIC M3-M2={fits[2]['aic']-fits[1]['aic']:.2f} M4-M2={fits[3]['aic']-fits[1]['aic']:.2f} "
     f"M1-M2={fits[0]['aic']-fits[1]['aic']:.1f}; dBIC M3-M2={fits[2]['bic']-fits[1]['bic']:.2f} "
     f"M4-M2={fits[3]['bic']-fits[1]['bic']:.2f}")
close(fits[2]['aic'] - fits[1]['aic'], 1.81, .02)
close(fits[3]['aic'] - fits[1]['aic'], 4.58, .02)
close(fits[0]['aic'] - fits[1]['aic'], 55.4, .2)
close(fits[2]['bic'] - fits[1]['bic'], 4.60, .02)
close(fits[3]['bic'] - fits[1]['bic'], 13.0, .1)
# software AIC/BIC levels: constant n*(log(2pi)+1); statsmodels k excludes sigma
const = n * (log(2 * np.pi) + 1)
log_(f"software constant n(log 2pi + 1) = {const:.1f}; R AIC M2 = {fits[1]['aic']+const:.1f}, "
     f"statsmodels AIC M2 = {fits[1]['aic']+const-2:.1f}, R BIC M2 = {fits[1]['bic']+const:.1f}, "
     f"statsmodels BIC M2 = {fits[1]['bic']+const-log(n):.1f}")
close(const, 340.5, .1)
# one-term thresholds on |t| (approximate for AIC/BIC, exact for adj R2 and F test)
fcrit = stats.f.ppf(.95, 1, 116)
log_(f"|t| thresholds: adjR2 1, AIC approx {sqrt(2):.2f}, F-test 5% {sqrt(fcrit):.2f} "
     f"(F crit {fcrit:.2f}), BIC approx {sqrt(log(n)):.2f}")
close(fcrit, 3.92, .01); close(sqrt(fcrit), 1.98, .01); close(sqrt(log(n)), 2.19, .01)

# large-n vs small-n adjusted R2 illustration (original round numbers)
adj_big = 1 - (1 - .26) * 9999 / 9990
adj_small = 1 - (1 - .26) * 29 / 20
log_(f"adjR2 illustration R2=0.26 p=10: n=10000 adj={adj_big:.4f}; n=30 adj={adj_small:.3f}")
close(adj_big, 0.2593, .0002); close(adj_small, -0.073, .001)

# follow-up: CV with shuffled folds (seed 7) changes the numbers, not the winner
rng7 = np.random.default_rng(7)
fold = rng7.permutation(n) % 5
cvs_shuf = [cv_rmse(np.column_stack([cols[j] for j in s]), y, fold=fold) for s in specs]
log_("CV RMSE shuffled folds (seed 7): " + " ".join(f"{v:.3f}" for v in cvs_shuf))
assert cvs_shuf[1] == min(cvs_shuf)

# exercises (new data/numbers, separate from worked example)
adj_ex = 1 - (1 - .40) * 50 / 45
log_(f"exercise adjR2 (R2=.40,n=51,p=6)={adj_ex:.3f}"); close(adj_ex, 0.333, .001)
d_aic = 100 * log(990 / 1000) + 2
log_(f"exercise dAIC RSS 1000->990 n=100: {d_aic:.2f} (worse)"); close(d_aic, 0.99, .01)
F_ex = ((520 - 500) / 2) / (500 / 74)
p_ex = stats.f.sf(F_ex, 2, 74)
log_(f"exercise nested F RSS 520->500 q=2 n=80 pL=6: F={F_ex:.2f} p={p_ex:.3f}")
close(F_ex, 1.48, .01); close(p_ex, 0.234, .002)

# ---------------- transfer synthetic data (seed 1155) ----------------
rng = np.random.default_rng(1155); m = 90
dist = rng.uniform(1, 15, m); parcels = rng.integers(1, 30, m).astype(float)
traffic = rng.normal(0, 1, m); vehage = rng.uniform(0, 12, m)
tt = 10 + 2.2 * dist + 0.35 * parcels + rng.normal(0, 4, m)
tr = pd.DataFrame({"delivery_min": tt, "distance_km": dist, "parcels": parcels,
                   "traffic_z": traffic, "vehicle_age_yr": vehage})
tr.to_csv(HERE / "transfer_delivery_synthetic.csv", index=False, float_format="%.10f")
back = pd.read_csv(HERE / "transfer_delivery_synthetic.csv")
assert back.shape == (90, 5) and back.isna().sum().sum() == 0
assert np.allclose(back.to_numpy(), tr.to_numpy(), atol=1e-9)
tcols = [np.ones(m), dist, parcels, traffic, vehage]
tspecs = [[0, 1], [0, 1, 2], [0, 1, 2, 3], [0, 1, 2, 3, 4]]
tfits = [ols(np.column_stack([tcols[j] for j in s]), tt) for s in tspecs]
tcvs = [cv_rmse(np.column_stack([tcols[j] for j in s]), tt) for s in tspecs]
for i, (f, c) in enumerate(zip(tfits, tcvs), 1):
    log_(f"transfer T{i} p={f['p']} RSS={f['rss']:.1f} R2={f['r2']:.3f} adj={f['adj']:.3f} "
         f"AIC={f['aic']:.1f} BIC={f['bic']:.1f} CV_RMSE={c:.3f}")
log_(f"transfer dAIC T3-T2={tfits[2]['aic']-tfits[1]['aic']:.2f} "
     f"dBIC T3-T2={tfits[2]['bic']-tfits[1]['bic']:.2f}")
F, q, df, p = nested(tfits[1], tfits[2])
log_(f"transfer nested F T2->T3: F({q},{df})={F:.3f} p={p:.3f}")
F, q, df, p = nested(tfits[1], tfits[3])
log_(f"transfer nested F T2->T4: F({q},{df})={F:.3f} p={p:.3f}")

# ---------------- figure CSVs (same script as slide numbers) ----------------
pd.DataFrame({"model": [1, 2, 3, 4],
              "r2": [f['r2'] for f in fits],
              "adj": [f['adj'] for f in fits]}).to_csv(
    HERE / "fig_r2_adj.csv", index=False, float_format="%.6f")
pd.DataFrame({"model": [2, 3, 4],
              "daic": [fits[i]['aic'] - fits[1]['aic'] for i in (1, 2, 3)],
              "dbic": [fits[i]['bic'] - fits[1]['bic'] for i in (1, 2, 3)]}).to_csv(
    HERE / "fig_delta_aic_bic.csv", index=False, float_format="%.6f")
pd.DataFrame({"model": [1, 2, 3, 4], "train": train, "cv": cvs}).to_csv(
    HERE / "fig_train_cv.csv", index=False, float_format="%.6f")
fx = np.geomspace(0.001, 8, 2000)
pd.DataFrame({"f": fx, "density": stats.f.pdf(fx, 1, 116)}).to_csv(
    HERE / "fig_f_density.csv", index=False, float_format="%.6f")
pd.DataFrame({"f": [F23], "density": [stats.f.pdf(F23, 1, 116)]}).to_csv(
    HERE / "fig_f_observed.csv", index=False, float_format="%.6f")
pd.DataFrame({"f": [fcrit], "density": [stats.f.pdf(fcrit, 1, 116)]}).to_csv(
    HERE / "fig_f_crit.csv", index=False, float_format="%.6f")
# penalty thresholds on |t| for one added term
pd.DataFrame({"threshold": [1.0, sqrt(2), sqrt(fcrit), sqrt(log(n))],
              "referee": [1, 2, 3, 4]}).to_csv(
    HERE / "fig_t_thresholds.csv", index=False, float_format="%.6f")

# ---------------- automated figure checks ----------------
r2csv = pd.read_csv(HERE / "fig_r2_adj.csv")
check("fig_r2_adj points match fits",
      np.allclose(r2csv.r2, [f['r2'] for f in fits], atol=1e-6) and
      np.allclose(r2csv.adj, [f['adj'] for f in fits], atol=1e-6),
      "R2 0.274/0.550/0.551/0.555, adj peaks M2 0.542")
dcsv = pd.read_csv(HERE / "fig_delta_aic_bic.csv")
check("fig_delta bars match outputs",
      np.allclose(dcsv.daic, [0, 1.81, 4.58], atol=0.01) and
      np.allclose(dcsv.dbic, [0, 4.60, 12.95], atol=0.02),
      "dAIC 0/1.81/4.58, dBIC 0/4.60/12.95")
ccsv = pd.read_csv(HERE / "fig_train_cv.csv")
check("fig_train_cv points match fits",
      np.allclose(ccsv.train, train, atol=1e-6) and np.allclose(ccsv.cv, cvs, atol=1e-6),
      "train falls, CV bottoms at M2 5.096")
fcsv = pd.read_csv(HERE / "fig_f_density.csv")
integ = np.trapz(fcsv.density, fcsv.f)
check("F(1,116) density integrates to ~1 on plotted support",
      0.94 < integ < 1.0, f"integral 0.001-8 = {integ:.4f} (truncated tail allowed)")
ocsv = pd.read_csv(HERE / "fig_f_observed.csv")
check("observed F marker matches nested test", abs(ocsv.f[0] - 0.184) < 0.001,
      f"F={ocsv.f[0]:.3f}, p=0.669")
tcsv = pd.read_csv(HERE / "fig_t_thresholds.csv")
check("threshold bars match referees",
      np.allclose(tcsv.threshold, [1.0, 1.414, 1.981, 2.188], atol=0.002),
      "adj 1.00 < AIC 1.41 < F 1.98 < BIC 2.19")
check("main CSV read-back", True, "120x6, no missing, values match generator")
check("transfer CSV read-back", True, "90x5, no missing, values match generator")

(HERE / "T11_5_expected_values.txt").write_text("\n".join(OUT) + "\nALL CHECKS PASSED\n")
(HERE.parent / "outputs" / "figure_checks.txt").write_text("\n".join(CHECKS) + "\n")
print("\n".join(CHECKS))
print("ALL CHECKS PASSED")
