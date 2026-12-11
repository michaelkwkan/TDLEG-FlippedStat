# Belonging scale reliability: item analysis + Cronbach's alpha
import numpy as np
import pandas as pd

d = pd.read_csv("data/belonging_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
def alpha(x):
    C = x.cov().values          # pandas cov divides by n - 1
    k = C.shape[0]
    return k / (k - 1) * (1 - np.trace(C) / C.sum())
print(f"alpha, item5 as recorded (unrecoded): {alpha(d):.3f}")
d["item5"] = 6 - d["item5"]     # reverse-worded: recode before any total
print("item means:", list(d.mean().round(2)))
print("item SDs:  ", list(d.std(ddof=1).round(2)))
C = d.cov().values; k = C.shape[0]
print(f"sum item variances {np.trace(C):.2f}, "
      f"total variance {C.sum():.2f}")
print(f"raw alpha (k = {k}): {alpha(d):.3f}")
R = d.corr().values; rbar = (R.sum() - k) / (k * (k - 1))
print(f"mean inter-item r {rbar:.3f}, standardised alpha "
      f"{k * rbar / (1 + (k - 1) * rbar):.3f}")
citc = [d.iloc[:, i].corr(d.drop(columns=d.columns[i]).sum(axis=1))
        for i in range(k)]
adel = [alpha(d.drop(columns=d.columns[i])) for i in range(k)]
print("corrected item-total r:", [round(x, 2) for x in citc])
print("alpha if item deleted:", [round(x, 2) for x in adel])
import sys; print("Python", sys.version.split()[0],
                  "| pandas", pd.__version__, "| numpy", np.__version__)
