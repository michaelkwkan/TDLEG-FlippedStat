# AI-generated code, checked by running. Topic 2.7 small cells.
# Run from this topic folder: python3 code/small_cells.py
import sys
import pandas as pd
print("Python", sys.version.split()[0], "| pandas", pd.__version__)
d = pd.read_csv("data/survey_synthetic.csv")
print("rows in file:", len(d))                      # diagnostics first
print("missing faculty:", int(d["faculty"].isna().sum()))
print("missing year:", int(d["year"].isna().sum()))
fac = ["Arts", "Business", "Engineering", "Medicine",
       "Science", "Social Science"]                 # keep all levels
tab = pd.crosstab(d["faculty"], d["year"]).reindex(
    index=fac, columns=[1, 2, 3, 4], fill_value=0)  # zeros kept
print(tab.to_string())
occ = tab.values[tab.values > 0]                    # occupied cells only
print("cells:", tab.size, "occupied:", len(occ),
      "empty:", int((tab.values == 0).sum()))
print("occupied below 5:", int((occ < 5).sum()),
      "singletons (size 1):", int((tab.values == 1).sum()))
print("occupied below 3 (follow-up):", int((occ < 3).sum()))
supp = tab.astype(str).where((tab >= 5) | (tab == 0), "<5")
print("suppressed table (occupied cells below 5 shown as <5):")
print(supp.to_string())
merged = pd.DataFrame({"Y1": tab[1], "Y2": tab[2], "Y3+Y4": tab[3] + tab[4]})
print("after merging Years 3-4: occupied:", int((merged.values > 0).sum()),
      "occupied below 5:", int(((merged.values > 0) & (merged.values < 5)).sum()))
# No randomness: no seed needed. Threshold 5 = policy choice, not law.
