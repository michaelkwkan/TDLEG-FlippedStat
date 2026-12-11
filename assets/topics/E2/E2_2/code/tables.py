import platform
import pandas as pd

print("Python", platform.python_version(), "| pandas", pd.__version__)
d = pd.read_csv("data/e2_commute_synthetic.csv")
print("rows:", len(d), "| missing cells:", int(d.isna().sum().sum()))
tab = pd.crosstab(d["residence"], d["mode"])[["MTR", "bus", "walk"]]
print("counts (residence x mode):")
print(tab.to_string())
print("row % within residence (normalize='index'):")
print((pd.crosstab(d["residence"], d["mode"], normalize="index")
       [["MTR", "bus", "walk"]] * 100).round(1).to_string())
print("column % within mode (normalize='columns'):")
print((pd.crosstab(d["residence"], d["mode"], normalize="columns")
       [["MTR", "bus", "walk"]] * 100).round(1).to_string())
# Doubling the event column: risks and RR move, odds ratio does not.
a, b, c, e = 30, 170, 50, 150
for k in (1, 2):
    r1, r2 = k * a / (k * a + b), k * c / (k * c + e)
    print(f"k={k}: risks {r1:.3f} {r2:.3f} | RR {r1 / r2:.3f} | "
          f"OR {(k * a * e) / (b * k * c):.3f}")
