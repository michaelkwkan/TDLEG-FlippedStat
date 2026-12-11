import pandas as pd
d = pd.read_csv("data/payments_synthetic.csv")
def rule(pred, label):
    a = d.actual_fraud
    tp = int(((a == 1) & (pred == 1)).sum())
    fn = int(((a == 1) & (pred == 0)).sum())
    fp = int(((a == 0) & (pred == 1)).sum())
    tn = int(((a == 0) & (pred == 0)).sum())
    prec = f"{tp/(tp+fp):.3f}" if tp + fp > 0 else "undefined"
    print(f"{label:16s} acc={(tp+tn)/len(d):.3f} recall={tp/(tp+fn):.3f} "
          f"precision={prec} alerts={tp+fp} cost={50*fn+fp}")
rule(pd.Series(0, index=d.index), "flag no one")
rule(d.flagged, "vendor threshold")
rule(d.flagged_low, "lower threshold")
print("cost unit: 1 false alarm; a missed fraud costs 50 units")
import sys; print("Python", sys.version.split()[0], "pandas", pd.__version__)
