import numpy as np, pandas as pd
d = pd.read_csv("data/transfer_lift_synthetic.csv")
print("rows", len(d), "buildings", d.building.nunique(),
      "excluded leakage: repair_cost_hkd")
X = d[["lift_age_years", "trips_per_month"]].to_numpy(float)
y = d.breakdowns.to_numpy(float)
def ridge_pred(Xtr, ytr, Xte):
    mu, sd = Xtr.mean(0), Xtr.std(0, ddof=1)
    A = np.c_[np.ones(len(Xtr)), (Xtr - mu) / sd]
    At = np.c_[np.ones(len(Xte)), (Xte - mu) / sd]
    beta = np.linalg.solve(A.T @ A + np.diag([0, 10, 10]), A.T @ ytr)
    return At @ beta
sq = []
for i in range(4):
    te = np.where(d.building.isin([f"B{i+1}", f"B{i+5}"]))[0]
    tr = np.setdiff1d(np.arange(len(y)), te)
    sq.extend((y[te] - ridge_pred(X[tr], y[tr], X[te])) ** 2)
print("grouped-by-building 4-fold RMSE %.4f" % np.sqrt(np.mean(sq)))
tr = np.where(d.month <= 8)[0]; te = np.where(d.month >= 10)[0]
print("time split train n", len(tr), "embargo month 9, test n", len(te))
print("time-split RMSE %.4f" % np.sqrt(np.mean(
    (y[te] - ridge_pred(X[tr], y[tr], X[te])) ** 2)))
print("mean-only time RMSE %.4f" % np.sqrt(np.mean((y[te] - y[tr].mean()) ** 2)))
print("no randomness: deterministic folds, so no seed is needed")
