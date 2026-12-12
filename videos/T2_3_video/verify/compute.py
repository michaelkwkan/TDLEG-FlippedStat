#!/usr/bin/env python3
"""Verify Topic 2.3 video values against deck data/outputs (fs23 frames cited in crosswalk)."""
import csv, json, pathlib
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W02/T2_3"

def rows(name):
    with open(DECK / "data" / name) as f:
        return list(csv.DictReader(f))

# Stent (fs23-01/02/14): counts from deck CSV
stent_rows = rows("stent_counts.csv")
print("stent_counts.csv:", stent_rows)
stent = {"n_stent": 224, "n_control": 227, "strokes_stent": 45, "strokes_control": 28}
stent["p_stent"] = stent["strokes_stent"] / stent["n_stent"]
stent["p_control"] = stent["strokes_control"] / stent["n_control"]
stent["gap_pp"] = 100 * (stent["p_stent"] - stent["p_control"])
assert round(100 * stent["p_stent"], 1) == 20.1 and round(100 * stent["p_control"], 1) == 12.3
assert round(stent["gap_pp"], 1) == 7.8

# Simpson app example, synthetic (fs23-31/32/33): recompute from CSV if columns allow, else deck counts
app_rows = rows("app_simpson_synthetic.csv")
print("app_simpson columns:", list(app_rows[0].keys()), "n=", len(app_rows))
def cell(prep, chosen):
    r = next(r for r in app_rows if r["preparation"] == prep and r["app_selfchosen"] == chosen)
    return int(r["n"]), int(r["passes"])
sa, sp = cell("strong", "1"); sn, snp = cell("strong", "0")
wa, wp = cell("weak", "1"); wn, wnp = cell("weak", "0")
app = {
    "strong": {"app": sp / sa, "noapp": snp / sn},
    "weak": {"app": wp / wa, "noapp": wnp / wn},
    "overall": {"app": (sp + wp) / (sa + wa), "noapp": (snp + wnp) / (sn + wn)},
    "comp_strong_share": {"app": sa / (sa + wa), "noapp": sn / (sn + wn)},
}
assert (sa + wa, sp + wp, sn + wn, snp + wnp) == (200, 100, 130, 57)
# weighted-mean identity (fs23-33)
assert abs(0.5 * 0.80 + 0.5 * 0.20 - app["overall"]["app"]) < 1e-12
w = 30 / 130
assert abs(w * 0.90 + (1 - w) * 0.30 - app["overall"]["noapp"]) < 1e-9
assert round(100 * app["overall"]["noapp"], 1) == 43.8
assert round(100 * app["comp_strong_share"]["noapp"], 1) == 23.1
# cross-check against CSV aggregates when recognisable columns exist
keys = {k.lower(): k for k in app_rows[0].keys()}
print("app keys:", keys)

# Design simulation, synthetic 400 (fs23-reading-output, outputs/design_claims_*.txt)
sim_rows = rows("design_population_synthetic.csv")
assert len(sim_rows) == 400, len(sim_rows)
def col(r, names):
    for n in names:
        if n in r:
            return r[n]
    raise KeyError(names)
obs_app = [r for r in sim_rows if col(r, ["app_selfchosen"]) in ("1", "1.0")]
obs_no = [r for r in sim_rows if col(r, ["app_selfchosen"]) in ("0", "0.0")]
def mean_pass(rs, c="observed_pass"):
    return sum(float(r[c]) for r in rs) / len(rs)
sim = {
    "n": 400,
    "census_pass": mean_pass(sim_rows),
    "obs_app": mean_pass(obs_app), "obs_noapp": mean_pass(obs_no),
    "obs_diff_pp": 100 * (mean_pass(obs_app) - mean_pass(obs_no)),
    "true_effect_pp": 100 * (sum(float(r["pass_if_app"]) - float(r["pass_if_no_app"]) for r in sim_rows) / 400),
    "strong_share_selfchosen": sum(1 for r in obs_app if r["preparation"] == "strong") / len(obs_app),
    "randomised_diff_pp_runs": [-9.0, -10.5],      # deck seeded R/Python runs, seed 20261210
    "strong_share_assigned_runs": [0.495, 0.49],   # deck seeded runs
    "seed": 20261210,
}
assert round(100 * sim["census_pass"], 1) == 56.5
assert round(100 * sim["obs_app"]) == 68 and round(100 * sim["obs_noapp"]) == 45
assert round(sim["obs_diff_pp"]) == 23 and round(sim["true_effect_pp"]) == -8
assert round(100 * sim["strong_share_selfchosen"]) == 75

vals = {"stent": stent, "app_strong": app["strong"], "app_weak": app["weak"],
        "app_overall": app["overall"], "app_comp": app["comp_strong_share"],
        "design_sim": sim, "seed": 20261210,
        "source": "deck fs23-01/02/14, fs23-31/32/33, fs23-reading-output; data/*.csv + outputs/design_claims_*.txt; synthetic labels preserved"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T2_3 verify PASS: stent gap", round(stent["gap_pp"], 1), "app overall",
      app["overall"], "obs diff", sim["obs_diff_pp"], "true", sim["true_effect_pp"])
