# AI-generated code, checked by running. Topic 5.6 conditional probability.
# Run from this topic folder: python3 code/conditional_rates.py
import platform
import pandas as pd
print("Python", platform.python_version())
d = pd.read_csv("data/cuhk_commute_synthetic.csv", index_col="mode")
print("rows in file:", len(d))
print("missing values:", int(d.isna().sum().sum()))
print(d.to_string())
print("row totals:", d.sum(axis=1).tolist())
print("column totals:", d.sum(axis=0).tolist())
print("grand total:", int(d.values.sum()))
print("P(late | mode):", (d["late"] / d.sum(axis=1)).tolist())
print("P(late):", d["late"].sum() / d.values.sum())
print("total-probability check:",
      float(((d.sum(axis=1) / d.values.sum()) * (d["late"] / d.sum(axis=1))).sum()))
print("P(MTR | late):", d.loc["MTR", "late"] / d["late"].sum())
print("no randomness, so no seed is needed")
