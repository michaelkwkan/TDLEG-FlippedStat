#!/usr/bin/env python3
"""Verify every number on Topic 4.7 v1.4 slides; write expected values
and the figure CSVs plotted with \\addplot table.

Data: w02_survey_synthetic.csv (synthetic, 60 rows) in this folder,
plus small exercise datasets defined below. Run from the topic folder:
    python3 data/verify_T4_7_v14.py
"""
import csv
import math
import os
import statistics as st
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
lines = []


def rec(label, value):
    lines.append(f"{label} = {value}")
    print(lines[-1])


def close(a, b, tol=5e-3):
    assert abs(a - b) < tol, (a, b)


rows = list(csv.DictReader(
    open(os.path.join(HERE, "w02_survey_synthetic.csv"))))
assert len(rows) == 60


def ok_sleep(r):
    return r["sleep_hours"] not in ("", "unknown")


def ok_com(r):
    return r["commute_min"] != "-99"


sleep = [float(r["sleep_hours"]) for r in rows if ok_sleep(r)]
sleep_cc = [float(r["sleep_hours"]) for r in rows
            if ok_sleep(r) and ok_com(r)]
com = [float(r["commute_min"]) for r in rows if ok_com(r)]
com_all = [float(r["commute_min"]) for r in rows]
assert (len(sleep), len(sleep_cc), len(com)) == (56, 54, 58)
assert sum(not ok_sleep(r) for r in rows) == 4  # 3 blank + 1 unknown
assert sum(not ok_com(r) for r in rows) == 2    # two -99 codes
rec("rows / sleep valid / commute valid / both valid",
    "60 / 56 / 58 / 54")
close(st.mean(sleep), 6.91); close(st.mean(sleep_cc), 6.93)
rec("sleep mean subset (n=56) / complete-case (n=54)", "6.91 / 6.93")
close(st.mean(com), 45.45); close(st.median(com), 45.5)
close(st.stdev(com), 20.18); close(st.pstdev(com), 20.00)
rec("commute mean / median / sample SD / population SD (n=58)",
    "45.45 / 45.5 / 20.18 / 20.00")
close(math.sqrt(57 / 58), 0.9913)
rec("SD ratio sqrt((n-1)/n), n=58", "0.9913")
q1 = st.quantiles(com, n=4, method="inclusive")[0]
close(q1, 32.5)
rec("commute Q1 linear interpolation (type 7)", "32.5")
# Raw / wrong-default numbers quoted in the audit
close(st.mean(com_all), 40.63)
close(st.pstdev(com_all), 32.54)          # np.std ddof=0, -99 kept
close(st.quantiles(com_all, n=4, method="inclusive")[0], 30.75)
rec("raw code prints mean / np.std ddof=0 / Q1 (n=60)",
    "40.63 / 32.54 / 30.75")
assert sorted(com_all)[:5] == [-99.0, -99.0, 5.0, 6.0, 9.0]
assert sorted(com)[:5] == [5.0, 6.0, 9.0, 12.0, 17.0]
rec("sorted head raw / five smallest valid",
    "-99, -99, 5, 6, 9 / 5, 6, 9, 12, 17")
assert Counter(com)[34.0] == 4 and Counter(com)[91.0] == 2
assert sorted(com)[-3:] == [77.0, 91.0, 91.0]
rec("ties: 34 occurs / 91 occurs; largest three", "4 / 2; 77, 91, 91")
rec("rows dropped any-column / sleep-valid rows lost", "6 / 2")

# Exercise datasets (separate from worked examples)
x = [2, 4, 4, 4, 5, 5, 7, 9]
close(st.pstdev(x), 2.00); close(st.stdev(x), 2.14)
rec("exercise 1 population SD / sample SD", "2.00 / 2.14")
rec("exercise 2 complete-case rows, 3 of 20 incomplete", 20 - 3)
library = [96, 142, 88, 142, 121, 105, 142, 77]
assert sorted(library, reverse=True)[:5] == [142, 142, 142, 121, 105]
assert Counter(library)[142] == 3
rec("exercise 4 five longest library stays (min), 142 tied x3",
    "142, 142, 142, 121, 105")
