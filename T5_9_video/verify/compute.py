#!/usr/bin/env python3
"""Recompute every number shown in T5_9_video from deck 5.9 inputs.
Asserts against deck expected-values / figure CSVs / verbatim outputs.
Gated exercise scenarios (exercise_scenarios_synthetic.csv) are NOT used."""
import csv, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[4]
DECK = ROOT / "fs_slides/topics/W05/T5_9"
VDIR = pathlib.Path(__file__).resolve().parent.parent

def ppv(se, sp, pi): return se*pi/(se*pi+(1-sp)*(1-pi))
def npv(se, sp, pi): return sp*(1-pi)/(sp*(1-pi)+(1-se)*pi)
def counts(se, sp, pi, n):
    d, h = n*pi, n*(1-pi)
    return dict(tp=round(d*se), fn=round(d*(1-se)), fp=round(h*(1-sp)),
                tn=round(h*sp), n=n)

rows = list(csv.DictReader(open(DECK/"data/screening_scenarios_synthetic.csv")))
assert len(rows) == 4
scen = {r["scenario"]: r for r in rows}
def build(name):
    r = scen[name]; se, sp, pi, n = (float(r["sensitivity"]), float(r["specificity"]),
                                     float(r["prevalence"]), int(r["n_total"]))
    c = counts(se, sp, pi, n)
    assert c["tp"]+c["fn"]+c["fp"]+c["tn"] == n
    return dict(se=se, sp=sp, pi=pi, **c, pos=c["tp"]+c["fp"], neg=c["tn"]+c["fn"],
                ppv=round(ppv(se, sp, pi), 4), npv=round(npv(se, sp, pi), 4),
                fp_per_tp=round(c["fp"]/c["tp"], 2))

s1, s10 = build("screening_prev_1pct"), build("screening_prev_10pct")
fraud, fare = build("fraud_filter"), build("fare_gate_flag")
assert (s1["tp"], s1["fn"], s1["fp"], s1["tn"], s1["pos"]) == (90, 10, 495, 9405, 585)
assert (s1["ppv"], s1["npv"], s1["fp_per_tp"]) == (0.1538, 0.9989, 5.50)
assert (s10["tp"], s10["fn"], s10["fp"], s10["tn"], s10["pos"]) == (900, 100, 450, 8550, 1350)
assert (s10["ppv"], s10["npv"], s10["fp_per_tp"]) == (0.6667, 0.9884, 0.50)
assert (fraud["tp"], fraud["fp"], fraud["ppv"], fraud["fp_per_tp"]) == (95, 999, 0.0868, 10.52)
assert (fare["tp"], fare["fp"], fare["pos"], fare["ppv"], fare["npv"]) == (92, 398, 490, 0.1878, 0.9996)
# curve points (deck fig CSVs) + illustrative-claim audit numbers
curve = {p: round(ppv(0.90, 0.95, p), 4) for p in (0.001, 0.01, 0.10, 0.20)}
assert curve == {0.001: 0.0177, 0.01: 0.1538, 0.10: 0.6667, 0.20: 0.8182}, curve
markers = list(csv.DictReader(open(DECK/"data/fig_ppv_markers.csv")))
assert abs(float(markers[0]["ppv"]) - ppv(0.9, 0.95, 0.01)) < 1e-9
assert abs(float(markers[1]["ppv"]) - ppv(0.9, 0.95, 0.10)) < 1e-9
pos_csv = list(csv.DictReader(open(DECK/"data/fig_positive_counts.csv")))
assert [round(float(r["tp"])) for r in pos_csv] == [90, 900]
assert [round(float(r["fp"])) for r in pos_csv] == [495, 450]
out = (DECK/"outputs/screening_predictive_values_python.txt").read_text()
for s in ("rows in file: 4", "missing cells: 0", "PPV=0.1538 NPV=0.9989",
          "PPV=0.6667 NPV=0.9884", "PPV=0.1878 NPV=0.9996",
          "counts sum to n_total: True", "PPV at 10% > PPV at 1% (same test): True"):
    assert s in out, s
values = {
 "screening_1pct": s1, "screening_10pct": s10, "fraud": fraud, "fare_gate": fare,
 "curve": {"pi": [0.001, 0.01, 0.10, 0.20],
           "ppv": [curve[p] for p in (0.001, 0.01, 0.10, 0.20)],
           "sensitivity": 0.90, "lr_plus": round(0.90/0.05, 1)},
 "audit": {"claim_pct": 92, "average": round((0.90+0.95)/2, 3),
           "accuracy_1pct": round((90+9405)/10000, 4)},
 "workflow": {"rows": 4, "missing": 0,
              "output_lines": ["rows in file: 4", "missing cells: 0",
                               "PPV=0.1538  FP/TP=5.50", "PPV=0.6667  FP/TP=0.50",
                               "counts sum to n: True", "PPV rises: True"]},
 "source": "deck 5.9 v1.4 content.tex read in full (87 frames incl. gated "
           "exercises/solutions + appendix; data/code/outputs/prompts read); "
           "screening/fraud/fare recomputed from shipped synthetic CSV, asserted "
           "vs figure CSVs and verbatim Python output; gated exercise answers "
           "(F38-F39, F66-F75) not used or revealed; B13 threshold variant "
           "EXTENSION, unanswered",
}
(VDIR/"values.json").write_text(json.dumps(values, indent=1) + "\n")
print("verify OK", json.dumps(curve), s1["ppv"], s10["ppv"], fare["ppv"])
