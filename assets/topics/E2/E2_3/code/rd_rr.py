import sys, math, pandas, scipy
from scipy import stats
print("Python", sys.version.split()[0], "pandas", pandas.__version__,
      "scipy", scipy.__version__)
d = pandas.read_csv("data/reminder_trial_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()),
      "total n:", int((d.missed + d.attended).sum()))
a, b, c, e = 30, 170, 50, 150
p1, p0 = a/(a+b), c/(c+e); rd, rr = p1-p0, p1/p0
se_rd = math.sqrt(p1*(1-p1)/200 + p0*(1-p0)/200)   # unpooled
print(f"risks {p1:.3f} vs {p0:.3f}  RD {rd:.3f}  RR {rr:.3f}")
print(f"RD 95% CI (unpooled Wald): {rd-1.96*se_rd:.3f} to {rd+1.96*se_rd:.3f}")
se_lrr = math.sqrt(1/a - 1/200 + 1/c - 1/200)
print(f"RR 95% CI (Wald, log scale): {math.exp(math.log(rr)-1.96*se_lrr):.3f}"
      f" to {math.exp(math.log(rr)+1.96*se_lrr):.3f}")
for corr in (False, True):   # scipy default correction=True (Yates)
    x2, pv, *_ = stats.chi2_contingency([[a, b], [c, e]], correction=corr)
    print(f"chi2 Yates {'ON' if corr else 'OFF'}: X2={x2:.3f} p={pv:.4f}")
