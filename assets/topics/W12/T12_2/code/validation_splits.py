import numpy as np, pandas as pd
print("Python validation splits; seed 1226 pinned")
d = pd.read_csv("data/shuttle_delay_synthetic.csv")
print("rows read", len(d), "rain -99 missing", int((d.rain_mm == -99).sum()))
d = d[d.rain_mm != -99].reset_index(drop=True)
print("valid n", len(d), "routes", d.route.nunique(),
      "days", d.day.min(), "to", d.day.max())
print("excluded leakage column: final_notice_min (recorded after)")
feats = ["rain_mm", "timetable_gap_min", "yesterday_delay_min"]
X = d[feats].to_numpy(float); y = d.delay_min.to_numpy(float)
def ridge_pred(Xtr, ytr, Xte, scaler=None):
    mu, sd = scaler or (Xtr.mean(0), Xtr.std(0, ddof=1))
    A = np.c_[np.ones(len(Xtr)), (Xtr - mu) / sd]
    At = np.c_[np.ones(len(Xte)), (Xte - mu) / sd]
    beta = np.linalg.solve(A.T @ A + np.diag([0, 10, 10, 10]), A.T @ ytr)
    return At @ beta
def cv(folds, leaky=False):
    sc = (X.mean(0), X.std(0, ddof=1)) if leaky else None
    sq = []
    for te in folds:
        tr = np.setdiff1d(np.arange(len(y)), te)
        sq.extend((y[te] - ridge_pred(X[tr], y[tr], X[te], sc)) ** 2)
    return float(np.sqrt(np.mean(sq)))
perm = np.random.default_rng(1226).permutation(len(y))
folds = [np.sort(c) for c in np.array_split(perm, 5)]
print("random fold sizes", [len(f) for f in folds])
print("holdout 141/36 RMSE %.4f" % np.sqrt(np.mean(
    (y[perm[141:]] - ridge_pred(X[perm[:141]], y[perm[:141]],
                                X[perm[141:]])) ** 2)))
print("random 5-fold CV RMSE %.4f" % cv(folds))
print("leaky scaler-on-all CV RMSE %.4f" % cv(folds, leaky=True))
routes = sorted(d.route.unique(), key=lambda s: int(s[1:]))
gf = [np.where(d.route.isin([routes[i], routes[i + 5]]))[0]
      for i in range(5)]
print("grouped fold sizes", [len(f) for f in gf],
      "route overlap 0 by construction")
print("grouped-by-route CV RMSE %.4f" % cv(gf))
tr = np.where(d.day <= 12)[0]; te = np.where(d.day >= 14)[0]
print("time split train n", len(tr), "embargo day 13, test n", len(te))
print("time-split RMSE %.4f" % np.sqrt(np.mean(
    (y[te] - ridge_pred(X[tr], y[tr], X[te])) ** 2)))
print("mean-only time RMSE %.4f" % np.sqrt(np.mean((y[te] - y[tr].mean()) ** 2)))
