#!/usr/bin/env python3
"""Recompute every number shown in T7_5_video from deck 7.5 inputs.
Asserts against shipped synthetic commute/transfer CSVs, figure CSVs,
expected-values file and verbatim R/Python outputs (read-only; deck verify
not run, as it rewrites figure CSVs). Gated exercise/transfer answers
(F72, F74, F76, F78, F80) NOT used; B20 prior-guess-55 variant is an
unanswered EXTENSION, not computed here. IMS2-adapted commute framing
credited in description + B22 (CC BY-SA 3.0)."""
import csv, json, math, pathlib, statistics
from scipy import stats
ROOT = pathlib.Path(__file__).resolve().parents[4]
DECK = ROOT / "fs_slides/topics/W07/T7_5"
VDIR = pathlib.Path(__file__).resolve().parent.parent

def close(a, b, tol=1e-6): assert abs(a - b) < tol, (a, b)

# --- synthetic commute sample from shipped CSV (deck F43-F45) ---
rows = list(csv.DictReader(open(DECK / "data/commute_synthetic.csv")))
assert len(rows) == 25
x = [float(r["commute_min"]) for r in rows]
assert x == [28, 32, 35, 38, 40, 42, 44, 30, 36, 39, 41, 45, 48, 33, 37,
             40, 43, 46, 52, 58, 34, 39, 44, 50, 65]
xm, xmed = statistics.mean(x), statistics.median(x)
close(xm, 41.56); close(xmed, 40.0)
shrink_x = 0.8 * xm + 8; close(shrink_x, 41.248, 1e-9)
s2_n1 = statistics.variance(x)          # n-1 divisor
s2_n = statistics.pvariance(x)          # n divisor
close(s2_n1, 73.0067, 1e-4); close(s2_n, 70.0864, 1e-4)
s = math.sqrt(s2_n1); close(s, 8.54439, 1e-4)
close(s2_n1 / 25, 2.92027, 1e-4)         # plug-in Var(Xbar)
close(12 / s, 1.40443, 1e-4)            # sigma12 / s ratio
# commute strip points (deck fig_commute_points.csv, read-only check)
pts = list(csv.DictReader(open(DECK / "data/fig_commute_points.csv")))
assert len(pts) == 25
assert [float(r["commute_min"]) for r in pts] == x
commute_pts = [[float(r["commute_min"]), float(r["jitter"])] for r in pts]

# --- three sampling distributions, sigma=10, n=25 (deck F8-F9) ---
sd_mean, sd_med, sd_x1 = 10 / math.sqrt(25), math.sqrt(math.pi / 2) * 10 / 5, 10.0
close(sd_mean, 2.0); close(sd_med, 2.50663, 1e-4); close(sd_x1, 10.0)
close(sd_x1 / sd_mean, 5.0)              # mean 5x as precise as X1
eff_med = 2 / math.pi; close(eff_med, 0.63662, 1e-4)
extra_pct = (1 / eff_med - 1) * 100; close(extra_pct, 57.0796, 1e-3)

# --- Laplace smoothing, n=20 (deck F16-F18, F39-F40) ---
def laplace(p):
    phat = {"bias": 0.0, "var": p * (1 - p) / 20}
    phat["mse"] = phat["var"] + phat["bias"] ** 2
    lap = {"bias": (20 * p + 1) / 22 - p, "var": 20 * p * (1 - p) / 22 ** 2}
    lap["mse"] = lap["var"] + lap["bias"] ** 2
    return phat, lap
lp01, ll01 = laplace(0.1); lp05, ll05 = laplace(0.5)
close(ll01["bias"], 0.036364, 1e-5); close(ll01["var"], 0.003719, 1e-5)
close(ll01["mse"], 0.005041, 1e-5); close(lp01["mse"], 0.0045)
close(ll05["bias"], 0.0); close(ll05["var"], 0.010331, 1e-5)
close(ll05["mse"], 0.010331, 1e-5); close(lp05["mse"], 0.0125)

# --- SD(Xbar) = 10/sqrt(n) landmarks (deck F24-F25) ---
for n, sd in ((25, 2.0), (100, 1.0), (400, 0.5)): close(10 / math.sqrt(n), sd)

