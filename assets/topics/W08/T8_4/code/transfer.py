# Method transfer (answer): AI-generated code, checked by running.
import numpy as np, pandas as pd, scipy
from scipy import stats
print("scipy version:", scipy.__version__)
d = pd.read_csv("data/transfer_commute_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
a = d.loc[d["mode"] == "minibus", "minutes"]
b = d.loc[d["mode"] == "walk_bus", "minutes"]
print("minibus n/mean/sd:", len(a), a.mean(), a.std(ddof=1),
      "walk_bus:", len(b), b.mean(), b.std(ddof=1))
def show(name, se, df):
    diff = a.mean() - b.mean(); t = diff / se
    crit = stats.t.ppf(0.975, df)
    print(f"{name} diff = {diff:.4f} t = {t:.4f} df = {df:.2f} "
          f"p = {2*stats.t.sf(abs(t), df):.4f} "
          f"95% CI = ({diff-crit*se:.4f},{diff+crit*se:.4f})")
va, vb = a.var(ddof=1)/len(a), b.var(ddof=1)/len(b)
show("Welch t (equal_var=False):", np.sqrt(va+vb),
     (va+vb)**2/(va**2/(len(a)-1)+vb**2/(len(b)-1)))
sp = np.sqrt(((len(a)-1)*a.var(ddof=1)+(len(b)-1)*b.var(ddof=1))
             / (len(a)+len(b)-2))
show("Pooled t (equal_var=True, scipy default):",
     sp*np.sqrt(1/len(a)+1/len(b)), len(a)+len(b)-2)
