# AI-generated code, checked by running: Python 3.12.3,
# pandas 2.1.4, numpy 1.26.4. Run from the topic folder:
# python3 code/check_delivery.py
import numpy as np
import pandas as pd

train = pd.read_csv("data/delivery_train_synthetic.csv")
test = pd.read_csv("data/delivery_test_synthetic.csv")
print("train rows:", len(train), " missing:",
      int(train.isna().sum().sum()))
print("test rows:", len(test), " missing:",
      int(test.isna().sum().sum()))

train_mean = train.minutes.mean()
train_med = train.minutes.median()
print(f"train mean = {train_mean:.4f} min, "
      f"train median = {train_med:.4f} min")
print(f"train sd pandas (ddof=1) = {train.minutes.std():.4f} min")
print(f"train sd numpy  (ddof=0) = "
      f"{np.std(train.minutes):.4f} min")

def rmse(e):            # denominator n, not n - p
    return float(np.sqrt(np.mean(np.asarray(e) ** 2)))

def mae(e):
    return float(np.mean(np.abs(e)))

e_base = test.actual_minutes - train_mean
e_med = test.actual_minutes - train_med
e_mod = test.actual_minutes - test.predicted_minutes
print(f"mean baseline:   SSE = {(e_base**2).sum():.0f}  "
      f"RMSE = {rmse(e_base):.4f}  MAE = {mae(e_base):.4f}")
print(f"median baseline: SSE = {(e_med**2).sum():.2f}  "
      f"RMSE = {rmse(e_med):.4f}  MAE = {mae(e_med):.4f}")
print(f"model:           SSE = {(e_mod**2).sum():.0f}  "
      f"RMSE = {rmse(e_mod):.4f}  MAE = {mae(e_mod):.4f}")
print(f"skill vs mean baseline = 1 - {(e_mod**2).sum():.0f}/"
      f"{(e_base**2).sum():.0f} = "
      f"{1 - (e_mod**2).sum()/(e_base**2).sum():.4f}")

# Follow-up check: where are the largest model residuals?
print("largest model residuals (actual - predicted), minutes:")
print(e_mod.reindex(e_mod.abs().sort_values(
    ascending=False).index).head(3).round(1).to_string())
print("test actual mean:", round(test.actual_minutes.mean(), 4),
      " sd pandas (ddof=1):",
      round(test.actual_minutes.std(), 4))
