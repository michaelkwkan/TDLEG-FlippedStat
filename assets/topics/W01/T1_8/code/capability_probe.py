# AI-generated code, checked by running. Topic 1.8 capability probe.
# Run from this topic folder: python3 code/capability_probe.py
import platform
import numpy as np, pandas as pd
print("Python", platform.python_version())
d = pd.read_csv("data/w01_quiz_synthetic.csv")  # synthetic teaching data
print("rows read:", len(d), "columns:", len(d.columns))
print("missing quiz_score:", int(d["quiz_score"].isna().sum()))  # blank -> NaN
x = d["quiz_score"].dropna()                    # blanks excluded, not 0
print("scores used:", len(x), "sum:", int(x.sum()))
print("mean:", round(x.mean(), 2))              # pandas skips NaN by default
print("median:", x.median())
print("sample SD (n-1):", round(x.std(ddof=1), 2))   # pandas default ddof=1
print("population SD (n):", round(x.std(ddof=0), 2)) # numpy std default ddof=0
counts, _ = np.histogram(x, bins=[30, 40, 50, 60, 70, 80, 90])
print("histogram [30,40)...[80,90):", counts.tolist())
print("histogram total:", int(counts.sum()))    # must equal scores used
print("mean - median:", round(x.mean() - x.median(), 2))  # skew check
print("wrong blanks-as-zero mean:", round(x.sum() / len(d), 2))
