# AI-generated code, checked by running (Python 3.12.3)
# Synthetic teaching data only. No randomness, so no seed is needed.
import platform
import numpy as np, pandas as pd
from scipy.stats import poisson, chi2
print(f"Python {platform.python_version()} | scipy poisson")
d = pd.read_csv("data/clinic_hourly_synthetic.csv")
print(f"rows read: {len(d)}")
print(f"missing (-99): {(d.calls == -99).sum()}")
x = d.loc[d.calls != -99, "calls"].to_numpy()   # calls per hour
print(f"valid n: {len(x)}")
lam = x.mean(); s2 = x.var(ddof=1)  # numpy default ddof=0 differs!
print(f"mean (lambda-hat): {lam:.4f} calls/hour")
print(f"variance: {s2:.4f}  var/mean: {s2 / lam:.4f}")
D = (len(x) - 1) * s2 / lam         # Fisher dispersion statistic
print(f"dispersion D: {D:.2f} on {len(x) - 1} df")
print(f"chi-square approx. upper-tail p: {chi2.sf(D, len(x)-1):.4f}")
print(f"P(X = 0)  = poisson.pmf(0, lam) = {poisson.pmf(0, lam):.4f}")
print(f"P(X <= 2) = poisson.cdf(2, lam) = {poisson.cdf(2, lam):.4f}")
print(f"P(X >= 6) = poisson.sf(5, lam)  = {poisson.sf(5, lam):.4f}")
print(f"half-hour lambda: {lam/2:.4f}  P(X = 0) = "
      f"{poisson.pmf(0, lam/2):.4f}")
print(f"95% quantile poisson.ppf(0.95, lam) = "
      f"{int(poisson.ppf(0.95, lam))} calls")
