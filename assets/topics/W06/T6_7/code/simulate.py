# AI-generated code, checked by running. Topic 6.7.1: seeded simulation.
import platform
import numpy as np
import pandas as pd

par = pd.read_csv("data/lab_parameters_synthetic.csv")
print("rows:", len(par), "missing cells:", int(par.isna().sum().sum()))
print(par.to_string(index=False))
r = par.iloc[0]
n, p = int(r.n_items), float(r.p_event)
k, B, seed = int(r.threshold), int(r.replications_B), int(r.seed)
rng = np.random.default_rng(seed)          # PCG64 stream, seed fixed first
x = rng.binomial(n, p, size=B)             # one replication = one batch
hits = int((x >= k).sum())
phat = hits / B
se = (phat * (1 - phat) / B) ** 0.5
print(f"Python {platform.python_version()} | numpy {np.__version__} "
      f"| pandas {pd.__version__}")
print(f"seed={seed} B={B} hits={hits} phat={phat:.5f} MC_SE={se:.5f}")
print(f"mean events per batch = {x.mean():.5f} (model mean = {n*p:.5f})")
print(f"approx 95% interval = ({phat-1.96*se:.5f}, {phat+1.96*se:.5f})")
