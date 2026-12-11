# AI-generated code, checked by running
# Python 3.12.3, pandas 2.1.4, scikit-learn 1.5.2
import itertools, random
import numpy as np, pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import (pairwise_distances,
    silhouette_samples, silhouette_score)
d = pd.read_csv("data/students_synthetic.csv")
print("rows:", len(d), " cols:", d.shape[1])
print(d.isna().sum().to_dict())
x = d[["study_h", "sleep_h"]].to_numpy(float)  # raw hours
fits = {}
for k in (2, 3, 4):
    km = KMeans(n_clusters=k, n_init=50,
                random_state=20261210).fit(x)
    fits[k] = km
    print("k =", k, " mean silhouette:",
          round(silhouette_score(x, km.labels_), 3),
          " sizes:", sorted(np.bincount(km.labels_)))
km = fits[3]
order = np.argsort(km.cluster_centers_[:, 0])
lab = np.empty(12, int)
for new, old in enumerate(order):
    lab[km.labels_ == old] = new
s = silhouette_samples(x, lab)
print("k = 3 per-cluster mean silhouettes:",
      [round(s[lab == c].mean(), 3) for c in range(3)])
print("k = 3 individual s range:",
      round(s.min(), 3), "to", round(s.max(), 3))
D = pairwise_distances(x)
i = 6  # student_id 7
a = D[i, (lab == lab[i]) & (np.arange(12) != i)].mean()
b = min(D[i, lab == c].mean() for c in range(3) if c != lab[i])
print("student 7: a =", round(a, 3), " b =", round(b, 3),
      " s =", round((b - a) / max(a, b), 3))
def lloyd(P, starts):
    cen = P[list(starts)].copy()
    for _ in range(100):
        new_lab = ((P[:, None, :] - cen[None])**2).sum(2).argmin(1)
        new_cen = np.array([P[new_lab == c].mean(0)
                            if (new_lab == c).any() else cen[c]
                            for c in range(3)])
        if np.allclose(new_cen, cen):
            cen = new_cen; break
        cen = new_cen
    return new_lab, ((P - cen[new_lab])**2).sum()
rng = random.Random(7)
pairs = list(itertools.combinations(range(12), 2))
agree = []
for _ in range(200):
    P = np.array([(u + rng.gauss(0, 1.5),
                   v + rng.gauss(0, 0.4)) for u, v in x])
    cands = [lloyd(P, st) for st in
             [(0,4,8), (1,5,9), (2,6,10), (3,7,11)]]
    refit = min(cands, key=lambda t: t[1])[0]
    agree.append(np.mean([(lab[p] == lab[q]) ==
                          (refit[p] == refit[q])
                          for p, q in pairs]))
agree = np.array(agree)
print("stability (mean, 20th smallest, exact rate):",
      round(agree.mean(), 3), round(np.sort(agree)[19], 3),
      round((agree == 1).mean(), 3))
