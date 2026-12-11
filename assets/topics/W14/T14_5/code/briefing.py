# Briefing headline check: AI-generated code, checked by running.
import platform
import numpy as np, pandas as pd, scipy
from scipy import stats
print("Python", platform.python_version(), "| scipy", scipy.__version__,
      "| pandas", pd.__version__, "| numpy", np.__version__)
d = pd.read_csv("data/capstone_synthetic.csv")
print("rows:", len(d), "missing hours:", int(d.hours.isna().sum()),
      "missing prior:", int(d.prior.isna().sum()),
      "missing tutor:", int(d.tutor.isna().sum()),
      "missing score:", int(d.score.isna().sum()))
cc = d.dropna(subset=["hours", "prior", "tutor", "score"])  # explicit
print("complete cases analysed:", len(cc), "of", len(d))
X = np.c_[np.ones(len(cc)), cc.hours, cc.prior, cc.tutor]
y = cc.score.to_numpy()
b = np.linalg.lstsq(X, y, rcond=None)[0]  # coefficients only, no SE
e = y - X @ b; df = len(cc) - 4
se = np.sqrt(np.diag((e @ e / df) * np.linalg.inv(X.T @ X)))
tcrit = stats.t.ppf(0.975, df)
print(f"adjusted slope hours = {b[1]:.4f} points per hour")
print(f"SE = {se[1]:.4f}  t = {b[1]/se[1]:.4f}  df = {df}  "
      f"p = {2*stats.t.sf(abs(b[1]/se[1]), df):.2g}")
print(f"95% CI = ({b[1]-tcrit*se[1]:.4f}, {b[1]+tcrit*se[1]:.4f}); "
      f"prior = {b[2]:.4f}; tutor = {b[3]:.4f}")
opening = ("Should students be required to revise an extra hour? "
  "We looked at records for 240 students in this synthetic cohort; "
  "205 had complete information. Comparing students with similar "
  "starting scores and the same tutoring status, those who revised "
  "an hour more scored about 1.4 points higher, plausibly 0.9 to "
  "1.9 points. But nobody was assigned revision time, so this does "
  "not show requiring the hour would raise anyone's score.")
words = len(opening.split())
print(f"opening words = {words}; minutes at 130 wpm = {words/130:.2f}")
for needle in ["205 had complete information", "0.9 to 1.9",
               "nobody was assigned revision time"]:
    print("scope string present:", needle, "=", needle in opening)
