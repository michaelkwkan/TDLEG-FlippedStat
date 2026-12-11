# AI-generated code, checked by running. Run from the T8_5 folder.
import platform
import numpy as np
import pandas as pd
import scipy
from scipy.stats import chisquare

d = pd.read_csv("data/formats_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
print("total n:", int(d["count"].sum()))
expected = np.repeat(d["count"].sum() / 4, 4)
res = chisquare(d["count"], f_exp=expected)  # goodness of fit
print(res)
print("expected:", expected)
print("Pearson residuals:",
      np.round((d["count"].to_numpy() - expected) / np.sqrt(expected), 4))
print("Python", platform.python_version(), "| scipy", scipy.__version__)
