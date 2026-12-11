# E2.5.2 matched pairs: workshop before/after (synthetic)
import math, platform
import pandas as pd
from scipy.stats import binomtest, chi2_contingency
from statsmodels.stats.contingency_tables import mcnemar
d = pd.read_csv("data/workshop_synthetic.csv")
print(f"rows: {len(d)} missing: {d.isna().sum().sum()}")
tab = [[21, 18], [6, 55]]  # rows before 0/1, cols after 0/1
assert pd.crosstab(d.before_pass, d.after_pass).values.tolist() == tab
print(f"pass rate before={d.before_pass.mean():.2f} "
      f"after={d.after_pass.mean():.2f}")
b, c = tab[0][1], tab[1][0]  # improved 18, worsened 6
print(f"discordant pairs: improved={b} worsened={c}")
exact = mcnemar(tab)  # statsmodels default: exact=True
plain = mcnemar(tab, exact=False, correction=False)
yates = mcnemar(tab, exact=False, correction=True)
print(f"McNemar exact (statsmodels default): p={exact.pvalue:.6f}")
print(f"McNemar asymptotic no Yates: X2={plain.statistic:.4f} "
      f"p={plain.pvalue:.6f}")
print(f"McNemar Yates: X2={yates.statistic:.4f} p={yates.pvalue:.6f}")
bt = binomtest(b, b + c, 0.5)  # same exact test via scipy
ci = bt.proportion_ci()  # Clopper-Pearson, then transform
print(f"scipy binomtest exact: p={bt.pvalue:.6f}")
print(f"matched OR={b/c:.4f} exact CI "
      f"({ci.low/(1-ci.low):.4f}, {ci.high/(1-ci.high):.4f})")
se = math.sqrt(1/b + 1/c)
print(f"matched OR Wald log CI ({(b/c)*math.exp(-1.96*se):.4f}, "
      f"{(b/c)*math.exp(1.96*se):.4f})")
wrong = chi2_contingency([[61, 39], [73, 27]], correction=False)
print(f"wrong unpaired Pearson: X2={wrong.statistic:.4f} "
      f"p={wrong.pvalue:.6f}")
print("Python", platform.python_version())
