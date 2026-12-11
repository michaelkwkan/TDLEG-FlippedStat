# Label bias audit: true, labelled and detection rates (pandas)
import pandas as pd
df = pd.read_csv("data/district_labels_synthetic.csv")
print("rows:", len(df), "missing per column:")
print(df.isna().sum().to_string())
for g, d in df.groupby("district"):
    det = d.loc[d["true_y"] == 1, "labelled_y"].mean()
    fal = d.loc[d["true_y"] == 0, "labelled_y"].mean()
    print(f"district {g} n={len(d)} true={d['true_y'].mean():.3f} "
          f"labelled={d['labelled_y'].mean():.3f} detection={det:.2f} false={fal:.3f}")
rates = df.groupby("district")["labelled_y"].mean()
print(f"labelled-rate ratio A/B: {rates['A'] / rates['B']:.4f}")
