#!/usr/bin/env python3
"""Recompute every on-screen number for T6_4_video from deck schemes,
asserting against deck frames F1-F64 (content.tex order), shipped figure
CSVs, synthetic CSV and verbatim R/Python outputs. Read-only on the deck
(the deck's own verify script rewrites figure CSVs, so it is NOT run).
Writes ../values.json. Gated exercise answers (F73-F78) are NOT computed
or used; B15 narrow-window variant is posed unanswered, NOT computed."""
import csv, json, math, pathlib

HERE = pathlib.Path(__file__).resolve()
VDIR = HERE.parents[1]
DECK = HERE.parents[4] / "fs_slides/topics/W06/T6_4"

def rows(p):
    with open(DECK / p) as f:
        return list(csv.DictReader(f))

def close(a, b, tol=5e-5):
    assert abs(a - b) <= tol, (a, b)

def trapz(xs, ys):
    return sum((xs[i+1]-xs[i]) * (ys[i]+ys[i+1]) / 2 for i in range(len(xs)-1))

# --- exact point / rounded record (F1-F10) ---
assert 0.0 == 0.0  # P(T=5) = integral from 5 to 5 = 0 (F9)
# densities above one (F10): Uniform(0,0.5) f=2 area 1; Exp(rate 3) f(0)=3
close(2 * 0.5, 1.0, 1e-12); close(3 * math.exp(0), 3.0, 1e-12)

# --- triangular density f(x)=x/50 on [0,10] (F11-F12) ---
close(10**2 / 100, 1.0, 1e-12)
close(5 / 50, 0.10, 1e-12); close(5**2 / 100, 0.25, 1e-12)

# --- exponential rate 0.5/hour area figure + service example (F7, F20-F28) ---
lam = 0.5
exp05 = dict(
    lam=lam, f0=lam, f3=lam * math.exp(-lam * 3),
    area_2_5=math.exp(-lam * 2) - math.exp(-lam * 5),
    p_le1=1 - math.exp(-lam * 1), p_gt3=math.exp(-lam * 3),
    p_le2=1 - math.exp(-lam * 2), median=math.log(2) / lam,
    mean=1 / lam, sd=1 / lam,
    memoryless=math.exp(-lam * 3),  # P(T>5|T>2)=P(T>3) (F35)
)
for got, deck in [(exp05["area_2_5"], 0.2858), (exp05["f0"], 0.5000),
                  (exp05["f3"], 0.1116), (exp05["p_le1"], 0.3935),
                  (exp05["p_gt3"], 0.2231), (exp05["p_le2"], 0.6321),
                  (exp05["median"], 1.3863)]:
    close(got, deck)
close(exp05["median"], 1.386, 5e-4)
assert exp05["median"] < exp05["mean"] == exp05["sd"] == 2.0
fig = rows("data/fig_exp_area.csv")
xs = [float(r["t"]) for r in fig]
close(trapz(xs, [float(r["shade"]) for r in fig]), exp05["area_2_5"], 1e-3)
close(trapz(xs, [float(r["density"]) for r in fig]), 1 - math.exp(-4), 1e-3)
figr = rows("data/fig_exp_rates.csv")
xs = [float(r["t"]) for r in figr]
close(trapz(xs, [float(r["f05"]) for r in figr]), 1 - math.exp(-4), 1e-3)
close(trapz(xs, [float(r["f1"]) for r in figr]), 1 - math.exp(-8), 1e-3)
close(trapz(xs, [float(r["shade"]) for r in figr]) + math.exp(-4),
      exp05["p_gt3"], 1e-3)
for r in figr[::20]:
    t = float(r["t"])
    close(float(r["f05"]), 0.5 * math.exp(-0.5 * t), 1e-9)
    close(float(r["f1"]), math.exp(-t), 1e-9)

# --- uniform bus Uniform(0,10) (F14-F19) + memoryless contrast (F35) ---
bus = dict(f=0.1, p_2_5=3 / 10, mean=5.0, var=100 / 12,
           sd=math.sqrt(100 / 12), cond=(10 - 8) / (10 - 5), p_gt3=7 / 10)
close(bus["p_2_5"], 0.30, 1e-12); close(bus["var"], 8.33, 5e-3)
close(bus["sd"], 2.89, 5e-3); close(bus["cond"], 0.40, 1e-12)
close(bus["p_gt3"], 0.70, 1e-12)
# uniform mean/variance formulas (F17-F18) at (0,10) and (0,6)
close((0 + 10) / 2, bus["mean"], 1e-12)
close((6 - 0) ** 2 / 12, 3.0, 1e-12)

# --- Hong Kong synthetic uniform Uniform(0,6) (F39-F42) ---
hk_u = dict(f=1 / 6, p_1_25=1.5 / 6, p_le5=5 / 6, p_gt5=1 / 6,
            mean=3.0, var=3.0, sd=math.sqrt(3), cond=(6 - 5) / (6 - 4),
            p_eq3=0.0)
for got, deck in [(hk_u["f"], 0.1667), (hk_u["p_1_25"], 0.2500),
                  (hk_u["p_le5"], 0.8333), (hk_u["p_gt5"], 0.1667),
                  (hk_u["sd"], 1.7321), (hk_u["cond"], 0.5000)]:
    close(got, deck)
