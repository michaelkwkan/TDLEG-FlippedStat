# Polynomial degree sweep: train vs test RMSE (numpy, pandas)
import numpy as np
import pandas as pd

d = pd.read_csv("data/temp_demand_synthetic.csv")
print("rows:", len(d), "columns:", len(d.columns))
print("missing per column:")
print(d.isna().sum().to_string())
train = d[d.split == "train"]
test = d[d.split == "test"]
print("train rows:", len(train), "test rows:", len(test))
print("train temp sd numpy ddof=0:",
      round(float(np.std(train.temp_c, ddof=0)), 4))
print("train temp sd pandas ddof=1:",
      round(float(train.temp_c.std()), 4))

def rmse(y, yhat):
    return float(np.sqrt(np.mean((np.asarray(y) - yhat) ** 2)))

print("degree train_RMSE test_RMSE train_R2")
for deg in range(1, 11):
    # polyfit: raw powers of x, no centring or scaling
    c = np.polyfit(train.temp_c, train.demand_index, deg)
    tr_hat = np.polyval(c, train.temp_c)
    te_hat = np.polyval(c, test.temp_c)
    ss_res = np.sum((train.demand_index - tr_hat) ** 2)
    ss_tot = np.sum((train.demand_index
                     - train.demand_index.mean()) ** 2)
    print(deg, round(rmse(train.demand_index, tr_hat), 2),
          round(rmse(test.demand_index, te_hat), 2),
          round(1 - ss_res / ss_tot, 3))
