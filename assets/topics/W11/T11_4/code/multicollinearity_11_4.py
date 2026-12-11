# Multicollinearity 11.4: same-rows fits and VIFs (synthetic housing)
# No randomness, so no seed is needed. Run from the topic folder.
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import (
    variance_inflation_factor)

d = pd.read_csv("data/housing_synthetic.csv")
print(f"rows read = {len(d)}")
keep = (d[["y", "x1", "x2"]] != -99).all(axis=1)
print(f"missing rows = {(~keep).sum()}  valid n = {keep.sum()}")
d = d[keep]
print(f"corr(x1, x2) = {d['x1'].corr(d['x2']):.3f}")


def show_fit(cols, label):
    X = sm.add_constant(d[cols])      # intercept is not automatic
    res = sm.OLS(d["y"], X).fit()
    print(f"{label} R2 = {res.rsquared:.3f}")
    for name in X.columns:
        print(f"  {name:>5s} coef = {res.params[name]:7.3f} "
              f"SE = {res.bse[name]:.3f}")
    return res


show_fit(["x1"], "y ~ x1")
show_fit(["x2"], "y ~ x2")
fit = show_fit(["x1", "x2"], "y ~ x1 + x2")
X = sm.add_constant(d[["x1", "x2"]])  # const, x1, x2 in that order
# Report VIFs for x1 and x2 only (indices 1 and 2), never the constant.
# Default standardize=True centres each column before the auxiliary fit.
vifs = [variance_inflation_factor(X.values, i) for i in (1, 2)]
aux = [1 - 1 / v for v in vifs]
print(f"auxiliary R2 x1 = {aux[0]:.3f}  x2 = {aux[1]:.3f}")
print(f"VIF x1 = {vifs[0]:.2f}  x2 = {vifs[1]:.2f}  "
      f"sqrt(VIF) = {np.sqrt(vifs[0]):.2f}")
print(f"b1 + b2 = {fit.params['x1'] + fit.params['x2']:.2f}")
