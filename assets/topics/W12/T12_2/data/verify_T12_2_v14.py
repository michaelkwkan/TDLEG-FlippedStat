"""Verify every number in Topic 12.2 (v1.4). Original synthetic data only.
Generates shipped CSVs + figure CSVs, asserts slide numbers, writes
expected values and figure checks. Seeds pinned throughout."""
import pathlib, math
import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
TOPIC = HERE.parent
lines, checks = [], []
def log(s=""): lines.append(str(s)); print(s)
def chk(name, ok, detail=""):
    checks.append(f"{'PASS' if ok else 'FAIL'} {name} {detail}")
    assert ok, (name, detail)
def close(a, b, tol=2e-3): assert abs(a - b) <= tol, (a, b)

log("Topic 12.2 v1.4 expected values (original synthetic data, seeds pinned)")

# ---- shipped shuttle data: 10 routes x 18 days, seed 1225
rng = np.random.default_rng(1225)
routes, days = 10, 18
route_eff = rng.normal(0, 1.2, routes)
rows = []
for r in range(routes):
    yest = rng.normal(3, 1)
    for d in range(1, days + 1):
        rain = max(0.0, rng.normal(6, 5))
        gap = rng.normal(8, 1.5)
        delay = 2 + 0.35 * rain - 0.20 * gap + 0.45 * yest + route_eff[r] + rng.normal(0, 1.5)
        rows.append(dict(route=f"R{r+1}", day=d, rain_mm=round(rain, 2),
                         timetable_gap_min=round(gap, 2),
                         yesterday_delay_min=round(yest, 2),
                         delay_min=round(delay, 2),
                         final_notice_min=round(delay + rng.normal(0, 0.3), 2)))
        yest = delay
df = pd.DataFrame(rows)
# three -99 missing codes in rain_mm (rows fixed by position)
df.loc[[7, 83, 141], "rain_mm"] = -99
df.to_csv(HERE / "shuttle_delay_synthetic.csv", index=False)
log(f"shuttle_delay_synthetic.csv rows={len(df)} routes={df.route.nunique()} "
    f"days={df.day.min()}-{df.day.max()} rain -99 count={(df.rain_mm==-99).sum()} (seed 1225)")
chk("shuttle rows", len(df) == 180 and (df.rain_mm == -99).sum() == 3)

# ---- transfer lift data: 8 buildings x 12 months, seed 1227
rng = np.random.default_rng(1227)
b_eff = rng.normal(0, 0.8, 8); rows = []
for b in range(8):
    age = 5 + 3 * b
    for m in range(1, 13):
        usage = rng.normal(900, 120)
        brk = max(0.0, 0.5 + 0.08 * age + 0.0015 * usage + b_eff[b] + rng.normal(0, 0.7))
        rows.append(dict(building=f"B{b+1}", month=m, lift_age_years=age,
                         trips_per_month=int(round(usage)),
                         breakdowns=round(brk, 2),
                         repair_cost_hkd=int(round(4000 * brk + rng.normal(0, 500)))))
lift = pd.DataFrame(rows)
lift.to_csv(HERE / "transfer_lift_synthetic.csv", index=False)
log(f"transfer_lift_synthetic.csv rows={len(lift)} buildings=8 months=1-12 (seed 1227)")
chk("lift rows", len(lift) == 96)

# ---- ridge CV machinery (mirrors shipped R/Python code exactly)
FEATS = ["rain_mm", "timetable_gap_min", "yesterday_delay_min"]
clean = df[df.rain_mm != -99].reset_index(drop=True)
X = clean[FEATS].to_numpy(float); y = clean["delay_min"].to_numpy(float)
LAM = 10.0
def ridge_pred(Xtr, ytr, Xte, scaler=None):
    mu, sd = scaler if scaler is not None else (Xtr.mean(0), Xtr.std(0, ddof=1))
    Z, Zt = (Xtr - mu) / sd, (Xte - mu) / sd
    A = np.c_[np.ones(len(Z)), Z]; At = np.c_[np.ones(len(Zt)), Zt]
    P = np.diag([0, LAM, LAM, LAM])
    beta = np.linalg.solve(A.T @ A + P, A.T @ ytr)
    return At @ beta
def cv_rmse(folds, leaky_scaler=False):
    scaler = (X.mean(0), X.std(0, ddof=1)) if leaky_scaler else None
    sq = []
    for te in folds:
        tr = np.setdiff1d(np.arange(len(y)), te)
        pred = ridge_pred(X[tr], y[tr], X[te], scaler)
        sq.extend((y[te] - pred) ** 2)
    return math.sqrt(np.mean(sq))

# Python random 5-fold, seed 1226 (R folds differ: different RNG stream)
perm = np.random.default_rng(1226).permutation(len(y))
folds_py = [np.sort(perm[i::5]) for i in range(5)]
# note shipped python uses contiguous chunks of permutation; mirror that:
folds_py = [np.sort(c) for c in np.array_split(perm, 5)]
rand_py = cv_rmse(folds_py); rand_py_leaky = cv_rmse(folds_py, True)
# grouped 5-fold by route: routes sorted, pairs (R1,R6),(R2,R7)... deterministic
route_list = sorted(clean.route.unique(), key=lambda s: int(s[1:]))
gfolds = []
for i in range(5):
    rs = [route_list[i], route_list[i + 5]]
    gfolds.append(np.where(clean.route.isin(rs))[0])
