# Centring the predictor: AI-generated, checked by running.
import sys, numpy, pandas, scipy
from scipy import stats
print("Python", sys.version.split()[0], "numpy", numpy.__version__,
      "pandas", pandas.__version__, "scipy", scipy.__version__)
d = pandas.read_csv("data/study_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
r0 = stats.linregress(d.study_hours, d.quiz_marks)
r5 = stats.linregress(d.study_hours - 5, d.quiz_marks)
rm = stats.linregress(d.study_hours - d.study_hours.mean(), d.quiz_marks)
print(f"raw:       a = {r0.intercept:.4f}  b = {r0.slope:.4f}")
print(f"centre 5:  a* = {r5.intercept:.4f}  b = {r5.slope:.4f}")
print(f"centre mean: a* = {rm.intercept:.4f} (= mean y {d.quiz_marks.mean():.4f})")
