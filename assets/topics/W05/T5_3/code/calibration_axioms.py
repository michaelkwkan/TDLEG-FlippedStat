# AI-generated code, checked by running. Topic 5.3 calibration and axioms.
# Run from this topic folder: python3 code/calibration_axioms.py
import platform
import pandas as pd
print("Python", platform.python_version())
d = pd.read_csv("data/t5_3_forecast_synthetic.csv")  # synthetic teaching data
print("rows in file:", len(d))
print("missing values:", int(d.isna().sum().sum()))  # check before computing
print("forecast values (pct):", sorted(d["forecast_pct"].unique()))
rainy = int((d["rained"] == 1).sum()); dry = int((d["rained"] == 0).sum())
print(f"rainy days: {rainy} of {len(d)} = {d['rained'].mean():.2f}")
print(f"dry days:   {dry} of {len(d)} = {(d['rained'] == 0).mean():.2f}")
print(f"proportions sum to: {d['rained'].mean() + (d['rained'] == 0).mean():.2f}")
print(f"complement of forecast 0.30: {1 - 0.30:.2f}")
print(f"reciprocal trap 1/0.30 = {1 / 0.30:.2f} (> 1: impossible)")
print(f"loaded die sums to: {5 * 0.1 + 0.5:.1f} (valid)")
print(f"four 0.3 quotes sum to: {4 * 0.3:.1f} (invalid)")
print(f"Dutch-book loss, quotes 0.6 + 0.6: {0.6 + 0.6 - 1:.1f}")
