# AI-generated code, checked by running. Topic 8.3.2 power/sample size.
# Run from this topic folder: python3 code/power_design.py
import math, platform
import pandas as pd, scipy
from scipy import stats
print("Python", platform.python_version(),
      "| pandas", pd.__version__, "| scipy", scipy.__version__)
# No randomness in this calculation, so no seed is needed.
d = pd.read_csv("data/design_power_synthetic.csv")  # synthetic data
print("rows in file:", len(d))                         # n/missing first
print("missing values (coded -999):", int((d == -999).sum().sum()))
m = d[d["scenario"] == "main_one_sample"].iloc[0]      # delta 3, sigma 9
print("main scenario: delta =", m["delta_marks"], "sigma =", m["sigma_marks"],
      "alpha =", m["alpha"], "target power =", m["target_power"])
z, zb = stats.norm.ppf(0.975), stats.norm.ppf(0.80)
n_norm = ((z + zb) * m["sigma_marks"] / m["delta_marks"]) ** 2
print(f"normal-approx n = {n_norm:.2f} -> plan n = {math.ceil(n_norm)} (total)")
def pw(n):
    lam = m["delta_marks"] / (m["sigma_marks"] / math.sqrt(n))
    return stats.norm.cdf(-z + lam) + stats.norm.cdf(-z - lam)
print(f"normal-approx power at n=36: {pw(36):.4f}  at n=71: {pw(71):.4f}")
# Defaults compared: scipy has no power.t.test; use noncentral t directly.
def pw_t(n):
    crit = stats.t.ppf(0.975, n - 1); ncp = (3 / 9) * math.sqrt(n)
    return 1 - stats.nct.cdf(crit, n - 1, ncp) + stats.nct.cdf(-crit, n - 1, ncp)
n_t = min(n for n in range(10, 300) if pw_t(n) >= 0.80)
print(f"noncentral-t power: n=71 gives {pw_t(71):.4f}; smallest n for 0.80 is {n_t}")
