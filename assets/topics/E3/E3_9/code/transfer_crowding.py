"""Method transfer (Topic E3.9): SVM + MLP on crowding data.
AI-generated code, checked by running (Python 3.12.3, numpy 1.26.4,
pandas 2.1.4, scipy 1.11.4; scikit-learn not installed, manual fits
as in code/svm_nn.py). Run: python3 code/transfer_crowding.py"""
import platform
import numpy as np
import pandas as pd
from scipy.optimize import minimize

print("Python", platform.python_version(), "| numpy", np.__version__)
d = pd.read_csv("data/transfer_crowding_synthetic.csv")
print(f"rows: {len(d)}  missing cells: {int(d.isna().sum().sum())}  "
      f"crowded: {int(d.crowded.sum())}")
X = d[["rain", "peak", "queue"]].to_numpy(float); y = d.crowded.to_numpy()
itr = np.where(d.split == "train")[0]; ite = np.where(d.split == "test")[0]
fold = d.fold.to_numpy()
print(f"train rows: {len(itr)}  test rows: {len(ite)}  majority "
      f"baseline test acc: {max(y[ite].mean(), 1-y[ite].mean()):.4f}")
mu, sd = X[itr].mean(0), X[itr].std(0, ddof=1); Z = (X - mu) / sd

def svm_fit(Ztr, ytr, C):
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

cv = {}
for C in (0.01, 0.1, 1.0):
    correct = 0
    for k in range(1, 6):
        tri, vai = itr[fold[itr] != k], itr[fold[itr] == k]
        m_, s_ = X[tri].mean(0), X[tri].std(0, ddof=1)
        w_, b_ = svm_fit((X[tri] - m_) / s_, y[tri], C)
        correct += int(np.sum((((X[vai] - m_) / s_) @ w_ + b_ >= 0)
                               == y[vai]))
    cv[C] = correct / len(itr)
    print(f"SVM C={C}: CV acc {cv[C]:.4f}")
best_c = max(cv, key=lambda c: (cv[c], -c))
w, b = svm_fit(Z[itr], y[itr], best_c)
print(f"chosen C={best_c}: margin {1/np.linalg.norm(w):.2f}  "
      f"test acc (scored once) {np.mean((Z[ite]@w+b>=0)==y[ite]):.4f}")

def mlp(H=8, seed=0, epochs=1500, lr=0.2, wd=0.01):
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

for s in range(5):
    pr = mlp(seed=s)
    print(f"MLP H=8 wd=0.01 seed {s}: test acc "
          f"{np.mean((pr(Z[ite]) >= .5) == y[ite]):.4f}")
