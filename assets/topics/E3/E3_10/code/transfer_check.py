# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
# numpy 1.26.4, statsmodels 0.15.0). Run from the topic folder.
import numpy as np, pandas as pd, statsmodels.api as sm
d = pd.read_csv("data/flood_warning_synthetic.csv")
print("rows:", len(d), "missing:", int(d.isna().sum().sum()),
      "flooded=1:", int(d.flooded.sum()))
y, s = d.flooded.to_numpy(), d.score.to_numpy()
for t in (0.2, 0.25, 0.3, 0.5):           # flag if score >= t
    pred = s >= t
    TP = int((pred & (y == 1)).sum()); FP = int((pred & (y == 0)).sum())
    FN = int((~pred & (y == 1)).sum()); TN = int((~pred & (y == 0)).sum())
    print(f"t={t:.2f} flagged {TP+FP} TP {TP} FP {FP} FN {FN} "
          f"TN {TN} cost {FP + 4*FN}")
cap = np.sort(s)[::-1][59]                # capacity: 60 warnings
print(f"capacity threshold {cap:.4f} flags >= {(s >= cap).sum()}, "
      f"> {(s > cap).sum()}")
edges = [0, 0.2, 0.3, 0.45, 0.6, 1.01]    # bins [a, b)
for a, b in zip(edges[:-1], edges[1:]):
    m = (s >= a) & (s < b)
    print(f"bin [{a},{b}) n {m.sum()} mean pred {s[m].mean():.3f} "
          f"observed {y[m].mean():.3f}")
fit = (d.half == "fit").to_numpy()        # rows 1-150 only
sc = np.clip(s, 1e-6, 1 - 1e-6)
lp = np.log(sc / (1 - sc))
platt = sm.Logit(y[fit], sm.add_constant(lp[fit])).fit(disp=0)
print(f"Platt intercept {platt.params[0]:.3f} "
      f"slope {platt.params[1]:.3f}")
p_platt = 1 / (1 + np.exp(-(platt.params[0] + platt.params[1] * lp)))
ev = ~fit
print(f"eval Brier raw {np.mean((s[ev]-y[ev])**2):.4f} "
      f"Platt {np.mean((p_platt[ev]-y[ev])**2):.4f}")
