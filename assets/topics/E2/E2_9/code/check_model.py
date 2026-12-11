# AI-generated code, checked by running:
# Python 3.12.3, pandas 2.1.4, statsmodels 0.15.0.
# Run from the topic folder: python3 code/check_model.py
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

d = pd.read_csv("data/pass_synthetic.csv")
print("rows read:", len(d), " columns:", len(d.columns))
print("missing per column:")
print(d.isna().sum().to_string())
print("passes (events):", int(d["pass"].sum()),
      "of", len(d))

X = sm.add_constant(d[["hours", "tutorial"]].astype(float))
fit = sm.Logit(d["pass"], X).fit(disp=0)
tab = pd.DataFrame({"coef": fit.params, "se": fit.bse,
                    "z": fit.tvalues, "Wald p": fit.pvalues})
print(tab.round(4).to_string())
print(f"ungrouped deviance {-2*fit.llf:.2f} on "
      f"{int(fit.df_resid)} df: NOT a")
print(" chi-square goodness-of-fit test (rows are 0/1)")
print(f"null deviance {-2*fit.llnull:.2f} on 239 df; "
      f"AIC {fit.aic:.2f}")
red = sm.Logit(d["pass"],
               sm.add_constant(d[["hours"]])).fit(disp=0)
lr = 2 * (fit.llf - red.llf)
print(f"drop tutorial: LR {lr:.2f} on 1 df, "
      f"p = {stats.chi2.sf(lr, 1):.4f}")
print(f"AIC with tutorial {fit.aic:.2f}, "
      f"without {red.aic:.2f}")

# Grouped: hours band x tutorial, x = mean hours.
d["band"] = pd.cut(d["hours"], [-np.inf, 4, 7, 10, np.inf],
                   right=False)
g = (d.groupby(["band", "tutorial"], observed=True)
       .agg(n=("pass", "size"), k=("pass", "sum"),
            mh=("hours", "mean")).reset_index())
g = g.sort_values(["band", "tutorial"]).reset_index(drop=True)
Xg = sm.add_constant(pd.DataFrame(
    {"mh": g["mh"], "tut": g["tutorial"].astype(float)}))
gf = sm.GLM(g["k"] / g["n"], Xg,
            family=sm.families.Binomial(),
            var_weights=g["n"]).fit()
print(f"grouped deviance {gf.deviance:.2f} on "
      f"{int(gf.df_resid)} df, "
      f"p = {stats.chi2.sf(gf.deviance, 5):.3f}")
print(f"grouped Pearson X2 {gf.pearson_chi2:.2f}, "
      f"p = {stats.chi2.sf(gf.pearson_chi2, 5):.3f}")
pr = np.asarray(gf.resid_pearson)
dr = np.asarray(gf.resid_deviance)
print("Pearson residuals:",
      " ".join(f"{v:+.2f}" for v in pr))
print("deviance residuals:",
      " ".join(f"{v:+.2f}" for v in dr))
print("statsmodels names: resid_pearson, resid_deviance")
print(f" (Logit: resid_dev); sums of squares: "
      f"deviance {np.sum(dr**2):.2f}, "
      f"Pearson {np.sum(pr**2):.2f}")

# Calibration quintiles by rank of fitted probability.
mu = np.asarray(fit.predict(X))
order = np.argsort(mu)
y = d["pass"].values
for i, q in enumerate(np.array_split(order, 5), 1):
    print(f"quintile {i}: mean predicted {mu[q].mean():.3f},"
          f" observed {int(y[q].sum())}/48 = "
          f"{y[q].mean():.3f}")
Xq = sm.add_constant(pd.DataFrame(
    {"hours": d["hours"], "hours2": d["hours"] ** 2,
     "tutorial": d["tutorial"].astype(float)}))
quad = sm.Logit(d["pass"], Xq).fit(disp=0)
lrq = 2 * (quad.llf - fit.llf)
print(f"add hours^2: LR {lrq:.2f} on 1 df, "
      f"p = {stats.chi2.sf(lrq, 1):.3f}")
print(f"fitted probabilities {mu.min():.3f} to "
      f"{mu.max():.3f}")

# Follow-up checks: deciles; drop the 10+ tutorial group.
dec = np.array_split(order, 10)
print(f"decile 6: predicted {mu[dec[5]].mean():.3f} "
      f"observed {y[dec[5]].mean():.3f}; "
      f"decile 9: {mu[dec[8]].mean():.3f} vs "
      f"{y[dec[8]].mean():.3f} (24 rows)")
keep = ~((d["hours"] >= 10) & (d["tutorial"] == 1))
f2 = sm.Logit(d["pass"][keep], X[keep]).fit(disp=0)
print(f"drop 10+ tutorial group (n = {int(keep.sum())}):")
tab2 = pd.DataFrame({"coef": f2.params, "se": f2.bse,
                     "z": f2.tvalues,
                     "Wald p": f2.pvalues})
print(tab2.round(4).to_string())
# Default demo: statsmodels refuses NaN instead of dropping.
d2 = d.copy()
d2.loc[0, "hours"] = np.nan
try:
    sm.Logit(d2["pass"],
             sm.add_constant(d2[["hours", "tutorial"]]
                             .astype(float))).fit(disp=0)
    print("one NaN hour: fitted anyway")
except Exception as e:
    print("one NaN hour: error -", type(e).__name__)