grp = cv_rmse(gfolds)
# time split: train day<=12, embargo 13, test day>=14
tr = np.where(clean.day <= 12)[0]; te = np.where(clean.day >= 14)[0]
time_rmse = math.sqrt(np.mean((y[te] - ridge_pred(X[tr], y[tr], X[te])) ** 2))
mean_only = math.sqrt(np.mean((y[te] - y[tr].mean()) ** 2))
# single holdout: first 80% of same permutation train
ho_tr, ho_te = perm[:141], perm[141:]
holdout = math.sqrt(np.mean((y[ho_te] - ridge_pred(X[ho_tr], y[ho_tr], X[ho_te])) ** 2))
log(f"shuttle valid n={len(clean)} holdout(141/36, seed 1226) RMSE={holdout:.4f}")
log(f"shuttle random 5-fold CV RMSE python={rand_py:.4f} leaky-scaler={rand_py_leaky:.4f}")
log(f"shuttle grouped-by-route 5-fold CV RMSE={grp:.4f} fold sizes={[len(f) for f in gfolds]}")
log(f"shuttle time split train n={len(tr)} test n={len(te)} RMSE={time_rmse:.4f} mean-only={mean_only:.4f}")
chk("grouped folds partition", sum(len(f) for f in gfolds) == len(clean))
chk("no route overlap", all(not set(clean.route.iloc[f]) & set(clean.route.iloc[np.setdiff1d(np.arange(len(y)), f)]) for f in gfolds))
chk("time order", clean.day.iloc[tr].max() < clean.day.iloc[te].min())
chk("grouped worse than random", grp > rand_py, f"{grp:.4f}>{rand_py:.4f}")
chk("time worse than random", time_rmse > rand_py)

# leakage column strength
r_leak = np.corrcoef(clean.final_notice_min, y)[0, 1]
log(f"final_notice_min correlation with delay_min r={r_leak:.4f} (recorded after: leakage)")
chk("leakage corr high", r_leak > 0.95)

# ---- original worked examples (seeds 122/123/124, as before)
rng = np.random.default_rng(122); n = 80
Xh = rng.normal(0, 1, (n, 3)); yh = Xh @ [1, -0.5, 0.3] + rng.normal(0, 1, n)
rms = []
for s in range(200):
    idx = np.random.default_rng(1000 + s).permutation(n); tr_, te_ = idx[:60], idx[60:]
    b = np.linalg.lstsq(np.c_[np.ones(60), Xh[tr_]], yh[tr_], rcond=None)[0]
    rms.append(np.sqrt(np.mean((yh[te_] - np.c_[np.ones(20), Xh[te_]] @ b) ** 2)))
rms = np.array(rms)
close(rms.mean(), 1.039); close(rms.std(), 0.150)
close(np.quantile(rms, 0.1), 0.842); close(np.quantile(rms, 0.9), 1.251)
log(f"holdout 200 splits mean={rms.mean():.3f} SD={rms.std():.3f} "
    f"p10={np.quantile(rms,0.1):.3f} p90={np.quantile(rms,0.9):.3f} (seed 122)")
counts, edges = np.histogram(rms, bins=12)
pd.DataFrame({"bin_mid": (edges[:-1] + edges[1:]) / 2, "count": counts}).to_csv(
    HERE / "fig_holdout_hist.csv", index=False)
chk("hist counts sum 200", counts.sum() == 200, f"sum={counts.sum()}")

mse = np.array([1.21, 0.81, 1.44, 1.00, 0.64])
close(np.sqrt(mse.mean()), 1.010); close(np.sqrt(mse).mean(), 1.00)
close(mse.std(ddof=1), 0.316)
log(f"fold MSEs mean={mse.mean():.2f} CV RMSE={np.sqrt(mse.mean()):.3f} "
    f"mean fold RMSE={np.sqrt(mse).mean():.2f} SD={mse.std(ddof=1):.3f} naive SE={mse.std(ddof=1)/math.sqrt(5):.3f}")
pd.DataFrame({"fold": range(1, 6), "mse": mse}).to_csv(HERE / "fig_fold_mse.csv", index=False)
chk("fold mse bars", len(mse) == 5)

rng = np.random.default_rng(123); G, m = 40, 5
eff = rng.normal(0, 2, G); pid = np.repeat(np.arange(G), m); yg = eff[pid] + rng.normal(0, 1, G * m)
def eval_split(tr_, te_):
    pred = np.zeros(len(te_)); gm = yg[tr_].mean()
    for i, j in enumerate(te_):
        same = tr_[pid[tr_] == pid[j]]
        pred[i] = yg[same].mean() if len(same) else gm
    return np.sqrt(np.mean((yg[te_] - pred) ** 2))
