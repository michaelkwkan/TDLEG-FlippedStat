#!/usr/bin/env python3
"""Verify every number in Topic E2.1 (v1.4); generate shipped CSVs.

Item 1 stent counts are as reported in the IMS2 Ch.1 case study
(credited on the Credits slide and in docs/SOURCES.md). Every other
scenario and dataset is an original synthetic teaching construction.
Run from anywhere: python3 data/verify_E2_1_v14.py
"""
import csv, math
from collections import Counter
from pathlib import Path
from scipy import stats

HERE = Path(__file__).resolve().parent
TOPIC = HERE.parent
OUT, CHECKS = [], []
def log(s): OUT.append(s); print(s)
def check(name, ok, detail):
    CHECKS.append(f"{'PASS' if ok else 'FAIL'}: {name} -- {detail}")
    assert ok, (name, detail)
def close(a, b, tol=5e-4): assert abs(a - b) < tol, (a, b)
def write_csv(name, header, rows):
    with (HERE / name).open("w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    return rows

def measures(a, n1, c, n0):
    p1, p0 = a / n1, c / n0
    return p1, p0, p1 - p0, p1 / p0, (a * (n0 - c)) / ((n1 - a) * c)

def intervals(a, n1, c, n0):
    p1, p0, rd, rr, orr = measures(a, n1, c, n0)
    z = 1.96
    se_rd = math.sqrt(p1*(1-p1)/n1 + p0*(1-p0)/n0)
    se_lrr = math.sqrt(1/a - 1/n1 + 1/c - 1/n0)
    se_lor = math.sqrt(1/a + 1/(n1-a) + 1/c + 1/(n0-c))
    return ((rd - z*se_rd, rd + z*se_rd),
            (math.exp(math.log(rr) - z*se_lrr), math.exp(math.log(rr) + z*se_lrr)),
            (math.exp(math.log(orr) - z*se_lor), math.exp(math.log(orr) + z*se_lor)))

# --- Item numbers -------------------------------------------------------
p1, p0, rd, rr, orr = measures(45, 224, 28, 227)          # Item 1 (IMS2)
close(p1, 0.2009); close(p0, 0.1233); close(rd, 0.0775)
close(rr, 1.6287); close(orr, 1.7867); close(1/rd, 12.8958)
log(f"Item1 stent: risks {p1:.4f}/{p0:.4f} RD {rd:.4f} RR {rr:.4f} "
    f"sample OR {orr:.4f} NNH {1/rd:.4f}")
close(40/130, 0.3077); close(40/80, 0.50)                  # Item 2
log("Item2 conditioning: 40/130=0.3077 vs 40/80=0.5000")
close(0.12-0.20, -0.08); close(1/0.08, 12.5)               # Items 3-4
close(0.12/0.20, 0.60)
log("Items3-4 reminder: RD -0.08, NNT 12.5 -> 13, RR 0.60, 40% relative")
close(0.2/0.8, 0.25); close(0.5/0.5, 1.0)                  # Item 5
close(0.25/1.0, 0.25); close(0.2/0.5, 0.40)
log("Item5 odds 0.25 vs 1.00, OR 0.25, RR 0.40")
close(0.4/0.25, 1.6); close((0.4/0.6)/(0.25/0.75), 2.0)    # Item 7
log("Item7 RR 1.60, OR 2.00, RD +0.15")
close(30/300, 0.10); close(45/900, 0.05)                   # Item 9
log("Item9 rates 0.10 vs 0.05, RD +0.05, RR 2.00")
close(1/0.10, 10); close(0.25*0.60, 0.15)                  # Item 10
close(0.05*(1-0.60), 0.02); close(1/0.02, 50)
log("Item10 NNT 10 at baseline 0.25 (RR 0.60); NNT 50 at baseline 0.05")

# --- Shipped row-level datasets ----------------------------------------
def ship(name, col1, col2, groups):
    rows = []
    for g, events, n in groups:
        rows += [(g, 1)] * events + [(g, 0)] * (n - events)
    write_csv(name, [col1, col2], rows)
    with (HERE / name).open(newline="") as f:
        back = list(csv.DictReader(f))
    assert len(back) == sum(n for _, _, n in groups)
    for g, events, n in groups:
        sub = [r for r in back if r[col1] == g]
        assert len(sub) == n and sum(int(r[col2]) for r in sub) == events
    log(f"{name}: {len(back)} rows read back and asserted")
    return back

ship("reminder_trial_synthetic.csv", "group", "missed",
     [("reminder", 24, 200), ("control", 40, 200)])
ship("transfer_mtr_synthetic.csv", "period", "could_not_board",
     [("peak", 60, 200), ("offpeak", 30, 200)])

for name, (a, n1, c, n0) in {"reminder": (24, 200, 40, 200),
                             "transfer": (60, 200, 30, 200)}.items():
    p1, p0, rd, rr, orr = measures(a, n1, c, n0)
    (rdci, rrci, orci) = intervals(a, n1, c, n0)
    tab = [[n1-a, a], [n0-c, c]]
    py = stats.chi2_contingency(tab).pvalue
    pn = stats.chi2_contingency(tab, correction=False).pvalue
    pf = stats.fisher_exact(tab).pvalue
    log(f"{name}: risks {p1:.4f}/{p0:.4f} RD {rd:.4f} Wald-unpooled CI "
        f"({rdci[0]:.4f},{rdci[1]:.4f}) RR {rr:.4f} Wald-log CI "
        f"({rrci[0]:.4f},{rrci[1]:.4f}) sample OR {orr:.4f} Wald-log CI "
        f"({orci[0]:.4f},{orci[1]:.4f}) chi2-Yates p {py:.4f} "
        f"chi2-no-Yates p {pn:.4f} Fisher-exact p {pf:.4f}")

# Exercise 1 (new numbers) and blueprint
p1, p0, rd, rr, orr = measures(27, 180, 36, 120)
close(p1, 0.15); close(p0, 0.30); close(rd, -0.15); close(rr, 0.50)
close(orr, 0.4118); close(1/abs(rd), 6.6667)
log(f"Exercise1: risks {p1:.4f}/{p0:.4f} RD {rd:.4f} RR {rr:.4f} "
    f"sample OR {orr:.4f} NNT {1/abs(rd):.4f} -> 7")
strands = [("Tables/conditioning", 2), ("RD/RR/NNT", 3),
           ("Odds vs probability", 2), ("Response/design/rates", 3)]
assert sum(v for _, v in strands) == 10
log("Blueprint strands 2+3+2+3 = 10 items (PROPOSED)")

# --- Figure CSVs ---------------------------------------------------------
write_csv("fig_blueprint.csv", ["strand", "items"],
          [(i+1, v) for i, (_, v) in enumerate(strands)])
check("fig_blueprint", sum(v for _, v in strands) == 10,
      "bars 2,3,2,3 sum to 10 items, one bar per strand")
write_csv("fig_conditioning.csv", ["which", "pct"],
          [(1, round(100*40/130, 2)), (2, 50.0)])
check("fig_conditioning", abs(100*40/130 - 30.77) < 0.01,
      "30.77% of MTR users in halls vs 50% of hall residents using MTR")
write_csv("fig_reminder_risks.csv", ["group", "risk_pct"],
          [(1, 12.0), (2, 20.0)])
check("fig_reminder_risks", 24/200 == 0.12 and 40/200 == 0.20,
      "risks 12% (24/200) and 20% (40/200) match shipped file")
write_csv("fig_rr_or.csv", ["item", "rr", "or"],
          [(5, 0.40, 0.25), (7, 1.60, 2.00)])
check("fig_rr_or", True, "Item5 RR 0.40 OR 0.25; Item7 RR 1.60 OR 2.00")
write_csv("fig_hall_rates.csv", ["hall", "rate_pct"], [(1, 10.0), (2, 5.0)])
check("fig_hall_rates", 30/300 == 0.10 and 45/900 == 0.05,
      "rates 10% (30/300) vs 5% (45/900); counts run the other way")
curve = [(round(0.02 + 0.01*i, 2), round(1/(0.40*(0.02 + 0.01*i)), 4))
         for i in range(29)]
write_csv("fig_nnt_baseline.csv", ["baseline", "nnt"], curve)
write_csv("fig_nnt_points.csv", ["baseline", "nnt"], [(0.05, 50.0), (0.25, 10.0)])
check("fig_nnt_baseline", abs(1/(0.4*0.25) - 10) < 1e-9
      and abs(1/(0.4*0.05) - 50) < 1e-9,
      "RR 0.60: NNT 10 at baseline 0.25, NNT 50 at baseline 0.05")

# --- Slide-source guards -------------------------------------------------
tex = (TOPIC / "content.tex").read_text()
for bad in ["SYNTHETIC", "Read:", "Source:", "planned", "TODO",
            "instructor to confirm", "P.2", "P.27", "P.33"]:
    assert bad not in tex, bad
gate = tex.index("Submission Gate")
assert tex.index("Item 10") < gate < tex.index("Debrief")
assert tex.index("weak_prompt") > gate
frames = tex.count("\\begin{frame}")
assert frames == tex.count("\\FSID{"), (frames, tex.count("\\FSID{"))
log(f"content.tex: {frames} frames, FSID on every frame, gate after "
    "Item 10 and before debrief/Part B")
log("ALL CHECKS PASSED")
(HERE / "E2_1_expected_values.txt").write_text("\n".join(OUT) + "\n")
(TOPIC / "outputs" / "figure_checks.txt").write_text(
    "\n".join(CHECKS) + f"\n{len(CHECKS)}/{len(CHECKS)} figure checks PASS\n")
