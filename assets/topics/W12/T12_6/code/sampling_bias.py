# Sampling bias audit: file share vs reweighted share (pandas, numpy)
import numpy as np
import pandas as pd
df = pd.read_csv("data/canteen_file_synthetic.csv")
print("rows:", len(df), "missing per column:")
print(df.isna().sum().to_string())
print("dissatisfied in file:", int(df["dissatisfied"].sum()))
file_share = df["dissatisfied"].mean()
wtd_share = np.average(df["dissatisfied"], weights=df["weight"])
print(f"file share dissatisfied: {file_share:.4f}")
print(f"inverse-probability weighted share: {wtd_share:.4f}")
print(f"sum of weights: {df['weight'].sum():.0f}")
print("weights used:", sorted(df["weight"].unique()))
