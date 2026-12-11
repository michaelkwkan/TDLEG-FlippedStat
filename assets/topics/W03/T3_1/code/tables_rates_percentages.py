# AI-generated code, checked by running. Topic 3.1 tables, rates, percentages.
# Run from this topic folder: python3 code/tables_rates_percentages.py
import platform
import pandas as pd
print("Python", platform.python_version(), "| pandas", pd.__version__)
s = pd.read_csv("data/survey_synthetic.csv")
print("survey rows:", len(s), "missing faculty:",
      int(s["faculty"].isna().sum() + (s["faculty"] == "missing").sum()))
fac = s["faculty"].value_counts()             # frequency table (counts)
print(fac.to_string())
print("relative frequency (% of", fac.sum(), "students):")
print((100 * fac / fac.sum()).round(1).to_string())  # denominator: all 60
loans = pd.read_csv("data/loans_reconstructed_counts.csv")
def cross(**kw):  # counts unless normalize= names a denominator
    return pd.crosstab(loans["application_type"], loans["homeownership"],
                       values=loans["count"], aggfunc="sum", **kw)
tab = cross().loc[["individual", "joint"], ["rent", "mortgage", "own"]]
print("loans total:", int(tab.values.sum())); print(tab.to_string())
print("row % (denominator: each row total):")
print((100 * cross(normalize="index")).round(1).to_string())  # within row
print("column % (denominator: each column total):")
print((100 * cross(normalize="columns")).round(1).to_string())  # in column
cell = tab.loc["individual", "rent"]
print(f"P(rent | individual) = {cell} / {tab.loc['individual'].sum()} = "
      f"{100 * cell / tab.loc['individual'].sum():.1f} % of individual applicants")
print(f"P(individual | rent) = {cell} / {tab['rent'].sum()} = "
      f"{100 * cell / tab['rent'].sum():.1f} % of renters")
r = pd.read_csv("data/rates_synthetic.csv")
r["rate_per_1000"] = (r["cases"] / r["residents"] * 1000).round(2)
print(r.head(2).to_string(index=False))
print("pooled A+B per 1,000:",
      round(r["cases"][:2].sum() / r["residents"][:2].sum() * 1000, 2),
      "(weight by population)")
ch = pd.read_csv("data/changes_synthetic.csv")
ch["pp_change"] = ch["after_pct"] - ch["before_pct"]   # percentage points
ch["relative_pct"] = (100 * (ch["after_pct"] - ch["before_pct"]) /
                      ch["before_pct"]).round(1)       # % of the base
print(ch.to_string(index=False))
