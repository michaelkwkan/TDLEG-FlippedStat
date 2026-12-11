# AI-generated code, checked by running (Python 3.12.3, pandas, scipy).
# Run from the topic folder: python3 code/interval_survey.py
import math
import pandas as pd
from scipy.stats import norm
d = pd.read_csv("data/survey_support_synthetic.csv")
print("rows:", len(d), "cols:", len(d.columns),
      "missing:", int(d.isna().sum().sum()))
x, n = int(d.successes[0]), int(d.trials[0]); p = x / n
z = norm.ppf(0.975); se = math.sqrt(p * (1 - p) / n)
print(f"count: {x} of {n}  p = {p:.4f}")
print(f"Wald 95% CI: {p - z*se:.4f} to {p + z*se:.4f} "
      f"(margin {z*se:.4f})")
den = 1 + z**2 / n; cen = (p + z**2 / (2*n)) / den
half = z * math.sqrt(p*(1-p)/n + z**2/(4*n**2)) / den
print(f"Wilson score, no correction: {cen-half:.4f} to {cen+half:.4f}")
