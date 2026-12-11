# AI-generated code, checked by running (Topic 11.2, synthetic data only)
import platform
import numpy as np, pandas as pd, statsmodels
import statsmodels.formula.api as smf
print("Python", platform.python_version(),
      "| statsmodels", statsmodels.__version__,
      "| pandas", pd.__version__, "| numpy", np.__version__)
d = pd.read_csv("data/faculty_synthetic.csv")
print("n =", len(d), "missing =", int(d.isna().sum().sum()))
print(d["faculty"].value_counts().to_dict())
print("get_dummies(drop_first=True) columns:",
      list(pd.get_dummies(d["faculty"], drop_first=True).columns))
m0 = smf.ols("score ~ C(faculty, Treatment(reference='Arts'))", d).fit()
print("dummy-only coef:", np.round(m0.params, 2).tolist(),
      "R2 =", round(m0.rsquared, 3))
m1 = smf.ols("score ~ hours + C(faculty, Treatment(reference='Arts'))",
             d).fit()
print("with-hours coef:", m1.params.round(2).to_dict())
print("with-hours SE:  ", np.round(m1.bse, 2).tolist(),
      "R2 =", round(m1.rsquared, 3))
new = pd.DataFrame({"hours": [6, 6, 6],
                    "faculty": ["Arts", "Science", "Medicine"]})
print("predicted at hours=6:", np.round(m1.predict(new), 1).tolist())
med = "C(faculty, Treatment(reference='Arts'))[T.Medicine]"
sci = "C(faculty, Treatment(reference='Arts'))[T.Science]"
est = m1.params[med] - m1.params[sci]  # unprinted contrast, with its SE
cov = m1.cov_params()
se = np.sqrt(cov.loc[med, med] + cov.loc[sci, sci] - 2 * cov.loc[med, sci])
print("Medicine - Science =", round(est, 2), "SE =", round(se, 2))
print("residual SD by faculty:",
      d.assign(r=m1.resid).groupby("faculty")["r"].std().round(2).to_dict())
# Follow-up 1: refit with Medicine as reference; fitted values must not move
m2 = smf.ols("score ~ hours + C(faculty, Treatment(reference='Medicine'))",
             d).fit()
print("Medicine-ref coef:", np.round(m2.params, 2).tolist(),
      "max fitted diff =", round(float(np.max(np.abs(
          m2.fittedvalues - m1.fittedvalues))), 10))  # ~1e-14 noise
t = pd.read_csv("data/tutoring_synthetic.csv")
print("tutoring n =", len(t), "missing =", int(t.isna().sum().sum()),
      "tutored =", int(t["tutored"].sum()))
mi = smf.ols("score ~ hours * tutored", t).fit()       # interaction model
print("interaction coef:", np.round(mi.params, 2).tolist(),
      "R2 =", round(mi.rsquared, 3))
print("slopes untutored/tutored:", round(mi.params.iloc[1], 2),
      round(mi.params.iloc[1] + mi.params.iloc[3], 2))
for xv in (2, 6, 8):
    print("gap at hours =", xv, ":",
          round(mi.params.iloc[2] + mi.params.iloc[3] * xv, 2))
# Follow-up 2: centre hours at 6 so the tutored coef is the gap at 6 hours
t["hours_c"] = t["hours"] - 6
mc = smf.ols("score ~ hours_c * tutored", t).fit()
print("centred coef:", np.round(mc.params, 2).tolist())
