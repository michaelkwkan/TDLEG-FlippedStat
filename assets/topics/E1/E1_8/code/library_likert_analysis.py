# Library-hours Likert item: distribution first (pandas, numpy)
import numpy as np
import pandas as pd

d = pd.read_csv("data/library_survey_synthetic.csv")
raw = d["library_hours"]
print(f"rows: {len(d)}  blank/missing: {raw.isna().sum()}  "
      f"not applicable (99): {(raw == 99).sum()}")
x = raw.replace(99, np.nan)            # 99 is a code, not a score
valid = x.dropna()
print(f"valid n: {len(valid)}")
print("value_counts default order (by frequency, NaN dropped):")
print(valid.value_counts().to_dict())
# Ordered categorical keeps levels 1..5 in order, zeros included
cat = pd.Categorical(valid, categories=[1, 2, 3, 4, 5], ordered=True)
tab = pd.Series(cat).value_counts().sort_index()
print("counts 1..5:", tab.tolist())
print("percent of valid:", (100 * tab / tab.sum()).round(1).tolist())
print(f"agree (4-5): {100 * (valid >= 4).mean():.1f}% of valid, "
      f"{100 * (valid >= 4).sum() / len(d):.1f}% of all asked")
q = np.quantile(valid, [0.25, 0.5, 0.75])   # linear = R type 7
print(f"median {q[1]:.1f}  Q1 {q[0]:.1f}  Q3 {q[2]:.1f} (numpy linear)")
print(f"coded mean {valid.mean():.2f}  sd {valid.std(ddof=1):.2f} "
      "(equal-spacing assumption!)")
import platform
print("Python", platform.python_version())
