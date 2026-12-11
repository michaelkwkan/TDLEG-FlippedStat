# AI-generated code, checked by running. Topic 5.9 screening/base rates.
# Run from this topic folder: python3 code/screening_predictive_values.py
import platform
import numpy as np, pandas as pd
print("Python", platform.python_version(), "| pandas", pd.__version__)
d = pd.read_csv("data/screening_scenarios_synthetic.csv")
print("rows in file:", len(d))                 # diagnostics before results
print("missing cells:", int(d.isna().sum().sum()))  # no missing code used
# Natural frequencies first: split by truth, then by test result.
d["tp"] = d.n_total * d.prevalence * d.sensitivity
d["fn"] = d.n_total * d.prevalence * (1 - d.sensitivity)
d["fp"] = d.n_total * (1 - d.prevalence) * (1 - d.specificity)
d["tn"] = d.n_total * (1 - d.prevalence) * d.specificity
# Predictive values condition on the result: read down the columns.
d["ppv"] = d.tp / (d.tp + d.fp)                # P(condition | positive)
d["npv"] = d.tn / (d.tn + d.fn)                # P(no condition | negative)
for _, r in d.iterrows():
    print(f"{r.scenario}: TP={r.tp:.0f} FN={r.fn:.0f} "
          f"FP={r.fp:.0f} TN={r.tn:.0f}")
    print(f"  PPV={r.ppv:.4f} NPV={r.npv:.4f} FP per TP={r.fp / r.tp:.2f}")
# Checks: counts rebuild each N; same test, PPV rises with prevalence.
total = d.tp + d.fn + d.fp + d.tn
print("counts sum to n_total:", bool((total == d.n_total).all()))
print("PPV at 10% > PPV at 1% (same test):", bool(d.ppv[1] > d.ppv[0]))
# Figure data for the slides: PPV curve and markers, screening test.
prev = np.arange(0.001, 0.2005, 0.001)
ppv = 0.90 * prev / (0.90 * prev + 0.05 * (1 - prev))   # Bayes formula
pd.DataFrame({"prevalence": prev, "ppv": ppv}).to_csv(
    "data/fig_ppv_curve.csv", index=False)
d.iloc[:2].assign(prevalence=[0.01, 0.10])[["prevalence", "ppv"]].to_csv(
    "data/fig_ppv_markers.csv", index=False)
pd.DataFrame({"position": [1, 2], "tp": d.tp[:2], "fp": d.fp[:2]}).to_csv(
    "data/fig_positive_counts.csv", index=False)
pd.DataFrame({"prevalence": [0, 0.20], "sensitivity": [0.90, 0.90]}).to_csv(
    "data/fig_sensitivity_line.csv", index=False)
print("figure CSVs written to data/fig_*.csv")
print("no randomness, so no seed is needed")
