# Method transfer (cycling): AI-generated, checked by running.
import sys, numpy, pandas, scipy
from scipy import stats
print("Python", sys.version.split()[0], "numpy", numpy.__version__,
      "pandas", pandas.__version__, "scipy", scipy.__version__)
d = pandas.read_csv("data/cycling_transfer_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
print("x range:", d.training_hours.min(), d.training_hours.max())
res = stats.linregress(d.training_hours, d.time_10km_min)
print(f"a (min) = {res.intercept:.4f}  b (min/hour) = {res.slope:.4f}")
print(f"b per minute of training = {res.slope/60:.5f}")
print(f"r = {res.rvalue:.4f}")
