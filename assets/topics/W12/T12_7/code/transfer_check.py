# Method-transfer check (pandas). Run from topic folder.
import pandas as pd

d = pd.read_csv("data/transfer_synthetic.csv")
print("rows:", len(d), "missing:", int(d.isna().sum().sum()))
for g, s in d.groupby("faculty"):
    tp = int(((s.needs_support == 1) & (s.flagged == 1)).sum())
    fn = int(((s.needs_support == 1) & (s.flagged == 0)).sum())
    fp = int(((s.needs_support == 0) & (s.flagged == 1)).sum())
    tn = int(((s.needs_support == 0) & (s.flagged == 0)).sum())
    print(f"Faculty {g} n={len(s)} TP={tp} FN={fn} FP={fp} TN={tn}")
    print(f" prev={s.needs_support.mean():.4f} "
          f"acc={(tp + tn) / len(s):.4f} "
          f"tpr={tp / (tp + fn):.4f} fpr={fp / (fp + tn):.4f}")
    print(f" ppv={tp / (tp + fp):.4f} sel={s.flagged.mean():.4f}")
