# t-tests: AI-generated code, checked by running (pandas, scipy).
import numpy as np, pandas as pd, scipy
from scipy import stats
print("scipy version:", scipy.__version__)
cls = pd.read_csv("data/class_scores_synthetic.csv")
grp = pd.read_csv("data/two_groups_synthetic.csv")
pair = pd.read_csv("data/paired_scores_synthetic.csv")
for nm, d in [("class", cls), ("groups", grp), ("paired", pair)]:
    print(nm, "rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
def show(name, est, se, df, null=0):
    t = (est - null) / se; crit = stats.t.ppf(0.975, df)
    print(f"{name} est = {est:.4f} t = {t:.4f} df = {df:.2f} "
          f"p = {2*stats.t.sf(abs(t), df):.4f} "
          f"95% CI = ({est-crit*se:.4f},{est+crit*se:.4f})")
x = cls["score_marks"]
print("class n/mean/sd(ddof=1):", len(x), x.mean(), x.std(ddof=1))
r = stats.ttest_1samp(x, 65)  # one-sample t, df = n - 1
show("One-sample t (mu=65):", x.mean(), x.std(ddof=1)/np.sqrt(len(x)), len(x)-1, null=65)
a = grp.loc[grp.group == "A", "score_marks"]
b = grp.loc[grp.group == "B", "score_marks"]
print("group A n/mean/sd:", len(a), a.mean(), a.std(ddof=1),
      " B:", len(b), b.mean(), b.std(ddof=1))
# scipy default is POOLED (equal_var=True): must override for Welch.
w = stats.ttest_ind(a, b, equal_var=False)
va, vb = a.var(ddof=1)/len(a), b.var(ddof=1)/len(b)
dfw = (va+vb)**2 / (va**2/(len(a)-1) + vb**2/(len(b)-1))
show("Welch t (equal_var=False):", a.mean()-b.mean(), np.sqrt(va+vb), dfw)
sp = np.sqrt(((len(a)-1)*a.var(ddof=1)+(len(b)-1)*b.var(ddof=1))
             / (len(a)+len(b)-2))
show("Pooled t (equal_var=True, scipy default):", a.mean()-b.mean(),
     sp*np.sqrt(1/len(a)+1/len(b)), len(a)+len(b)-2)
g = pair["gain_marks"]
print("paired gain n/mean/sd:", len(g), g.mean(), g.std(ddof=1),
      "corr(pre,post) =", round(pair.pre_marks.corr(pair.post_marks), 4))
pr = stats.ttest_rel(pair.post_marks, pair.pre_marks)  # paired t on gains
show("Paired t (ttest_rel):", g.mean(), g.std(ddof=1)/np.sqrt(len(g)), len(g)-1)
va, vb = pair.post_marks.var(ddof=1)/20, pair.pre_marks.var(ddof=1)/20
dfi = (va+vb)**2 / (va**2/19 + vb**2/19)
show("WRONG independent t on paired data:", g.mean(), np.sqrt(va+vb), dfi)
