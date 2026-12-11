# Explore only: counts first, denominators everywhere.
import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv("data/capstone_exploration_synthetic.csv")
print("rows", len(d), "cols", d.shape[1])
print("missing per column:")
print(d.isna().sum().to_string())
cc = d.notna().all(axis=1)
print("complete cases", int(cc.sum()), "of", len(d))
lo = d.prior < 55
for name, m in [("prior<55", lo), ("prior>=55", ~lo)]:
    miss = int(d.hours[m].isna().sum())
    print(f"hours missing, {name}: {miss} of {int(m.sum())} "
          f"= {100 * miss / m.sum():.1f}%")
for name in ["prior", "hours", "score"]:
    v = d[name].dropna()
    print(f"{name}: n={len(v)} mean={v.mean():.2f} "
          f"median={v.median():.2f} sd={v.std(ddof=1):.2f} "
          f"Q1={v.quantile(0.25):.2f} Q3={v.quantile(0.75):.2f}")
print(f"mean score, complete cases: {d.score[cc].mean():.2f} "
      f"observed scores: {d.score.mean():.2f}")
counts, _ = np.histogram(d.score.dropna(), bins=np.arange(20, 110, 10))
print("score hist counts [20,30)...[90,100):", list(counts))
v = d.score.dropna()
q1, q3 = v.quantile(0.25), v.quantile(0.75)
iqr = q3 - q1
lf, hf = q1 - 1.5 * iqr, q3 + 1.5 * iqr
print(f"score IQR {iqr:.2f} fences {lf:.2f} {hf:.2f} "
      f"flagged {int(((v < lf) | (v > hf)).sum())} of {len(v)}")
c = d[cc]
print(f"r(hours,score) cc: {c.hours.corr(c.score):.3f} "
      f"Spearman: {stats.spearmanr(c.hours, c.score).statistic:.3f}")
print(f"r(prior,score) cc: {c.prior.corr(c.score):.3f} "
      f"r(hours,prior) cc: {c.hours.corr(c.prior):.3f}")
for t in [0, 1]:
    w = c.score[c.tutor == t]
    print(f"tutor {t} n {len(w)} mean {w.mean():.2f} "
          f"sd {w.std(ddof=1):.2f}")
print(f"Q1 score, linear (default): {v.quantile(0.25):.3f} "
      f"inverted_cdf: "
      f"{np.quantile(v, 0.25, method='inverted_cdf'):.3f}")
print(f"score sd ddof=1: {v.std(ddof=1):.3f} "
      f"numpy ddof=0: {np.std(v):.3f}")
