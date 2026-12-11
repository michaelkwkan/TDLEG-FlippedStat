# Classroom trial: naive vs class-level analysis (pandas, scipy)
import sys
import pandas as pd
from scipy import stats
d = pd.read_csv("data/classroom_gain_synthetic.csv")
print("rows:", len(d), " missing cells:", int(d.isna().sum().sum()))
print(d.groupby("method").agg(students=("gain_points", "size"),
      classes=("class_id", "nunique")).to_string())
new = d.loc[d.method == "new_method", "gain_points"]
usual = d.loc[d.method == "usual", "gain_points"]
# Naive student-level Welch (equal_var=False must be set in scipy)
nv = stats.ttest_ind(new, usual, equal_var=False)
ci = nv.confidence_interval(0.95)
print("naive Welch diff %.2f 95%% CI (%.2f, %.2f) p %.5f"
      % (new.mean() - usual.mean(), ci.low, ci.high, nv.pvalue))
cm = d.groupby(["class_id", "method"], as_index=False).gain_points.mean()
print(cm.round(2).to_string(index=False))
a = cm.loc[cm.method == "new_method", "gain_points"]
b = cm.loc[cm.method == "usual", "gain_points"]
cl = stats.ttest_ind(a, b, equal_var=False)   # class-level Welch, 4 v 4
ci = cl.confidence_interval(0.95)
print("class-level Welch diff %.2f 95%% CI (%.2f, %.2f) p %.4f"
      % (a.mean() - b.mean(), ci.low, ci.high, cl.pvalue))
print("Python", sys.version.split()[0])
