#!/usr/bin/env python3
"""Verify every number in Topic E1.13 v1.4 and generate figure CSVs.

Run from the topic folder:  python3 data/verify_E1_13_v14.py
Requires outputs/protocol_simulation_python.txt (verbatim run output);
the R output is checked too when present.
"""
import csv
import math
import re
import sys
from pathlib import Path

from scipy.stats import norm

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
fails = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f"  {detail}" if detail else ""))
    if not cond:
        fails.append(name)


def close(a, b, tol=5e-4):
    return abs(a - b) <= tol


# ---- shipped input datasets (synthetic planning inputs) ----
inputs = [
    ("outcomes_tested_k", 10), ("per_test_alpha", 0.05),
    ("best_secondary_p", 0.03), ("difference_worth_detecting_marks", 5),
    ("sd_each_arm_marks", 10), ("treated_adherers", 45),
    ("treated_nonadherers", 15), ("adherer_mean_marks", 72),
    ("nonadherer_mean_marks", 64), ("control_mean_marks", 66),
    ("simulation_trials_B", 20000), ("simulation_seed", 20261210),
]
with open(DATA / "protocol_inputs_synthetic.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["parameter", "value"]); w.writerows(inputs)
transfer = [("outcomes_tested_k", 6), ("per_test_alpha", 0.05),
            ("best_secondary_p", 0.02),
            ("difference_worth_detecting_marks", 4),
            ("sd_each_arm_marks", 10), ("simulation_trials_B", 20000),
            ("simulation_seed", 20261210)]
with open(DATA / "transfer_protocol_inputs_synthetic.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["parameter", "value"]); w.writerows(transfer)
for name, rows in [("protocol_inputs_synthetic.csv", inputs),
                   ("transfer_protocol_inputs_synthetic.csv", transfer)]:
    back = list(csv.reader(open(DATA / name)))
    check(f"{name} read-back", len(back) == len(rows) + 1, f"{len(back)-1} rows")

# ---- FWER table / outcome switching / sample size (preserved numbers) ----
fwer = {k: 1 - 0.95 ** k for k in (1, 5, 10, 20)}
check("FWER k=1,5,10,20", all(close(fwer[k], v) for k, v in
      [(1, 0.050), (5, 0.226), (10, 0.401), (20, 0.642)]),
      str({k: round(v, 4) for k, v in fwer.items()}))
check("FWER 4dp", [round(fwer[k], 4) for k in (1, 5, 10, 20)]
      == [0.0500, 0.2262, 0.4013, 0.6415])
check("Bonferroni adjusted p", close(min(1, 10 * 0.03), 0.30))
n_exact = 2 * ((1.96 + 0.84) * 10 / 5) ** 2
check("sample size 62.72 -> 63/group, 126 total",
      close(n_exact, 62.72) and math.ceil(n_exact) == 63)

# ---- ITT vs per-protocol (preserved) ----
itt = (45 * 72 + 15 * 64) / 60
check("ITT 70.0 diff 4.0; per-protocol diff 6.0; adherence 75%",
      itt == 70.0 and itt - 66 == 4.0 and 72 - 66 == 6.0 and 45 / 60 == 0.75)

# ---- exercises (preserved) ----
check("Ex1 FWER k=8, Bonferroni level",
      close(1 - 0.95 ** 8, 0.337) and close(0.05 / 8, 0.00625, 1e-9),
      f"{1-0.95**8:.4f}")
check("Ex2 smallest k with FWER>0.50 is 14",
      1 - 0.95 ** 13 <= 0.50 < 1 - 0.95 ** 14,
      f"k=13 {1-0.95**13:.4f}, k=14 {1-0.95**14:.4f}")

# ---- transfer exercise expected values ----
t_fwer = 1 - 0.95 ** 6
t_bonf_p = min(1, 6 * 0.02)
t_n = math.ceil(2 * ((1.96 + 0.84) * 10 / 4) ** 2)
check("transfer FWER/Bonferroni p/n", close(t_fwer, 0.2649)
      and close(t_bonf_p, 0.12) and t_n == 98,
      f"FWER {t_fwer:.4f}, adj p {t_bonf_p:.2f}, n {t_n}")

# ---- verbatim simulation outputs ----
def parse_output(path):
    txt = path.read_text()
    grab = lambda pat: float(re.search(pat + r":\s+([0-9.]+)", txt).group(1))
    return {"primary": grab("primary-only rejection rate"),
            "any10": grab("any-of-10 rejection rate"),
            "theory": grab(r"theory 1 - 0\.95\^10"),
            "bonf": grab("Bonferroni any-of-10 rate"),
            "n": int(re.search(r"n per group \(formula\): (\d+)", txt).group(1)),
            "power": float(re.search(r"simulated power at n=63: ([0-9.]+)",
                                     txt).group(1)),
            "mcse": float(re.search(r"MC SE ([0-9.]+)", txt).group(1))}

py = parse_output(ROOT / "outputs/protocol_simulation_python.txt")
check("Python output: theory/n/power plausible",
      close(py["theory"], 0.4013) and py["n"] == 63
      and 0.78 < py["power"] < 0.83 and close(py["mcse"], 0.0028),
      str(py))
check("Python output: selective reporting inflates rate",
      py["primary"] < 0.07 and py["any10"] > 0.35 and py["bonf"] < 0.07)
r_path = ROOT / "outputs/protocol_simulation_r.txt"
r = None
if r_path.exists():
    r = parse_output(r_path)
    check("R output agrees with Python within MC error",
          all(abs(r[k] - py[k]) < 0.02 for k in ("primary", "any10", "bonf",
                                                  "power")) and r["n"] == 63,
          str(r))
else:
    check("R output present", False, "outputs/protocol_simulation_r.txt missing")

# ---- figure CSVs (plotted with addplot table) ----
with open(DATA / "fig_fwer.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["k", "fwer"])
    for k in range(1, 21):
        w.writerow([k, f"{1 - 0.95**k:.6f}"])
rows = list(csv.DictReader(open(DATA / "fig_fwer.csv")))
check("fig_fwer.csv: 20 points, values = 1-0.95^k, monotone",
      len(rows) == 20 and all(close(float(r_["fwer"]), 1 - 0.95 ** int(r_["k"]), 1e-6)
                              for r_ in rows)
      and all(float(rows[i]["fwer"]) < float(rows[i + 1]["fwer"]) for i in range(19)))

sim_rows = [("primary only", py["primary"], 0.05),
            ("any of 10 (selective)", py["any10"], fwer[10]),
            ("any of 10, Bonferroni", py["bonf"], 1 - 0.995 ** 10)]
with open(DATA / "fig_sim.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["x", "simulated", "theory"])
    for i, (_, s, t) in enumerate(sim_rows, start=1):
        w.writerow([i, f"{s:.4f}", f"{t:.4f}"])
rows = list(csv.DictReader(open(DATA / "fig_sim.csv")))
check("fig_sim.csv: 3 bars, heights match verbatim Python output",
      len(rows) == 3 and all(close(float(rows[i]["simulated"]), sim_rows[i][1], 1e-9)
                             for i in range(3))
      and all(0 <= float(r_["simulated"]) <= 1 for r_ in rows),
      str(sim_rows))

def power_at(n, delta=5.0, sd=10.0):
    se = sd * math.sqrt(2 / n)
    return float(norm.cdf(delta / se - 1.96) + norm.cdf(-delta / se - 1.96))

with open(DATA / "fig_power.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["n", "power"])
    for n in range(20, 121, 5):
        w.writerow([n, f"{power_at(n):.6f}"])
rows = list(csv.DictReader(open(DATA / "fig_power.csv")))
check("fig_power.csv: monotone, power(63)~0.80",
      all(float(rows[i]["power"]) < float(rows[i + 1]["power"])
          for i in range(len(rows) - 1)) and close(power_at(63), 0.801, 0.002),
      f"power(63)={power_at(63):.4f}")

# ---- scoped lint on the deck source ----
tex = (ROOT / "content.tex").read_text()
check("no Read:/Source:/hard-coded P.xx/jamovi/planned hours",
      not re.search(r"Read:|Source:|slide~?P\.\d|P\.\d+\b|jamovi|planned half|0\.5 h",
                    tex))
check("bar shift=0pt on ybar figure", "ybar" in tex and "bar shift=0pt" in tex)
heights = [float(h) for h in re.findall(r"height=([0-9.]+)cm", tex)]
check("all axis heights >= 4.5cm", heights and min(heights) >= 4.5, str(heights))
frames = tex.count(r"\begin{frame}")
check("every frame carries FSID", tex.count(r"\FSID{") >= frames,
      f"{frames} frames")
check("verbatim outputs via lstinputlisting",
      "lstinputlisting" in tex and "outputs/protocol_simulation_r.txt" in tex
      and "outputs/protocol_simulation_python.txt" in tex)
check("answer-only transfer frame guarded", r"\ifFSselfstudy" in tex)
check("LO E1.LO3 + predict-first present",
      "E1.LO3" in tex and tex.count(r"\FSPredict") >= 5,
      f"{tex.count(chr(92)+'FSPredict')} predicts")
check("addplot table for statistical figures", tex.count("table[x=") >= 3)

expected = f"""Topic E1.13 v1.4 expected values (verify_E1_13_v14.py)
FWER k=1,5,10,20: 0.0500 0.2262 0.4013 0.6415 (1-0.95^k)
Bonferroni adjusted p (10 x 0.03): 0.30
Sample size: 62.72 -> 63 per group, 126 total
ITT treated mean 70.0, difference 4.0; per-protocol difference 6.0; adherence 75%
Exercise 1: FWER k=8 {1-0.95**8:.4f}; Bonferroni level 0.00625
Exercise 2: smallest k with FWER>0.50 is 14 (k=13 {1-0.95**13:.4f}, k=14 {1-0.95**14:.4f})
Transfer: FWER k=6 {t_fwer:.4f}; Bonferroni adj p {t_bonf_p:.2f}; n per group {t_n}
Simulation (B=20000, seed 20261210) Python: primary {py['primary']:.4f}, any-of-10 {py['any10']:.4f}, Bonferroni {py['bonf']:.4f}, power at n=63 {py['power']:.4f} (MC SE {py['mcse']:.4f})
Simulation R: {r if r else 'NOT RUN'}
Theoretical power at n=63 (normal approx.): {power_at(63):.4f}
"""
(DATA / "E1_13_v14_expected_values.txt").write_text(expected)
print("\n" + ("ALL CHECKS PASSED" if not fails else f"FAILURES: {fails}"))
sys.exit(1 if fails else 0)
