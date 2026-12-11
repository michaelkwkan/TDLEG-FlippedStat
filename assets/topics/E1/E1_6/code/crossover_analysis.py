# Crossover trial: paired analysis (pandas, scipy)
import pandas as pd
from scipy import stats

d = pd.read_csv("data/crossover_synthetic.csv")
print("rows:", len(d), "missing cells:",
      int(d.isna().sum().sum()))
print(d.sequence.value_counts().to_dict())
d["diff"] = d.score_b - d.score_a
print(f"diff mean {d['diff'].mean():.2f} "
      f"sd {d['diff'].std(ddof=1):.2f} "
      f"se {d['diff'].std(ddof=1) / len(d) ** 0.5:.2f}")
print(f"corr(A, B) {d.score_a.corr(d.score_b):.3f}")
print(d.groupby("sequence")["diff"].mean().round(2).to_dict())
# Paired t: ttest_rel is the paired function
paired = stats.ttest_rel(d.score_b, d.score_a)
ci = paired.confidence_interval()
print(f"Paired t = {paired.statistic:.2f}, "
      f"df = {paired.df:.0f}, p = {paired.pvalue:.2g}")
print(f"Paired 95% CI ({ci.low:.2f}, {ci.high:.2f}) marks")
# Fingerprint: pairing dropped (Welch needs equal_var=False)
un = stats.ttest_ind(d.score_b, d.score_a, equal_var=False)
print(f"Unpaired Welch t = {un.statistic:.2f}, "
      f"df = {un.df:.2f}, p = {un.pvalue:.3f}")
# Carry-over screen: two-period totals by sequence (Welch)
d["total"] = d.score_a + d.score_b
print(d.groupby("sequence")["total"].mean().round(2).to_dict())
tot = stats.ttest_ind(d.loc[d.sequence == "AB", "total"],
                      d.loc[d.sequence == "BA", "total"],
                      equal_var=False)
print(f"Totals Welch t = {tot.statistic:.2f}, "
      f"df = {tot.df:.2f}, p = {tot.pvalue:.3f}")
import sys; print("Python", sys.version.split()[0])
