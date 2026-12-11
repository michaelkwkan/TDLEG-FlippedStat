"""Figure CSVs from the shipped data (never hand-typed bar heights)."""
import pandas as pd

d = pd.read_csv("data/e2_commute_synthetic.csv")
sat = d["satisfaction"].value_counts().sort_index()
pd.DataFrame({"x": sat.index, "count": sat.values,
              "label": [f"{v}" for v in sat.values]}
             ).to_csv("data/fig_satisfaction.csv", index=False)
tab = pd.crosstab(d["residence"], d["mode"], normalize="index") * 100
for res, dx in [("hall", -0.19), ("home", 0.19)]:
    vals = [tab.loc[res, m] for m in ["MTR", "bus", "walk"]]
    pd.DataFrame({"x": [i + dx for i in (1, 2, 3)],
                  "pct": [round(v, 1) for v in vals],
                  "label": [f"{v:.1f}\\%" for v in vals]}
                 ).to_csv(f"data/fig_rowpct_{res}.csv", index=False)
print("figure CSVs written")
