# Design audit: allocation, weights, alpha, randomisation (numpy, pandas)
import numpy as np, pandas as pd

s = pd.read_csv("data/strata_frame_synthetic.csv")
p = pd.read_csv("data/pilot_items_synthetic.csv")
print("strata rows:", len(s), "pilot rows:", len(p),
      "missing cells:", int(s.isna().sum().sum() + p.isna().sum().sum()))
s["allocation"] = (240 * s.population_Nh / s.population_Nh.sum()).round().astype(int)
s["rate"] = s.respondents / s.sampled_nh
s["weight"] = s.sampled_nh / s.respondents
print(s[["faculty", "allocation", "respondents", "rate", "weight"]]
      .round(3).to_string(index=False))
print("response:", s.respondents.sum(), "of", s.sampled_nh.sum(),
      "=", round(100 * s.respondents.sum() / s.sampled_nh.sum(), 1), "%")
X = p[["q1", "q2", "q3", "q4", "q5"]].to_numpy(float); k = 5
alpha = k / (k - 1) * (1 - X.var(0, ddof=1).sum() / X.sum(1).var(ddof=1))
C = np.corrcoef(X, rowvar=False); rbar = (C.sum() - k) / (k * (k - 1))
print("item means:", np.round(X.mean(0), 2))
print(f"alpha raw {alpha:.3f}; mean r {rbar:.3f}; "
      f"alpha standardised {k*rbar/(1+(k-1)*rbar):.3f}")
rng = np.random.default_rng(20261210); seq = []
for n in s.sampled_nh:
    for _ in range(n // 4):
        seq.extend(rng.permutation(["A", "A", "B", "B"]).tolist())
blocks_ok = all(seq[i:i+4].count("A") == 2 for i in range(0, 240, 4))
print("assignments A/B:", seq.count("A"), "/", seq.count("B"),
      "; every block 2A/2B:", blocks_ok)
print("first 12 assignments (reveal only after enrolment):", "".join(seq[:12]))
import sys; print("Python", sys.version.split()[0])
