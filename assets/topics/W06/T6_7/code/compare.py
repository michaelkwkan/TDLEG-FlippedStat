# AI-generated code, checked by running. Topic 6.7.2: exact comparison.
# No randomness here, so no seed is needed; inputs are the logged run.
import math, platform
import pandas as pd
from scipy.stats import binom, poisson

par = pd.read_csv("data/lab_parameters_synthetic.csv")
summ = pd.read_csv("data/simulated_summary_synthetic.csv")
print("parameter rows:", len(par), "missing:", int(par.isna().sum().sum()))
print("summary rows:", len(summ), "missing:", int(summ.isna().sum().sum()))
r, s = par.iloc[0], summ.iloc[0]
n, p, k = int(r.n_items), float(r.p_event), int(r.threshold)
B, hits = int(s.replications_B), int(s.hits)
phat, se = hits / B, math.sqrt((hits/B) * (1 - hits/B) / B)
exact = binom.sf(k - 1, n, p)              # sf(k-1) = P(X >= k)
pois = poisson.sf(k - 1, n * p)            # Poisson(lambda = np) approx.
print(f"Python {platform.python_version()} | pandas {pd.__version__}")
print(f"exact P(X>={k}) = {exact:.5f} | Poisson approx = {pois:.5f} "
      f"| approx error = {pois-exact:.6f}")
print(f"phat = {phat:.5f} | MC_SE = {se:.5f} | "
      f"discrepancy = {(phat-exact)/se:+.2f} SE units")
for rel in (0.05, 0.02):
    need = math.ceil((1 - exact) / (exact * rel**2))
    print(f"B for {rel:.0%} relative SE = {need}")
