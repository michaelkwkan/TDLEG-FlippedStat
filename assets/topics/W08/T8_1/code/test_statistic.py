# AI-generated code, checked by running. Topic 8.1.2 test statistic.
# Run from this topic folder: python3 code/test_statistic.py
import platform
import numpy as np
import pandas as pd
print("Python", platform.python_version(),
      "pandas", pd.__version__, "numpy", np.__version__)
# No randomness in this calculation, so no seed is needed.
d = pd.read_csv("data/app_scores_synthetic.csv")  # synthetic data
print("rows in file:", len(d))                    # n/missing first
print("missing score_points:", int(d["score_points"].isna().sum()))
x = d["score_points"]; n = len(x); mu0 = 65
print(f"mean = {x.mean():.4f}  sd pandas (ddof=1) = {x.std():.4f}")
print(f"sd numpy default (ddof=0) = {np.std(x):.4f}  <- default trap")
se = x.std() / np.sqrt(n)                         # ddof=1, as in R
print(f"SE = {se:.4f}  gap = {x.mean() - mu0:.4f}")
print(f"z = {(x.mean() - mu0) / se:.4f}")
