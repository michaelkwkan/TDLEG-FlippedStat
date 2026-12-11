# AI-generated code, checked by running. Topic 8.9.1.
import sys
import numpy as np
import pandas as pd
print("Python", sys.version.split()[0],
      "pandas", pd.__version__, "numpy", np.__version__)
d = pd.read_csv("data/outcomes20_synthetic.csv")
print("rows:", len(d), "missing p-values:",
      int(d["p_value"].isna().sum()))
p = d["p_value"].to_numpy()
print("smallest p:", p.min(), "count p < 0.05:",
      int((p < 0.05).sum()))
print("Bonferroni adjusted smallest p:",
      min(1.0, len(p) * p.min()))
print("Holm adjusted smallest p:",
      min(1.0, len(p) * p.min()))
print("Note: no p.adjust here; both methods coded by name.")
rng = np.random.default_rng(20261210)
B, k = 10000, 20
mins = rng.random((B, k)).min(axis=1)
print("simulation B:", B, "k:", k, "seed: 20261210")
print("P(min p < 0.05) simulated:", (mins < 0.05).mean())
print("mean smallest p simulated:", mins.mean())
print("exact P(min p < 0.05):", 1 - 0.95**k)
print("exact mean smallest p:", 1 / (k + 1))
