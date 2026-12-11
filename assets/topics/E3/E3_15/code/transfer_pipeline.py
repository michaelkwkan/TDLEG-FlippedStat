# Transfer library pipeline: ridge logistic regression, explicit numpy/pandas
# (scikit-learn is not installed here, so nothing below claims to use it.)
import sys
import numpy as np
import pandas as pd

d = pd.read_csv("data/transfer_library_synthetic.csv")
print("rows:", len(d), "columns:", len(d.columns),
      "missing cells:", int(d.isna().sum().sum()))
print("split counts:", d["split"].value_counts().to_dict(),
      "full:", int(d["full"].sum()))
FEATS = ["peak", "rain", "exam_week", "event"]

def fit_predict(train, test, feats, lam=1.0):
    # Scaler fitted on training rows only; numpy std uses ddof=0.
    Xtr = train[feats].to_numpy(float); ytr = train["full"].to_numpy(float)
    mu, sd = Xtr.mean(0), Xtr.std(0)          # ddof=0 (population SD)
    A = np.column_stack([np.ones(len(train)), (Xtr - mu) / sd])
    B = np.column_stack([np.ones(len(test)),
                         (test[feats].to_numpy(float) - mu) / sd])
    w = np.zeros(A.shape[1])                  # ridge penalty lam on slopes
    for _ in range(50):                       # Newton steps
        q = 1 / (1 + np.exp(-A @ w)); W = q * (1 - q) + 1e-9
        g = A.T @ (q - ytr) + lam * np.r_[0, w[1:]]
        H = (A.T * W) @ A + lam * np.diag(np.r_[0, np.ones(len(w) - 1)])
        step = np.linalg.solve(H, g); w -= step
        if np.max(np.abs(step)) < 1e-10: break
    return 1 / (1 + np.exp(-B @ w))

def metrics(y, p, thr=0.5):
    y = np.asarray(y); pred = (p >= thr).astype(int)
    tp = int(((pred == 1) & (y == 1)).sum()); fp = int(((pred == 1) & (y == 0)).sum())
    fn = int(((pred == 0) & (y == 1)).sum()); tn = int(((pred == 0) & (y == 0)).sum())
    vals, inv, cnt = np.unique(p, return_inverse=True, return_counts=True)
    ends = np.cumsum(cnt); ranks = ((ends - cnt + ends + 1) / 2)[inv]  # tie-averaged
    npos, nneg = int(y.sum()), int(len(y) - y.sum())
    auc = (ranks[y == 1].sum() - npos * (npos + 1) / 2) / (npos * nneg)
    return dict(tp=tp, fp=fp, fn=fn, tn=tn, acc=(tp + tn) / len(y),
                auc=auc, brier=float(np.mean((p - y) ** 2)), cost=fp + 2 * fn)

train = d[d.split == "train"]; val = d[d.split == "validation"]
test = d[d.split == "test"]                  # seed-7 stratified split
p_val = fit_predict(train, val, FEATS)
grid = [0.25, 0.30, 0.35, 0.40, 0.45, 0.50]  # threshold chosen on validation
costs = [metrics(val["full"], p_val, t)["cost"] for t in grid]
thr = grid[int(np.argmin(costs))]
print("validation costs FP+2FN at", grid, "=", costs, "-> threshold", thr)
p_test = fit_predict(train, test, FEATS)      # test scored once
m = metrics(test["full"], p_test, thr)
print(f"test n={len(test)} full={int(test['full'].sum())} "
      f"Brier={m['brier']:.3f} AUC={m['auc']:.3f} acc@0.50="
      f"{metrics(test['full'], p_test)['acc']:.3f}")
print(f"at threshold {thr}: TP/FP/FN/TN={m['tp']}/{m['fp']}/{m['fn']}/{m['tn']} "
      f"sensitivity={m['tp']/(m['tp']+m['fn']):.3f} cost={m['cost']}")
# Leakage ablation: only seats_after (measured after departure) is added.
ml = metrics(test["full"], fit_predict(train, test, FEATS + ["seats_after"]))
print(f"leakage ablation acc@0.50={ml['acc']:.3f} AUC={ml['auc']:.3f} "
      f"Brier={ml['brier']:.3f}")

print("Python", sys.version.split()[0], "numpy", np.__version__,
      "pandas", pd.__version__)
