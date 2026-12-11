# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
# numpy 1.26.4). Run from the topic folder.
import numpy as np, pandas as pd
d = pd.read_csv("data/course_profiles_synthetic.csv")
print("rows:", len(d), "missing (-999):",
      int((d.mean_grade == -999).sum()))
ok = d[d.mean_grade != -999]  # -999 is a code, not a grade
print("analysed:", len(ok))
print("means:", " ".join(f"{v:.4f}" for v in ok.mean()))
print("sds (ddof=1):", " ".join(f"{v:.4f}" for v in ok.std(ddof=1)))
print("class_size sd (ddof=0):",
      f"{np.std(ok.class_size, ddof=0):.4f}")
print("cor class_size-mean_grade:",
      f"{ok.corr().loc['class_size', 'mean_grade']:.4f}")
vals, vecs = np.linalg.eigh(ok.corr().to_numpy())
order = np.argsort(vals)[::-1]
vals, vecs = vals[order], vecs[:, order]
print("eigenvalues:", " ".join(f"{v:.4f}" for v in vals))
print("variance shares:", " ".join(f"{v:.4f}" for v in vals / vals.sum()))
load1 = vecs[:, 0]
if load1[1] < 0:
    load1 = -load1  # sign convention: class_size loading positive
print("PC1 loadings:", " ".join(f"{v:.4f}" for v in load1))
print("PC1 share:", f"{vals[0] / vals.sum():.4f}")
