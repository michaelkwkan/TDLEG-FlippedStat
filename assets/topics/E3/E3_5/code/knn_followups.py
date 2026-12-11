"""Follow-ups: Manhattan CV, leaky scaling, even-k tie (manual Python).
AI-generated code, checked by running. Run from the topic folder."""
import numpy as np
import pandas as pd

cv = pd.read_csv("data/knn_cv_synthetic.csv")
X = cv[["feature1", "feature2"]].to_numpy(float); y = cv.label.to_numpy()
ks = [1, 3, 5, 9, 15, 25, 41, 71, 121]

def cv_errors(mode):
    errs = []
    for k in ks:
        wrong = 0
        for f in np.array_split(np.arange(len(y)), 5):
            tr = np.setdiff1d(np.arange(len(y)), f)
            if mode == "leak":      # scaler fitted on ALL rows: wrong
                mu, sd = X.mean(0), X.std(0, ddof=1)
            else:                   # scaler on training folds only
                mu, sd = X[tr].mean(0), X[tr].std(0, ddof=1)
            Ztr, Zte = (X[tr] - mu) / sd, (X[f] - mu) / sd
            if mode == "manhattan":
                dist = np.abs(Zte[:, None, :] - Ztr[None]).sum(2)
            else:
                dist = np.sqrt(((Zte[:, None, :] - Ztr[None]) ** 2).sum(2))
            nn = np.argsort(dist, axis=1, kind="stable")[:, :k]
            wrong += int(((y[tr][nn].mean(1) > 0.5).astype(int)
                          != y[f]).sum())
        errs.append(wrong / len(y))
    return errs

for mode in ("manhattan", "leak"):
    print(mode, " ".join(f"k={k}:{e:.3f}"
                         for k, e in zip(ks, cv_errors(mode))))
# Even k on the six students: scaled 2NN are C (pass) and B (fail).
# Manual rule stated in advance: a tied vote predicts the label of
# the single nearest neighbour, here C, so predict 1 every time.
print("scaled 2NN tie C(1) vs B(0): manual nearest-wins rule -> 1")
