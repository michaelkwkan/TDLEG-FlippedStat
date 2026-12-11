# Method-transfer answer code, checked by running. No seed needed.
import pandas as pd
from scipy import stats
d = pd.read_csv("data/transfer_tutoring_synthetic.csv")
print("rows:", len(d), "students:", d.n.sum(),
      "missing cells:", int(d.isna().sum().sum()))
d["rate"] = d.passed / d.n
print(d.to_string(index=False))
def get(band, prog):
    return d[(d.prior_band == band) & (d.programme == prog)].iloc[0]
for band in ["high", "low"]:
    a, b = get(band, "tutoring"), get(band, "usual")
    se = (a.rate*(1-a.rate)/a.n + b.rate*(1-b.rate)/b.n) ** 0.5
    print(band, "diff", round(a.rate-b.rate,4), "Wald SE", round(se,4),
          "p", round(2*stats.norm.sf(abs((a.rate-b.rate)/se)),4))
crude = d.groupby("programme")[["passed","n"]].sum()
crude["rate"] = crude.passed / crude.n
print(crude)
adj = {t: .5*get("high",t).rate + .5*get("low",t).rate
       for t in ["tutoring","usual"]}
var = .25*sum(get(b,"tutoring").rate*(1-get(b,"tutoring").rate)/get(b,"tutoring").n
    + get(b,"usual").rate*(1-get(b,"usual").rate)/get(b,"usual").n
    for b in ["high","low"])
se, diff = var**0.5, adj["tutoring"] - adj["usual"]
print("standardised", {k: round(v,4) for k,v in adj.items()},
      "diff", round(diff,4), "Wald SE", round(se,4),
      "p", round(2*stats.norm.sf(abs(diff/se)),4),
      "95% Wald CI", [round(diff+s*1.96*se,4) for s in (-1,1)])
low = [[110,90],[40,60]]
print("low Fisher exact p", round(stats.fisher_exact(low)[1],4),
      "chi2 Yates default p", round(stats.chi2_contingency(low)[1],4))
