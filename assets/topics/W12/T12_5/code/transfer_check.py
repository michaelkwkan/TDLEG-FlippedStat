# Transfer check: screening districts X and Y (pandas).
import pandas as pd

d = pd.read_csv("data/screening_transfer_synthetic.csv")
print("rows:", len(d), "missing:", int(d.isna().sum().sum()))
for g, s in d.groupby("district"):
    tp = int(((s.case == 1) & (s.referred == 1)).sum())
    fn = int(((s.case == 1) & (s.referred == 0)).sum())
    fp = int(((s.case == 0) & (s.referred == 1)).sum())
    tn = int(((s.case == 0) & (s.referred == 0)).sum())
    print(f"District {g} n={len(s)} TP={tp} FN={fn} "
          f"FP={fp} TN={tn}")
    print(f" base={s.case.mean():.4f} "
          f"sens={tp/(tp+fn):.4f} fpr={fp/(fp+tn):.4f} "
          f"prec={tp/(tp+fp):.4f} sel={s.referred.mean():.4f}")
print(f"selection ratio Y/X = {0.135/0.305:.4f}")
