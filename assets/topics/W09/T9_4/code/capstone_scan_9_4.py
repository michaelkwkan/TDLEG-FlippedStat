# AI-generated code, checked by running (Topic 9.4, synthetic data only)
import numpy as np
import pandas as pd
from scipy import stats

waits = pd.read_csv("data/pilot_waits_synthetic.csv")  # blank -> NaN
scan = pd.read_csv("data/source_scan_synthetic.csv")
print("waits rows =", len(waits), "missing wait_min =",
      int(waits.wait_min.isna().sum()), "valid n =",
      int(waits.wait_min.notna().sum()))
print("scan rows =", len(scan), "missing pinpoint =",
      int(scan.pinpoint_found.isna().sum()), "missing minutes =",
      int(scan.minutes_to_check.isna().sum()))
w = waits.wait_min.dropna()
print("wait mean =", w.mean(), "sd ddof=1 =", w.std(),
      "sd ddof=0 =", w.std(ddof=0), "median =", w.median())
print("quartiles (linear) =", w.quantile([0.25, 0.75]).tolist())
print(waits.groupby("period").wait_min.agg(["count", "mean", "std"]))
peak = waits.loc[waits.period == "peak", "wait_min"].dropna()
off = waits.loc[waits.period == "off_peak", "wait_min"].dropna()
# Welch two-sample t interval (unpooled; equal_var=False)
res = stats.ttest_ind(peak, off, equal_var=False)
print("Welch diff =", peak.mean() - off.mean(), "95% CI =",
      res.confidence_interval(0.95))
kept = int((scan.verdict == "kept").sum())
print("kept =", kept, "of", len(scan))
print(pd.crosstab(scan.role, scan.verdict))
# Wilson score interval for the kept proportion (named method)
print("Wilson 95% CI =", stats.binomtest(kept, len(scan)).proportion_ci(
    0.95, method="wilson"))
print("minutes median =", scan.minutes_to_check.median(),
      "quartiles =", scan.minutes_to_check.quantile([0.25, 0.75]).tolist())
