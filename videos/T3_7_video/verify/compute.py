#!/usr/bin/env python3
"""Verify Topic 3.7 video values against deck CSVs.
Gated exercise data/answers are deliberately not read (no exercise_summary,
no expected-values file): every number is recomputed from the synthetic
survey and the deck's constructed/clinic/finance summary CSVs."""
import csv, json, math, pathlib, statistics
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W03/T3_7"
def rows(name):
    with open(DECK / "data" / name) as f: return list(csv.DictReader(f))

# Synthetic survey (fs37-sixty-rows..., codes, denominators, overlap)
survey = rows("survey_sleep_commute_synthetic.csv")
sleep_raw = [r["sleep_hours"].strip() for r in survey]
comm_raw = [r["commute_min"].strip() for r in survey]
sleep = [float(x) for x in sleep_raw if x not in ("", "unknown")]
comm = [float(x) for x in comm_raw if x != "-99"]
both = [(float(s), float(c)) for s, c in zip(sleep_raw, comm_raw)
        if s not in ("", "unknown") and c != "-99"]
assert len(survey) == 60
assert sleep_raw.count("") == 3 and sleep_raw.count("unknown") == 1
assert comm_raw.count("-99") == 2
assert (len(sleep), len(comm), len(both)) == (56, 58, 54)
assert max(0, 56 + 58 - 60) == 54  # overlap bound, equality: disjoint missing sets
smean, smed, ssd = statistics.mean(sleep), statistics.median(sleep), statistics.stdev(sleep)
cmean, cmed = statistics.mean(comm), statistics.median(comm)
assert round(smean, 2) == 6.91 and smed == 7.0 and round(ssd, 3) == 0.831
assert round(sum(sleep), 1) == 386.8 and (min(sleep), max(sleep)) == (5.2, 9.0)
assert round(cmean, 2) == 45.45 and cmed == 45.5
cc_sleep = statistics.mean([s for s, _ in both]); cc_comm = statistics.mean([c for _, c in both])
assert round(cc_sleep, 2) == 6.93 and round(cc_comm, 2) == 44.59
r = statistics.correlation([s for s, _ in both], [c for _, c in both])
assert round(r, 2) == 0.25
hist = [sum(1 for x in sleep if lo <= x < lo + 1) for lo in (5, 6, 7, 8, 9)]
assert hist == [7, 19, 25, 4, 1]
spike = rows("fig_spike.csv")
assert [int(x["observed"]) for x in spike] == hist
assert [int(x["invented"]) for x in spike] == [0, 4, 0, 0, 0]

# Sensitivity bounds for sleep, missing in [4,10] h (assumption stated)
total = sum(sleep)
lo_b, hi_b = (total + 4 * 4) / 60, (total + 4 * 10) / 60
assert (round(lo_b, 2), round(hi_b, 2)) == (6.71, 7.11)

# Mean-filling audit: SS unchanged, divisor 55 -> 59
ss = sum((x - smean) ** 2 for x in sleep)
assert round(ss, 2) == 37.96
sd_filled = math.sqrt(ss / 59); factor = math.sqrt(55 / 59)
assert round(sd_filled, 3) == 0.802 and round(factor, 3) == 0.966
se_honest, se_filled = ssd / math.sqrt(56), sd_filled / math.sqrt(60)
assert (round(se_honest, 3), round(se_filled, 3)) == (0.111, 0.104)
assert round(100 * (1 - se_filled / se_honest), 1) == 6.7

# Constructed complete-case example (synthetic; missing mean assumed, labelled)
cons = {x["group"]: x for x in rows("constructed_example_summary.csv")}
assert (int(cons["reported"]["n"]), float(cons["reported"]["mean_sleep_h"])) == (80, 7.0)
assert (int(cons["not_reported"]["n"]), float(cons["not_reported"]["mean_sleep_h"])) == (20, 5.5)
cons_all = (80 * 7.0 + 20 * 5.5) / 100
assert cons_all == 6.7 and round(7.0 - cons_all, 1) == 0.3

