# AI-generated code, checked by running:
# Python 3.12.3, pandas 2.1.4, statsmodels 0.15.0.
# Run from the topic folder: python3 code/transfer_check.py
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

d = pd.read_csv("data/transfer_mooc_synthetic.csv")
print("rows read:", len(d), " columns:", len(d.columns))
print("missing per column:")
print(d.isna().sum().to_string())
print("completed (events):", int(d["completed"].sum()),
      "of", len(d))

X = sm.add_constant(d[["videos", "mentor"]].astype(float))
fit = sm.Logit(d["completed"], X).fit(disp=0)
tab = pd.DataFrame({"coef": fit.params, "se": fit.bse,
                    "z": fit.tvalues, "Wald p": fit.pvalues})
print(tab.round(4).to_string())
print(f"ungrouped deviance {-2*fit.llf:.2f} on "
      f"{int(fit.df_resid)} df: NOT a")
print(" chi-square goodness-of-fit test (rows are 0/1)")
mu = np.asarray(fit.predict(X))
print(f"fitted probabilities {mu.min():.3f} to "
      f"{mu.max():.3f}")

d["band"] = pd.cut(d["videos"], [-np.inf, 12, 22, np.inf],
                   right=False)
g = (d.groupby(["band", "mentor"], observed=True)
       .agg(n=("completed", "size"),
            k=("completed", "sum"),
            mv=("videos", "mean")).reset_index())
g = g.sort_values(["band", "mentor"]).reset_index(drop=True)
Xg = sm.add_constant(pd.DataFrame(
    {"mv": g["mv"], "mentor": g["mentor"].astype(float)}))
gf = sm.GLM(g["k"] / g["n"], Xg,
            family=sm.families.Binomial(),
            var_weights=g["n"]).fit()
print(f"grouped deviance {gf.deviance:.2f} on "
      f"{int(gf.df_resid)} df, "
      f"p = {stats.chi2.sf(gf.deviance, 3):.3f}")
print(f"grouped Pearson X2 {gf.pearson_chi2:.2f}, "
      f"p = {stats.chi2.sf(gf.pearson_chi2, 3):.3f}")
pr = np.asarray(gf.resid_pearson)
print("Pearson residuals:",
      " ".join(f"{v:+.2f}" for v in pr))

order = np.argsort(mu)
y = d["completed"].values
for i, q in enumerate(np.array_split(order, 5), 1):
    print(f"quintile {i}: mean predicted {mu[q].mean():.3f},"
          f" observed {int(y[q].sum())}/32 = "
          f"{y[q].mean():.3f}")
Xq = sm.add_constant(pd.DataFrame(
    {"videos": d["videos"], "videos2": d["videos"] ** 2,
     "mentor": d["mentor"].astype(float)}))
quad = sm.Logit(d["completed"], Xq).fit(disp=0)
lrq = 2 * (quad.llf - fit.llf)
print(f"add videos^2: LR {lrq:.2f} on 1 df, "
      f"p = {stats.chi2.sf(lrq, 1):.3f}")