# --- Exp(1) median, n=3 (deck F21) ---
close(1 / 3 + 1 / 2, 0.833333, 1e-5); close(math.log(2), 0.693147, 1e-5)

# --- divisor MSE table, sigma^2=25, normal (deck F37-F38) ---
def div_mse(n, d, sig2=25.0):
    var = 2 * (n - 1) * sig2 ** 2 / d ** 2
    bias = sig2 * (n - 1) / d - sig2
    return var + bias ** 2
div_table = {}
for n in (5, 10, 20):
    div_table[str(n)] = {"n_1": div_mse(n, n - 1), "n": div_mse(n, n),
                         "n_1plus": div_mse(n, n + 1)}
assert [round(div_table["5"][k], 1) for k in ("n_1", "n", "n_1plus")] == [312.5, 225.0, 208.3]
assert [round(div_table["10"][k], 1) for k in ("n_1", "n", "n_1plus")] == [138.9, 118.8, 113.6]
assert [round(div_table["20"][k], 1) for k in ("n_1", "n", "n_1plus")] == [65.8, 60.9, 59.5]

# --- target diagram MSEs (deck F35-F36) ---
target_mse = {"A": 0.0 ** 2 + 2.0 ** 2, "B": 1.0 ** 2 + 1.0 ** 2,
              "C": 2.5 ** 2 + 0.5 ** 2}
assert target_mse == {"A": 4.0, "B": 2.0, "C": 6.5}
target_pts = {}
for k in ("A", "B", "C"):
    trows = list(csv.DictReader(open(DECK / f"data/fig_target_{k}.csv")))
    assert len(trows) == 14
    target_pts[k] = [[float(r["x"]), float(r["y"])] for r in trows]
# centroids land near the stated 1-D biases (schematic 2-D scatter)
assert abs(statistics.mean(p[0] for p in target_pts["A"]) - 0.0) < 1.0
assert abs(statistics.mean(p[0] for p in target_pts["B"]) - 1.0) < 1.0
assert abs(statistics.mean(p[0] for p in target_pts["C"]) - 2.5) < 1.0
rings = list(csv.DictReader(open(DECK / "data/fig_target_rings.csv")))
assert len(rings) == 121

# --- shrinkage 0.9*Xbar toward 0, mu=50, Var(Xbar)=4 (deck F41) ---
close(0.81 * 4 + 5 ** 2, 28.24)

# --- commute exact bias/variance/MSE, teaching model sigma=12, n=25 ---
def shrink_stats(mu):
    bias = 0.8 * mu + 8 - mu; var = 0.8 ** 2 * 12 ** 2 / 25
    return {"bias": bias, "var": var, "mse": var + bias ** 2}
mean_stats = {"bias": 0.0, "var": 12 ** 2 / 25, "mse": 12 ** 2 / 25}
commute_table = {"42": {"mean": mean_stats, "shrink": shrink_stats(42)},
                 "55": {"mean": mean_stats, "shrink": shrink_stats(55)}}
close(commute_table["42"]["shrink"]["mse"], 3.8464, 1e-4)
close(commute_table["55"]["shrink"]["mse"], 12.6864, 1e-4)
# MSE crossings: 3.6864 + (8-0.2 mu)^2 = 5.76 -> mu = 32.8, 47.2
disc = math.sqrt(5.76 - 3.6864)
cross = sorted([(8 - disc) / 0.2, (8 + disc) / 0.2])
close(cross[0], 32.8, 1e-9); close(cross[1], 47.2, 1e-9)

# --- s^2 divisor theory, sigma^2=144, n=25 (deck F66 reading) ---
close(2 * 144 ** 2 / 24, 1728)                    # Var(s^2 n-1)
close((24 * 144 / 25) - 144, -5.76)               # bias of divisor-n
close(2 * 24 * 144 ** 2 / 25 ** 2, 1592.52, 1e-2)  # Var(s^2 n)
close(1592.52 + 5.76 ** 2, 1625.70, 1e-2)         # MSE(s^2 n)

