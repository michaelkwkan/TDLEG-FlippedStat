import numpy as np
import pandas as pd

df = pd.read_csv("data/schools_synthetic.csv")
xcols = ["study_hours", "prior_score", "q1", "q2", "q3", "q4", "q5", "q6"]
print("rows:", len(df), "schools:", df["school"].nunique())
print("missing per column:\n", df.isna().sum().to_string())

def fit_predict(tr, te, alpha):
    # Pipeline fitted on training rows only: median impute, then scale
    # (sd with ddof=1, matching R), then ridge on centred y.
    med = tr[xcols].median()
    Xtr = tr[xcols].fillna(med)
    mu, sd = Xtr.mean(), Xtr.std(ddof=1)
    Ztr = ((Xtr - mu) / sd).to_numpy()
    Zte = ((te[xcols].fillna(med) - mu) / sd).to_numpy()
    ytr = tr["score"].to_numpy()
    beta = np.linalg.solve(Ztr.T @ Ztr + alpha * np.eye(len(xcols)),
                           Ztr.T @ (ytr - ytr.mean()))
    return ytr.mean() + Zte @ beta

alphas = [0.1, 1, 10, 100, 1000]
outer, inner_best = [], []
for k in sorted(df["outer_fold"].unique()):
    te = df[df["outer_fold"] == k]
    tr = df[df["outer_fold"] != k]
    schools = sorted(tr["school"].unique())  # inner folds by school
    scores = []
    for a in alphas:
        errs = []
        for j in range(4):
            val_schools = schools[j::4]
            va = tr[tr["school"].isin(val_schools)]
            tr_in = tr[~tr["school"].isin(val_schools)]
            errs.append(va["score"].to_numpy() - fit_predict(tr_in, va, a))
        scores.append(np.sqrt(np.mean(np.concatenate(errs) ** 2)))
    best = int(np.argmin(scores))
    pred = fit_predict(tr, te, alphas[best])
    rmse = np.sqrt(np.mean((te["score"].to_numpy() - pred) ** 2))
    outer.append(rmse)
    inner_best.append(scores[best])
    print(f"outer fold {k}: {te['school'].nunique()} schools, "
          f"chosen alpha {alphas[best]}, inner-best RMSE {scores[best]:.4f}, "
          f"outer RMSE {rmse:.4f}")
print(f"outer mean RMSE {np.mean(outer):.4f} "
      f"(fold range {min(outer):.4f} to {max(outer):.4f})")
print(f"inner-best mean RMSE {np.mean(inner_best):.4f} (do not report this)")
print("fits: 5 outer x (4 inner x 5 alphas + 1 refit) = 105")
