# AI-generated code, checked by running. Topic 8.9.3.
import sys
import numpy as np
import pandas as pd
from scipy import stats
import scipy
print("Python", sys.version.split()[0], "scipy", scipy.__version__, "pandas",
      pd.__version__, "numpy", np.__version__)
d = pd.read_csv("data/studies20_synthetic.csv")
print("rows:", len(d), "missing p-values:",
      int(d["p_value"].isna().sum()))
print("count p < 0.05:", int((d["p_value"] < 0.05).sum()),
      "expected under no effect:", len(d) * 0.05)
rng = np.random.default_rng(20261210)
B = 100000
z = rng.standard_normal(B)
kept = np.abs(z[np.abs(z) > 1.96])
print("simulation B:", B, "seed: 20261210")
print("proportion kept, |Z| > 1.96:", len(kept) / B)
print("mean |Z| among kept:", kept.mean())
print("mean |Z| overall:", np.abs(z).mean())
print("exact kept proportion:",
      2 * (1 - stats.norm.cdf(1.96)))
print("exact mean |Z| given kept:",
      stats.norm.pdf(1.96) / (1 - stats.norm.cdf(1.96)))
print("norm.ppf(0.975) is", stats.norm.ppf(0.975),
      "not exactly 1.96")
