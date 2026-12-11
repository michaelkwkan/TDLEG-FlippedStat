# Proxy audit: selection rates by group for a Z-only rule (pandas)
import pandas as pd
df = pd.read_csv("data/proxy_rule_synthetic.csv")
print("rows:", len(df), "missing per column:")
print(df.isna().sum().to_string())
for g, d in df.groupby("group"):
    print(f"group {g} selected {int(d['selected'].sum())} of {len(d)}, "
          f"rate {d['selected'].mean():.2f}")
rates = df.groupby("group")["selected"].mean()
print(f"selection-rate ratio A/B: {rates['A'] / rates['B']:.2f}")
z1 = df[df["proxy_z"] == 1]
print(f"share of Z=1 rows in group A: {(z1['group'] == 'A').mean():.2f}")
