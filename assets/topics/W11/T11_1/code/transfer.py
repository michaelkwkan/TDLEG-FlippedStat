# Transfer rents: AI-generated code, checked by running.
import sys, pandas, statsmodels
import statsmodels.formula.api as smf
print("Python", sys.version.split()[0], "pandas", pandas.__version__,
      "statsmodels", statsmodels.__version__)
d = pandas.read_csv("data/rent_transfer_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
print("district levels sorted (first = reference):",
      sorted(d.district.unique()))
crude = smf.ols("rent_hkd ~ area_sqft", data=d).fit()
adj = smf.ols("rent_hkd ~ area_sqft + C(district)", data=d).fit()
print("crude area slope:", round(crude.params["area_sqft"], 4),
      "R-squared:", round(crude.rsquared, 4))
print(pandas.DataFrame({"coef": adj.params, "SE": adj.bse}).round(4))
print("adjusted R-squared:", round(adj.rsquared, 4),
      "n =", int(adj.nobs))
