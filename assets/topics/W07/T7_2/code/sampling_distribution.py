# AI-generated code, checked by running. Topic 7.2 sampling distributions.
# Run from this topic folder: python3 code/sampling_distribution.py
import platform
import numpy as np, pandas as pd
print("Python", platform.python_version())
d = pd.read_csv("data/commute_sample_synthetic.csv")  # synthetic teaching data
print("rows in file:", len(d))
print("missing commute_min:", int((d["commute_min"] == -99).sum()))
x = d.loc[d["commute_min"] != -99, "commute_min"]     # -99 = missing code
print("valid n:", len(x))
print("sample mean xbar (min):", round(x.mean(), 3))
print("sample sd s, ddof=1 (min):", round(x.std(ddof=1), 3))
print("numpy std default ddof=0 (min):", round(np.std(x), 3))
print("estimated SE = s/sqrt(n) (min):",
      round(x.std(ddof=1) / np.sqrt(len(x)), 3))
rng = np.random.default_rng(7202)  # fixed seed: the simulation is random
k, theta = (45 / 20) ** 2, 20 ** 2 / 45  # gamma: mu = 45, sigma = 20
means = rng.gamma(k, theta, size=(10000, 25)).mean(axis=1)
print("simulated means: B = 10000, n = 25, seed = 7202")
print("mean of sample means (min):", round(means.mean(), 3))
print("sd of sample means, ddof=1 (min):", round(means.std(ddof=1), 3))
print("theory: mu = 45  sigma/sqrt(n) =", 20 / np.sqrt(25))
for n in (25, 100, 400):
    print(f"SE at n = {n}: {20 / np.sqrt(n):.3f} min")
print("SE(phat), p = 0.16, n = 800:",
      round(np.sqrt(0.16 * 0.84 / 800), 4))
