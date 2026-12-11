# AI-generated code, checked by running: Python 3.12.3,
# pandas 2.1.4, numpy 1.26.4. Run from the topic folder:
# python3 code/check_fraud.py
import pandas as pd

d = pd.read_csv("data/fraud_synthetic.csv")
print("rows read:", len(d), " columns:", len(d.columns))
print("missing per column:")
print(d.isna().sum().to_string())
print("actual fraud (positive class = 1):", int((d.actual == 1).sum()))

def metrics(flag, label):
    tp = int(((d.actual == 1) & (flag == 1)).sum())
    fn = int(((d.actual == 1) & (flag == 0)).sum())
    fp = int(((d.actual == 0) & (flag == 1)).sum())
    tn = int(((d.actual == 0) & (flag == 0)).sum())
    print(label, "TP", tp, "FN", fn, "FP", fp, "TN", tn,
          "alerts", tp + fp)
    print(f" accuracy  = ({tp}+{tn})/{tp+fn+fp+tn} = "
          f"{(tp+tn)/(tp+fn+fp+tn):.4f}")
    print(f" precision = {tp}/({tp}+{fp}) = {tp/(tp+fp):.4f}"
          "  [of alerts]")
    print(f" recall    = {tp}/({tp}+{fn}) = {tp/(tp+fn):.4f}"
          "  [of actual fraud]")
    print(f" specificity = {tn}/({tn}+{fp}) = {tn/(tn+fp):.4f}"
          "  [of actual genuine]")
    print(f" balanced accuracy = "
          f"{(tp/(tp+fn) + tn/(tn+fp))/2:.4f}   "
          f"F1 = {2*tp/(2*tp+fp+fn):.4f}")
    return tp, fn, fp, tn

loose = metrics(d.flagged_loose, "loose threshold:")
strict = metrics(d.flagged_strict, "strict threshold:")

# Majority-class baseline: flag nobody. Precision is 0/0, undefined.
print("majority baseline: accuracy = 960/1000 =", 960/1000)
print(" recall = 0/40 = 0  balanced accuracy = 0.5")
print("cost if FN = 20 x FP: loose", 60 + 20*10,
      " strict", 10 + 20*20, "false-alarm units")
print("cost if FN = 5 x FP:  loose", 60 + 5*10,
      " strict", 10 + 5*20, "(a tie)")

# Follow-up check: swap the positive class to genuine (loose flags).
tp = int(((d.actual == 0) & (d.flagged_loose == 0)).sum())
fp = int(((d.actual == 1) & (d.flagged_loose == 0)).sum())
print(f"swapped positive: precision = {tp}/({tp}+{fp}) = "
      f"{tp/(tp+fp):.4f}")
# Default demo: pandas mean() skips NaN unless skipna=False.
print("pandas mean of [40, NaN]:",
      pd.Series([40.0, float("nan")]).mean())
