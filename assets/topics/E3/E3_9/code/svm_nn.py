"""SVM and neural network (Topic E3.9): margin, scaling, seeds.
AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
numpy 1.26.4, scipy 1.11.4). scikit-learn is NOT installed in this
environment, so the linear soft-margin SVM (hinge form, L-BFGS-B) and
the tanh MLP are implemented by hand -- every control is ours.
Run from the topic folder: python3 code/svm_nn.py"""
import platform
import numpy as np
import pandas as pd
from scipy.optimize import minimize

print("Python", platform.python_version(), "| pandas", pd.__version__,
      "| numpy", np.__version__, "| scikit-learn not used (not installed)")
d = pd.read_csv("data/commute_synthetic.csv")
folds = pd.read_csv("data/commute_folds.csv")
print(f"rows: {len(d)}  missing cells: {int(d.isna().sum().sum())}  "
      f"late: {int(d.late.sum())}")
tr = d[d.split == "train"]; te = d[d.split == "test"]
print(f"train rows: {len(tr)}  test rows: {len(te)}  "
      f"majority baseline test acc: {1 - te.late.mean():.4f}")
cols = ["rain", "peak", "walk"]
X, y = d[cols].to_numpy(float), d.late.to_numpy()
itr, ite = np.where(d.split == "train")[0], np.where(d.split == "test")[0]
fold = folds.set_index("row").loc[itr + 1, "fold"].to_numpy()

# Standardise with TRAINING means/sds only (ddof=1, as in R sd()).
mu, sd = X[itr].mean(0), X[itr].std(0, ddof=1)
Z = (X - mu) / sd
print("training means:", np.round(mu, 2), " sds:", np.round(sd, 2))

def svm_fit(Ztr, ytr, C):
    """Linear soft-margin SVM: min 0.5||w||^2 + C*sum(hinge)."""
    yv = np.where(ytr == 1, 1.0, -1.0)
    def fn(v):
        m = yv * (Ztr @ v[:3] + v[3])
        return 0.5 * np.sum(v[:3] ** 2) + C * np.sum(np.maximum(0, 1 - m))
    def gr(v):
        m = yv * (Ztr @ v[:3] + v[3]); act = (m < 1).astype(float)
        return np.r_[v[:3] - C * Ztr.T @ (act * yv), -C * np.sum(act * yv)]
    best = None
    for st in (np.zeros(4), np.array([0.6, 0.2, 0, -0.6]),
               np.array([1.0, 0, 0, 0])):
        r = minimize(fn, st, jac=gr, method="L-BFGS-B",
                     options={"maxiter": 10000, "ftol": 1e-18,
                              "gtol": 1e-14})
        if best is None or r.fun < best.fun:
            best = r
    return best.x[:3], best.x[3]

def acc(Zz, yy, w, b):
    return np.mean((Zz @ w + b >= 0) == yy)

# C grid: margin, violations, training acc; C chosen by 5-fold CV
# inside training (scaler refit per fold); test scored once.
for C in (0.01, 0.1, 1.0):
    w, b = svm_fit(Z[itr], y[itr], C)
    xi = np.maximum(0, 1 - np.where(y[itr] == 1, 1, -1) * (Z[itr] @ w + b))
    correct = 0
    for k in range(1, 6):
        tri, vai = itr[fold != k], itr[fold == k]
        m_, s_ = X[tri].mean(0), X[tri].std(0, ddof=1)
        w_, b_ = svm_fit((X[tri] - m_) / s_, y[tri], C)
        correct += int(np.sum((((X[vai] - m_) / s_) @ w_ + b_ >= 0)
                               == y[vai]))
    print(f"SVM C={C}: margin {1/np.linalg.norm(w):.2f}  "
          f"xi>0.01 rows {int(np.sum(xi > 0.01))}  "
          f"train acc {acc(Z[itr], y[itr], w, b):.4f}  "
          f"CV acc {correct/len(itr):.4f}")
w, b = svm_fit(Z[itr], y[itr], 0.1)  # CV-chosen C
print(f"chosen C=0.1: w {np.round(w, 3)} b {b:.3f}  "
      f"test acc (scored once) {acc(Z[ite], y[ite], w, b):.4f}")
for C in (0.01, 0.1, 1.0):  # illustration only, not selection
    w, b = svm_fit(X[itr], y[itr], C)
    print(f"SVM raw units C={C}: test acc {acc(X[ite], y[ite], w, b):.4f}")

def mlp(H=8, seed=5, epochs=1500, lr=0.2, wd=0.01):
    """One-hidden-layer tanh network, log-loss, weight decay wd."""
    r = np.random.default_rng(seed)
    W1 = r.normal(0, 0.7, (3, H)); b1 = np.zeros(H)
    W2 = r.normal(0, 0.7, (H, 1)); b2 = np.zeros(1)
    Ztr, ytr = Z[itr], y[itr].reshape(-1, 1).astype(float)
    for _ in range(epochs):
        h = np.tanh(Ztr @ W1 + b1)
        p = 1 / (1 + np.exp(-(h @ W2 + b2)))
        d_eta = (p - ytr) / len(ytr)
        dW2 = h.T @ d_eta + wd * W2; db2 = d_eta.sum(0)
        dh = (d_eta @ W2.T) * (1 - h ** 2)
        dW1 = Ztr.T @ dh + wd * W1; db1 = dh.sum(0)
        W1 -= lr * dW1; b1 -= lr * db1; W2 -= lr * dW2; b2 -= lr * db2
    def pred(Zz):
        h = np.tanh(Zz @ W1 + b1)
        return (1 / (1 + np.exp(-(h @ W2 + b2)))).ravel()
    return pred

for H, wd in ((2, 0.001), (8, 0.0), (8, 0.01), (32, 0.0), (32, 0.01)):
    pr = mlp(H=H, wd=wd)
    print(f"MLP H={H} wd={wd}: train acc "
          f"{np.mean((pr(Z[itr]) >= .5) == y[itr]):.4f}  test acc "
          f"{np.mean((pr(Z[ite]) >= .5) == y[ite]):.4f}  test Brier "
          f"{np.mean((pr(Z[ite]) - y[ite])**2):.4f}")
for s in range(5):  # report every seed, not just the best
    pr = mlp(H=8, seed=s, wd=0.01)
    print(f"MLP H=8 wd=0.01 seed {s}: test acc "
          f"{np.mean((pr(Z[ite]) >= .5) == y[ite]):.4f}")
