# AI-generated code, checked by running (Python 3.12.3).
# Run from the topic folder: python3 code/transfer_check.py
import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv("data/transfer_practice_synthetic.csv")
print("rows:", len(d), "missing scores:", int(d.score.isna().sum()))
print("mean score, pandas default (skips blanks):", round(d.score.mean(), 4))
print("mean blanks-as-zero (wrong):", round(d.score.fillna(0).mean(), 4))
ok = d.dropna()
print("analysed pairs:", len(ok),
      "sd practice_minutes pandas (ddof=1):",
      round(ok.practice_minutes.std(), 4))
print("sd practice_minutes numpy (ddof=0):",
      round(np.std(ok.practice_minutes), 4))
slope, intercept = np.polyfit(ok.practice_minutes, ok.score, 1)
r = ok.practice_minutes.corr(ok.score)
t = r * np.sqrt((len(ok) - 2) / (1 - r ** 2))
p = 2 * stats.t.sf(abs(t), len(ok) - 2)
z, se = np.arctanh(r), 1 / np.sqrt(len(ok) - 3)
lo, hi = np.tanh(z - 1.96 * se), np.tanh(z + 1.96 * se)
print("intercept:", round(intercept, 4),
      "slope marks/minute:", round(slope, 4))
print("Pearson r:", round(r, 4), "t:", round(t, 4),
      "df:", len(ok) - 2, "p:", round(p, 4))
print("Fisher 95% interval:", round(lo, 4), round(hi, 4))
