# Follow-up check, checked by running (Python 3.12.3, pandas/numpy):
# subgroup sensitivity and calibration for the chosen logistic model.
# Reuses the fitted probabilities by re-running the comparison code's
# logistic route on the same split; the test set is only reported on.
import numpy as np
import pandas as pd

d = pd.read_csv("data/shuttle_synthetic.csv")
feats = ["peak", "rain", "headway", "teaching", "event"]
tr, te = d[d.split == "train"], d[d.split == "test"]
Xtr, Xte = tr[feats].to_numpy(float), te[feats].to_numpy(float)
ytr, yte = tr.crowded.to_numpy(float), te.crowded.to_numpy(float)
mu, sd = Xtr.mean(0), Xtr.std(0)  # train only, ddof=0 as in the main code
A = np.column_stack([np.ones(len(tr)), (Xtr - mu) / sd])
B = np.column_stack([np.ones(len(te)), (Xte - mu) / sd])
w = np.zeros(A.shape[1])
for _ in range(50):  # ridge logistic, penalty 1.0 on slopes only
    q = 1 / (1 + np.exp(-A @ w)); W = q * (1 - q) + 1e-9
    g = A.T @ (q - ytr) + np.r_[0, w[1:]]
    H = (A.T * W) @ A + np.diag(np.r_[0, np.ones(len(w) - 1)])
    step = np.linalg.solve(H, g); w -= step
    if np.max(np.abs(step)) < 1e-10:
        break
p = 1 / (1 + np.exp(-B @ w))
for label, mask in [("peak", te.peak.to_numpy() == 1),
                    ("off-peak", te.peak.to_numpy() == 0)]:
    yy, pp = yte[mask], p[mask]
    sens = ((pp >= 0.5) & (yy == 1)).sum() / (yy == 1).sum()
    print(f"{label}: n={mask.sum()} crowded={int(yy.sum())} "
          f"prevalence={yy.mean():.3f} sens@0.50={sens:.3f}")
for lo, hi in [(0, .2), (.2, .4), (.4, .6), (.6, .8), (.8, 1.01)]:
    m = (p >= lo) & (p < hi)
    print(f"calibration [{lo:.1f},{hi:.1f}): n={int(m.sum())} "
          f"mean predicted={p[m].mean():.3f} observed={yte[m].mean():.3f}")
