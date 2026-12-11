# AI-generated code, checked by running. Topic 1.9 prompt contract.
# Run from this topic folder: python3 code/prompt_contract.py
import platform
import numpy as np, pandas as pd
print("Python", platform.python_version())
d = pd.read_csv("data/w01_quiz_synthetic.csv")  # synthetic teaching data
print("rows in file:", len(d), "columns:", len(d.columns))
print("missing quiz_score:", int(d["quiz_score"].isna().sum()))
print("missing study_hours:", int(d["study_hours"].isna().sum()))
x = d["quiz_score"]                             # blanks read as NaN
print("valid n:", int(x.notna().sum()))
print("sum of recorded scores:", x.sum())       # pandas skips NaN
print("mean (pandas, skipna=True):", x.mean())
print("mean (numpy on array, nan propagates):", np.mean(x.to_numpy()))
print("median (pandas):", x.median())
print("std pandas (ddof=1):", x.std())
print("std numpy default (ddof=0):", np.nanstd(x))
print("below 60 (threshold supplied in prompt):",
      int((x < 60).sum()), "of", int(x.notna().sum()))
print("WRONG blanks-as-zero mean:", x.sum() / len(d))
print("mean - median:", x.mean() - x.median())  # skew check
