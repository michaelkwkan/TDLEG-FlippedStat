import platform
import pandas as pd

print("Python", platform.python_version(), "| pandas", pd.__version__)
d = pd.read_csv("data/e2_commute_synthetic.csv")
print("rows:", len(d), "| missing cells:", int(d.isna().sum().sum()))
late = int(d["late"].sum())
print(f"late (binary 0/1): {late}/{len(d)} = {late / len(d):.3f}")
sat = d["satisfaction"].value_counts().sort_index()
print("satisfaction counts 1-5:", sat.tolist(), "| sum", int(sat.sum()))
cum = sat.cumsum()
med_cat = int(cum[cum >= (len(d) + 1) / 2].index[0])
print("cumulative counts:", cum.tolist(), "| median category:", med_cat)
share45 = int(sat.loc[4:].sum())
print(f"share scoring 4-5: {share45}/{len(d)} = {share45 / len(d) * 100:.1f}%")
print(f"mean of satisfaction codes (labelled as such): {d['satisfaction'].mean():.4f}")
print("mode counts (nominal, no mean):")
print(d["mode"].value_counts().sort_index().to_string())
