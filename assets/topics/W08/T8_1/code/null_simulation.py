# AI-generated code, checked by running. Topic 8.1.3 null simulation.
# Run from this topic folder: python3 code/null_simulation.py
import platform
import numpy as np
import pandas as pd
print("Python", platform.python_version(),
      "pandas", pd.__version__, "numpy", np.__version__)
d = pd.read_csv("data/app_scores_synthetic.csv")  # synthetic data
print("rows in file:", len(d))                    # n/missing first
print("missing score_points:", int(d["score_points"].isna().sum()))
rng = np.random.default_rng(20261210)             # randomness: seed stated
B, n, mu0, sigma, z_obs = 20000, 36, 65, 9, 3.2 / 1.5
# Null world: sample means of n = 36 from Normal(65, 9), so the
# mean has sd 9/sqrt(36) = 1.5; z uses that known sigma.
means = rng.normal(mu0, sigma / np.sqrt(n), B)
z_sim = (means - mu0) / (sigma / np.sqrt(n))
tail_count = int(np.sum(np.abs(z_sim) >= z_obs))
p_hat = tail_count / B
print(f"B = {B}  z_obs = {z_obs:.4f}")
print(f"sim mean z = {z_sim.mean():.4f}  sim sd z = {z_sim.std(ddof=1):.4f}")
print(f"tail count = {tail_count}  simulated p = {p_hat:.4f}")
print(f"Monte Carlo SE = {np.sqrt(p_hat * (1 - p_hat) / B):.4f}")