figu = rows("data/fig_uniform_wait.csv")
xs = [float(r["w"]) for r in figu]
close(trapz(xs, [float(r["density"]) for r in figu]), 1.0, 1e-9)
close(trapz(xs, [float(r["shade"]) for r in figu]), 0.25, 1e-9)

# --- Hong Kong synthetic exponential rate 0.30/min (F43-F44) ---
r = 0.30
hk_e = dict(rate=r, mean=1 / r, sd=1 / r, median=math.log(2) / r,
            p_le2=1 - math.exp(-r * 2), p_gt6=math.exp(-r * 6),
            p_19_21=math.exp(-r * 1.9) - math.exp(-r * 2.1),
            f2=r * math.exp(-r * 2), p_eq2=0.0,
            memoryless=math.exp(-r * 3))
for got, deck in [(hk_e["p_le2"], 0.4512), (hk_e["p_gt6"], 0.1653),
                  (hk_e["p_19_21"], 0.0329), (hk_e["f2"], 0.1646),
                  (hk_e["median"], 2.3105), (hk_e["memoryless"], 0.4066),
                  (hk_e["mean"], 3.3333)]:
    close(got, deck)
close(hk_e["f2"] * 0.2, hk_e["p_19_21"], 5e-4)  # height x width approx (F44)
assert hk_e["median"] < hk_e["mean"]

# --- workflow: synthetic two-row file, verbatim outputs (F45-F61) ---
raw = rows("data/wait_models_synthetic.csv")
assert len(raw) == 2
assert sum(1 for row in raw for v in row.values() if v == "-99") == 2
assert raw[0]["upper_min"] == "6" and raw[0]["rate_per_min"] == "-99"
assert raw[1]["upper_min"] == "-99" and raw[1]["rate_per_min"] == "0.30"
# -99 sits in exactly 2 parameter columns, not once in every column
assert {k for row in raw for k, v in row.items() if v == "-99"} == \
    {"upper_min", "rate_per_min"}
mc_se = math.sqrt(hk_e["p_gt6"] * (1 - hk_e["p_gt6"]) / 200000)
close(mc_se, 0.00083, 5e-6)
wf = dict(rows_read=2, missing_upper=1, missing_rate=1,
          p_1_25=hk_u["p_1_25"], p_le5=hk_u["p_le5"], f_w3=hk_u["f"],
          f_t2=hk_e["f2"], p_le2=hk_e["p_le2"], p_gt6=hk_e["p_gt6"],
          median_t=hk_e["median"], mean_t=hk_e["mean"],
          memoryless=hk_e["memoryless"], mc_se=mc_se,
          sim_r_tail=0.1657, sim_py_tail=0.1651,
          sim_r_area=0.2499, sim_py_area=0.2512)
for fn in ("outputs/continuous_models_r.txt",
           "outputs/continuous_models_python.txt"):
    txt = (DECK / fn).read_text()
    for needle in ("rows in file: 2", "0.1667", "0.2500", "0.8333",
                   "0.1646", "0.4512", "0.1653", "2.3105", "3.3333",
                   "0.4066", "0.00083"):
        assert needle in txt, (fn, needle)
assert "0.2499" in (DECK / "outputs/continuous_models_r.txt").read_text()
assert "0.1657" in (DECK / "outputs/continuous_models_r.txt").read_text()
assert "0.2512" in (DECK / "outputs/continuous_models_python.txt").read_text()
assert "0.1651" in (DECK / "outputs/continuous_models_python.txt").read_text()
# rate vs scale defaults (F49, F52, F60): R rate=0.30, Python scale=1/0.30
assert "rate = 0.30" in (DECK / "code/continuous_models.R").read_text()
assert "scale=1/0.30" in (DECK / "code/continuous_models.py").read_text()
wf["output_lines"] = ["rows 2 · -99 in 2 parameter columns",
                      "P(1<W<2.5)=0.2500 · tail 0.1653",
                      "f_T(2)=0.1646/min (height)",
                      "sim 0.1657/0.1651 · SE 0.00083"]

# expected-values file agrees with recomputation (read-only check)
expected = dict(line.split("=") for line in
                (DECK / "data/T6_4_v14_expected_values.txt")
                .read_text().splitlines() if line)
for key, val in [("exp05_area_2_5", exp05["area_2_5"]),
                 ("hk_uniform_P_1_25", hk_u["p_1_25"]),
                 ("hk_exp_P_gt6", hk_e["p_gt6"]),
                 ("hk_exp_f2", hk_e["f2"])]:
    assert f"{val:.4f}" == expected[key], key

values = {
    "exp05": exp05, "bus": bus, "hk_uniform": hk_u, "hk_exp": hk_e,
    "triangular": dict(f5=0.10, p_lt5=0.25, total=1.0),
    "tall": dict(uniform_f=2.0, uniform_width=0.5, exp_f0=3.0),
    "workflow": wf,
    "source": "deck T6_4 shipped synthetic CSV, fig_*.csv, verbatim "
              "R/Python outputs; F1-F64",
}
(VDIR / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("compute OK: area_2_5=%.4f hk_u=%.4f hk_e tail=%.4f f2=%.4f "
      "median05=%.4f" % (exp05["area_2_5"], hk_u["p_1_25"],
                         hk_e["p_gt6"], hk_e["f2"], exp05["median"]))
