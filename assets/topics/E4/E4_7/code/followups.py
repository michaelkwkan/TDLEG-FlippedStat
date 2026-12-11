# AI-generated code, checked by running
# Python 3.12.3, scikit-learn 1.5.2
# Follow-up 1: one start only, 20 seeds, two init schemes
import pandas as pd
from sklearn.cluster import KMeans

d = pd.read_csv("data/students_synthetic.csv")
x = d[["study_h", "sleep_h"]]
for init in ["k-means++", "random"]:
    w = [KMeans(n_clusters=3, n_init=1, init=init,
                random_state=s).fit(x).inertia_
         for s in range(20)]
    print(init, "single-start WCSS: min", round(min(w), 3),
          "max", round(max(w), 3),
          "| seeds at 13.500:",
          sum(abs(v - 13.5) < 1e-6 for v in w), "of 20")
# Follow-up 3: what changes at k = 4?
km = KMeans(n_clusters=4, n_init=50,
            random_state=20261210).fit(x)
o = km.cluster_centers_[:, 0].argsort()
print("k = 4 WCSS:", round(km.inertia_, 3), "sizes:",
      [int((km.labels_ == i).sum()) for i in o])
print(km.cluster_centers_[o].round(2))
