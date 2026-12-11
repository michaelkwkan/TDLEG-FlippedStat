# AI-generated code, checked by running. Topic 7.3 CLT simulation.
# Run from this topic folder: python3 code/clt_simulation.py
import platform
import numpy as np, pandas as pd
from scipy.stats import gamma, norm
print("Python", platform.python_version())
d = pd.read_csv("data/clt_scenarios_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
rng = np.random.default_rng(7303)  # fixed seed, reproducible
def skew(x):
    return ((x - x.mean())**3).mean() / ((x - x.mean())**2).mean()**1.5
for _, r in d.iterrows():
    n, B, mu = int(r["n"]), int(r["replicates"]), r["mu_min"]
    xbar = rng.exponential(mu, size=(B, n)).mean(axis=1)
    print(f"n={n} sim mean {xbar.mean():.3f} sd {xbar.std(ddof=1):.3f} "
          f"skew {skew(xbar):.3f}")
    print(f"  theory mean {mu:.1f} sd {r['sigma_min']/np.sqrt(n):.3f} "
          f"skew {2/np.sqrt(n):.3f}")
    for t in (12, 15):
        exact = gamma.sf(t, a=n, scale=mu / n)
        clt = norm.sf(t, mu, r["sigma_min"] / np.sqrt(n))
        print(f"  P(xbar>{t}) sim {(xbar > t).mean():.4f} "
              f"exact {exact:.4f} CLT {clt:.4f}")
    print(f"  q99 sim {np.quantile(xbar, 0.99):.3f} "
          f"exact {gamma.ppf(0.99, a=n, scale=mu / n):.3f} "
          f"CLT {norm.ppf(0.99, mu, r['sigma_min']/np.sqrt(n)):.3f}")
