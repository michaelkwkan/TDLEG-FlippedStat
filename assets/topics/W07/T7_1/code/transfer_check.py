# Method-transfer check (Python 3.12.3, pandas 2.1.4, numpy 1.26.4).
import numpy as np
import pandas as pd

d = pd.read_csv("data/transfer_sample_means_synthetic.csv")
x = d["sample_mean_min"]
print("rows:", len(d), "missing:", int(x.isna().sum()))
print("n per sample (unique):", sorted(d["n_per_sample"].unique()))
print(f"mean of sample means: {x.mean():.4f} min")
print(f"sd, ddof=1 (pandas default): {x.std():.4f} min")
print(f"sd, ddof=0 (numpy default): {np.std(x):.4f} min")
print("theory: centre 30 min, SE 2 min")
