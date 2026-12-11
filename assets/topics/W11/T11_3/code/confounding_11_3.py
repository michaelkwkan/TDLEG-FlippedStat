# AI-generated code, checked by running (Python 3.12.3)
# Synthetic teaching data only. No randomness, so no seed is needed.
import platform
import numpy as np, pandas as pd
print(f"Python {platform.python_version()} | numpy {np.__version__} "
      f"| pandas {pd.__version__}")
def ols(X, y):  # no formula interface: intercept column added by hand
    b, *_ = np.linalg.lstsq(X, y, rcond=None); return b
d = pd.read_csv("data/effort_prior_synthetic.csv")
print(f"effort file rows: {len(d)} missing: {int(d.isna().sum().sum())}")
one = np.ones(len(d))
short = ols(np.c_[one, d.effort], d.score)
long = ols(np.c_[one, d.effort, d.prior], d.score)
delta = ols(np.c_[one, d.effort], d.prior)
print(f"short effort slope: {short[1]:.4f}")
print(f"long effort slope: {long[1]:.4f} prior slope: {long[2]:.4f}")
print(f"delta (prior on effort): {delta[1]:.4f}")
rhs = long[1] + long[2] * delta[1]
print(f"identity: short {short[1]:.4f} vs long+prior*delta {rhs:.4f} "
      f"diff {short[1]-rhs:.2e}")
quad = ols(np.c_[one, d.effort, d.prior, d.prior**2], d.score)
print(f"added prior-squared coef: {quad[3]:.4f} (form check)")
h = pd.read_csv("data/hospital_recovery_synthetic.csv")
print(f"hospital rows: {len(h)} missing: {int(h.isna().sum().sum())}")
print(h.groupby(["treatment", "severity"]).recovered
      .agg(["sum", "count", "mean"]))
pool = h.groupby("treatment").recovered.mean()
print(f"pooled A {pool['A']:.4f} B {pool['B']:.4f} "
      f"diff B-A {pool['B']-pool['A']:.4f}")
r = h.groupby(["treatment", "severity"]).recovered.mean()
print(f"standardised 50/50 A {r['A'].mean():.4f} B {r['B'].mean():.4f}")
w = np.array([250, 200]) / 450  # combined mix: mild then severe
print(f"standardised combined mix A {float(r['A'] @ w):.4f} "
      f"B {float(r['B'] @ w):.4f}")
B = (h.treatment == "B").astype(float)   # reference A, chosen by coder
S = (h.severity == "severe").astype(float)  # reference mild
adj = ols(np.c_[np.ones(len(h)), B, S], h.recovered)
print(f"adjusted B-A {adj[1]:.4f} severe coef {adj[2]:.4f} (ref A, mild)")
cells = h.groupby(["treatment", "severity"]).size()
print(f"smallest overlap cell: {cells.min()}")
