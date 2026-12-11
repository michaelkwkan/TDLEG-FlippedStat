import sys, math, pandas, scipy
from scipy import stats
print("Python", sys.version.split()[0], "pandas", pandas.__version__,
      "scipy", scipy.__version__)
d = pandas.read_csv("data/reminder_trial_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()),
      "total n:", int((d.missed + d.attended).sum()))
a, b, c, e = 30, 170, 50, 150
print(f"odds {a/b:.3f} vs {c/e:.3f}")
res = stats.fisher_exact([[a, b], [c, e]])  # sample OR, exact p
se_lor = math.sqrt(1/a + 1/b + 1/c + 1/e)
lo = math.exp(math.log(res.statistic) - 1.96 * se_lor)
hi = math.exp(math.log(res.statistic) + 1.96 * se_lor)
print(f"sample OR {res.statistic:.3f}  Fisher exact p={res.pvalue:.4f}")
print(f"OR 95% CI (Wald, log scale): {lo:.3f} to {hi:.3f}")
print("scipy gives no exact conditional CI; R fisher.test does.")
