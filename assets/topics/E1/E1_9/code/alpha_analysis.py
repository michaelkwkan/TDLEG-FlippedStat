# Internal consistency: Cronbach alpha (pandas, numpy)
import numpy as np
import pandas as pd

d = pd.read_csv("data/confidence_items_synthetic.csv")
print("rows:", len(d), "missing cells:",
      int(d.isna().sum().sum()))
items = d[[f"item{j}" for j in range(1, 6)]].copy()
items["item6"] = 6 - d["item6_reverse_raw"]  # recode

def alpha_stats(X):
    k = X.shape[1]
    C = np.cov(X, rowvar=False, ddof=1)  # matches R cov
    raw = k / (k - 1) * (1 - np.trace(C) / C.sum())
    R = np.corrcoef(X, rowvar=False)
    rbar = (R.sum() - k) / (k * (k - 1))
    std = k * rbar / (1 + (k - 1) * rbar)
    return k, rbar, raw, std

k, rbar, raw, std = alpha_stats(items.to_numpy(float))
print(f"k {k} rbar {rbar:.3f} raw {raw:.3f} std {std:.3f}")
print("item means:", np.round(items.mean(), 2).tolist())
print("item sds:",
      np.round(items.std(ddof=1), 2).tolist())
forgotten = d[[f"item{j}" for j in range(1, 6)] +
              ["item6_reverse_raw"]].to_numpy(float)
k, rbar, raw, std = alpha_stats(forgotten)
print(f"forgotten: k {k} rbar {rbar:.3f} "
      f"raw {raw:.3f} std {std:.3f}")
odd = items.iloc[:, [0, 2, 4]].sum(axis=1)
even = items.iloc[:, [1, 3, 5]].sum(axis=1)
r_hh = odd.corr(even)
print(f"split-half r = {r_hh:.3f}, "
      f"Spearman-Brown {2 * r_hh / (1 + r_hh):.3f}")
import sys; print("Python", sys.version.split()[0])
