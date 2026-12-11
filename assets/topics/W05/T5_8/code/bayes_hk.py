# AI-generated code, checked by running. Topic 5.8 Bayes (Hong Kong trips).
# Run from this topic folder: python3 code/bayes_hk.py
import platform
import pandas as pd
print("Python", platform.python_version())
d = pd.read_csv("data/hk_trips_synthetic.csv")  # synthetic teaching data
print("rows in file:", len(d))
print("missing values:", int(d.isna().sum().sum()))
print("modes in order:", " | ".join(d["mode"]))
print("prior sum:", f"{d['prior'].sum():.3f}")
joint = d["prior"] * d["p_late_given_mode"]     # P(mode and late)
print("joint P(mode and late):", " ".join(f"{v:.3f}" for v in joint))
total = joint.sum()                             # P(late), total probability
posterior = joint / total                       # P(mode | late), Bayes
print("P(late):", f"{total:.3f}")
print("posterior P(mode | late):", " ".join(f"{v:.3f}" for v in posterior))
print("posterior sum:", f"{posterior.sum():.3f}")
trips = 1000 * d["prior"]                       # natural frequencies
late = trips * d["p_late_given_mode"]
print("trips per 1000:", " ".join(f"{v:.0f}" for v in trips))
print("late per 1000:", " ".join(f"{v:.0f}" for v in late))
print("posterior from counts:", " ".join(f"{v:.3f}" for v in late / late.sum()))
