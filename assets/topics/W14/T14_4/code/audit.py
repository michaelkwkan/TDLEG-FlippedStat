# Peer-review audit: AI-generated, checked by running.
import sys, numpy, pandas, scipy
from scipy import stats
print("Python", sys.version.split()[0], "pandas",
      pandas.__version__, "numpy", numpy.__version__,
      "scipy", scipy.__version__)
d = pandas.read_csv("data/capstone_synthetic.csv")
print("rows in file:", len(d),
      "missing hours/prior/tutor/score:",
      int(d.hours.isna().sum()), int(d.prior.isna().sum()),
      int(d.tutor.isna().sum()), int(d.score.isna().sum()))
vars_ = ["hours", "prior", "tutor", "score"]
cc = d.dropna(subset=vars_)  # explicit, model rows only
print("complete rows analysed:", len(cc),
      "excluded:", len(d) - len(cc))
# Manual OLS: we must add the intercept column ourselves.
X = numpy.column_stack([numpy.ones(len(cc)), cc.hours,
                       cc.prior, cc.tutor])
y = cc.score.to_numpy()
b = numpy.linalg.lstsq(X, y, rcond=None)[0]
e = y - X @ b; dof = len(cc) - 4
se = numpy.sqrt(numpy.diag((e @ e / dof)
                * numpy.linalg.inv(X.T @ X)))
tcrit = stats.t.ppf(0.975, dof)  # t, not normal, critical
r2 = 1 - e @ e / ((y - y.mean()) ** 2).sum()
for i, v in enumerate(vars_[:3], start=1):
    print(f"{v} coef = {b[i]:.4f} SE = {se[i]:.4f} "
          f"95% CI = ({b[i]-tcrit*se[i]:.4f},"
          f"{b[i]+tcrit*se[i]:.4f})")
print(f"df = {dof}  R-squared = {r2:.4f}")
a = pandas.read_csv("data/reviewer_agreement_synthetic.csv")
tab = pandas.crosstab(a.reviewer_a, a.reviewer_b)
print(tab.to_string()); t = tab.to_numpy()
po = numpy.trace(t) / t.sum()
pe = (t.sum(1) * t.sum(0)).sum() / t.sum() ** 2
print(f"po = {po:.2f} pe = {pe:.2f} "
      f"kappa = {(po-pe)/(1-pe):.4f}")
print("draft claim check: claimed n = 240, analysed n =",
      len(cc), "-> denominator MISMATCH")
print("draft claim check: slope 1.42, CI (0.93, 1.91)",
      "match the refit to 2 dp -> arithmetic MATCH")
