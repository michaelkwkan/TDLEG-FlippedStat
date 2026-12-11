# AI-generated code, checked by running (Python 3.12.3, pandas, scipy).
# Run from the topic folder: python3 code/transfer_gap.py
import math
import pandas as pd
from scipy.stats import norm
d = pd.read_csv("data/transfer_library_synthetic.csv")
print("rows:", len(d), "cols:", len(d.columns),
      "missing:", int(d.isna().sum().sum()))
p = d.successes / d.trials; gap = p[0] - p[1]
se = math.sqrt(p[0]*(1-p[0])/d.trials[0] + p[1]*(1-p[1])/d.trials[1])
z = norm.ppf(0.975)
print(f"UG: {d.successes[0]} of {d.trials[0]} = {p[0]:.4f}   "
      f"PG: {d.successes[1]} of {d.trials[1]} = {p[1]:.4f}")
print(f"gap UG-PG: {gap:.4f}  unpooled Wald 95% CI: "
      f"{gap - z*se:.4f} to {gap + z*se:.4f}")
print("No pooling and no continuity correction in this formula.")
