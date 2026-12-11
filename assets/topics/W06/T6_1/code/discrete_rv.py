# AI-generated code, checked by running. Topic 6.1.
# Run from this topic folder: python3 code/discrete_rv.py
import platform
import numpy as np, pandas as pd
print("Python", platform.python_version())
d = pd.read_csv("data/discrete_distributions_synthetic.csv")
missing = int(((d["value"] == -99) | (d["probability"] == -99)).sum())
print("rows:", len(d), "missing codes:", missing)
for nm, s in d.groupby("distribution", sort=False):
    x, p = s["value"].to_numpy(float), s["probability"].to_numpy(float)
    assert (p >= 0).all() and abs(p.sum() - 1) < 1e-9  # valid pmf check
    mu = float((x * p).sum()); v = float((x * x * p).sum() - mu ** 2)
    print(f"{nm} sum_p= {p.sum():.10g} E= {mu:.10g} "
          f"Var= {v:.10g} SD= {np.sqrt(v):.10g}")
r = d[d["distribution"] == "requests_per_hour"]
print(f"P(requests >= 3) = {r.loc[r.value >= 3, 'probability'].sum():.10g}")
sel = (r["value"] > 1) & (r["value"] <= 3)
print(f"P(1 < requests <= 3) = {r.loc[sel, 'probability'].sum():.10g}")
j = d[d["distribution"] == "journey_extra_minutes"]
print(f"P(extra minutes >= 5) = {j.loc[j.value >= 5, 'probability'].sum():.10g}")
x, p = r["value"].to_numpy(float), r["probability"].to_numpy(float)
mu = float((x * p).sum()); v = float((x * x * p).sum() - mu ** 2)
print(f"profit 50+20X: E = {50 + 20 * mu:.10g} Var = {400 * v:.10g} "
      f"SD = {20 * np.sqrt(v):.10g}")
# No randomness, so no seed is needed.
