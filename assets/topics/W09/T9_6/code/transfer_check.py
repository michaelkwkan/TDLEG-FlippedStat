# AI-generated code, checked by running (Python 3.12.3, pandas, numpy).
# Run from the topic folder: python3 code/transfer_check.py
import numpy as np
import pandas as pd

d = pd.read_csv("data/transfer_rainfall_synthetic.csv")
print("rows:", len(d), "missing:", int(d.isna().sum().sum()))
print("rainfall range:", d.rainfall_mm.min(), d.rainfall_mm.max())
print("sd rainfall pandas (ddof=1):", round(d.rainfall_mm.std(), 4))
print("sd rainfall numpy (ddof=0):", round(np.std(d.rainfall_mm), 4))
slope, intercept = np.polyfit(d.rainfall_mm, d.yield_t_ha, 1)
r = d.rainfall_mm.corr(d.yield_t_ha)  # Pearson by default
print("intercept:", round(intercept, 4), "slope:", round(slope, 5))
print("Pearson r:", round(r, 4), "r^2:", round(r ** 2, 4))
print("predicted yield at 150 mm:", round(intercept + 150 * slope, 4))
