# Audit defaults explicitly: recode missing codes first.
# Run from the topic folder: python3 code/audit_defaults.py
import platform
import numpy as np
import pandas as pd

print("Python", platform.python_version())
d = pd.read_csv("data/w02_survey_synthetic.csv",
                na_values=["unknown"])
d["commute_min"] = d["commute_min"].replace(-99, np.nan)
print("rows in file:", len(d))
print("missing sleep_hours:",
      int(d["sleep_hours"].isna().sum()))
print("missing commute_min:",
      int(d["commute_min"].isna().sum()))
both = d[["sleep_hours", "commute_min"]].notna().all(axis=1)
print("valid n sleep / commute / both:",
      int(d["sleep_hours"].notna().sum()), "/",
      int(d["commute_min"].notna().sum()), "/",
      int(both.sum()))
x = d["commute_min"]
print(f"commute mean (min): {x.mean():.2f}")
print(f"commute sample SD, ddof=1 (min): "
      f"{x.std(ddof=1):.2f}")
print(f"commute Q1, linear (min): {x.quantile(0.25):.2f}")
print(f"sleep mean, subset deletion: "
      f"{d['sleep_hours'].mean():.2f}")
print(f"sleep mean, complete-case: "
      f"{d.loc[both, 'sleep_hours'].mean():.2f}")
o = d.sort_values(["commute_min", "id"],
                  na_position="last")
five = [int(v) for v in o["commute_min"].head(5)]
print("five smallest valid commutes:",
      ", ".join(map(str, five)))
