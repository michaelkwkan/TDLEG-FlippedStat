# AI-generated code, checked by running. Topic 5.10 audit lab.
# Run: python3 code/audit_conditionals.py (from topic folder)
import platform
import pandas as pd
print("Python", platform.python_version())
d = pd.read_csv("data/audit_counts_synthetic.csv")
print("rows in file:", len(d))
print("missing cells:", int(d.isna().sum().sum()))
for _, r in d.iterrows():
    ppv = r.tp / (r.tp + r.fp)  # condition on testing +
    npv = r.tn / (r.tn + r.fn)  # condition on testing -
    acc = (r.tp + r.tn) / r.population_n
    print(f"{r.scenario} PPV {ppv:.4f} NPV {npv:.4f} "
          f"accuracy {acc:.4f}")
a = d[d.scenario == "A_general_screening"].iloc[0]
print(f"check sens A {a.tp / (a.tp + a.fn):.4f} "
      f"spec A {a.tn / (a.tn + a.fp):.4f}")
lr = 0.95 / (1 - 0.90)          # LR+ for the main test
print(f"LR+ main test {lr:.4f}")
print(f"prevalence for PPV=0.50: {1 / (1 + lr):.4f}")
print("no randomness, so no seed is needed")
