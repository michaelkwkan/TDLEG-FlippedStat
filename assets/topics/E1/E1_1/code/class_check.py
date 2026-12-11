# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
# numpy 1.26.4, scipy 1.11.4). Run from the topic folder.
import numpy as np, pandas as pd
from scipy import stats
d = pd.read_csv("data/class_gains_synthetic.csv")
print("rows:", len(d), "classes:", d.class_id.nunique())
print("missing (-999):", int((d.gain_marks == -999).sum()))
ok = d[d.gain_marks != -999]             # -999 is a code, not a gain
print("analysed:", len(ok))
print("means by method:", ok.groupby("method").gain_marks.mean()
      .round(4).to_dict())
print("sd all gains (ddof=1):", f"{ok.gain_marks.std(ddof=1):.4f}")
print("sd all gains (ddof=0):", f"{np.std(ok.gain_marks, ddof=0):.4f}")
new = ok.loc[ok.method == "new", "gain_marks"]
std = ok.loc[ok.method == "standard", "gain_marks"]
# WRONG unit. scipy defaults to equal_var=True (pooled Student);
# equal_var=False gives the Welch test R runs by default.
w = stats.ttest_ind(new, std, equal_var=False)
se = np.sqrt(new.var(ddof=1)/len(new) + std.var(ddof=1)/len(std))
print(f"naive Welch diff: {new.mean()-std.mean():.4f} SE: {se:.4f}"
      f" p: {w.pvalue:.4f}")
print("naive pooled p (scipy default):",
      f"{stats.ttest_ind(new, std).pvalue:.4f}")
cm = ok.groupby(["class_id", "method"]).gain_marks.mean().reset_index()
print("class means:", [round(v, 4) for v in cm.gain_marks])
cn = cm.loc[cm.method == "new", "gain_marks"]
cs_ = cm.loc[cm.method == "standard", "gain_marks"]
wc = stats.ttest_ind(cn, cs_, equal_var=False)  # honest unit: 8 classes
sec = np.sqrt(cn.var(ddof=1)/len(cn) + cs_.var(ddof=1)/len(cs_))
print(f"class Welch diff: {cn.mean()-cs_.mean():.4f} SE: {sec:.4f}"
      f" p: {wc.pvalue:.4f}")
