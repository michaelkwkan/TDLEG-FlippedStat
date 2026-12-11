# Topic 11.5 follow-ups: sequential anova and shuffled folds.
# AI-generated code, checked by running (Python 3.12.3,
# pandas 2.1.4, numpy 1.26.4, statsmodels 0.15.0).
# Run from the topic folder: python code/followup_checks.py
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.anova import anova_lm

d = pd.read_csv("data/quiz_models_synthetic.csv")
specs = [["x1"], ["x1", "x2"], ["x1", "x2", "x3"],
         ["x1", "x2", "x3", "x4", "x5"]]
fits = [sm.OLS(d.score, sm.add_constant(d[c])).fit()
        for c in specs]
print("Sequential anova_lm(m1, m2, m3, m4): one shared")
print("denominator, from the largest model M4:")
print(anova_lm(*fits).round(3).to_string())
rng = np.random.default_rng(7)    # shuffled folds need a seed
fold = rng.permutation(len(d)) % 5

def cv_rmse(cols):
    sq = []
    for k in range(5):
        tr, te = fold != k, fold == k
        m = sm.OLS(d.score[tr],
                   sm.add_constant(d[cols][tr])).fit()
        pred = m.predict(sm.add_constant(d[cols][te],
                                         has_constant="add"))
        sq.extend((d.score[te] - pred) ** 2)
    return float(np.sqrt(np.mean(sq)))

print("CV RMSE, shuffled folds (numpy seed 7):")
for i, cols in enumerate(specs, 1):
    print(f"M{i} cvRMSE={cv_rmse(cols):.3f}")
