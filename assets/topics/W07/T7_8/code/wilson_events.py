# AI-generated code, checked by running. Topic 7.8.2 Wilson interval.
# Run from this topic folder: python3 code/wilson_events.py
import math, platform
import pandas as pd, statsmodels
from statsmodels.stats.proportion import proportion_confint
print("Python", platform.python_version(),
      "| pandas", pd.__version__, "| statsmodels", statsmodels.__version__)
# No randomness in this calculation, so no seed is needed.
d = pd.read_csv("data/events_synthetic.csv")           # synthetic data
print("rows in file:", len(d))                         # n/missing first
print("missing event:", int(d["event"].isna().sum()))
x, n = int(d["event"].sum()), len(d)                   # events, patients
print("x =", x, " n =", n, " failures =", n - x)
phat, z = x / n, 1.959964
se = math.sqrt(phat * (1 - phat) / n)                  # plug-in Wald SE
print(f"p-hat = {phat:.4f}  Wald SE = {se:.4f}")
print(f"Wald 95% CI: ({phat - z*se:.4f}, {phat + z*se:.4f})")
print("success-failure check (>=10 each):", x >= 10 and n - x >= 10)
# Defaults compared: proportion_confint default is Wald ('normal'),
# silently clipped into [0, 1]; ask for 'wilson' explicitly.
lo, hi = proportion_confint(x, n)                      # default: Wald
print(f"proportion_confint default (normal/Wald): ({lo:.4f}, {hi:.4f})")
lo, hi = proportion_confint(x, n, method="wilson")     # Wilson (score)
print(f"proportion_confint method='wilson': ({lo:.4f}, {hi:.4f})")
lo, hi = proportion_confint(x, n, method="beta")       # Clopper-Pearson
print(f"proportion_confint method='beta' (exact): ({lo:.4f}, {hi:.4f})")
