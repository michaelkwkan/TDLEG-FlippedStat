# AI-generated code, checked by running (Topic 9.7, synthetic data only)
import platform
import numpy as np
import pandas as pd
import scipy
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

print("Python", platform.python_version(), "| scipy", scipy.__version__,
      "| pandas", pd.__version__, "| numpy", np.__version__)
heat = pd.read_csv("data/heat_demand_synthetic.csv")
print("n =", len(heat), "missing temp =", heat.temp_c.isna().sum(),
      "missing demand =", heat.demand_index.isna().sum())
print("pearsonr:", stats.pearsonr(heat.temp_c, heat.demand_index))
print("spearmanr:", stats.spearmanr(heat.temp_c, heat.demand_index))
plt.scatter(heat.temp_c, heat.demand_index)
plt.xlabel("Temperature (deg C)"); plt.ylabel("Demand index")
app = pd.read_csv("data/applicants60_synthetic.csv")
adm = app[app.entrance_x >= 55]
print("applicants n =", len(app), "admitted n =", len(adm))
print("r full =", stats.pearsonr(app.entrance_x, app.performance_y)[0])
print("r admitted =", stats.pearsonr(adm.entrance_x, adm.performance_y)[0])
print("SD x full (ddof=1) =", app.entrance_x.std(ddof=1),
      "SD x admitted =", adm.entrance_x.std(ddof=1))
print("numpy std default ddof=0 =", np.std(app.entrance_x))
cloud = pd.read_csv("data/base_cloud_synthetic.csv")
base = cloud[cloud.kind == "base"]
both = pd.concat([base, cloud[cloud.kind == "aligned_far"]])
print("base r =", stats.pearsonr(base.x, base.y)[0],
      "with far point r =", stats.pearsonr(both.x, both.y)[0])
print("base rho =", stats.spearmanr(base.x, base.y)[0],
      "with far point rho =", stats.spearmanr(both.x, both.y)[0])
