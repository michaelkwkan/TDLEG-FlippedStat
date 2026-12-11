import sys, math, pandas, scipy
from scipy import stats
print("Python", sys.version.split()[0], "pandas", pandas.__version__,
      "scipy", scipy.__version__)
d = pandas.read_csv("data/reminder_trial_synthetic.csv")
s = pandas.read_csv("data/stent_trial_counts.csv")
print("reminder rows:", len(d), "missing:", int(d.isna().sum().sum()),
      "n:", int((d.missed + d.attended).sum()))
print("stent rows:", len(s), "missing:", int(s.isna().sum().sum()),
      "n:", int((s.stroke + s.no_stroke).sum()))
rd = 30/200 - 50/200
se = math.sqrt(0.15*0.85/200 + 0.25*0.75/200)
lo, hi = rd - 1.96*se, rd + 1.96*se
print(f"reminder RD {rd:.3f}  NNT {1/abs(rd):.1f} (baseline risk 0.25)")
print(f"NNT 95% CI by inverting Wald RD CI: {1/abs(lo):.1f} to {1/abs(hi):.1f}")
ors = [2*(1-p)/(1-2*p) for p in (0.01, 0.05, 0.10, 0.25, 0.40)]
print("OR at RR=2:", " ".join(f"{x:.2f}" for x in ors))
print(f"rare OR {(2*996)/(998*4):.3f}  common OR {(40*40)/(60*60):.3f}")
res = stats.fisher_exact([[45, 179], [28, 199]])
print(f"stent OR {res.statistic:.2f}  Fisher exact p={res.pvalue:.4f}")
