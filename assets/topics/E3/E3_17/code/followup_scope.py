# AI-generated code, checked by running (Python 3.12.3, standard library).
import csv
with open("data/subgroup_synthetic.csv", newline="") as f:
    sub = list(csv.DictReader(f))
for r in sub:
    print(r["subgroup"], "n =", r["n"], "prevalence =", r["prevalence"],
          "sensitivity =", r["sensitivity"])
gap = float(sub[0]["sensitivity"]) - float(sub[1]["sensitivity"])
print(f"Sensitivity gap peak minus off-peak = {gap:.3f}")
print("Scoped claim: peak sensitivity 0.740 on n = 123 peak departures;")
print("off-peak sensitivity 0.182 on n = 178; no all-day claim.")