# exercise 5: 40 valid values summing to 1528, plus two -99 codes
valid_sum, valid_n = 1528, 40
close(valid_sum / valid_n, 38.20)
close((valid_sum - 198) / 42, 31.67)
rec("exercise 5 mean valid (n=40) / sentinel kept (n=42)",
    "38.20 / 31.67")

# Tool behaviour actually executed (pandas / NumPy defaults)
import numpy as np
import pandas as pd

survey = os.path.join(HERE, "w02_survey_synthetic.csv")
raw = pd.read_csv(survey)
assert raw["sleep_hours"].dtype == object       # 'unknown' -> text
assert len(raw.dropna()) == 57                  # only 3 blanks go
assert len(raw.dropna(subset=["sleep_hours"])) == 57
rec("raw pandas sleep dtype / dropna rows / subset rows",
    "text / 57 / 57")
try:
    raw.dropna()["sleep_hours"].mean()
    raise AssertionError("raw sleep mean should raise TypeError")
except TypeError:
    rec("raw pandas sleep mean", "TypeError (text column)")
xc = raw["commute_min"].dropna()
assert len(xc) == 60
close(xc.mean(), 40.63); close(np.std(xc), 32.54)
close(xc.quantile(0.25), 30.75)
rec("raw audit code n / mean / np.std / Q1", "60 / 40.63 / 32.54 / 30.75")
d = pd.read_csv(survey, na_values=["unknown"])
d["commute_min"] = d["commute_min"].replace(-99, np.nan)
assert len(d.dropna()) == 54
assert len(d.dropna(subset=["sleep_hours"])) == 56
close(d.dropna()["sleep_hours"].mean(), 6.93)
close(d.dropna(subset=["sleep_hours"])["sleep_hours"].mean(), 6.91)
rec("recoded dropna rows+mean / subset rows+mean",
    "54, 6.93 / 56, 6.91")
# defaults quoted on slides
assert np.isnan(np.percentile([1.0, np.nan], 25))
close(pd.Series([1.0, np.nan]).quantile(0.25), 1.0)
assert pd.DataFrame({"g": [1, None], "v": [1, 2]}).groupby("g")[
    "v"].sum().sum() == 1                       # missing key dropped
rec("defaults: np.percentile NaN / pandas quantile / groupby",
    "NaN / 1.0 / missing-key row dropped")
# scatterplot points with both coordinates present
assert int(d[["sleep_hours", "commute_min"]].notna().all(axis=1).sum()) == 54
rec("scatterplot points plotted (both valid)", 54)

# Figure CSVs (plotted via \addplot table; no hand-typed coordinates)
with open(os.path.join(HERE, "fig_sample_sizes.csv"), "w",
          newline="") as f:
    w = csv.writer(f); w.writerow(["idx", "n"])
    for i, n in enumerate([56, 58, 54], start=1):
        w.writerow([i, n])
head = sorted(com_all)[:7]
assert head == [-99.0, -99.0, 5.0, 6.0, 9.0, 12.0, 17.0]
with open(os.path.join(HERE, "fig_sorted_head_sentinel.csv"), "w",
          newline="") as f:
    w = csv.writer(f); w.writerow(["rank", "value"])
    for i, v in enumerate(head[:2], start=1):
        w.writerow([i, int(v)])
with open(os.path.join(HERE, "fig_sorted_head_valid.csv"), "w",
          newline="") as f:
    w = csv.writer(f); w.writerow(["rank", "value"])
    for i, v in enumerate(head[2:], start=3):
        w.writerow([i, int(v)])
# figure checks: bars match data; points match shipped data
fig_n = [int(r["n"]) for r in csv.DictReader(
    open(os.path.join(HERE, "fig_sample_sizes.csv")))]
assert fig_n == [len(sleep), len(com), len(sleep_cc)]
fig_head = [int(r["value"]) for name in
            ("fig_sorted_head_sentinel.csv",
             "fig_sorted_head_valid.csv")
            for r in csv.DictReader(open(os.path.join(HERE, name)))]
assert fig_head == [int(v) for v in head]
rec("figure checks: sample-size bars / sorted-head bars match data",
    "PASS / PASS")

with open(os.path.join(HERE, "T4_7_v14_expected_values.txt"), "w") as f:
    f.write("\n".join(lines) + "\nALL CHECKS PASSED\n")
print("ALL CHECKS PASSED")
