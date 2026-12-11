# AI-generated code, checked by running. Topic 4.8.
# Run from this topic folder: python3 code/audit_exhibits.py
import platform
import numpy as np
import pandas as pd

print("Python", platform.python_version(),
      "| pandas", pd.__version__, "| numpy", np.__version__)
fa = "data/exhibit_a_monthly_visits_synthetic.csv"
a = pd.read_csv(fa)                  # synthetic teaching data
print("Exhibit A rows:", len(a),
      "missing:", int(a["visits"].isna().sum()))
print("mean, pandas default skipna=True:",
      a["visits"].mean())            # blanks silently dropped
print("recorded median:", a["visits"].median())
z = a["visits"].fillna(0)            # zero-filled
print("zero-filled mean:", round(z.mean(), 4),
      "median:", z.median())
print("December share %:",
      round(100 * 96 / a["visits"].sum(), 1))
fb = "data/exhibit_b_waits_reconstruction_synthetic.csv"
b = pd.read_csv(fb)                  # reconstruction file
w = b["wait_minutes"].dropna()
print("Exhibit B rows:", len(b),
      "missing:", int(b["wait_minutes"].isna().sum()))
print("recorded n:", len(w), "median:", w.median())
print("above 20.4:", int((w > 20.4).sum()),
      "share %:", round(100 * (w > 20.4).mean(), 1))
print("recon. mean:", round(w.mean(), 2),
      "recon. max:", w.max())
wz = b["wait_minutes"].fillna(0)
print("zero-filled mean:", round(wz.mean(), 2),
      "median:", wz.median())
print("zero-filled share above 20.4 %:",
      round(100 * (wz > 20.4).mean(), 1))
print("numpy mean with NaN kept:",
      np.mean(b["wait_minutes"].to_numpy()))
