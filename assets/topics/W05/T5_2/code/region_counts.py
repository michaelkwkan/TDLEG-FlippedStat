# AI-generated code, checked by running. Topic 5.2 region counts.
# Run from this topic folder: python3 code/region_counts.py
import platform
import pandas as pd
print("Python", platform.python_version())
d = pd.read_csv("data/t5_2_commute_synthetic.csv")  # synthetic teaching data
print("rows in file:", len(d))
print("missing values:", int(d.isna().sum().sum()))  # check before computing
print("mtr values:", sorted(d["mtr"].unique()), "bus values:", sorted(d["bus"].unique()))
both = int(((d["mtr"] == 1) & (d["bus"] == 1)).sum())
mtr_only = int(((d["mtr"] == 1) & (d["bus"] == 0)).sum())
bus_only = int(((d["mtr"] == 0) & (d["bus"] == 1)).sum())
neither = int(((d["mtr"] == 0) & (d["bus"] == 0)).sum())
print("both:", both, "MTR only:", mtr_only)
print("bus only:", bus_only, "neither:", neither)
print("regions sum to:", both + mtr_only + bus_only + neither)  # must equal n
print("MTR margin:", int((d["mtr"] == 1).sum()), "bus margin:", int((d["bus"] == 1).sum()))
print("at least one:", both + mtr_only + bus_only)  # not the margin sum
print("margin sum (double-counts both):", int((d["mtr"] == 1).sum() + (d["bus"] == 1).sum()))
print("not both:", len(d) - both)
print(pd.crosstab(d["mtr"], d["bus"]))  # rows: mtr 0/1; columns: bus 0/1
