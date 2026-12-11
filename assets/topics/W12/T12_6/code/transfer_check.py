# Transfer audit: clinic survey file share vs reweighted share
import numpy as np
import pandas as pd
df = pd.read_csv("data/clinic_file_synthetic.csv")
print("rows:", len(df), "missing per column:")
print(df.isna().sum().to_string())
print("dissatisfied in file:", int(df["dissatisfied"].sum()))
print(f"file share dissatisfied: {df['dissatisfied'].mean():.4f}")
wtd = np.average(df["dissatisfied"], weights=df["weight"])
print(f"inverse-probability weighted share: {wtd:.4f}")
print(f"sum of weights: {df['weight'].sum():.0f}")
