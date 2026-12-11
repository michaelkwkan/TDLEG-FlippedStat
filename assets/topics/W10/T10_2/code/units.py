# Rescaling units: AI-generated, checked by running.
import sys, numpy, pandas, scipy
from scipy import stats
print("Python", sys.version.split()[0], "numpy", numpy.__version__,
      "pandas", pandas.__version__, "scipy", scipy.__version__)
d = pandas.read_csv("data/study_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
r1 = stats.linregress(d.study_hours*60, d.quiz_marks)
r2 = stats.linregress(d.study_hours, d.quiz_marks/100)
print(f"b per minute = {r1.slope:.5f}  a = {r1.intercept:.4f}")
print(f"b proportion/hour = {r2.slope:.5f} (= pp/hour x 100)")
print(f"r unchanged: {r1.rvalue:.4f} {r2.rvalue:.4f}")
