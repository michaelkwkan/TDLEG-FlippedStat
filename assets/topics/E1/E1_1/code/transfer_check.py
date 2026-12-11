# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
# numpy 1.26.4, scipy 1.11.4). Run from the topic folder.
import numpy as np, pandas as pd
from scipy import stats
d = pd.read_csv("data/ferry_delays_synthetic.csv")
print("rows:", len(d), "sailings:", d.sailing_id.nunique())
print("missing (-999):", int((d.delay_min == -999).sum()))
ok = d[d.delay_min != -999]              # -999 is a code, not a delay
print("analysed:", len(ok))
print("means by routine:", ok.groupby("routine").delay_min.mean()
      .round(4).to_dict())
print("sd all delays (ddof=1):", f"{ok.delay_min.std(ddof=1):.4f}")
print("sd all delays (ddof=0):", f"{np.std(ok.delay_min, ddof=0):.4f}")
new = ok.loc[ok.routine == "new", "delay_min"]
cur = ok.loc[ok.routine == "current", "delay_min"]
# WRONG unit. scipy defaults to equal_var=True (pooled Student);
# equal_var=False gives the Welch test R runs by default.
w = stats.ttest_ind(new, cur, equal_var=False)
se = np.sqrt(new.var(ddof=1)/len(new) + cur.var(ddof=1)/len(cur))
print(f"naive Welch diff: {new.mean()-cur.mean():.4f} SE: {se:.4f}"
      f" p: {w.pvalue:.4f}")
print("naive pooled p (scipy default):",
      f"{stats.ttest_ind(new, cur).pvalue:.4f}")
sm = ok.groupby(["sailing_id", "routine"]).delay_min.mean().reset_index()
print("sailing means:", [round(v, 4) for v in sm.delay_min])
sn = sm.loc[sm.routine == "new", "delay_min"]
sc = sm.loc[sm.routine == "current", "delay_min"]
ws = stats.ttest_ind(sn, sc, equal_var=False)  # honest unit: 12 sailings
ses = np.sqrt(sn.var(ddof=1)/len(sn) + sc.var(ddof=1)/len(sc))
print(f"sailing Welch diff: {sn.mean()-sc.mean():.4f} SE: {ses:.4f}"
      f" p: {ws.pvalue:.4f}")
