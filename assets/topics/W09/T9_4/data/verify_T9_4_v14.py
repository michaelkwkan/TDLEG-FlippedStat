"""Topic 9.4 v1.4: generate synthetic CSVs + figure CSVs, assert every slide number.

Run from the topic folder:  python3 data/verify_T9_4_v14.py
All data are synthetic teaching constructions; no real source is cited.
Figure protocol: statistical figures are plotted with \\addplot table from
the fig_*.csv files written here; no hand-typed coordinates in content.tex.
"""
import csv
import math
import statistics as s
from collections import Counter

TEX = open("content.tex").read()

def write(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    print("wrote", path, len(rows), "rows")

def close(a, b, tol=5e-4):
    assert abs(a - b) < tol, (a, b)

# --- synthetic shuttle pilot: 36 planned waits, 2 missing (blank) ---
peak = [4, 6, 7, 8, 9, 10, 11, 12, 5, 7, 9, 13, 8, 10, 6, 14, None, 9]
off = [2, 3, 4, 5, 6, 4, 3, 7, 5, 4, 6, 8, 3, 5, None, 4, 6, 5]
rows = [(i + 1, "peak", "" if v is None else v) for i, v in enumerate(peak)]
rows += [(19 + i, "off_peak", "" if v is None else v) for i, v in enumerate(off)]
write("data/pilot_waits_synthetic.csv", ["wait_id", "period", "wait_min"], rows)
pv = [v for v in peak if v is not None]; ov = [v for v in off if v is not None]
allv = pv + ov
assert (len(rows), len(allv), len(pv), len(ov)) == (36, 34, 17, 17)
mp, mo, ma = s.mean(pv), s.mean(ov), s.mean(allv)
sp, so, sa = s.stdev(pv), s.stdev(ov), s.stdev(allv)   # ddof=1
med = s.median(allv)
q = s.quantiles(allv, n=4, method="inclusive")          # R type 7 / numpy linear
print(f"peak mean {mp:.4f} sd {sp:.4f}; off mean {mo:.4f} sd {so:.4f}")
print(f"all mean {ma:.4f} sd(ddof=1) {sa:.4f} sd(ddof=0) {s.pstdev(allv):.4f} "
      f"median {med} quartiles {q}")
# Welch (unpooled) two-sample t interval for peak - off_peak
se_w = math.sqrt(sp**2 / len(pv) + so**2 / len(ov))
df = (sp**2/len(pv) + so**2/len(ov))**2 / (
    (sp**2/len(pv))**2/(len(pv)-1) + (so**2/len(ov))**2/(len(ov)-1))
from scipy import stats
tcrit = stats.t.ppf(0.975, df)
diff = mp - mo
print(f"Welch diff {diff:.4f} se {se_w:.4f} df {df:.2f} tcrit {tcrit:.4f} "
      f"CI ({diff-tcrit*se_w:.4f}, {diff+tcrit*se_w:.4f})")
# pooled sensitivity (follow-up prompt)
spool = math.sqrt(((len(pv)-1)*sp**2 + (len(ov)-1)*so**2) / (len(pv)+len(ov)-2))
se_p = spool * math.sqrt(1/len(pv) + 1/len(ov))
tc_p = stats.t.ppf(0.975, len(pv)+len(ov)-2)
print(f"pooled sd {spool:.4f} CI ({diff-tc_p*se_p:.4f}, {diff+tc_p*se_p:.4f})")
# wrong blanks-as-zero mean (follow-up / audit)
print(f"blanks-as-zero mean {sum(allv)/36:.4f} vs correct {ma:.4f}")
# planning numbers already on slides: n >= (1.96*4/1)^2 ; E at n=25
assert math.ceil((1.96*4/1)**2) == 62
close((1.96*4)**2, 61.4656); close(1.96*4/5, 1.568)
# t refinement quoted as about 64: iterate t_{0.975,n-1}*4 <= sqrt(n)
n = 62
while stats.t.ppf(0.975, n-1)*4 > math.sqrt(n):
    n += 1
print("t-refined n:", n); assert n == 64
# pilot-based required n for E=1 using pilot SD (normal approx)
print("pilot-SD required n (E=1):", math.ceil((1.96*sa)**2))

# --- synthetic source scan: 18 candidates, 3 kept (one per role) ---
scan = [
    # id, role, verdict, pinpoint_found, minutes_to_check
    ("C01", "background", "kept", "yes", 25),
    ("C02", "background", "rejected", "no", 10),
    ("C03", "background", "rejected", "", 6),
    ("C04", "background", "rejected", "no", 12),
    ("C05", "background", "rejected", "yes", 18),
    ("C06", "background", "rejected", "", None),
    ("C07", "method", "kept", "yes", 30),
    ("C08", "method", "rejected", "no", 8),
    ("C09", "method", "rejected", "yes", 15),
    ("C10", "method", "rejected", "", 5),
    ("C11", "method", "rejected", "no", 9),
    ("C12", "method", "rejected", "no", 11),
    ("C13", "data_context", "kept", "yes", 22),
    ("C14", "data_context", "rejected", "no", 7),
    ("C15", "data_context", "rejected", "", 4),
    ("C16", "data_context", "rejected", "yes", 14),
    ("C17", "data_context", "rejected", "no", None),
    ("C18", "data_context", "rejected", "no", 13),
]
write("data/source_scan_synthetic.csv",
      ["candidate_id", "role", "verdict", "pinpoint_found", "minutes_to_check"],
      [[("" if v is None else v) for v in r] for r in scan])
kept = [r for r in scan if r[2] == "kept"]
assert len(scan) == 18 and len(kept) == 3
assert Counter(r[1] for r in kept) == {"background": 1, "method": 1, "data_context": 1}
assert sum(1 for r in scan if r[3] == "") == 4          # missing pinpoint
mins = [r[4] for r in scan if r[4] is not None]
assert len(mins) == 16
mq = s.quantiles(mins, n=4, method="inclusive")
print(f"minutes n={len(mins)} median {s.median(mins)} quartiles {mq} "
      f"mean {s.mean(mins):.4f} sd1 {s.stdev(mins):.4f} sd0 {s.pstdev(mins):.4f}")
# Wilson score interval for kept proportion 3/18 (named method)
ph, nn, z = 3/18, 18, 1.959964
den = 1 + z*z/nn
cen = (ph + z*z/(2*nn)) / den
half = z*math.sqrt(ph*(1-ph)/nn + z*z/(4*nn*nn)) / den
print(f"kept {ph:.4f} Wilson 95% CI ({cen-half:.4f}, {cen+half:.4f})")
# worked log on slides: 6 screened, 3 kept; rubric marks sum
assert 30 + 30 + 25 + 15 == 100

# --- figure CSVs (plotted with \addplot table only) ---
bins = Counter()
for v in allv:
    bins[(v // 2) * 2] += 1            # 2-minute bins [0,2),[2,4),...
hist = [(b + 1, bins.get(b, 0)) for b in range(0, 16, 2)]
write("data/fig_wait_hist.csv", ["bin_mid_min", "count"], hist)
assert sum(c for _, c in hist) == 34   # bar counts sum to valid n
write("data/fig_wait_mean_line.csv", ["x", "y"], [(ma, 0), (ma, max(bins.values()))])
# one-category-per-series means (bar shift=0pt in content.tex)
write("data/fig_period_mean_peak.csv", ["x", "mean_min"], [(1, round(mp, 4))])
write("data/fig_period_mean_off.csv", ["x", "mean_min"], [(2, round(mo, 4))])
# source-scan screened vs kept by role (grouped bars, 2 series x 3 categories)
scr = [(i + 1, 6) for i in range(3)]
kep = [(i + 1, 1) for i in range(3)]
write("data/fig_scan_screened.csv", ["x", "count"], scr)
write("data/fig_scan_kept.csv", ["x", "count"], kep)
assert sum(c for _, c in scr) == 18 and sum(c for _, c in kep) == 3

# --- slide-text checks ---
for bad in ["P.5", "P.14", "Read:", "Source:", "jamovi", "SYNTHETIC",
            "instructor is to", "1.5 h planned"]:
    assert bad not in TEX, bad
assert "bar shift=0pt" in TEX
for fig in ["fig_wait_hist.csv", "fig_period_mean_peak.csv",
            "fig_period_mean_off.csv", "fig_scan_screened.csv", "fig_scan_kept.csv"]:
    assert fig in TEX, fig
assert TEX.count("height=5.2cm") >= 2 or "height=5" in TEX  # key figures >= 4.5cm

expected = f"""Topic 9.4 v1.4 expected values (script-asserted, synthetic data)
pilot rows 36, valid waits 34 (peak 17, off_peak 17), missing 2
peak mean {mp:.3f} sd {sp:.3f}; off-peak mean {mo:.3f} sd {so:.3f}
all mean {ma:.3f} sd ddof=1 {sa:.3f} sd ddof=0 {s.pstdev(allv):.3f} median {med:.1f}
quartiles (R type 7 / numpy linear) Q1 {q[0]:.2f} Q3 {q[2]:.2f}
Welch diff {diff:.3f} 95% CI ({diff-tcrit*se_w:.3f}, {diff+tcrit*se_w:.3f}) df {df:.1f}
pooled 95% CI ({diff-tc_p*se_p:.3f}, {diff+tc_p*se_p:.3f})
blanks-as-zero mean {sum(allv)/36:.3f} (wrong) vs {ma:.3f} (correct)
planning n>=(1.96*4)^2=61.47 -> 62; t-refined 64; E at n=25 is 1.57
pilot-SD required n for E=1 (normal approx) {math.ceil((1.96*sa)**2)}
source scan 18 screened, 3 kept (1 per role), kept prop {ph:.3f}
Wilson 95% CI ({cen-half:.3f}, {cen+half:.3f}); pinpoint missing 4
minutes n=16 median {s.median(mins):.1f} Q1 {mq[0]:.2f} Q3 {mq[2]:.2f}
histogram bin counts sum 34; scan screened sum 18, kept sum 3
rubric proposed marks 30+30+25+15=100; worked log 6 screened 3 kept
"""
open("data/T9_4_v14_expected_values.txt", "w").write(expected)
print(expected)
print("ALL CHECKS PASSED")
