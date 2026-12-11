# AI-generated code, checked by running. Topic 2.8 survey overview and bias check.
# Run from this topic folder: python3 code/survey_overview.py
import platform
import numpy as np, pandas as pd
print("Python", platform.python_version(),
      "| pandas", pd.__version__, "| numpy", np.__version__)
d = pd.read_csv("data/w02_survey_synthetic.csv", dtype=str,
                keep_default_na=False)  # raw text: no code is hidden by defaults
print("rows x cols:", d.shape[0], "x", d.shape[1])
print("sleep missing: blank", int((d["sleep_hours"] == "").sum()),
      " unknown", int((d["sleep_hours"] == "unknown").sum()))
print("commute missing: -99 count", int((d["commute_min"] == "-99").sum()))
sleep = pd.to_numeric(d["sleep_hours"], errors="coerce")  # blank/unknown -> NaN
commute = pd.to_numeric(d["commute_min"]).replace(-99, np.nan)  # code -> NaN
print("valid n: sleep", int(sleep.notna().sum()),
      " commute", int(commute.notna().sum()),
      " both", int((sleep.notna() & commute.notna()).sum()))
print(f"sleep h: mean {sleep.mean():.2f} median {sleep.median():.1f} "
      f"sd {sleep.std():.2f} min {sleep.min():.1f} max {sleep.max():.1f}")
print(f"commute min: mean {commute.mean():.2f} median {commute.median():.1f} "
      f"sd {commute.std():.2f} min {commute.min():.0f} max {commute.max():.0f}")
print("sleep quartiles (linear):",
      [round(v, 3) for v in sleep.quantile([.25, .75])])
print(d["faculty"].value_counts().sort_index().to_string())
print(d["year"].value_counts().sort_index().to_string())
print(d["satisfaction_1to5"].value_counts().sort_index().to_string())
print(f"check, wrong mean if -99 kept: "
      f"{pd.to_numeric(d['commute_min']).mean():.2f} (n=60)")
# Note: pandas .std() uses ddof=1 (sample SD); numpy .std() defaults to ddof=0.
