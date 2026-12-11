# AI-generated code, checked by running
# Python 3.12.3, pandas 2.1.4, scikit-learn 1.5.2
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

d = pd.read_csv("data/students_synthetic.csv")
print("rows:", len(d), " cols:", d.shape[1])
print(d.isna().sum().to_dict())
x = d[["study_h", "sleep_h"]]  # raw hours, as prompted
print(x.std(ddof=1).round(4).to_dict())
for k in range(1, 7):
    km = KMeans(n_clusters=k, n_init=50,
                random_state=20261210).fit(x)
    print("k =", k, " WCSS =", round(km.inertia_, 3))
km = KMeans(n_clusters=3, n_init=50,
            random_state=20261210).fit(x)
o = km.cluster_centers_[:, 0].argsort()
print("k = 3 sizes:", [int((km.labels_ == i).sum()) for i in o])
print("k = 3 WCSS:", round(km.inertia_, 3))
print(km.cluster_centers_[o].round(2))
# sensitivity: StandardScaler uses the population sd
z = StandardScaler().fit_transform(x)
kmz = KMeans(n_clusters=3, n_init=50,
             random_state=20261210).fit(z)
print("standardised WCSS (population sd):",
      round(kmz.inertia_, 4),
      "sizes:", sorted([int((kmz.labels_ == i).sum())
                         for i in range(3)]))
