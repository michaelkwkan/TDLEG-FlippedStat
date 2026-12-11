
# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
# numpy 1.26.4). Run from the topic folder.
import numpy as np, pandas as pd
d = pd.read_csv("data/exit_survey_synthetic.csv")
print("invited:", len(d))
x = d.loc[d.item_check_ai != -9, "item_check_ai"]  # -9 = did not respond
print("respondents:", len(x), "missing:", int((d.item_check_ai == -9).sum()))
print("response rate %:", round(100 * len(x) / len(d), 1))
# value_counts() sorts by frequency by default; sort_index() restores 1..5.
print("counts 1..5:", x.value_counts().sort_index().tolist())
print("agree or strongly agree:", int((x >= 4).sum()), "of", len(x))
print("mean (index only):", f"{x.mean():.4f}")
print("sd (ddof=1):", f"{x.std(ddof=1):.4f}")   # pandas default ddof=1
print("sd (ddof=0):", f"{np.std(x, ddof=0):.4f}")  # numpy default ddof=0
print("quartiles (linear):", [f"{q:.4f}" for q in x.quantile([.25, .5, .75])])
print("median category:", int(x.median()))
