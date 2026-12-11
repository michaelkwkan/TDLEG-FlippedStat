# Partialling out (FWL): AI-generated code, checked by running.
import sys, pandas, statsmodels
import statsmodels.formula.api as smf
print("Python", sys.version.split()[0], "pandas", pandas.__version__,
      "statsmodels", statsmodels.__version__)
d = pandas.read_csv("data/revision_seed111_synthetic.csv")
cc = d.dropna().copy()
print("rows in file:", len(d), "complete rows:", len(cc))
cc["rh"] = smf.ols("hours ~ prior", data=cc).fit().resid
cc["rs"] = smf.ols("score ~ prior", data=cc).fit().resid
print("resid SD hours/score (ddof=1):", round(cc.rh.std(), 4),
      round(cc.rs.std(), 4), "resid corr:", round(cc.rh.corr(cc.rs), 4))
print("residual-on-residual slope:",
      round(smf.ols("rs ~ rh", data=cc).fit().params["rh"], 4))
adj = smf.ols("score ~ hours + prior", data=cc).fit()
print("adjusted hours coefficient:", round(adj.params["hours"], 4))
new = pandas.DataFrame({"hours": [4, 5], "prior": [60, 60]})
print("fitted at prior 60, hours 4 and 5:",
      adj.predict(new).round(4).tolist())
