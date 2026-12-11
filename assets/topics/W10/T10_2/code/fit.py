# Least squares fit: AI-generated, checked by running.
import sys, numpy, pandas, scipy
from scipy import stats
print("Python", sys.version.split()[0], "numpy", numpy.__version__,
      "pandas", pandas.__version__, "scipy", scipy.__version__)
d = pandas.read_csv("data/study_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
print("x range:", d.study_hours.min(), d.study_hours.max(),
      "y range:", d.quiz_marks.min(), d.quiz_marks.max())
res = stats.linregress(d.study_hours, d.quiz_marks)
print(f"a (marks) = {res.intercept:.4f}  b (marks/hour) = {res.slope:.4f}")
sse = ((d.quiz_marks - (res.intercept + res.slope*d.study_hours))**2).sum()
print(f"SSE = {sse:.2f}  r = {res.rvalue:.4f}")
print(f"sx (pandas, ddof=1) = {d.study_hours.std():.4f}",
      f"sy = {d.quiz_marks.std():.4f}")
