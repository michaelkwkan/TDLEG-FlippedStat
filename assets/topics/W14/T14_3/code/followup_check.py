# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
# numpy 1.26.4, scipy 1.11.4). Follow-ups 1-2, same synthetic file.
import numpy as np, pandas as pd
from scipy import stats
d = pd.read_csv("data/capstone_synthetic.csv")
cc = d.dropna(subset=["score", "hours", "prior", "tutor"])
def slope(X, y):
    b = np.linalg.lstsq(X, y, rcond=None)[0]; return b, y - X @ b
y = cc.score.to_numpy(); one = np.ones(len(cc))
crude, _ = slope(np.c_[one, cc.hours], y)
b, r = slope(np.c_[one, cc.hours, cc.prior, cc.tutor], y)
d_prior, _ = slope(np.c_[one, cc.hours], cc.prior.to_numpy())
d_tutor, _ = slope(np.c_[one, cc.hours], cc.tutor.to_numpy())
print(f"crude {crude[1]:.3f} = adjusted {b[1]:.3f} + prior {b[2]:.3f}"
      f" x {d_prior[1]:.3f} + tutor {b[3]:.3f} x {d_tutor[1]:.3f}")
print(f"identity check: {b[1] + b[2]*d_prior[1] + b[3]*d_tutor[1]:.3f}")
print(f"residual SD: {np.sqrt(r@r/(len(cc)-4)):.3f}  "
      f"max |residual|: {np.max(np.abs(r)):.3f}")
w, p = stats.shapiro(r)
print(f"Shapiro-Wilk W = {w:.4f}  p = {p:.4f}")
