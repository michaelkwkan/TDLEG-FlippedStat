# AI-generated code, checked by running. Topic 8.3.4 risk difference.
# Run from this topic folder: python3 code/risk_difference.py
import math, platform
import pandas as pd, scipy
from scipy import stats
print("Python", platform.python_version(),
      "| pandas", pd.__version__, "| scipy", scipy.__version__)
# No randomness in this calculation, so no seed is needed.
d = pd.read_csv("data/risk_trial_synthetic.csv")  # synthetic data
print("rows in file:", len(d))                       # n/missing first
print("missing event values:", int(d["event"].isna().sum()))
t = d[d["group"] == "treatment"]; c = d[d["group"] == "control"]
x1, n1, x2, n2 = int(t["event"].sum()), len(t), int(c["event"].sum()), len(c)
print("events/n: treatment =", x1, "/", n1, " control =", x2, "/", n2)
p1, p2 = x1/n1, x2/n2; rd = p1 - p2
print(f"risks: treatment = {p1:.4f}  control = {p2:.4f}  RD = {rd:.4f}")
z = stats.norm.ppf(0.975)
se = math.sqrt(p1*(1-p1)/n1 + p2*(1-p2)/n2)          # unpooled Wald SE
print(f"95% Wald CI (unpooled SE): ({rd-z*se:.4f}, {rd+z*se:.4f})")
def wilson(x, n):
    ph = x/n; den = 1 + z*z/n; cen = (ph + z*z/(2*n))/den
    half = z*math.sqrt(ph*(1-ph)/n + z*z/(4*n*n))/den
    return cen-half, cen+half
l1, u1 = wilson(x1, n1); l2, u2 = wilson(x2, n2)    # Newcombe-Wilson RD interval
lo = rd - math.sqrt((p1-l1)**2 + (u2-p2)**2)
hi = rd + math.sqrt((u1-p1)**2 + (p2-l2)**2)
print(f"95% Newcombe-Wilson CI: ({lo:.4f}, {hi:.4f})")
pp = (x1+x2)/(n1+n2); sep = math.sqrt(pp*(1-pp)*(1/n1 + 1/n2))  # pooled, for test
print(f"pooled z test: z = {rd/sep:.4f}  p = {2*stats.norm.sf(abs(rd/sep)):.4f}")
tab = [[x1, n1-x1], [x2, n2-x2]]
# Defaults compared: chi2_contingency applies Yates correction by default.
print(f"chi-square no Yates: p = {stats.chi2_contingency(tab, correction=False).pvalue:.4f}; "
      f"default Yates: p = {stats.chi2_contingency(tab).pvalue:.4f}")
print(f"Fisher exact test: p = {stats.fisher_exact(tab).pvalue:.4f}")
print(f"risk ratio = {p1/p2:.4f}  NNT = {1/abs(rd):.1f}")
