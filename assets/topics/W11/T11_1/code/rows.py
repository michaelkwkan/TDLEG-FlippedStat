# Which rows? AI-generated code, checked by running.
import sys, pandas, statsmodels
import statsmodels.formula.api as smf
print("Python", sys.version.split()[0], "pandas", pandas.__version__,
      "statsmodels", statsmodels.__version__)
d = pandas.read_csv("data/revision_seed111_synthetic.csv")
print("rows in file:", len(d), "missing hours/prior/score:",
      int(d.hours.isna().sum()), int(d.prior.isna().sum()),
      int(d.score.isna().sum()))
print("missing both hours and prior:",
      int((d.hours.isna() & d.prior.isna()).sum()))
# TRAP: statsmodels formula default missing="drop" also drops PER MODEL.
crude_full = smf.ols("score ~ hours", data=d).fit()
adj_full = smf.ols("score ~ hours + prior", data=d).fit()
print("default drops: crude n =", int(crude_full.nobs), "slope =",
      round(crude_full.params["hours"], 4), "| adjusted n =",
      int(adj_full.nobs), "slope =", round(adj_full.params["hours"], 4))
cc = d.dropna()  # fix the rows first, then compare like with like
print("same complete rows: n =", len(cc), "crude slope =",
      round(smf.ols("score ~ hours", data=cc).fit().params["hours"], 4),
      "adjusted slope =",
      round(smf.ols("score ~ hours + prior", data=cc).fit()
            .params["hours"], 4))
