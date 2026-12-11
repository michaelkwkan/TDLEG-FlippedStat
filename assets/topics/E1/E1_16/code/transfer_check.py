# AI-generated code, checked by running (Python 3.12.3,
# pandas 2.1.4, numpy 1.26.4, scipy 1.11.4).
# Run from the topic folder. No randomness, so no seed is needed.
import itertools

import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv("data/transfer_classrooms_synthetic.csv")
print("rows", len(d), "missing", int(d.isna().sum().sum()))
prog = d.loc[d.arm == "programme", "class_mean"].to_numpy(dtype=float)
ctrl = d.loc[d.arm == "control", "class_mean"].to_numpy(dtype=float)
print(f"programme mean {prog.mean():.4f} control mean {ctrl.mean():.4f} "
      f"diff {prog.mean() - ctrl.mean():.4f}")
pool = stats.ttest_ind(prog, ctrl)  # scipy default: pooled
print(f"pooled (scipy default) t {pool.statistic:.4f} "
      f"df {pool.df:.4f} p {pool.pvalue:.4f}")
welch = stats.ttest_ind(prog, ctrl, equal_var=False)
print(f"Welch t {welch.statistic:.4f} df {welch.df:.4f} "
      f"p {welch.pvalue:.4f}")
vals = d["class_mean"].to_numpy(dtype=float)
obs = abs(prog.mean() - ctrl.mean())
diffs = [abs(vals[list(i)].mean()
             - vals[[j for j in range(6) if j not in i]].mean())
         for i in itertools.combinations(range(6), 3)]
print(f"randomisation p {np.mean([x >= obs - 1e-9 for x in diffs]):.4f} "
      f"of {len(diffs)} assignments")
