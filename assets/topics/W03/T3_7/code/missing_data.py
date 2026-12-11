# AI-generated code, checked by running (Topic 3.7: missing data)
# Run from the topic folder: python3 code/missing_data.py
import platform, warnings
import numpy as np
import pandas as pd
print("Python", platform.python_version(),
      "| pandas", pd.__version__, "| numpy", np.__version__)
d = pd.read_csv("data/survey_sleep_commute_synthetic.csv",
                dtype=str, keep_default_na=False)  # keep blank/unknown visible
print("rows in file:", len(d))
print("sleep missing (blank or unknown):",
      int(((d.sleep_hours == "") | (d.sleep_hours == "unknown")).sum()))
print("commute missing (code -99):", int((d.commute_min == "-99").sum()))
sleep = pd.to_numeric(d.sleep_hours, errors="coerce")   # blank/unknown -> NaN
commute = pd.to_numeric(d.commute_min).replace(-99, np.nan)
print("pandas sleep.mean() (skipna=True by default):", round(sleep.mean(), 2),
      "| analysed n from sleep.count():", int(sleep.count()))
print("numpy np.mean(sleep.to_numpy()):", np.mean(sleep.to_numpy()),
      "| np.nanmean(sleep):", round(np.nanmean(sleep), 2))
cc = sleep.notna() & commute.notna()
print("complete cases (both valid):", int(cc.sum()))
def summ(x, label):
    print(f"{label}: n = {int(x.count())}, mean = {x.mean():.2f}, "
          f"median = {x.median():.1f}, sd = {x.std():.3f}")  # std: ddof=1
summ(sleep, "available-case sleep (h)  ")
summ(commute, "available-case commute (min)")
summ(sleep[cc], "complete-case sleep (h)   ")
summ(commute[cc], "complete-case commute (min)")
tot = sleep.sum()
print(f"sleep sensitivity bounds, missing in [4, 10] h: "
      f"[{(tot + 16) / 60:.2f}, {(tot + 40) / 60:.2f}]")
filled = sleep.fillna(sleep.mean())  # audit only, not advice
print(f"mean-fill audit: sd {sleep.std():.3f} (n=56) -> {filled.std():.3f} "
      f"(n=60); naive SE {sleep.std() / np.sqrt(56):.3f} -> "
      f"{filled.std() / np.sqrt(60):.3f}")
print("numpy std ddof=0 vs ddof=1:",
      round(np.nanstd(sleep, ddof=0), 3), round(np.nanstd(sleep, ddof=1), 3))
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    print("np.nanmean of all-missing:", np.nanmean([np.nan, np.nan]),
          "| warning:", str(w[0].message) if w else "none")
