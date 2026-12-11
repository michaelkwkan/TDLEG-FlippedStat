# Citation-check log audit (synthetic data). pandas + scipy; no randomness.
import math
import pandas as pd
from scipy.stats import binomtest, norm

d = pd.read_csv("data/citation_check_log_synthetic.csv")  # blank -> NaN
print("rows:", len(d), " cols:", len(d.columns))
print("missing per column:")
print(d.isna().sum().to_string())
def verdict(r):
    if r["exists"] == "no":
        return "not_found"
    return ("exists_supports" if r["supports_claim"] == "yes"
            else "exists_no_support")
d["verdict"] = d.apply(verdict, axis=1)
order = ["exists_supports", "exists_no_support", "not_found"]
types = ["journal", "guideline", "dataset", "webpage"]
print("verdict counts (value_counts sorts by count by default):")
print(d["verdict"].value_counts().reindex(order).to_string())
print("verdict by source type:")
tab = pd.crosstab(d["source_type"], d["verdict"]).reindex(
    index=types, columns=order, fill_value=0)
print(tab.to_string())
n = len(d); usable = int((d["verdict"] == "exists_supports").sum())
existing = int((d["exists"] == "yes").sum())
print(f"usable: {usable}/{n} = {100*usable/n:.1f}%")
print(f"support among existing: {usable}/{existing} "
      f"= {100*usable/existing:.1f}%")
p, z = usable/n, norm.ppf(0.975)
wald = (p - z*math.sqrt(p*(1-p)/n), p + z*math.sqrt(p*(1-p)/n))
den = 1 + z*z/n; centre = (p + z*z/(2*n))/den
half = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/den
wilson = (centre-half, centre+half)  # no statsmodels: formula by hand
exact_ci = binomtest(usable, n).proportion_ci(0.95, method="exact")
print(f"Wald 95% CI:          {wald[0]:.3f} to {wald[1]:.3f}")
print(f"Wilson 95% CI:        {wilson[0]:.3f} to {wilson[1]:.3f}")
print(f"Exact (CP) 95% CI:    {exact_ci.low:.3f} to {exact_ci.high:.3f}")
for pin in ["yes", "no"]:
    sub = d[d["pinpoint_recorded"] == pin]
    u = int((sub["verdict"] == "exists_supports").sum())
    print(f"pinpoint {pin}: usable {u}/{len(sub)} = {100*u/len(sub):.1f}%")