# Synthetic Sha Tin clinic (returners, scenario, bounds [-5,15])
clin = {x["group"]: x for x in rows("clinic_summary.csv")}
assert (int(clin["returned"]["n"]), float(clin["returned"]["mean_systolic_reduction_mmHg"])) == (96, 8.0)
assert int(clin["did_not_return"]["n"]) == 24
clin_scenario = (96 * 8.0 + 24 * 2.0) / 120
clin_lo, clin_hi = (96 * 8.0 + 24 * -5) / 120, (96 * 8.0 + 24 * 15) / 120
assert clin_scenario == 6.8 and (clin_lo, clin_hi) == (5.4, 9.4)

# Synthetic finance suspension audit (mean-fill only, never a fix)
fin = {x["group"]: x for x in rows("finance_summary.csv")}
fin_factor = math.sqrt(39 / 49)
assert round(fin_factor, 3) == 0.892
assert round(1.20 * fin_factor, 2) == 1.07
fin_se_h, fin_se_f = 1.20 / math.sqrt(40), (1.20 * fin_factor) / math.sqrt(50)
assert (round(fin_se_h, 3), round(fin_se_f, 3)) == (0.190, 0.151)
assert round(100 * (1 - fin_se_f / fin_se_h)) == 20

vals = {
 "survey": {"rows": 60, "sleep_missing": 4, "sleep_blank": 3, "sleep_unknown": 1,
   "commute_missing": 2, "sleep_n": 56, "commute_n": 58, "both_n": 54,
   "overlap_bound": 54, "sleep_mean": smean, "sleep_median": smed,
   "sleep_sd": ssd, "sleep_total": total, "sleep_min": min(sleep),
   "sleep_max": max(sleep), "commute_mean": cmean, "commute_median": cmed,
   "cc_sleep_mean": cc_sleep, "cc_commute_mean": cc_comm, "r_both": r,
   "hist_bins": [[5, 6], [6, 7], [7, 8], [8, 9], [9, 10]], "hist_observed": hist,
   "hist_invented": [0, 4, 0, 0, 0], "synthetic": True},
 "bounds_sleep": {"assumed_missing_range_h": [4, 10], "low": lo_b, "high": hi_b,
   "centre_available_case": smean, "not_a_confidence_interval": True},
 "mean_fill": {"ss": ss, "sd_observed": ssd, "sd_filled": sd_filled,
   "factor": factor, "se_honest_naive": se_honest, "se_filled_naive": se_filled,
   "se_shrink_pct": 100 * (1 - se_filled / se_honest), "n_observed": 56, "n_filled": 60},
 "constructed": {"reported_n": 80, "reported_mean": 7.0, "missing_n": 20,
   "missing_mean_assumed": 5.5, "everyone_mean": cons_all, "bias": 7.0 - cons_all,
   "synthetic": True},
 "clinic": {"enrolled": 120, "returned_n": 96, "returned_mean": 8.0,
   "missing_n": 24, "scenario_missing_mean": 2.0, "scenario_everyone": clin_scenario,
   "assumed_missing_range": [-5, 15], "bounds": [clin_lo, clin_hi], "synthetic": True},
 "finance": {"observed_days": 40, "filled_days": 10, "n_filled": 50,
   "sd_observed_pct": 1.20, "factor": fin_factor, "sd_filled_pct": 1.20 * fin_factor,
   "se_honest_naive_pct": fin_se_h, "se_filled_naive_pct": fin_se_f,
   "se_shrink_pct": 100 * (1 - fin_se_f / fin_se_h), "synthetic": True},
 "source": "deck fs37 frames (see crosswalk); data/survey_sleep_commute_synthetic.csv, "
           "fig_spike.csv, constructed_example_summary.csv, clinic_summary.csv, "
           "finance_summary.csv; synthetic/constructed labels preserved; "
           "workflow/exercises/casebook omitted (one insight); gated answers not read"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T3_7 verify PASS: n 56/58/54 mean", round(smean, 4), "bounds",
      round(lo_b, 4), round(hi_b, 4), "sd", round(ssd, 4), "->", round(sd_filled, 4))
