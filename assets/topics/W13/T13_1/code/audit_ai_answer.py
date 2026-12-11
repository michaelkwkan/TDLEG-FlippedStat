# AI-generated code, checked by running (Python 3.12.3).
# Run from the topic folder: python3 code/audit_ai_answer.py
import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv("data/study_hours_synthetic.csv")
q = pd.read_csv("data/quiz_synthetic.csv")
print("study rows:", len(d), "missing:", int(d.isna().sum().sum()))
print("quiz rows:", len(q), "missing:", int(q.score.isna().sum()))
print("quiz mean, pandas default (skips blanks):", round(q.score.mean(), 4))
print("quiz mean blanks-as-zero (wrong):", round(q.score.fillna(0).mean(), 4))
print("sd study_hours pandas (ddof=1):", round(d.study_hours.std(), 4))
print("sd study_hours numpy (ddof=0):", round(np.std(d.study_hours), 4))
slope, intercept = np.polyfit(d.study_hours, d.score, 1)
r = d.study_hours.corr(d.score)  # Pearson by default
t = r * np.sqrt((len(d) - 2) / (1 - r ** 2))
p = 2 * stats.t.sf(abs(t), len(d) - 2)
z, se = np.arctanh(r), 1 / np.sqrt(len(d) - 3)  # Fisher interval
lo, hi = np.tanh(z - 1.96 * se), np.tanh(z + 1.96 * se)
print("intercept:", round(intercept, 4), "slope marks/hour:", round(slope, 4))
print("Pearson r:", round(r, 4), "t:", round(t, 4),
      "df:", len(d) - 2, "p:", round(p, 4))
print("Fisher 95% interval:", round(lo, 4), round(hi, 4))
