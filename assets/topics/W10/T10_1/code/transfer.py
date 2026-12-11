# Method transfer: AI-generated code, checked by running.
import platform
import numpy as np, pandas as pd, scipy
print("Python", platform.python_version(), "| numpy",
      np.__version__, "| pandas", pd.__version__,
      "| scipy", scipy.__version__)
d = pd.read_csv("data/delivery_transfer_synthetic.csv")
print("rows:", len(d), "missing cells:",
      int(d.isna().sum().sum()))
x, y = d["distance_km"], d["minutes"]
print("distance_km range:", x.min(), x.max(), "mean:", x.mean())
print(f"minutes range: {y.min()} {y.max()} "
      f"mean: {y.mean():.4f}")
b, a = np.polyfit(x, y, 1)  # slope first, intercept second
print(f"a = {a:.4f} minutes, b = {b:.4f} min per km")
print(f"fitted at mean x = 7.5: {a + b * x.mean():.4f} minutes")
r = y - (a + b * x)
print("residual signs in x order:",
      "".join("+" if v > 0 else "-" for v in r))
print(f"residual SD (n-2) = "
      f"{np.sqrt((r**2).sum() / (len(d) - 2)):.4f} minutes")
print(f"numpy std ddof=1 (wrong denominator) = "
      f"{np.std(r, ddof=1):.4f} minutes")
