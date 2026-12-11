# AI-generated code, checked by running. Topic 8.8.1 FWER.
# Run from this topic folder: python3 code/fwer_simulation.py
import platform
import numpy as np, pandas as pd
print("Python", platform.python_version(),
      "| pandas", pd.__version__, "| numpy", np.__version__)
d = pd.read_csv("data/fwer_scenarios_synthetic.csv")  # synthetic
print("rows in file:", len(d))                         # counts first
print("missing values:", int(d.isna().sum().sum()))
for _, r in d.iterrows():
    m, a = int(r["n_tests"]), float(r["alpha"])
    print(f"m={m} alpha={a:.2f} exact FWER={1-(1-a)**m:.4f} "
          f"E[FP]={m*a:.2f}")  # independence assumed
print(f"median smallest p, m=20: {1 - 0.5**(1/20):.4f}")
rng = np.random.default_rng(20261210)  # seed stated in prompt
B, m = 20000, 20
p = rng.random((B, m))  # uniform p-values under the global null
est = float((p.min(axis=1) <= 0.05).mean())
print(f"simulated FWER (B={B}, seed 20261210): {est:.4f}")
print(f"Monte Carlo SE: {np.sqrt(est*(1-est)/B):.4f}")
print(f"mean false positives per family: "
      f"{(p <= 0.05).sum(axis=1).mean():.3f}")  # exact: m*alpha = 1
