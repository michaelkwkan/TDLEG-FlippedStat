import numpy as np
import pandas as pd

df = pd.read_csv("data/clinics_transfer_synthetic.csv")
xcols = ["age", "bmi", "q1", "q2", "q3", "q4"]
print("rows:", len(df), "clinics:", df["clinic"].nunique())
print("missing bmi:", int(df["bmi"].isna().sum()))

def fit_predict(tr, te, alpha):
    med = tr[xcols].median()
    Xtr = tr[xcols].fillna(med)
    mu, sd = Xtr.mean(), Xtr.std(ddof=1)
    Ztr = ((Xtr - mu) / sd).to_numpy()
    Zte = ((te[xcols].fillna(med) - mu) / sd).to_numpy()
    ytr = tr["risk_score"].to_numpy()
    beta = np.linalg.solve(Ztr.T @ Ztr + alpha * np.eye(len(xcols)),
                           Ztr.T @ (ytr - ytr.mean()))
    return ytr.mean() + Zte @ beta

alphas = [0.1, 1, 10, 100, 1000]
outer, inner_best = [], []
for k in sorted(df["outer_fold"].unique()):
    te = df[df["outer_fold"] == k]
    tr = df[df["outer_fold"] != k]
    clinics = sorted(tr["clinic"].unique())
    scores = []
    for a in alphas:
        errs = []
        for j in range(3):
            val = clinics[j::3]
            va = tr[tr["clinic"].isin(val)]
            tr_in = tr[~tr["clinic"].isin(val)]
            errs.append(va["risk_score"].to_numpy()
                        - fit_predict(tr_in, va, a))
        scores.append(np.sqrt(np.mean(np.concatenate(errs) ** 2)))
    best = int(np.argmin(scores))
    rmse = np.sqrt(np.mean((te["risk_score"].to_numpy()
                            - fit_predict(tr, te, alphas[best])) ** 2))
    outer.append(rmse)
    inner_best.append(scores[best])
    print(f"outer fold {k}: {te['clinic'].nunique()} clinics, "
          f"chosen alpha {alphas[best]}, outer RMSE {rmse:.4f}")
print(f"outer mean RMSE {np.mean(outer):.4f} "
      f"(fold range {min(outer):.4f} to {max(outer):.4f})")
print(f"inner-best mean RMSE {np.mean(inner_best):.4f} (do not report this)")
print("fits: 4 outer x (3 inner x 5 alphas + 1 refit) = 64")
