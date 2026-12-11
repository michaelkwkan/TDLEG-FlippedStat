# AI-generated code, checked by running. No randomness: no seed needed.
import pandas as pd
from scipy import stats
d = pd.read_csv("data/recovery_counts_synthetic.csv")
print("rows:", len(d), "patients:", d.n.sum(),
      "missing cells:", int(d.isna().sum().sum()))
d["rate"] = d.recovered / d.n
print(d.to_string(index=False))
def get(age, trt):
    return d[(d.age_group == age) & (d.treatment == trt)].iloc[0]
def diff_se(a, b):  # Wald, unpooled SE
    se = (a.rate*(1-a.rate)/a.n + b.rate*(1-b.rate)/b.n) ** 0.5
    return a.rate - b.rate, se
for age in ["young", "old"]:
    diff, se = diff_se(get(age, "new"), get(age, "standard"))
    print(age, "diff", round(diff, 4), "Wald SE", round(se, 4))
crude = d.groupby("treatment")[["recovered", "n"]].sum()
crude["rate"] = crude.recovered / crude.n
print(crude)
w = {"young": 0.5, "old": 0.5}  # combined-population standard
adj = {t: sum(w[a] * get(a, t).rate for a in w) for t in ["new", "standard"]}
var = sum(w[a]**2 * (get(a,"new").rate*(1-get(a,"new").rate)/get(a,"new").n
        + get(a,"standard").rate*(1-get(a,"standard").rate)/get(a,"standard").n)
        for a in w)
se, diff = var**0.5, adj["new"] - adj["standard"]
z = diff / se
print("standardised new", adj["new"], "standard", adj["standard"], "diff", diff)
print("Wald SE", round(se, 4), "z", round(z, 3),
      "p", round(2*stats.norm.sf(abs(z)), 4),
      "95% Wald CI", [round(diff + s*1.96*se, 4) for s in (-1, 1)])
# Cochran-Mantel-Haenszel by hand (no continuity correction)
num = den = 0.0
for age in ["young", "old"]:
    a, b = get(age, "new"), get(age, "standard"); n = a.n + b.n
    e = a.n * (a.recovered + b.recovered) / n
    v = a.n*b.n*(a.recovered+b.recovered)*(n-a.recovered-b.recovered)/(n*n*(n-1))
    num += a.recovered - e; den += v
cmh = num**2 / den
print("CMH (no correction) chi2", round(cmh, 4),
      "p", round(stats.chi2.sf(cmh, 1), 4))
