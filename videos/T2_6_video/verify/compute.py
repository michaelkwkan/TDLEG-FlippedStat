#!/usr/bin/env python3
"""Verify Topic 2.6 video values against deck data/outputs (fs26 frames in crosswalk)."""
import csv, json, math, pathlib
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W02/T2_6"

def wald(phat, n):
    se = math.sqrt(phat * (1 - phat) / n); moe = 1.96 * se
    return se, moe, phat - moe, phat + moe

# Marist (fs26-1/4/24/25/48..51): reported phat=0.66 (rounded), n=1018, MOE 3%
se, moe, lo, hi = wald(0.66, 1018)
marist = {"phat": 0.66, "n": 1018, "se": se, "moe": moe, "lo": lo, "hi": hi,
          "approx_count": 0.66 * 1018, "bound_1_sqrt_n": 1 / math.sqrt(1018),
          "two_thirds": 2 / 3}
assert round(se, 4) == 0.0148 and round(moe, 4) == 0.0291
assert round(lo, 3) == 0.631 and round(hi, 3) == 0.689
assert round(marist["bound_1_sqrt_n"], 3) == 0.031 and lo < 2 / 3 < hi

# Synthetic commute (fs26-5/6/33/34): recompute from CSV
with open(DECK / "data" / "commute_synthetic.csv") as f:
    rows = list(csv.DictReader(f))
valid = [r for r in rows if r["long_commute"] != "-99"]
x = sum(int(r["long_commute"]) for r in valid); n = len(valid)
phat = x / n; se, moe, lo, hi = wald(phat, n)
commute = {"rows": len(rows), "missing": len(rows) - n, "n": n, "x": x,
           "failures": n - x, "phat": phat, "se": se, "moe": moe, "lo": lo, "hi": hi,
           "bound": 0.98 / math.sqrt(n)}
print("commute:", commute)
assert (len(rows), commute["missing"], n, x, n - x) == (612, 12, 600, 252, 348)
assert phat == 0.42 and round(se, 4) == 0.0201 and round(moe, 4) == 0.0395
assert round(lo, 3) == 0.381 and round(hi, 3) == 0.459 and round(commute["bound"], 4) == 0.0400

# Synthetic indicator strip (fs26-8): 9 ones in 20
with open(DECK / "data" / "fig_indicator_strip.csv") as f:
    strip_rows = list(csv.DictReader(f))
ones = sum(1 for r in strip_rows if r["y_one"] not in ("", "nan"))
strip = {"n": len(strip_rows), "ones": ones, "phat": ones / len(strip_rows),
         "pattern": [1 if r["y_one"] not in ("", "nan") else 0 for r in strip_rows]}
assert strip["n"] == 20 and ones == 9 and strip["phat"] == 0.45

# Synthetic/hypothetical scatter (fs26-14/15): p=0.42, n=600, central 95% 0.381-0.459
sd = math.sqrt(0.42 * 0.58 / 600)
scatter = {"p": 0.42, "n": 600, "sd": sd, "lo": 0.42 - 1.96 * sd, "hi": 0.42 + 1.96 * sd}
assert round(sd, 3) == 0.020 and round(scatter["lo"], 3) == 0.381 and round(scatter["hi"], 3) == 0.459

# Worst-case MOE curve (fs26-31/32): 0.98/sqrt(n), halving sequence
ns = [100, 400, 1600, 6400]
moe_curve = {"n": ns, "moe": [0.98 / math.sqrt(k) for k in ns],
             "curve_n": [100, 200, 400, 800, 1600, 3200, 6400, 10000]}
moe_curve["curve_moe"] = [0.98 / math.sqrt(k) for k in moe_curve["curve_n"]]
assert all(abs(m - e) < 1e-12 for m, e in zip(moe_curve["moe"], [0.098, 0.049, 0.0245, 0.01225]))

# Synthetic HK transport (fs26-42/43/44): 744/1200
se, moe, lo, hi = wald(744 / 1200, 1200)
transport = {"x": 744, "n": 1200, "phat": 744 / 1200, "se": se, "moe": moe, "lo": lo, "hi": hi}
assert transport["phat"] == 0.62 and round(se, 4) == 0.0140 and round(moe, 4) == 0.0275
assert round(lo, 3) == 0.593 and round(hi, 3) == 0.647 and lo > 0.50

# Synthetic/hypothetical biased centre (fs26-47): p=0.50, centre 0.58, n=10000, half-width ~0.0098
biased = {"p": 0.50, "centre": 0.58, "n": 10000, "half_width": 0.98 / math.sqrt(10000)}
assert round(biased["half_width"], 4) == 0.0098

# Harder variant posed only (fs26-36): synthetic QC 18/500, claim below 5%. No verdict/bound computed or shown.
pose = {"x": 18, "n": 500, "phat": 18 / 500, "threshold": 0.05}
assert pose["phat"] == 0.036

# Dense worst-case curve + variance scaling (fs26-10/12/27/31/32)
moe_curve["dense_log10n"]=[2+2*i/40 for i in range(41)]  # n 100..10000
moe_curve["dense_moe"]=[0.98/math.sqrt(10**x) for x in moe_curve["dense_log10n"]]
assert abs(moe_curve["dense_moe"][0]-0.098)<1e-12 and abs(moe_curve["dense_moe"][-1]-0.0098)<1e-12
scaling={"n":[100,400,1600],"var_factor":[1.0,0.25,0.0625],"sd_factor":[1.0,0.5,0.25],
         "p_half_product":0.25}
assert scaling["var_factor"][1]==100/400 and scaling["sd_factor"][1]==math.sqrt(100/400)
# Normal-approx scatter density points (fs26-14/15), hypothetical p=0.42 n=600
scatter["density_x"]=[0.42+(i-20)*0.004 for i in range(41)]
scatter["density_y"]=[math.exp(-0.5*((x-0.42)/sd)**2)/(sd*math.sqrt(2*math.pi)) for x in scatter["density_x"]]

vals = {"marist": marist, "scaling": scaling, "commute": commute, "strip": strip, "scatter": scatter,
        "moe_curve": moe_curve, "transport": transport, "biased": biased, "qc_pose": pose,
        "source": "deck fs26-1/4/5/6/8/14/15/16/17/19/24/25/27/30/31/32/33/34/42/43/44/47/48/49/50/51; data/commute_synthetic.csv + outputs/proportion_moe_*.txt; synthetic/hypothetical labels preserved; Wald = normal approximation, plug-in SE"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T2_6 verify PASS: commute", phat, round(commute["moe"], 4), "marist moe", round(marist["moe"], 4),
      "transport", round(transport["lo"], 3), round(transport["hi"], 3))
