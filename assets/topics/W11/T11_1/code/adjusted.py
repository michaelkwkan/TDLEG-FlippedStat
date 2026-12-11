# Crude vs adjusted: AI-generated code, checked by running.
import sys, pandas, statsmodels
import statsmodels.formula.api as smf
print("Python", sys.version.split()[0], "pandas", pandas.__version__,
      "statsmodels", statsmodels.__version__)
d = pandas.read_csv("data/revision_seed111_synthetic.csv")
print("rows in file:", len(d), "missing hours/prior/score:",
      int(d.hours.isna().sum()), int(d.prior.isna().sum()),
      int(d.score.isna().sum()))
cc = d.dropna()  # same complete rows for BOTH models
print("complete rows analysed:", len(cc))
for nm, formula in [("crude", "score ~ hours"),
                    ("adjusted", "score ~ hours + prior")]:
    f = smf.ols(formula, data=cc).fit()  # formula API adds intercept
    print(nm, "n =", int(f.nobs), "R-squared =", round(f.rsquared, 4))
    print(pandas.DataFrame({"coef": f.params, "SE": f.bse}).round(4))
adj = smf.ols("score ~ hours + prior", data=cc).fit()
print("adjusted hours 95% CI:", adj.conf_int().loc["hours"].round(4).tolist())
