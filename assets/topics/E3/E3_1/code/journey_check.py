# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
# numpy 1.26.4). Run from the topic folder.
import numpy as np, pandas as pd
d = pd.read_csv("data/journey_late_synthetic.csv")
print("rows:", len(d), "missing (-999):", int((d.wait_min == -999).sum()))
ok = d[d.wait_min != -999]             # -999 is a code, not a wait
tr, te = ok[ok.split == "train"], ok[ok.split == "test"]
print("analysed:", len(ok), "train:", len(tr), "test:", len(te))
print("test prevalence late:", f"{te.late.mean():.4f}")
print("majority baseline test acc:",
      f"{max(te.late.mean(), 1 - te.late.mean()):.4f}")
# Standardise with TRAIN mean/sd only (leakage-safe).
vars = ["distance_km", "wait_min"]
mu, sd = tr[vars].mean(), tr[vars].std(ddof=1)  # pandas default ddof=1
print("train sd distance (ddof=1):", f"{sd['distance_km']:.4f}")
print("train sd distance (ddof=0):",
      f"{np.std(tr.distance_km, ddof=0):.4f}")   # numpy default ddof=0
ztr = ((tr[vars] - mu) / sd).to_numpy()
zte = ((te[vars] - mu) / sd).to_numpy()
ytr, yte = tr.late.to_numpy(), te.late.to_numpy()
def knn_acc(znew, ynew, k):
    d2 = ((znew[:, None, :] - ztr[None, :, :]) ** 2).sum(axis=2)
    # kind="stable": distance ties break by training-row order, as in R.
    nn = np.argsort(d2, axis=1, kind="stable")[:, :k]
    pred = (ytr[nn].mean(axis=1) > 0.5).astype(int)  # k odd: no tie
    return (pred == ynew).mean()
for k in (1, 25):
    print(f"k={k} train acc: {knn_acc(ztr, ytr, k):.4f} "
          f"test acc: {knn_acc(zte, yte, k):.4f}")
