# AI-generated code, checked by running. Topic 6.4 continuous models.
# Run from this topic folder: python3 code/continuous_models.py
import platform
import numpy as np, pandas as pd
from scipy.stats import expon, uniform
print("Python", platform.python_version(),
      "| numpy", np.__version__)
d = pd.read_csv("data/wait_models_synthetic.csv")  # synthetic inputs
print("rows in file:", len(d))
print("missing (-99) per column:")
print((d == -99).sum().to_string())
W = uniform(loc=0, scale=6)    # scale = width b - a, not upper limit
T = expon(scale=1/0.30)           # scale = 1/rate = mean, NOT the rate
print(f"uniform pdf(3) per min: {W.pdf(3):.4f}")
print(f"P(1<W<2.5): {W.cdf(2.5) - W.cdf(1):.4f}")
print(f"P(W<=5): {W.cdf(5):.4f}  median W: {W.ppf(0.5):.4f}")
print(f"expon pdf(2) per min: {T.pdf(2):.4f}")
print(f"P(T<=2): {T.cdf(2):.4f}")
print(f"P(T>6): {T.sf(6):.4f}")          # sf = survival function
print(f"median T ppf(0.5): {T.ppf(0.5):.4f}  mean = SD: {T.mean():.4f}")
print(f"P(T>8|T>5): {T.sf(8) / T.sf(5):.4f}  P(T>3): {T.sf(3):.4f}")
# Simulation check: seed fixed because randomness is used
rng = np.random.default_rng(6404); B = 200000
w = rng.uniform(0, 6, B); t = rng.exponential(scale=1/0.30, size=B)
print(f"sim P(1<W<2.5): {np.mean((w > 1) & (w < 2.5)):.4f}"
      f"  sim mean W: {w.mean():.4f}")
print(f"sim P(T>6): {np.mean(t > 6):.4f}  sim mean T: {t.mean():.4f}"
      f"  sim median T: {np.median(t):.4f}")
p = np.exp(-0.30 * 6)
print(f"Monte Carlo SE for tail: {np.sqrt(p * (1 - p) / B):.5f}")
