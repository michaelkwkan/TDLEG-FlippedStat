# AI-generated code, checked by running (Python 3.12.3)
import sys
import pandas as pd
import statsmodels
from statsmodels.stats.multitest import multipletests
print("Python", sys.version.split()[0],
      "pandas", pd.__version__, "statsmodels", statsmodels.__version__)
d = pd.read_csv("data/transfer_sensors_synthetic.csv")
p = d["p_value"].to_numpy()
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()),
      "p below 0.05:", int((p < 0.05).sum()))
for name, alpha, method in [("Bonferroni", 0.05, "bonferroni"),
                            ("Holm", 0.05, "holm"),
                            ("Benjamini-Hochberg", 0.10, "fdr_bh")]:
    r = multipletests(p, alpha=alpha, method=method)
    print(name, "rejections:", int(r[0].sum()))
    if method == "fdr_bh":
        print("adjusted BH, first 8:",
              " ".join(f"{x:.3f}" for x in r[1][:8]))
default = multipletests(p)
print("multipletests(p) default is Holm-Sidak; rejections:",
      int(default[0].sum()))
print("No randomness, so no seed is needed.")
