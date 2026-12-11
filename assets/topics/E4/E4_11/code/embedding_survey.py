import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE

df = pd.read_csv("data/survey_synthetic.csv")
print("rows:", len(df), "columns:", list(df.columns))
print("missing per column:", df.isna().sum().to_dict())
X = df.to_numpy(dtype=float)  # common synthetic scale: no rescaling

def preserve(X, Y, k=5):
    def knn(Z):
        D = ((Z[:, None] - Z[None]) ** 2).sum(-1)
        np.fill_diagonal(D, np.inf)
        return [set(np.argsort(D[i], kind="stable")[:k])
                for i in range(len(Z))]
    a, b = knn(X), knn(Y)
    return float(np.mean([len(a[i] & b[i]) / k
                          for i in range(len(X))]))

pca = PCA(n_components=2).fit(X)  # centres only; no scaling
Y_pca = pca.transform(X)
print("PCA variance shares:", np.round(
    pca.explained_variance_ratio_, 3))
print("PCA 5-NN preservation:", round(preserve(X, Y_pca), 3))
for perp in (5, 15, 30):
    Y = TSNE(n_components=2, perplexity=perp, init="pca",
             method="exact", random_state=411).fit_transform(X)
    print("t-SNE perplexity", perp,
          "5-NN preservation:", round(preserve(X, Y), 3))
rng = np.random.default_rng(411)
Y_rand = (X - X.mean(0)) @ rng.normal(0, 1, (8, 2))
print("random projection 5-NN preservation:",
      round(preserve(X, Y_rand), 3))
print("chance level 5/89:", round(5 / 89, 3))
