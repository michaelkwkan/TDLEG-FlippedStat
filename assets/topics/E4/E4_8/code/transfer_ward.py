# AI-generated code, checked by running
# Python 3.12.3, pandas 2.1.4, scipy 1.11.4
import pandas as pd
from scipy.cluster.hierarchy import linkage, fcluster
d = pd.read_csv("data/transfer_districts_synthetic.csv")
print("n =", len(d), "missing =", int(d.isna().sum().sum()))
x = d[["rent_hkd", "commute_min", "green_pct"]]
z = (x - x.mean()) / x.std(ddof=1)  # match R scale()
Z = linkage(z, method="ward")
print("ward heights:", [round(v, 3) for v in Z[:, 2]])
print("k=3 membership:", list(fcluster(Z, 3, criterion="maxclust")))
print("default single heights:",
      [round(v, 3) for v in linkage(z)[:, 2]])
z0 = (x - x.mean()) / x.std(ddof=0)
print("ddof=0 ward heights:",
      [round(v, 3) for v in linkage(z0, method="ward")[:, 2]])
