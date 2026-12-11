import numpy as np
import pandas as pd

df = pd.read_csv("data/schools_synthetic.csv")
xcols = ["study_hours", "prior_score", "q1", "q2", "q3", "q4", "q5", "q6"]

# Follow-up 1: school-mean predictor, row-wise folds vs grouped folds.
errs = []
for k in range(5):
    te = df.iloc[np.arange(len(df)) % 5 == k]
    tr = df.iloc[np.arange(len(df)) % 5 != k]
    means = tr.groupby("school")["score"].mean()
    errs.append(te["score"].to_numpy()
                - te["school"].map(means).to_numpy())
print(f"school-mean predictor, row-wise folds RMSE "
      f"{np.sqrt(np.mean(np.concatenate(errs) ** 2)):.4f}")
errs = []
for k in sorted(df["outer_fold"].unique()):
    te = df[df["outer_fold"] == k]
    tr = df[df["outer_fold"] != k]
    errs.append(te["score"].to_numpy() - tr["score"].mean())
print(f"school-mean predictor, grouped folds RMSE "
      f"{np.sqrt(np.mean(np.concatenate(errs) ** 2)):.4f}")

# Follow-up 2: grouped folds, alpha = 10, preprocessing inside the folds
# versus median and scaler fitted once on all rows (leaky).
def grouped_rmse(leaky):
    med_all = df[xcols].median()
    X_all = df[xcols].fillna(med_all)
    mu_all, sd_all = X_all.mean(), X_all.std(ddof=1)
    errs = []
    for k in sorted(df["outer_fold"].unique()):
        te = df[df["outer_fold"] == k]
        tr = df[df["outer_fold"] != k]
        if leaky:
            med, mu, sd = med_all, mu_all, sd_all
        else:
            med = tr[xcols].median()
            Xtr0 = tr[xcols].fillna(med)
            mu, sd = Xtr0.mean(), Xtr0.std(ddof=1)
        Ztr = ((tr[xcols].fillna(med) - mu) / sd).to_numpy()
        Zte = ((te[xcols].fillna(med) - mu) / sd).to_numpy()
        ytr = tr["score"].to_numpy()
        beta = np.linalg.solve(Ztr.T @ Ztr + 10 * np.eye(len(xcols)),
                               Ztr.T @ (ytr - ytr.mean()))
        errs.append(te["score"].to_numpy() - (ytr.mean() + Zte @ beta))
    return np.sqrt(np.mean(np.concatenate(errs) ** 2))

print(f"grouped alpha=10, preprocessing inside folds RMSE "
      f"{grouped_rmse(False):.4f}")
print(f"grouped alpha=10, preprocessing on all data (leaky) RMSE "
      f"{grouped_rmse(True):.4f}")
