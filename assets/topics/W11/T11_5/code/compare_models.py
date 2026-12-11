# Topic 11.5: compare nested models M1-M4 on the same 120 rows.
# AI-generated code, checked by running (Python 3.12.3,
# pandas 2.1.4, numpy 1.26.4, statsmodels 0.15.0).
# Run from the topic folder: python code/compare_models.py
import numpy as np
import pandas as pd
import statsmodels.api as sm

d = pd.read_csv("data/quiz_models_synthetic.csv")
print("rows:", len(d), " cols:", d.shape[1])
print("missing per column:")
print(d.isna().sum().to_string())
specs = [["x1"], ["x1", "x2"], ["x1", "x2", "x3"],
         ["x1", "x2", "x3", "x4", "x5"]]
# OLS has NO intercept unless add_constant() adds one;
# R lm() includes an intercept by default.
fits = [sm.OLS(d.score, sm.add_constant(d[c])).fit()
        for c in specs]                       # same rows

def cv_rmse(cols):            # 5 folds: row number mod 5
    fold = np.arange(len(d)) % 5; sq = []
    for k in range(5):
        tr, te = fold != k, fold == k
        m = sm.OLS(d.score[tr],
                   sm.add_constant(d[cols][tr])).fit()
        pred = m.predict(sm.add_constant(d[cols][te],
                                         has_constant="add"))
        sq.extend((d.score[te] - pred) ** 2)
    return float(np.sqrt(np.mean(sq)))

for i, (cols, m) in enumerate(zip(specs, fits), 1):
    print(f"M{i} p={len(cols)+1} RSS={m.ssr:.1f} "
          f"R2={m.rsquared:.3f} adjR2={m.rsquared_adj:.3f} "
          f"AIC={m.aic:.1f} BIC={m.bic:.1f} "
          f"trainRMSE={np.sqrt(m.ssr / len(d)):.3f} "
          f"cvRMSE={cv_rmse(cols):.3f}")
print("Nested F tests (compare_f_test):")
for a, b in [(0, 1), (1, 2), (1, 3)]:
    F, p, q = fits[b].compare_f_test(fits[a])
    print(f"M{a+1}->M{b+1}: F({int(q)},{int(fits[b].df_resid)})"
          f"={F:.3f} p={p:.4g}")
print("x3 coefficient in M3, t-based 95% CI:")
print(fits[2].conf_int().loc["x3"].to_string())
