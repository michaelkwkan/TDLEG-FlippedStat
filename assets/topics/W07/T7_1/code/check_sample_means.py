# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4, numpy 1.26.4).
# Run from the topic folder: python3 code/check_sample_means.py
import numpy as np
import pandas as pd

d = pd.read_csv("data/T7_1_synthetic_sample_means.csv")
x = d["sample_mean_min"]
print("rows:", len(d), "missing:", int(x.isna().sum()))
print("n per sample (unique):", sorted(d["n_per_sample"].unique()))
print(f"mean of sample means: {x.mean():.4f} min")
print(f"sd, ddof=1 (pandas default): {x.std():.4f} min")
print(f"sd, ddof=0 (numpy default): {np.std(x):.4f} min")
print(f"median: {x.median():.4f} min")
print("quartiles (linear):", [f"{q:.4f}" for q in x.quantile([0.25, 0.75])], "min")
print("theory: centre 45 min, SE 4 min")
print(f"difference, mean - 45: {x.mean() - 45:.4f} min")
print(f"difference, sd(ddof=1) - 4: {x.std() - 4:.4f} min")
