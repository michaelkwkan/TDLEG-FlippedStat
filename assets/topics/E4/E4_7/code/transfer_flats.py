# AI-generated code, checked by running
# Python 3.12.3, pandas 2.1.4, scikit-learn 1.5.2
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

d = pd.read_csv("data/flats_synthetic.csv")
print("rows:", len(d), " cols:", d.shape[1])
print(d.isna().sum().to_dict())
x = d[["rent_hkd", "area_sqft"]]
print(x.std(ddof=1).round(2).to_dict())
z = StandardScaler().fit_transform(x)  # population sd
km = KMeans(n_clusters=3, n_init=50,
            random_state=20261210).fit(z)
d["cluster"] = km.labels_
g = d.groupby("cluster")[["rent_hkd", "area_sqft"]].mean()
g = g.sort_values("rent_hkd")
o = list(g.index)
print("standardised WCSS (population sd):",
      round(km.inertia_, 4))
print("sizes:", [int((km.labels_ == i).sum()) for i in o])
print(g.round(1).to_string(index=False))
