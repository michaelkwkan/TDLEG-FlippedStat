# AI-generated code, checked by running: Python 3.12.3,
# pandas 2.1.4. Run from the topic folder:
# python3 code/transfer_check.py
import pandas as pd

d = pd.read_csv("data/transfer_noshow_synthetic.csv")
print("rows read:", len(d), " missing:",
      int(d.isna().sum().sum()))
tp = int(((d.actual == 1) & (d.flagged == 1)).sum())
fn = int(((d.actual == 1) & (d.flagged == 0)).sum())
fp = int(((d.actual == 0) & (d.flagged == 1)).sum())
tn = int(((d.actual == 0) & (d.flagged == 0)).sum())
print("TP", tp, "FN", fn, "FP", fp, "TN", tn, "alerts", tp + fp)
print(f"accuracy = {(tp+tn)/len(d):.4f}  "
      f"precision = {tp}/{tp+fp} = {tp/(tp+fp):.4f}")
print(f"recall = {tp}/{tp+fn} = {tp/(tp+fn):.4f}  "
      f"specificity = {tn/(tn+fp):.4f}")
print(f"balanced accuracy = "
      f"{(tp/(tp+fn) + tn/(tn+fp))/2:.4f}  "
      f"F1 = {2*tp/(2*tp+fp+fn):.4f}")
print("majority baseline accuracy = 720/800 =", 720/800)
