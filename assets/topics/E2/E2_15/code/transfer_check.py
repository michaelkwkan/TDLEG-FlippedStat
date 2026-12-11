# Transfer check, method-transfer exercise (pandas, numpy, statsmodels)
import numpy as np
import pandas as pd
import statsmodels.api as sm

d = pd.read_csv("data/transfer_workshop_synthetic.csv")
print(f"rows: {len(d)}  columns: {d.shape[1]}")
print("missing per column:", d.isna().sum().tolist())
d = d.dropna()
print(f"analysed rows: {len(d)}")
X = sm.add_constant(d[["prior", "attended"]].astype(float))
fit = sm.Logit(d["submitted"].astype(float), X).fit(disp=0)
b, se = fit.params["attended"], fit.bse["attended"]
print(f"attended OR={np.exp(b):.4f} Wald 95% CI="
      f"({np.exp(b - 1.96 * se):.4f}, {np.exp(b + 1.96 * se):.4f})")
grid = pd.DataFrame({"const": 1.0, "prior": 62.0,
                     "attended": [0.0, 1.0]})
p = fit.predict(grid).tolist()
print(f"pred prior62 attended0={p[0]:.4f} attended1={p[1]:.4f}")
print(f"converted RR={p[1] / p[0]:.4f} RD={p[1] - p[0]:+.4f} "
      f"at baseline {p[0]:.4f}")
print(f"prior sd pandas ddof=1={d['prior'].std():.4f} "
      f"sd numpy ddof=0={np.std(d['prior']):.4f} "
      f"median (linear)={np.median(d['prior']):.4f}")
import platform
print("Python version:", platform.python_version())
