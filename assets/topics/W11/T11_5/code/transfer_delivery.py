# Topic 11.5 method transfer: delivery times, same referees.
# AI-generated code, checked by running (Python 3.12.3,
# pandas 2.1.4, numpy 1.26.4, statsmodels 0.15.0).
# Run from the topic folder: python code/transfer_delivery.py
import numpy as np
import pandas as pd
import statsmodels.api as sm

d = pd.read_csv("data/transfer_delivery_synthetic.csv")
print("rows:", len(d), " cols:", d.shape[1])
print("missing per column:")
print(d.isna().sum().to_string())
specs = [["distance_km"], ["distance_km", "parcels"],
         ["distance_km", "parcels", "traffic_z"],
         ["distance_km", "parcels", "traffic_z",
          "vehicle_age_yr"]]
fits = [sm.OLS(d.delivery_min,
               sm.add_constant(d[c])).fit()
        for c in specs]                       # same rows

def cv_rmse(cols):            # 5 folds: row number mod 5
    fold = np.arange(len(d)) % 5; sq = []
    for k in range(5):
        tr, te = fold != k, fold == k
        m = sm.OLS(d.delivery_min[tr],
                   sm.add_constant(d[cols][tr])).fit()
        pred = m.predict(sm.add_constant(d[cols][te],
                                         has_constant="add"))
        sq.extend((d.delivery_min[te] - pred) ** 2)
    return float(np.sqrt(np.mean(sq)))

for i, (cols, m) in enumerate(zip(specs, fits), 1):
    print(f"T{i} p={len(cols)+1} RSS={m.ssr:.1f} "
          f"R2={m.rsquared:.3f} adjR2={m.rsquared_adj:.3f} "
          f"AIC={m.aic:.1f} BIC={m.bic:.1f} "
          f"cvRMSE={cv_rmse(cols):.3f}")
print("Nested F tests (compare_f_test):")
for a, b in [(1, 2), (1, 3)]:
    F, p, q = fits[b].compare_f_test(fits[a])
    print(f"T{a+1}->T{b+1}: F({int(q)},{int(fits[b].df_resid)})"
          f"={F:.3f} p={p:.4g}")
