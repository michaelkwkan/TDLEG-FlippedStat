import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("data/stations_synthetic.csv")
print("rows:", len(df), "columns:", list(df.columns))
print("missing per column:", df.isna().sum().to_dict())
cols = ["morning_entries", "evening_exits",
        "midday_entries", "weekend_ratio"]
X = df[cols].to_numpy(dtype=float)
Z = StandardScaler().fit_transform(X)  # counts vs a ratio

def preserve(X, Y, k=5):
    def knn(W):
        D = ((W[:, None] - W[None]) ** 2).sum(-1)
        np.fill_diagonal(D, np.inf)
        return [set(np.argsort(D[i], kind="stable")[:k])
                for i in range(len(W))]
    a, b = knn(X), knn(Y)
    return float(np.mean([len(a[i] & b[i]) / k
                          for i in range(len(X))]))

pca = PCA(n_components=2).fit(Z)
print("PCA variance shares:", np.round(
    pca.explained_variance_ratio_, 3))
print("PCA 5-NN preservation:",
      round(preserve(Z, pca.transform(Z)), 3))
for perp in (5, 15):
    Y = TSNE(n_components=2, perplexity=perp, init="pca",
             method="exact", random_state=411).fit_transform(Z)
    print("t-SNE perplexity", perp,
          "5-NN preservation:", round(preserve(Z, Y), 3))
print("chance level 5/59:", round(5 / 59, 3))
