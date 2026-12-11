# Transfer check: humidity vs library occupancy (numpy, pandas)
import numpy as np
import pandas as pd

d = pd.read_csv("data/humidity_occupancy_synthetic.csv")
print("rows:", len(d), "missing:", int(d.isna().sum().sum()))
train = d[d.split == "train"]
test = d[d.split == "test"]
print("train rows:", len(train), "test rows:", len(test))

def rmse(y, yhat):
    return float(np.sqrt(np.mean((np.asarray(y) - yhat) ** 2)))

print("degree train_RMSE test_RMSE")
for deg in range(1, 11):
    c = np.polyfit(train.humidity_pct,
                   train.occupancy_pct, deg)
    print(deg,
          round(rmse(train.occupancy_pct,
                     np.polyval(c, train.humidity_pct)), 2),
          round(rmse(test.occupancy_pct,
                     np.polyval(c, test.humidity_pct)), 2))
