# Audit metrics by group (pandas). Run from topic folder.
import math
import pandas as pd

d = pd.read_csv("data/screening_audit_synthetic.csv")
print("rows:", len(d), "missing:", int(d.isna().sum().sum()))

def wald(p, n):  # Wald 95% CI, no continuity correction
    h = 1.959964 * math.sqrt(p * (1 - p) / n)
    return p - h, p + h

for g, s in d.groupby("group"):
    tp = int(((s.condition == 1) & (s.flagged == 1)).sum())
    fn = int(((s.condition == 1) & (s.flagged == 0)).sum())
    fp = int(((s.condition == 0) & (s.flagged == 1)).sum())
    tn = int(((s.condition == 0) & (s.flagged == 0)).sum())
    ppv = tp / (tp + fp)
    lo, hi = wald(ppv, tp + fp)
    print(f"Group {g} n={len(s)} TP={tp} FN={fn} FP={fp} TN={tn}")
    print(f" prev={s.condition.mean():.4f} "
          f"acc={(tp + tn) / len(s):.4f} "
          f"tpr={tp / (tp + fn):.4f} fpr={fp / (fp + tn):.4f}")
    print(f" ppv={ppv:.4f} sel={s.flagged.mean():.4f} "
          f"Wald95 ppv ({lo:.4f}, {hi:.4f})")
# Unpooled Wald 95% CI for the PPV difference A - B:
pa, pb = 450 / 500, 90 / 180
se = math.sqrt(pa * (1 - pa) / 500 + pb * (1 - pb) / 180)
print(f"ppv diff A-B = {pa - pb:.4f} "
      f"({pa - pb - 1.959964 * se:.4f}, "
      f"{pa - pb + 1.959964 * se:.4f})")
