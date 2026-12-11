# AI-generated code, checked by running
# Python 3.12.3, pandas 2.1.4, scipy 1.11.4
import pandas as pd
from scipy.cluster.hierarchy import linkage, fcluster
d = pd.read_csv("data/hclust_students_synthetic.csv")
print("n =", len(d), "missing =", int(d.isna().sum().sum()))
x = d[["study_h", "sleep_h"]]
Z = linkage(x, method="average")
print("average heights:", [round(v, 3) for v in Z[:, 2]])
print("k=3 membership:", list(fcluster(Z, 3, criterion="maxclust")))
print("default single heights:",
      [round(v, 3) for v in linkage(x)[:, 2]])
print("complete heights:",
      [round(v, 3) for v in linkage(x, method="complete")[:, 2]])
print("ward heights:",
      [round(v, 3) for v in linkage(x, method="ward")[:, 2]])
z = (x - x.mean()) / x.std(ddof=1)
print("standardised average heights:",
      [round(v, 3) for v in linkage(z, method="average")[:, 2]])
