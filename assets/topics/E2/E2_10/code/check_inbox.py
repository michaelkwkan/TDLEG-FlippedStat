# AI-generated code, checked by running: Python 3.12.3,
# pandas 2.1.4, numpy 1.26.4. Run from the topic folder:
# python3 code/check_inbox.py
import numpy as np
import pandas as pd

d = pd.read_csv("data/inbox_synthetic.csv")
print("rows read:", len(d), " columns:", len(d.columns))
print("missing per column:")
print(d.isna().sum().to_string())
print("spam (positive class = 1):", int((d.spam == 1).sum()),
      " prevalence:", d.spam.mean())
print(d.phat.value_counts().sort_index(ascending=False)
      .rename_axis("score").to_string())


def counts(t, strict=False):
    flag = d.phat > t if strict else d.phat >= t
    return (int((flag & (d.spam == 1)).sum()),
            int((flag & (d.spam == 0)).sum()),
            int((~flag & (d.spam == 1)).sum()),
            int((~flag & (d.spam == 0)).sum()))


for t in [0.9, 0.7, 0.5, 0.3, 0.1]:
    tp, fp, fn, tn = counts(t)
    print(f"t={t:.1f} TP {tp} FP {fp} FN {fn} TN {tn} "
          f"sens {tp/146:.3f} spec {tn/854:.3f} "
          f"prec {tp/(tp+fp):.3f} acc {(tp+tn)/1000:.3f} "
          f"cost2/1 {2*fp+fn} cost1/20 {fp+20*fn}")
print("majority baseline (deliver all) accuracy:", 854/1000)

# AUC: pairwise, ties one half; higher score = more likely spam.
sp = d.loc[d.spam == 1, "phat"].to_numpy()
gd = d.loc[d.spam == 0, "phat"].to_numpy()
cmp = (sp[:, None] > gd) + 0.5*(sp[:, None] == gd)
print(f"AUC = {cmp.mean():.4f}  "
      f"reversed score AUC = {1-cmp.mean():.4f}")

# Calibration: the six score values are the bins.
for p, g in d.groupby("phat", sort=False):
    print(f"bin {p:.2f} n {len(g):3d} mean phat "
          f"{g.phat.mean():.2f} observed {g.spam.mean():.3f}")
print(f"Brier = {np.mean((d.phat-d.spam)**2):.4f}  "
      f"prevalence baseline = "
      f"{np.mean((d.spam.mean()-d.spam)**2):.4f}")

# Defaults: >= includes a bin equal to t; > excludes it.
print("t=0.58 with >= : TP", counts(0.58)[0],
      " with > : TP", counts(0.58, strict=True)[0])
# Swapped positive class: precision at t=0.5 becomes the NPV.
tp, fp, fn, tn = counts(0.5)
print(f"swapped positive precision = {tn}/{tn+fn} "
      f"= {tn/(tn+fn):.3f}")
