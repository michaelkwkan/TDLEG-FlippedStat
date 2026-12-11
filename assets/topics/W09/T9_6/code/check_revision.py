# AI-generated code, checked by running (Python 3.12.3, pandas, numpy).
# Run from the topic folder: python3 code/check_revision.py
import numpy as np
import pandas as pd

d = pd.read_csv("data/revision_synthetic.csv")
print("rows:", len(d), "missing:", int(d.isna().sum().sum()))
print("hours range:", d.revision_hours.min(), d.revision_hours.max())
print("sd hours pandas (ddof=1):", round(d.revision_hours.std(), 4))
print("sd hours numpy (ddof=0):", round(np.std(d.revision_hours), 4))
slope, intercept = np.polyfit(d.revision_hours, d.exam_score, 1)
r = d.revision_hours.corr(d.exam_score)  # Pearson by default
print("intercept:", round(intercept, 4), "slope:", round(slope, 4))
print("Pearson r:", round(r, 4), "r^2:", round(r ** 2, 4))
print("predicted score at 8 hours:", round(intercept + 8 * slope, 4))
print("30 hours is outside the fitted range; no prediction reported.")
