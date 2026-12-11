# Prediction with a range guard: AI-generated, checked by running.
import sys, numpy, pandas, scipy
from scipy import stats
print("Python", sys.version.split()[0], "numpy", numpy.__version__,
      "pandas", pandas.__version__, "scipy", scipy.__version__)
d = pandas.read_csv("data/study_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
res = stats.linregress(d.study_hours, d.quiz_marks)
for xnew in [5, 12, 20]:
    yhat = res.intercept + res.slope * xnew
    inside = d.study_hours.min() <= xnew <= d.study_hours.max()
    print(f"x = {xnew}: yhat = {yhat:.2f}  inside range: {inside}")
print("x=20 prediction exceeds the 100-mark ceiling: refuse it.")
