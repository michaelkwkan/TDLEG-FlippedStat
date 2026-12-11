import pandas as pd
d = pd.read_csv("data/hk_parcel_screening_synthetic.csv")
print("rows", len(d), "damaged", int(d.damaged.sum()))
def score(pred, label):
    a = d.damaged
    tp = int(((a == 1) & (pred == 1)).sum())
    fn = int(((a == 1) & (pred == 0)).sum())
    fp = int(((a == 0) & (pred == 1)).sum())
    tn = int(((a == 0) & (pred == 0)).sum())
    print(f"{label:20s} TP={tp} FN={fn} FP={fp} TN={tn} "
          f"acc={(tp+tn)/len(d):.4f} recall={tp/(tp+fn):.3f} "
          f"precision={tp/(tp+fp):.3f}")
score(d.flagged, "screening flag")
score(d.claim_paid, "with claim_paid")
print(f"majority baseline accuracy = {(d.damaged == 0).mean():.3f}")
import sys; print("Python", sys.version.split()[0], "pandas", pd.__version__)
