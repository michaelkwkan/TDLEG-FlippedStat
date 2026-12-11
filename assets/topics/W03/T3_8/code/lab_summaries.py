# AI-generated code, checked by running. Topic 3.8 Copilot lab.
# Reveal/debrief reference: compare only after your own outputs are saved.
# Run from this topic folder: python3 code/lab_summaries.py
import platform
import numpy as np, pandas as pd
print("Python", platform.python_version(),
      "| numpy", np.__version__, "| pandas", pd.__version__)
d = pd.read_csv("data/w02_survey_synthetic.csv", dtype={"sleep_hours": str})
print("rows read:", len(d))
raw = d["sleep_hours"]                       # blanks are NaN, "unknown" is text
print("sleep missing: blank", int(raw.isna().sum()),
      " unknown", int((raw == "unknown").sum()))
sleep = pd.to_numeric(raw, errors="coerce").dropna()
print("commute missing: -99 code", int((d["commute_min"] == -99).sum()))
commute = d.loc[d["commute_min"] != -99, "commute_min"]  # drop the -99 code

def summ(x):
    xs = np.sort(np.asarray(x, dtype=float)); n = len(xs)
    q_lin = np.quantile(xs, [0.25, 0.75])                    # linear = inclusive (default)
    q_pd = x.quantile([0.25, 0.75]).to_numpy()               # pandas: linear by default
    q_exc = np.quantile(xs, [0.25, 0.75], method="weibull")  # exclusive (R type 6)
    halves = [np.median(xs[:n // 2]), np.median(xs[n // 2:])]  # median of halves
    print(f"n={n} mean={x.mean():.4f} median={x.median():.2f} "
          f"sd(ddof=1)={x.std():.4f} sd(ddof=0)={np.std(xs):.4f}")
    print(f"Q1={q_lin[0]:.3f} Q3={q_lin[1]:.3f} (numpy linear, inclusive) | "
          f"pandas Q1={q_pd[0]:.3f} Q3={q_pd[1]:.3f}")
    print(f"Q1={q_exc[0]:.3f} Q3={q_exc[1]:.3f} (weibull, exclusive) | "
          f"halves Q1={halves[0]:.3f} Q3={halves[1]:.3f}")
    print(f"min={xs.min():.1f} max={xs.max():.1f} range={xs.max() - xs.min():.1f}")

print("sleep_hours (hours):");   summ(sleep)
print("commute_min (minutes):"); summ(commute)
# np.histogram bins are [a, b) except the last bin, which also includes b
print("sleep hist counts [5,6) [6,7) [7,8) [8,9) [9,10]:",
      np.histogram(sleep, bins=[5, 6, 7, 8, 9, 10])[0])
print("commute hist counts [0,20) [20,40) [40,60) [60,80) [80,100]:",
      np.histogram(commute, bins=[0, 20, 40, 60, 80, 100])[0])
