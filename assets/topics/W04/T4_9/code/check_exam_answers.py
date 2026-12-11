# AI-generated code, checked by running (Python 3.12.3). pandas + numpy.
# Recompute Items 3, 4, 5, 8 and the post-check gain from the shipped files.
import platform
import numpy as np
import pandas as pd

print("Python", platform.python_version())
counts = pd.read_csv("data/item3_counts.csv")
vals = pd.read_csv("data/item4_values.csv")["x"]
groups = pd.read_csv("data/groups_synthetic.csv")
income = pd.read_csv("data/income_synthetic.csv")["monthly_income_hkd_thousand"]
gains = pd.read_csv("data/postcheck_gains_synthetic.csv")
print("rows: counts", len(counts), "values", len(vals), "groups", len(groups),
      "income", len(income), "gains", len(gains))
print("missing gains (non-completers):", int(gains["gain_points"].isna().sum()))
p = counts["joint"] / counts["total"]       # condition within each group
print(f"Item 3 proportions renter/mortgage: {p.iloc[0]:.4f} {p.iloc[1]:.4f}")
print(f"Item 3 difference (percentage points): {100 * (p.iloc[1] - p.iloc[0]):.2f}")
print(f"Item 4 mean {vals.mean():.2f}  sample SD (ddof=1) {vals.std(ddof=1):.4f}")
q1, q3 = vals.quantile([0.25, 0.75], interpolation="linear")  # type 7
print(f"Item 4 quartiles linear/type 7: {q1:.2f} {q3:.2f}  IQR {q3 - q1:.2f}")
print(f"Item 5 approx 95% margin of error: {1.96 * np.sqrt(0.3 * 0.7 / 400):.4f}")
print(f"Item 8 correlation hours/score: {groups['study_hours'].corr(groups['score']):.4f}")
print(f"Item 8 income mean {income.mean():.2f} median {income.median():.2f} "
      f"geomean {np.exp(np.log(income).mean()):.2f} (HK$ thousand)")
g = gains["gain_points"].dropna()           # completers only, stated
se = g.std(ddof=1) / np.sqrt(len(g))
print(f"gain n {len(g)} mean {g.mean():.2f} SD {g.std(ddof=1):.2f} SE {se:.4f}")
print(f"gain normal-approx interval: {g.mean() - 1.96 * se:.2f} "
      f"to {g.mean() + 1.96 * se:.2f} points")
