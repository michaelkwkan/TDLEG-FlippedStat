# AI-generated code, checked by running. Topic 2.3 types of study.
# Run from this topic folder: python3 code/design_claims.py
import sys, numpy as np, pandas as pd
print("Python", sys.version.split()[0], "| pandas", pd.__version__,
      "| numpy", np.__version__)
rng = np.random.default_rng(20261210)
d = pd.read_csv("data/design_population_synthetic.csv")  # synthetic data
print("rows:", len(d), "missing prior_score:", int((d.prior_score == -99).sum()))
print("census observed pass %:", 100 * d.observed_pass.mean())
s = d.iloc[rng.choice(len(d), 50, replace=False)]        # random sample
print("random sample n=50 pass %:", 100 * s.observed_pass.mean())
obs = d.groupby("app_selfchosen").observed_pass.mean()   # 0 = no app, 1 = app
print("observational no-app/app %:", 100*obs[0], 100*obs[1],
      "diff pp:", 100 * (obs[1] - obs[0]))
for p in ["strong", "weak"]:                             # within preparation
    m = d[d.preparation == p].groupby("app_selfchosen").observed_pass.mean()
    print(p, "observational diff pp:", 100 * (m[1] - m[0]))
d["assigned"] = rng.permutation([0]*200 + [1]*200)       # randomised experiment
d["pass_rct"] = np.where(d.assigned == 1, d.pass_if_app, d.pass_if_no_app)
rct = d.groupby("assigned").pass_rct.mean()
print("randomised no-app/app %:", 100*rct[0], 100*rct[1],
      "diff pp:", 100 * (rct[1] - rct[0]))
print("true effect in simulation pp:",
      100 * (d.pass_if_app - d.pass_if_no_app).mean())
print("strong share, self-chosen app %:",
      100 * (d[d.app_selfchosen == 1].preparation == "strong").mean(),
      "assigned app %:",
      100 * (d[d.assigned == 1].preparation == "strong").mean())
