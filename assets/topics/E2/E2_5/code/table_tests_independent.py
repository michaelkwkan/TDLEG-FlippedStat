# E2.5.1 independent tables: review session + tasting (synthetic)
import math, platform
import pandas as pd
from scipy.stats import chi2_contingency, fisher_exact
from scipy.stats.contingency import odds_ratio
rev = pd.read_csv("data/review_session_synthetic.csv")
tas = pd.read_csv("data/tasting_synthetic.csv")
print(f"rows review/tasting: {len(rev)} {len(tas)}"
      f" missing: {rev.isna().sum().sum() + tas.isna().sum().sum()}")
tab1 = [[96, 24], [48, 32]]   # attended yes/no x passed 1/0
tab2 = [[7, 1], [2, 6]]       # sample/control x prefer 1/0
assert rev.groupby(["attended", "passed"]).size().tolist() == [32, 48, 24, 96]
plain = chi2_contingency(tab1, correction=False)
yates = chi2_contingency(tab1)  # scipy default: correction=True
print("expected counts:", plain.expected_freq.ravel().round(1).tolist())
print(f"Pearson no Yates: X2={plain.statistic:.4f} "
      f"df={plain.dof} p={plain.pvalue:.6f}")
print(f"Pearson Yates (scipy default): X2={yates.statistic:.4f} "
      f"p={yates.pvalue:.6f}")
for name, tab in [("review", tab1), ("tasting", tab2)]:
    f = fisher_exact(tab)  # statistic = sample odds ratio
    cond = odds_ratio(tab, kind="conditional")
    ci = cond.confidence_interval()
    print(f"Fisher {name}: p={f.pvalue:.6f} sample OR={f.statistic:.4f} "
          f"cond. OR={cond.statistic:.4f} exact CI ({ci.low:.4f}, {ci.high:.4f})")
def or_wald(t):  # sample OR, Wald log-scale 95% CI
    est = t[0][0]*t[1][1] / (t[0][1]*t[1][0])
    se = math.sqrt(sum(1/x for row in t for x in row))
    return est, math.exp(math.log(est)-1.96*se), math.exp(math.log(est)+1.96*se)
print("review sample OR=%.4f Wald CI (%.4f, %.4f)" % or_wald(tab1))
print("tasting sample OR=%.1f Wald CI (%.4f, %.2f)" % or_wald(tab2))
p1, p2 = 96/120, 48/80
se_rd = math.sqrt(p1*(1-p1)/120 + p2*(1-p2)/80)
print(f"risk difference={p1-p2:.4f} unpooled Wald CI "
      f"({p1-p2-1.96*se_rd:.4f}, {p1-p2+1.96*se_rd:.4f})")
print(f"Cramer's V (uncorrected Pearson)={math.sqrt(plain.statistic/200):.4f}")
print("Python", platform.python_version())
