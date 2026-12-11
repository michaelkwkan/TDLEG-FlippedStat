"""kNN: distance, scaling, choosing k by CV (synthetic teaching data).
AI-generated code, checked by running. Run from the topic folder.
scikit-learn is not installed here, so kNN is implemented manually
with NumPy; no randomness (fixed folds), so no seed is needed."""
import platform
import numpy as np
import pandas as pd

six = pd.read_csv("data/knn_six_synthetic.csv")
cv = pd.read_csv("data/knn_cv_synthetic.csv")
print("six rows:", len(six), "missing cells:", int(six.isna().sum().sum()))
print("cv rows:", len(cv), "missing cells:", int(cv.isna().sum().sum()))
print("cv class counts 0/1:", int((cv.label == 0).sum()),
      int((cv.label == 1).sum()))

# Step 1: raw vs scaled distances to the query student (6 h, 45 min).
# Stipulated scales from a larger training file: 2 hours, 20 minutes.
query = np.array([6.0, 45.0]); scales = np.array([2.0, 20.0])
X6 = six[["hours", "commute_min"]].to_numpy(float)
raw = np.sqrt(((X6 - query) ** 2).sum(1))
scl = np.sqrt((((X6 - query) / scales) ** 2).sum(1))
for i, s in enumerate(six.student):
    print(f"{s} raw={raw[i]:.2f} scaled={scl[i]:.3f} "
          f"passed={six.passed[i]}")
def vote(d, k):  # stable sort: distance ties keep file order
    return list(six.student[np.argsort(d, kind="stable")[:k]])
print("raw 1NN:", vote(raw, 1), "raw 3NN:", vote(raw, 3))
print("scaled 1NN:", vote(scl, 1), "scaled 3NN:", vote(scl, 3))
lab = six.passed.to_numpy()[np.argsort(scl, kind="stable")[:3]]
print("scaled 3NN labels:", list(lab), "-> predict 0 (vote 1 of 3)")

# Step 2: choose k by 5-fold CV; scaler fitted on training folds ONLY.
# Folds are the five contiguous blocks of 120 rows, fixed in advance.
X = cv[["feature1", "feature2"]].to_numpy(float)
y = cv.label.to_numpy()
ks = [1, 3, 5, 9, 15, 25, 41, 71, 121]
for k in ks:
    wrong = 0
    for f in np.array_split(np.arange(len(y)), 5):
        tr = np.setdiff1d(np.arange(len(y)), f)
        mu, sd = X[tr].mean(0), X[tr].std(0, ddof=1)  # match R sd
        Ztr, Zte = (X[tr] - mu) / sd, (X[f] - mu) / sd
        dist = np.sqrt(((Zte[:, None, :] - Ztr[None]) ** 2).sum(2))
        nn = np.argsort(dist, axis=1, kind="stable")[:, :k]
        pred = (y[tr][nn].mean(1) > 0.5).astype(int)
        wrong += int((pred != y[f]).sum())
    print(f"k={k} CV error={wrong / len(y):.3f}")
print("Plateau k=25..71 near 0.162; report the curve, not only argmin.")
print("Python", platform.python_version(), "| numpy", np.__version__,
      "| pandas", pd.__version__, "| manual kNN, no scikit-learn")
