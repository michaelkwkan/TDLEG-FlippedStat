# Test-retest reliability and agreement (pandas, numpy)
import math
import numpy as np
import pandas as pd

d = pd.read_csv("data/confidence_test_retest_synthetic.csv")
print("rows:", len(d), "missing cells:",
      int(d.isna().sum().sum()))
x, y = d["first_score"], d["retest_score"]
diff = y - x
print(f"first: mean {x.mean():.1f}, sd {x.std(ddof=1):.1f}")
print(f"retest: mean {y.mean():.1f}, sd {y.std(ddof=1):.1f}")
r = x.corr(y)  # Pearson is the default method
z = math.atanh(r); se = 1 / math.sqrt(len(x) - 3)
print(f"r = {r:.3f}, Fisher 95% CI "
      f"({math.tanh(z - 1.96 * se):.2f}, "
      f"{math.tanh(z + 1.96 * se):.2f})")
m, s = diff.mean(), diff.std(ddof=1)  # ddof=1 matches R sd
print(f"mean diff {m:.2f}, sd diff {s:.2f}")
print(f"95% limits of agreement ({m - 1.96 * s:.2f}, "
      f"{m + 1.96 * s:.2f})")
# Shift check: add 5 to every retest score
print(f"shift +5: r = {x.corr(y + 5):.3f}, "
      f"mean diff {(y + 5 - x).mean():.2f}")
import sys; print("Python", sys.version.split()[0])
