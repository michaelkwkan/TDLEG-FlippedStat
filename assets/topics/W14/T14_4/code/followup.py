# Follow-ups: AI-generated, checked by running.
import sys, numpy, pandas, scipy
from scipy import stats
print("Python", sys.version.split()[0],
      "scipy", scipy.__version__)
d = pandas.read_csv("data/capstone_synthetic.csv")
cc = d.dropna(subset=["hours", "prior", "tutor", "score"])
def ols(cols):
    X = numpy.column_stack([numpy.ones(len(cc))] + cols)
    b = numpy.linalg.lstsq(X, cc.score, rcond=None)[0]
    return b, cc.score.to_numpy() - X @ b, X
bc, _, _ = ols([cc.hours])
ba, e, X = ols([cc.hours, cc.prior, cc.tutor])
print(f"crude slope = {bc[1]:.4f}  "
      f"adjusted slope = {ba[1]:.4f}")
sw = stats.shapiro(e)
print(f"residual Shapiro-Wilk W = {sw.statistic:.4f} "
      f"p = {sw.pvalue:.4f}")
hat = numpy.einsum("ij,jk,ik->i", X,
                   numpy.linalg.inv(X.T @ X), X)
print(f"max leverage = {hat.max():.4f}  "
      f"rows above 2p/n = {int((hat > 2*4/len(cc)).sum())}")
