# AI-generated code, checked by running. Run from T7_5 folder.
import platform
import numpy as np

rng = np.random.default_rng(7505)
B, n, mu, sig = 20000, 25, 42, 12
print("model: Normal(mu=42, sigma=12), n=25, B=20000, seed 7505")
x = rng.normal(mu, sig, (B, n)); xb = x.mean(axis=1)
est = {"mean": (xb, 42), "shrink": (0.8 * xb + 8, 42),
       "s2_n_1": (x.var(axis=1, ddof=1), 144),
       "s2_n": (x.var(axis=1, ddof=0), 144)}
for name, (e, truth) in est.items():
    bias = e.mean() - truth
    var = ((e - e.mean()) ** 2).mean()
    mse = ((e - truth) ** 2).mean()
    print(name, "bias", round(bias, 3), "var", round(var, 2),
          "MSE", round(mse, 2))
print("theory MSE: mean 5.76, shrink 3.85,",
      "s2(n-1) 1728, s2(n) 1625.70")
print("MCSE of simulated bias of mean:",
      round(xb.std(ddof=1) / np.sqrt(B), 3))
print("Python", platform.python_version(),
      "| numpy", np.__version__)
