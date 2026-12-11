# AI-generated code, checked by running. Topic 5.7 independence.
# Run from this topic folder: python3 code/independence_check.py
import platform
import numpy as np, pandas as pd
print("Python", platform.python_version())
d = pd.read_csv("data/hk_commute_synthetic.csv", index_col="route")
print("rows in file:", len(d))
print("missing values:", int(d.isna().sum().sum()))
print(d.to_string())
print("row totals:", d.sum(axis=1).tolist())
print("column totals:", d.sum(axis=0).tolist())
print("grand total:", int(d.values.sum()))
print("early rate by route:", (d["early"] / d.sum(axis=1)).tolist())
print("joint P(MTR and early):", d.loc["MTR", "early"] / d.values.sum())
print("product P(A)P(B):", (d.sum(axis=1).iloc[0] / d.values.sum()) *
      (d.sum(axis=0).iloc[0] / d.values.sum()))
print("expected counts under independence:")
print(np.outer(d.sum(axis=1), d.sum(axis=0)) / d.values.sum())
print("no randomness, so no seed is needed")