# --- sensor transfer, 25 sensors, SD 10, shared offset +3 (deck F29-F30) ---
close(10 / math.sqrt(25), 2.0)

# --- density / MSE curve arrays for true-geometry plotting ---
def curve(xs, ys): return [[round(float(x), 4), round(float(y), 6)] for x, y in zip(xs, ys)]
sx = [(-120 + i) / 10 for i in range(241)]       # -12..12
samp = {"x": sx,
        "mean": curve(sx, stats.norm.pdf(sx, 0, 2.0)),
        "median": curve(sx, stats.norm.pdf(sx, 0, sd_med)),
        "x1": curve(sx, stats.norm.pdf(sx, 0, 10.0))}
# spot-check against deck figure CSV (read-only)
fig_s = list(csv.DictReader(open(DECK / "data/fig_sampling_densities.csv")))
r0 = min(fig_s, key=lambda r: abs(float(r["x"])))
close(float(r0["mean"]), float(stats.norm.pdf(0, 0, 2.0)), 1e-5)
close(float(r0["median"]), float(stats.norm.pdf(0, 0, sd_med)), 1e-5)
close(float(r0["x1"]), float(stats.norm.pdf(0, 0, 10.0)), 1e-5)
ns = list(range(5, 401))
sd_curve = {"n": ns, "sd": [round(10 / math.sqrt(n), 4) for n in ns]}
fig_sd = list(csv.DictReader(open(DECK / "data/fig_sd_vs_n.csv")))
for n, sd in ((25, 2.0), (100, 1.0), (400, 0.5)):
    row = next(r for r in fig_sd if int(r["n"]) == n)
    close(float(row["sd"]), sd, 1e-4)
ps = [i / 100 for i in range(2, 99)]
mse_p = {"p": ps,
         "phat": [round(p * (1 - p) / 20, 6) for p in ps],
         "laplace": [round(laplace(p)[1]["mse"], 6) for p in ps]}
fig_p = list(csv.DictReader(open(DECK / "data/fig_mse_vs_p.csv")))
row = min(fig_p, key=lambda r: abs(float(r["p"]) - 0.1))
close(float(row["mse_phat"]), 0.1 * 0.9 / 20, 1e-4)
close(float(row["mse_laplace"]), laplace(0.1)[1]["mse"], 1e-4)
mus = [30 + i * 0.25 for i in range(121)]        # 30..60
mse_mu = {"mu": mus,
          "mean": [5.76] * len(mus),
          "shrink": [round(3.6864 + (8 - 0.2 * mu) ** 2, 4) for mu in mus]}
fig_mu = list(csv.DictReader(open(DECK / "data/fig_mse_vs_mu.csv")))
row = next(r for r in fig_mu if abs(float(r["mu"]) - 42) < 0.01)
close(float(row["mse_shrink"]), 3.8464, 1e-3)
assert all(float(r["mse_shrink"]) < 5.76 for r in fig_mu
           if 33.0 <= float(r["mu"]) <= 47.0)
assert all(float(r["mse_shrink"]) > 5.76 for r in fig_mu
           if float(r["mu"]) in (30.0, 55.0, 60.0))

# --- verbatim outputs (read-only assertions) ---
r_out = (DECK / "outputs/commute-R.txt").read_text()
py_out = (DECK / "outputs/commute-python.txt").read_text()
sim_r = (DECK / "outputs/simulate-R.txt").read_text()
sim_py = (DECK / "outputs/simulate-python.txt").read_text()
out_lines = ["rows: 25 missing cells: 0",
             "mean: 41.56  median: 40",
             "s2 divisor n-1: 73.00667  s: 8.544394",
             "s2 divisor n: 70.0864",
             "mu 42 shrink bias -0.4 var 3.6864 MSE 3.8464  mean MSE 5.76"]
for line in out_lines: assert line in r_out, line
for line in ("mean: 41.56  median: 40.0",
          "s2 divisor n-1 (ddof=1): 73.00666666666667",
          "s2 divisor n (ddof=0): 70.0864",
          "mu 42 shrink bias -0.4 var 3.69 MSE 3.85 mean MSE 5.76"):
    assert line in py_out, line
