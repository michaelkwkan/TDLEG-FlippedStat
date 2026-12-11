# Four classrooms: cluster-level analysis (pandas, scipy)
import itertools, platform
import pandas as pd
from scipy import stats

d = pd.read_csv("data/students_synthetic.csv")
print(f"rows: {len(d)}  missing cells: {int(d.isna().sum().sum())}  "
      f"classes: {d['class_id'].nunique()}")
cm = d.groupby(["class_id", "arm"], as_index=False)["score"].mean()
m = dict(zip(cm.class_id, cm.score))
print(f"class means: T1 {m['T1']:.0f}, T2 {m['T2']:.0f}, "
      f"C1 {m['C1']:.0f}, C2 {m['C2']:.0f}")
trt = cm.loc[cm.arm == "new", "score"]      # class means: randomised unit
ctl = cm.loc[cm.arm == "control", "score"]
print(f"arm means of class means: new {trt.mean():.1f}, "
      f"control {ctl.mean():.1f}, diff {trt.mean() - ctl.mean():.1f}")
# WRONG UNIT, for audit only: pooled t-test on 40 student rows
s_trt = d.loc[d.arm == "new", "score"]; s_ctl = d.loc[d.arm == "control", "score"]
naive = stats.ttest_ind(s_trt, s_ctl, equal_var=True)
print(f"naive student-level (WRONG): t = {naive.statistic:.2f}, "
      f"df = {naive.df:.0f}, p = {naive.pvalue:.2e}")
# scipy default is pooled (equal_var=True), opposite default from R
pool = stats.ttest_ind(trt, ctl, equal_var=True)
ci = pool.confidence_interval()
print(f"cluster pooled (scipy default): t = {pool.statistic:.2f}, "
      f"df = {pool.df:.0f}, p = {pool.pvalue:.3f}, "
      f"95% CI ({ci.low:.2f}, {ci.high:.2f})")
welch = stats.ttest_ind(trt, ctl, equal_var=False)
print(f"cluster Welch: t = {welch.statistic:.2f}, "
      f"df = {welch.df:.2f}, p = {welch.pvalue:.3f}")
# Randomisation inference: all 6 assignments of 2 of 4 classes
vals = list(trt) + list(ctl)
diffs = [sum(c) / 2 - (sum(vals) - sum(c)) / 2
         for c in itertools.combinations(vals, 2)]
print("randomisation diffs:", sorted(diffs))
p_rand = sum(abs(x) >= 8 for x in diffs) / len(diffs)
print(f"randomisation two-sided p = {p_rand:.3f}")
print("ICC/DE/effective n:", "  ".join(
    f"{r:.2f}/{1 + 9 * r:.2f}/{40 / (1 + 9 * r):.1f}"
    for r in [0, 0.10, 0.25, 0.50]))
print("Python", platform.python_version())
