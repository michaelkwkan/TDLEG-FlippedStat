# AI-generated code, checked by running (Python 3.12.3,
# pandas 2.1.4, numpy 1.26.4, scipy 1.11.4).
# Run from the topic folder. No randomness, so no seed is needed.
import itertools

import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv("data/classrooms_synthetic.csv")
g = pd.read_csv("data/gain_summary_synthetic.csv")
print("rows classrooms", len(d), "missing", int(d.isna().sum().sum()))
print("rows gain summary", len(g), "missing", int(g.isna().sum().sum()))
prog = d.loc[d.arm == "programme", "class_mean"].to_numpy(dtype=float)
ctrl = d.loc[d.arm == "control", "class_mean"].to_numpy(dtype=float)
print(f"programme mean {prog.mean():.4f} control mean {ctrl.mean():.4f} "
      f"diff {prog.mean() - ctrl.mean():.4f}")
# scipy default is the pooled test (equal_var=True).
pool = stats.ttest_ind(prog, ctrl)
print(f"pooled (scipy default) t {pool.statistic:.4f} "
      f"df {pool.df:.4f} p {pool.pvalue:.4f}")
welch = stats.ttest_ind(prog, ctrl, equal_var=False)
print(f"Welch t {welch.statistic:.4f} df {welch.df:.4f} "
      f"p {welch.pvalue:.4f}")
# Exact randomisation test: all choose(4, 2) = 6 assignments.
vals = d["class_mean"].to_numpy(dtype=float)
obs = abs(prog.mean() - ctrl.mean())
diffs = [abs(vals[list(i)].mean()
             - vals[[j for j in range(4) if j not in i]].mean())
         for i in itertools.combinations(range(4), 2)]
print(f"randomisation p {np.mean([x >= obs - 1e-9 for x in diffs]):.4f} "
      f"of {len(diffs)} assignments")
# Item checks from the debrief.
print(f"allocation {300 / 1200 * 240:.0f} fwer {1 - 0.95**5:.4f} "
      f"deff {1 + 9 * 0.10:.2f} eff_n {240 / 1.9:.1f}")
print(f"bonferroni {min(1, 10 * 0.03):.2f} response {168 / 240:.3f}")
# Gain interval: one-sample t interval from the summary row.
row = g.iloc[0]
se = row.sd_gain / np.sqrt(row.completers)
crit = stats.t.ppf(0.975, df=row.completers - 1)
print(f"completion {row.completers / row.starters:.4f} "
      f"se {se:.4f} crit {crit:.4f}")
print(f"gain CI ({row.mean_gain - crit * se:.4f}, "
      f"{row.mean_gain + crit * se:.4f}) "
      f"implied cluster SE {8 / pool.statistic:.4f}")
print(f"sd programme ddof=1 {prog.std(ddof=1):.4f} "
      f"ddof=0 (numpy default) {prog.std():.4f}")
