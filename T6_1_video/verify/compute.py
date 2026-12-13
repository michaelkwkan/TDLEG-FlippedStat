#!/usr/bin/env python3
"""Recompute every number shown in T6_1_video from deck 6.1 inputs.
Asserts against shipped synthetic CSV, expected-values file and verbatim
Python/R outputs. Gated exercise/transfer distributions are NOT used."""
import csv, json, math, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[4]
DECK = ROOT / "fs_slides/topics/W06/T6_1"
VDIR = pathlib.Path(__file__).resolve().parent.parent

rows = list(csv.DictReader(open(DECK / "data/discrete_distributions_synthetic.csv")))
assert len(rows) == 14
assert sum(1 for r in rows if float(r["value"]) == -99 or float(r["probability"]) == -99) == 0
dists = {}
for r in rows:
    dists.setdefault(r["distribution"], []).append((float(r["value"]), float(r["probability"])))

def stats(pairs):
    x = [a for a, _ in pairs]; p = [b for _, b in pairs]
    assert all(v >= 0 for v in p) and abs(sum(p) - 1) < 1e-9
    mu = sum(a * b for a, b in pairs)
    ex2 = sum(a * a * b for a, b in pairs)
    var = ex2 - mu ** 2
    return dict(x=x, p=p, sum_p=round(sum(p), 10), mean=round(mu, 10),
                ex2=round(ex2, 10), var=round(var, 10), sd=round(math.sqrt(var), 6))

req = stats(dists["requests_per_hour"])
assert req["x"] == [0, 1, 2, 3, 4] and req["p"] == [0.10, 0.25, 0.35, 0.20, 0.10]
cdf, run = [], 0.0
for p in req["p"]:
    run += p; cdf.append(round(run, 10))
assert cdf == [0.10, 0.35, 0.70, 0.90, 1.00]
assert round(sum(p for x, p in zip(req["x"], req["p"]) if x >= 3), 10) == 0.30
assert round(sum(p for x, p in zip(req["x"], req["p"]) if 1 < x <= 3), 10) == 0.55
assert round(sum(p for x, p in zip(req["x"], req["p"]) if 1 <= x <= 3), 10) == 0.80
assert (req["mean"], req["ex2"], req["var"], req["sd"]) == (1.95, 5.05, 1.2475, 1.116915)
contrib = [round(x * p, 10) for x, p in zip(req["x"], req["p"])]
assert contrib == [0, 0.25, 0.70, 0.60, 0.40] and abs(sum(contrib) - 1.95) < 1e-9
# variance by definition equals shortcut
var_def = sum((x - 1.95) ** 2 * p for x, p in zip(req["x"], req["p"]))
assert abs(var_def - 1.2475) < 1e-9
profit = dict(mean=round(50 + 20 * req["mean"], 10), var=round(400 * req["var"], 10),
              sd=round(20 * req["sd"], 6))
assert profit == {"mean": 89, "var": 499, "sd": 22.3383} or abs(profit["sd"] - 22.338308) < 1e-4
ins = stats(dists["insurance_payout_hkd"])
assert (ins["mean"], ins["var"]) == (120, 1005600) and abs(ins["sd"] - 1002.796091) < 1e-6
z = stats(dists["all_or_nothing_requests"])
assert (z["mean"], z["var"]) == (1.95, 3.9975) and abs(z["sd"] - 1.999375) < 1e-6
journey = stats(dists["journey_extra_minutes"])
assert (journey["mean"], journey["var"]) == (1.85, 6.5275)
unweighted = sum(req["x"]) / len(req["x"])
assert unweighted == 2.0
py = (DECK / "outputs/discrete_rv_python.txt").read_text()
r = (DECK / "outputs/discrete_rv_r.txt").read_text()
for s in ("rows: 14 missing codes: 0",
          "requests_per_hour sum_p= 1 E= 1.95 Var= 1.2475 SD= 1.116915395",
          "insurance_payout_hkd sum_p= 1 E= 120 Var= 1005600 SD= 1002.796091",
          "all_or_nothing_requests sum_p= 1 E= 1.95 Var= 3.9975 SD= 1.999374902",
          "P(1 < requests <= 3) = 0.55",
          "profit 50+20X: E = 89 Var = 499 SD = 22.3383079"):
    assert s in py, s
assert "rows: 14  missing codes: 0" in r and "SD= 1.116915" in r
exp = (DECK / "data/T6_1_v14_expected_values.txt").read_text()
assert "E(X)=1.95, E(X^2)=5.05, Var(X)=1.2475, SD(X)=1.116915" in exp

values = {
    "requests": {**req, "cdf": cdf, "contributions": contrib,
                 "p_ge_3": 0.30, "p_1_lt_x_le_3": 0.55, "p_1_le_x_le_3": 0.80,
                 "mode": 2, "p_mode": 0.35},
    "profit": profit,
    "insurance": ins,
    "all_or_nothing": z,
    "journey": journey,
    "audit": {"unweighted_mean": unweighted, "mislabelled_sd": 1.2475},
    "workflow": {"rows": 14, "missing": 0,
                 "output_lines": ["rows: 14 missing codes: 0",
                                  "requests sum_p= 1 E= 1.95",
                                  "Var= 1.2475 SD= 1.116915395"]},
    "source": "deck T6_1 data/discrete_distributions_synthetic.csv; F5-F54; gated F62-F66 not used",
}
(VDIR / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("values.json written; all assertions passed")
