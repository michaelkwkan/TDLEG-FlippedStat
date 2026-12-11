# AI-generated code, checked by running. Topic 8.8.2 Holm/Bonferroni.
# Run from this topic folder: python3 code/hk_outcomes.py
import platform
import numpy as np, pandas as pd
print("Python", platform.python_version(),
      "| pandas", pd.__version__, "| numpy", np.__version__)
# No randomness in this calculation, so no seed is needed.
d = pd.read_csv("data/hk_tutorial_outcomes_synthetic.csv")
print("rows in file:", len(d))                       # counts first
print("missing values:", int(d.isna().sum().sum()))
print("family size m =", len(d),
      " all prespecified:", bool((d["prespecified"] == 1).all()))
p = np.sort(d["p_value"].to_numpy()); m = len(p)
print("sorted p:", " ".join(f"{x:.3f}" for x in p))
bonf = np.minimum(1.0, m * p)  # Bonferroni, formula written out
raw = (m - np.arange(m)) * p   # Holm multipliers m, m-1, ..., 1
holm = np.minimum(1.0, np.maximum.accumulate(raw))  # step-down max
print("Bonferroni adjusted:", " ".join(f"{x:.3f}" for x in bonf))
print("Holm adjusted:      ", " ".join(f"{x:.3f}" for x in holm))
# No silent default here: both methods are named in the code.
print("Holm thresholds:    ",
      " ".join(f"{0.05/k:.4f}" for k in range(m, 0, -1)))
print("reject at FWER 0.05, Bonferroni:", int((bonf <= 0.05).sum()),
      " Holm:", int((holm <= 0.05).sum()))
