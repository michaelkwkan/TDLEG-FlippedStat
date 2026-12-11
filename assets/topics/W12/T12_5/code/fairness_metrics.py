# Fairness metrics by group (pandas). Run from topic folder.
import math
import pandas as pd

d = pd.read_csv("data/shortlist_synthetic.csv")
print("rows:", len(d), "missing:", int(d.isna().sum().sum()))

def wald(p, n):  # Wald 95% CI, no continuity correction
    h = 1.959964 * math.sqrt(p * (1 - p) / n)
    return p - h, p + h

for g, s in d.groupby("group"):
    tp = int(((s.qualified == 1) & (s.flagged == 1)).sum())
    fn = int(((s.qualified == 1) & (s.flagged == 0)).sum())
    fp = int(((s.qualified == 0) & (s.flagged == 1)).sum())
    tn = int(((s.qualified == 0) & (s.flagged == 0)).sum())
    sens, prec = tp / (tp + fn), tp / (tp + fp)
    print(f"Group {g} n={len(s)} TP={tp} FN={fn} FP={fp} TN={tn}")
    print(f" base={s.qualified.mean():.4f} sens={sens:.4f} "
          f"fpr={fp/(fp+tn):.4f} prec={prec:.4f} "
          f"sel={s.flagged.mean():.4f}")
    lo1, hi1 = wald(sens, tp + fn)
    lo2, hi2 = wald(prec, tp + fp)
    print(f" Wald95 sens ({lo1:.4f}, {hi1:.4f}) "
          f"prec ({lo2:.4f}, {hi2:.4f})")
print(f"selection ratio B/A = {0.17/0.38:.4f}")
# Unpooled Wald 95% CI for the precision difference A - B:
pa, pb = 320/380, 80/170
se = math.sqrt(pa*(1-pa)/380 + pb*(1-pb)/170)
print(f"prec diff A-B = {pa-pb:.4f} "
      f"({pa-pb-1.959964*se:.4f}, {pa-pb+1.959964*se:.4f})")