for line in ("mean bias 0.011 var 5.72 MSE 5.72",
          "shrink bias -0.391 var 3.66 MSE 3.81",
          "s2_n_1 bias -0.003 var 1712.18 MSE 1712.18",
          "s2_n bias -5.763 var 1577.94 MSE 1611.15",
          "MCSE of simulated bias of mean: 0.017"):
    assert line in sim_py, line
for line in ("shrink -0.393    3.684    3.838",
          "s2_n   -5.611 1589.171 1620.653"):
    assert line in sim_r, line
exp_txt = (DECK / "expected_values.txt").read_text()
for line in ("commute mean = 41.56", "commute s2 divisor n-1 = 73.0067",
          "Laplace MSE p=0.1 = 0.00504132", "divisor n+1 MSE n=5 = 208.333",
          "shrink MSE mu=42 = 3.8464", "shrink MSE mu=55 = 12.6864",
          "MSE crossing mu (upper) = 47.2", "MSE(s2 n) theory = 1625.7"):
    assert line in exp_txt, line

values = {
    "sampling": {"sds": {"mean": sd_mean, "median": round(sd_med, 5),
                         "x1": sd_x1},
                 "curves": samp},
    "sd_vs_n": {"curve": sd_curve,
                "landmarks": {"25": 2.0, "100": 1.0, "400": 0.5}},
    "laplace": {"p01": {"phat": {k: round(v, 6) for k, v in lp01.items()},
                        "laplace": {k: round(v, 6) for k, v in ll01.items()}},
                "p05": {"phat": {k: round(v, 6) for k, v in lp05.items()},
                        "laplace": {k: round(v, 6) for k, v in ll05.items()}}},
    "divisor_mse": {n: {k: round(v, 4) for k, v in d.items()}
                    for n, d in div_table.items()},
    "target": {"mse": target_mse, "points": target_pts, "rings": [1, 2, 3]},
    "shrink09": {"mse_mu50": 28.24, "var_mean": 4.0},
    "commute": {"n": 25, "mean": xm, "median": xmed, "shrink": round(shrink_x, 4),
                "s2_n1": round(s2_n1, 4), "s2_n": round(s2_n, 4),
                "s": round(s, 5), "plugin_var": round(s2_n1 / 25, 5),
                "model_var": 5.76, "points": commute_pts,
                "table": {"42": {k: {kk: round(vv, 4) for kk, vv in v.items()}
                                 for k, v in commute_table["42"].items()},
                          "55": {k: {kk: round(vv, 4) for kk, vv in v.items()}
                                 for k, v in commute_table["55"].items()}},
                "crossings": cross},
    "mse_vs_p": mse_p, "mse_vs_mu": mse_mu,
    "efficiency": {"median": round(eff_med, 5), "extra_pct": round(extra_pct, 2)},
    "exp_median": {"e_median": round(1 / 3 + 1 / 2, 6),
                   "pop_median": round(math.log(2), 6)},
    "s2_theory": {"var_n1": 1728, "bias_n": -5.76, "var_n": 1592.52,
                  "mse_n": 1625.70},
    "sensor": {"sd_avg": 2.0, "bias": 3.0},
    "sim": {"python": {"mean_bias": 0.011, "mean_mse": 5.72,
                       "shrink_mse": 3.81, "s2n1_mse": 1712.18,
                       "s2n_mse": 1611.15, "mcse": 0.017},
            "r": {"mean_bias": 0.009, "shrink_mse": 3.838,
                  "s2n1_mse": 1724.38, "s2n_mse": 1620.65},
            "theory": {"mean_mse": 5.76, "shrink_mse": 3.85,
                       "s2n1_mse": 1728, "s2n_mse": 1625.70}},
    "output_lines": out_lines,
    "source": "deck T7_5 synthetic commute CSV + figure CSVs + expected values + "
              "verbatim R/Python outputs; gated F72/F74/F76/F78/F80 not used; "
              "B20 prior-guess-55 variant unanswered EXTENSION, not computed; "
              "IMS2-adapted commute framing credited (CC BY-SA 3.0)",
}
(VDIR / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("values.json written; all assertions passed")
