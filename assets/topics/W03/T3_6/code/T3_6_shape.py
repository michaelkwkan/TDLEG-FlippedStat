# AI-generated code, checked by running. Topic 3.6 shape.
# Run from topic folder: python3 code/T3_6_shape.py
import platform
import numpy as np, pandas as pd, scipy
from scipy.stats import skew, kurtosis
print("Python", platform.python_version(), "| numpy",
      np.__version__, "| pandas", pd.__version__,
      "| scipy", scipy.__version__)
d = pd.read_csv("data/rainfall_synthetic.csv")  # synthetic
print("rows in file:", len(d))
x = d.loc[d["rainfall_mm"] != -99, "rainfall_mm"]  # missing
print("missing rainfall_mm:",
      int((d["rainfall_mm"] == -99).sum()))
print("valid n:", len(x))
# pandas .std() divides by n-1; numpy std by n (ddof=0).
print(f"mean {x.mean():.4f}  median {x.median():.4f}  "
      f"sample sd (n-1) {x.std():.4f}  "
      f"numpy sd (n) {np.std(x):.4f}")
z = (x - x.mean()) / x.std()   # z uses sample sd s
print("z-scores:", " ".join(f"{v:.3f}" for v in z))
print(f"mean(z) {z.mean():.4f}  sd(z) {z.std():.4f}  "
      f"max z {z.max():.4f}")
m2 = ((x - x.mean())**2).mean()  # moments: divisor n
m3 = ((x - x.mean())**3).mean()
m4 = ((x - x.mean())**4).mean()
print(f"m2 {m2:.4f}  m3 {m3:.4f}  m4 {m4:.4f}")
# scipy bias=True: moment g1 / excess g2; bias=False:
# adjusted G1 / G2, as pandas .skew()/.kurtosis() report.
print(f"moment g1 {skew(x, bias=True):.4f}  adjusted G1 "
      f"{skew(x, bias=False):.4f}  pandas {x.skew():.4f}")
print(f"b2 {kurtosis(x, fisher=False, bias=True):.4f}  "
      f"excess g2 {kurtosis(x, bias=True):.4f}  "
      f"adjusted G2 {kurtosis(x, bias=False):.4f}  "
      f"pandas {x.kurtosis():.4f}")
print("check mean - median:", x.mean() - x.median(),
      "(positive: right skew)")
