import importlib.util
import inspect

import numpy as np
import pandas as pd
from sklearn.manifold import TSNE
from sklearn.preprocessing import StandardScaler

exec(open("code/embedding_survey.py").read().split("pca =")[0])

# Follow-up 1: random initialisation, two seeds, perplexity 15
for seed in (411, 412):
    Y = TSNE(n_components=2, perplexity=15, init="random",
             method="exact",
             random_state=seed).fit_transform(X)
    print("random init seed", seed, "preservation:",
          round(preserve(X, Y), 3))
# Follow-up 2: standardise first (population sd), perplexity 15
Z = StandardScaler().fit_transform(X)
Y = TSNE(n_components=2, perplexity=15, init="pca",
         method="exact", random_state=411).fit_transform(Z)
print("standardised t-SNE 15 preservation vs standardised X:",
      round(preserve(Z, Y), 3))
# Follow-up 3: defaults and the missing UMAP package
sig = inspect.signature(TSNE.__init__).parameters
print("TSNE defaults: perplexity", sig["perplexity"].default,
      "init", sig["init"].default,
      "method", sig["method"].default,
      "random_state", sig["random_state"].default)
print("umap package installed:",
      importlib.util.find_spec("umap") is not None)
print("UMAP not run: package absent, no substitute claimed.")
