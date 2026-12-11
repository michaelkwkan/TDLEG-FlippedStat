# AI-generated code, checked by running
# Python 3.12.3, pandas 2.1.4, scikit-learn 1.5.2
import itertools, random
import numpy as np, pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_samples, silhouette_score
from sklearn.preprocessing import StandardScaler

d = pd.read_csv("data/shops_synthetic.csv")
print("rows:", len(d), " cols:", d.shape[1])
print(d.isna().sum().to_dict())
x = d[["footfall_day", "rent_hkd"]].to_numpy(float)
z = StandardScaler().fit_transform(x)  # population sd
fits = {}
for k in (2, 3, 4):
    km = KMeans(n_clusters=k, n_init=50,
                random_state=20261210).fit(z)
    fits[k] = km
    print("k =", k, " mean silhouette:",
          round(silhouette_score(z, km.labels_), 3),
          " sizes:", sorted(np.bincount(km.labels_)))
km = fits[3]
centres = np.array([x[km.labels_ == c].mean(0)
                    for c in range(3)])
order = np.argsort(centres[:, 0])
lab = np.empty(15, int)
for new, old in enumerate(order):
    lab[km.labels_ == old] = new
print("k = 3 sizes:", [int((lab == c).sum()) for c in range(3)])
print("k = 3 centres (footfall, rent HKD):",
      [tuple(np.round(centres[c], 0)) for c in order])
s = silhouette_samples(z, lab)
print("k = 3 per-cluster mean silhouettes:",
      [round(s[lab == c].mean(), 3) for c in range(3)])
print("k = 3 individual s range:",
      round(s.min(), 3), "to", round(s.max(), 3))

def lloyd(P, starts):
    cen = P[list(starts)].copy()
    for _ in range(100):
        dist = ((P[:, None, :] - cen[None]) ** 2).sum(2)
        new_lab = dist.argmin(1)
        new_cen = np.array([P[new_lab == c].mean(0)
                            if (new_lab == c).any() else cen[c]
                            for c in range(3)])
        if np.allclose(new_cen, cen):
            cen = new_cen; break
        cen = new_cen
    return new_lab, ((P - cen[new_lab]) ** 2).sum()

rng = random.Random(11)
pairs = list(itertools.combinations(range(15), 2))
agree = []
for _ in range(200):
    P = np.array([(u + rng.gauss(0, 140),
                   v + rng.gauss(0, 5000)) for u, v in x])
    zp = StandardScaler().fit_transform(P)  # refit scaling
    cands = [lloyd(zp, st) for st in
             [(0, 5, 10), (1, 6, 11), (2, 7, 12),
              (3, 8, 13), (4, 9, 14)]]
    refit = min(cands, key=lambda t: t[1])[0]
    agree.append(np.mean([(lab[p] == lab[q]) ==
                          (refit[p] == refit[q])
                          for p, q in pairs]))
agree = np.array(agree)
print("stability (mean, 20th smallest, exact rate):",
      round(agree.mean(), 3), round(np.sort(agree)[19], 3),
      round((agree == 1).mean(), 3))
