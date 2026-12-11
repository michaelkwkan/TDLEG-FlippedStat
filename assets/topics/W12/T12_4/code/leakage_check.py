import pandas as pd
d = pd.read_csv("data/payments_synthetic.csv")
def score(pred, label):
    a = d.actual_fraud
    tp = int(((a == 1) & (pred == 1)).sum())
    fn = int(((a == 1) & (pred == 0)).sum())
    fp = int(((a == 0) & (pred == 1)).sum())
    tn = int(((a == 0) & (pred == 0)).sum())
    print(f"{label:22s} TP={tp} FN={fn} FP={fp} TN={tn} "
          f"acc={(tp+tn)/len(d):.3f} recall={tp/(tp+fn):.3f} "
          f"precision={tp/(tp+fp):.3f}")
score(d.refund_issued, "with refund_issued")
score(d.flagged, "leak removed (flagged)")
print("refund_issued = 1 for", int((d.refund_issued == 1).sum()), "rows;",
      int(((d.refund_issued == 1) & (d.actual_fraud == 1)).sum()), "of them fraud")
import sys; print("Python", sys.version.split()[0], "pandas", pd.__version__)
