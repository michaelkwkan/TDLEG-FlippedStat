# AI-generated code, checked by running: Python 3.12.3,
# pandas 2.1.4, numpy 1.26.4. Run from the topic folder:
# python3 code/transfer_check.py
import numpy as np
import pandas as pd

d = pd.read_csv("data/transfer_atrisk_synthetic.csv")
print("rows read:", len(d), " columns:", len(d.columns))
print("missing per column:")
print(d.isna().sum().to_string())
print("at risk (positive class = 1):",
      int((d.atrisk == 1).sum()), " prevalence:", d.atrisk.mean())
for t in [0.7, 0.5, 0.3, 0.15]:
    flag = d.phat >= t
    tp = int((flag & (d.atrisk == 1)).sum())
    fp = int((flag & (d.atrisk == 0)).sum())
    fn = int((~flag & (d.atrisk == 1)).sum())
    tn = int((~flag & (d.atrisk == 0)).sum())
    print(f"t={t:.2f} TP {tp} FP {fp} FN {fn} TN {tn} "
          f"sens {tp/120:.3f} spec {tn/480:.3f} "
          f"prec {tp/(tp+fp):.3f} acc {(tp+tn)/600:.3f} "
          f"cost1/5 {fp+5*fn}")
print("majority baseline (flag nobody) accuracy:", 480/600)
sp = d.loc[d.atrisk == 1, "phat"].to_numpy()
gd = d.loc[d.atrisk == 0, "phat"].to_numpy()
cmp = (sp[:, None] > gd) + 0.5*(sp[:, None] == gd)
print(f"AUC = {cmp.mean():.4f}")
for p, g in d.groupby("phat", sort=False):
    print(f"bin {p:.2f} n {len(g):3d} mean phat "
          f"{g.phat.mean():.2f} observed {g.atrisk.mean():.3f}")
print(f"Brier = {np.mean((d.phat-d.atrisk)**2):.4f}  "
      f"prevalence baseline = "
      f"{np.mean((d.atrisk.mean()-d.atrisk)**2):.4f}")