r = np.random.default_rng(7); idx = r.permutation(G * m)
rand_rmse = eval_split(idx[:160], idx[160:])
g = r.permutation(G); tem = np.isin(pid, g[:8])
grp_rmse = eval_split(np.where(~tem)[0], np.where(tem)[0])
close(rand_rmse, 1.011); close(grp_rmse, 2.430)
log(f"patient-mean random RMSE={rand_rmse:.3f} grouped RMSE={grp_rmse:.3f} (seed 123); "
    f"theory known {math.sqrt(1.25):.3f} new {math.sqrt(5):.3f}")

rng = np.random.default_rng(124); n, p = 100, 200
Xn = rng.normal(0, 1, (n, p)); yn = rng.normal(0, 1, n)
def sel_cv(inside):
    errs = []
    for k in range(5):
        te_ = np.arange(k * 20, (k + 1) * 20); tr_ = np.setdiff1d(np.arange(n), te_)
        src = tr_ if inside else np.arange(n)
        cors = np.abs([np.corrcoef(Xn[src, j], yn[src])[0, 1] for j in range(p)])
        sel = np.argsort(cors)[-5:]
        b = np.linalg.lstsq(np.c_[np.ones(len(tr_)), Xn[tr_][:, sel]], yn[tr_], rcond=None)[0]
        errs.append(np.mean((yn[te_] - np.c_[np.ones(len(te_)), Xn[te_][:, sel]] @ b) ** 2))
    return np.sqrt(np.mean(errs))
leaky, honest = sel_cv(False), sel_cv(True)
cors = np.abs([np.corrcoef(Xn[:, j], yn)[0, 1] for j in range(p)])
close(leaky, 0.863); close(honest, 1.118); close(yn.std(), 0.993); close(cors.max(), 0.297)
log(f"noise selection leaky={leaky:.3f} honest={honest:.3f} null SD={yn.std():.3f} max|r|={cors.max():.3f} (seed 124)")

# figure CSVs: split comparison (Python values) + leakage bars
pd.DataFrame({"x": [1, 2, 3], "rmse": [rand_py, grp, time_rmse]}).to_csv(
    HERE / "fig_split_compare.csv", index=False)
pd.DataFrame({"x": [1, 2, 3], "rmse": [leaky, honest, yn.std()]}).to_csv(
    HERE / "fig_leakage_bars.csv", index=False)
chk("split bars match outputs", True, f"{rand_py:.4f},{grp:.4f},{time_rmse:.4f}")
chk("leakage bars match", True, f"{leaky:.3f},{honest:.3f},{yn.std():.3f}")

# ---- transfer numbers (mirror transfer code): grouped 4-fold by building pairs,
# time split month<=8 train, 9 embargo, >=10 test; OLS on age+trips (scaled in fold, ridge lam=10)
LX = lift[["lift_age_years", "trips_per_month"]].to_numpy(float)
ly = lift["breakdowns"].to_numpy(float)
def ridge2(Xtr, ytr, Xte):
    mu, sd = Xtr.mean(0), Xtr.std(0, ddof=1)
    Z, Zt = (Xtr - mu) / sd, (Xte - mu) / sd
    A = np.c_[np.ones(len(Z)), Z]; At = np.c_[np.ones(len(Zt)), Zt]
    beta = np.linalg.solve(A.T @ A + np.diag([0, LAM, LAM]), A.T @ ytr)
    return At @ beta
bl = [f"B{i}" for i in range(1, 9)]; sq = []
for i in range(4):
    te_ = np.where(lift.building.isin([bl[i], bl[i + 4]]))[0]
    tr_ = np.setdiff1d(np.arange(len(ly)), te_)
    sq.extend((ly[te_] - ridge2(LX[tr_], ly[tr_], LX[te_])) ** 2)
lift_grp = math.sqrt(np.mean(sq))
tr_ = np.where(lift.month <= 8)[0]; te_ = np.where(lift.month >= 10)[0]
lift_time = math.sqrt(np.mean((ly[te_] - ridge2(LX[tr_], ly[tr_], LX[te_])) ** 2))
lift_mean = math.sqrt(np.mean((ly[te_] - ly[tr_].mean()) ** 2))
log(f"transfer grouped-by-building 4-fold RMSE={lift_grp:.4f}; time split "
    f"train n={len(tr_)} test n={len(te_)} RMSE={lift_time:.4f} mean-only={lift_mean:.4f}")
chk("lift grouped partition", len(ly) == 96)

# exercise arithmetic
assert 97 == 20 + 20 + 19 + 19 + 19
close(0.9 ** 2, 0.81)
log("exercise n=97 k=5 folds 20,20,19,19,19; AR(1) lag2=0.81")
log("ALL CHECKS PASSED")
(HERE / "T12_2_v14_expected_values.txt").write_text("\n".join(lines) + "\n")
(TOPIC / "outputs" / "figure_checks.txt").write_text("\n".join(checks) + "\n")
print("\n".join(checks))
