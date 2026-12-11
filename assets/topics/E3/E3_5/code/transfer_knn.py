"""Method transfer: clinic recovery kNN, manual Python (synthetic).
AI-generated code, checked by running. Run from the topic folder.
No randomness (fixed folds), so no seed is needed."""
import numpy as np
import pandas as pd

d = pd.read_csv("data/transfer_clinic_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
print("recovered counts 0/1:", int((d.recovered == 0).sum()),
      int((d.recovered == 1).sum()))
X = d[["age_years", "systolic_bp"]].to_numpy(float)
y = d.recovered.to_numpy()
for k in [1, 3, 5, 9, 15, 25, 41]:
    wrong = 0
    for f in np.array_split(np.arange(len(y)), 5):  # blocks of 48
        tr = np.setdiff1d(np.arange(len(y)), f)
        mu, sd = X[tr].mean(0), X[tr].std(0, ddof=1)  # train only
        Ztr, Zte = (X[tr] - mu) / sd, (X[f] - mu) / sd
        dist = np.sqrt(((Zte[:, None, :] - Ztr[None]) ** 2).sum(2))
        nn = np.argsort(dist, axis=1, kind="stable")[:, :k]
        wrong += int(((y[tr][nn].mean(1) > 0.5).astype(int)
                      != y[f]).sum())
    print(f"k={k} CV error={wrong / len(y):.3f}")
