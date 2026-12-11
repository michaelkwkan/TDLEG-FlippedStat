# AI-generated code, checked by running (Python 3.12.3)
import sys
import pandas as pd
import statsmodels
from statsmodels.stats.multitest import multipletests
print("Python", sys.version.split()[0],
      "pandas", pd.__version__, "statsmodels", statsmodels.__version__)
d = pd.read_csv("data/screen_synthetic.csv")
p = d["p_value"].to_numpy()
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()),
      "p below 0.05:", int((p < 0.05).sum()))
print("family size m:", len(p), "(full family, nothing selected out)")
bonf = multipletests(p, alpha=0.05, method="bonferroni")
holm = multipletests(p, alpha=0.05, method="holm")
bh = multipletests(p, alpha=0.10, method="fdr_bh")
print("Bonferroni alpha 0.05 rejections:", int(bonf[0].sum()))
print("Holm alpha 0.05 rejections:", int(holm[0].sum()))
print("Benjamini-Hochberg q 0.10 rejections:", int(bh[0].sum()))
print("adjusted BH, first 8:", " ".join(f"{x:.3f}" for x in bh[1][:8]))
print("adjusted Holm, first 8:", " ".join(f"{x:.3f}" for x in holm[1][:8]))
# Default trap: no method named means Holm-Sidak ('hs'), alpha 0.05
default = multipletests(p)
print("multipletests(p) default is Holm-Sidak; rejections:",
      int(default[0].sum()))
print("default adjusted, first 8:",
      " ".join(f"{x:.3f}" for x in default[1][:8]))
# Dependence sensitivity: Benjamini-Yekutieli at q 0.10
by = multipletests(p, alpha=0.10, method="fdr_by")
print("Benjamini-Yekutieli q 0.10 rejections:", int(by[0].sum()))
# Warning only: BH on the 7 winners is invalid (selected family)
w = p[p < 0.05]
win = multipletests(w, alpha=0.10, method="fdr_bh")
print("INVALID winners-only BH q 0.10 rejections:",
      int(win[0].sum()), "of", len(w))
print("Assumption: BH needs independent true-null p-values or PRDS.")
print("Guarantee: unconditional expectation over repetitions of the")
print("procedure, not a statement about this realised list.")
print("No randomness, so no seed is needed.")
