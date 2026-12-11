# AI-generated code, checked by running. Topic 4.4 chart choice and index.
# Run from this topic folder: python3 code/chart_choice_index.py
import platform
import pandas as pd
print("Python", platform.python_version(), "| pandas", pd.__version__)
d = pd.read_csv("data/delay_causes_synthetic.csv")  # synthetic teaching data
print("delay rows:", len(d), "missing counts:", int(d["count"].isna().sum()))
print("total late students:", int(d["count"].sum()))  # n before any share
d["share_pct"] = 100 * d["count"] / d["count"].sum()
d = d.sort_values("share_pct")                      # ascending for bar plot
print(d.to_string(index=False))
print("shares sum (%):", d["share_pct"].sum())      # check: must be 100
print("top two share (%):", d["share_pct"].tail(2).sum())
print("pie angles (deg):", ", ".join(str(a) for a in 3.6 * d["share_pct"]))
print("largest / overslept ratio:", 42.0 / 21.0)
f = pd.read_csv("data/fee_enrolment_synthetic.csv")  # -99 would mean missing
print("fee rows:", len(f), "missing (-99):",
      int((f[["fee_hkd_thousand", "enrolment"]] == -99).sum().sum()))
fee_index = 100 * f["fee_hkd_thousand"] / f["fee_hkd_thousand"].iloc[0]
enr_index = 100 * f["enrolment"] / f["enrolment"].iloc[0]
print("fee index:", ", ".join(str(v) for v in fee_index))
print("enrolment index:", ", ".join(str(v) for v in enr_index))
print("2026 gap (index points):", fee_index.iloc[4] - enr_index.iloc[4])
rebased = 100 * fee_index / fee_index.iloc[2]
print("fee rebased to 2024:", ", ".join(str(round(v, 1)) for v in rebased))
lib = pd.read_csv("data/library_synthetic.csv")
print("library rows:", len(lib), "missing:", int(lib.isna().sum().sum()))
vis_i = 100 * lib["visits_thousand"] / lib["visits_thousand"].iloc[0]
dow_i = 100 * lib["downloads_thousand"] / lib["downloads_thousand"].iloc[0]
print("visits index:", ", ".join(str(v) for v in vis_i))
print("downloads index:", ", ".join(str(v) for v in dow_i))
