#!/usr/bin/env python3
"""Topic 9.3 v1.4 canonical verify: generates synthetic CSVs + figure CSVs,
asserts every number quoted on the slides. Run from the topic directory:
    python3 data/verify_T9_3_v14.py
All citations/datasets are synthetic teaching constructions; no real
paper, author, journal or DOI is asserted anywhere in this topic.
"""
import csv, math, pathlib
from scipy.stats import binomtest, norm

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# ---- Part B citation-check log (synthetic), n=40 ---------------------------
# verdict codes: S = exists and supports, N = exists, no support, F = not found
# pinpoint: 1 = pinpoint recorded, 0 = not recorded
PLAN = {
    "journal":   [("S",1)]*8 + [("S",0)]*2 + [("N",1)]*3 + [("N",0)] + [("F",0)]*2,
    "guideline": [("S",1)]*4 + [("S",0)] + [("N",1)]*2 + [("N",0)],
    "dataset":   [("S",1)]*5 + [("S",0)] + [("N",1)] + [("F",0)],
    "webpage":   [("S",1)]*2 + [("S",0)] + [("N",1)] + [("N",0)]*2 + [("F",0)]*2,
}
rows, cid = [], 0
for stype, entries in PLAN.items():
    for verdict, pin in entries:
        cid += 1
        rows.append({
            "citation_id": f"C{cid:02d}", "source_type": stype,
            "exists": "no" if verdict == "F" else "yes",
            "supports_claim": "" if verdict == "F" else ("yes" if verdict == "S" else "no"),
            "pinpoint_recorded": "yes" if pin else "no",
        })
assert len(rows) == 40
with open(DATA / "citation_check_log_synthetic.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def verdict_of(r):
    if r["exists"] == "no": return "not_found"
    return "exists_supports" if r["supports_claim"] == "yes" else "exists_no_support"

from collections import Counter
vc = Counter(verdict_of(r) for r in rows)
assert vc == {"exists_supports": 24, "exists_no_support": 11, "not_found": 5}, vc
n, usable = 40, 24
assert usable / n == 0.60
existing = 35
assert round(100 * usable / existing, 1) == 68.6          # support among existing
assert sum(1 for r in rows if r["supports_claim"] == "") == 5   # missing = not found
by_type = {t: Counter(verdict_of(r) for r in rows if r["source_type"] == t) for t in PLAN}
assert by_type["journal"] == {"exists_supports":10,"exists_no_support":4,"not_found":2}
assert by_type["guideline"] == {"exists_supports":5,"exists_no_support":3}
assert by_type["dataset"] == {"exists_supports":6,"exists_no_support":1,"not_found":1}
assert by_type["webpage"] == {"exists_supports":3,"exists_no_support":3,"not_found":2}
pin_yes = [r for r in rows if r["pinpoint_recorded"] == "yes"]
pin_no = [r for r in rows if r["pinpoint_recorded"] == "no"]
u_yes = sum(verdict_of(r) == "exists_supports" for r in pin_yes)
u_no = sum(verdict_of(r) == "exists_supports" for r in pin_no)
assert (len(pin_yes), u_yes, len(pin_no), u_no) == (26, 19, 14, 5)
assert round(100*u_yes/len(pin_yes),1) == 73.1 and round(100*u_no/len(pin_no),1) == 35.7

# ---- 95% intervals for usable proportion 24/40: Wald / Wilson / exact -----
p, z = usable/n, norm.ppf(0.975)
wald = (p - z*math.sqrt(p*(1-p)/n), p + z*math.sqrt(p*(1-p)/n))
den = 1 + z*z/n; centre = (p + z*z/(2*n))/den
half = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/den
wilson = (centre-half, centre+half)
exact = binomtest(usable, n).proportion_ci(0.95, method="exact")
exact = (exact.low, exact.high)
for name, ci, exp in [("wald", wald, (0.448,0.752)), ("wilson", wilson, (0.446,0.737)),
                      ("exact", exact, (0.433,0.751))]:
    assert tuple(round(v,3) for v in ci) == exp, (name, ci)
print("CI usable 24/40  Wald", [round(v,4) for v in wald],
      "Wilson", [round(v,4) for v in wilson], "exact CP", [round(v,4) for v in exact])

# ---- Existing worked examples / exercises (preserved wording) --------------
assert round(100*7/12,1)==58.3 and round(100*2/12,1)==16.7
assert 3/12==0.25 and round(100*5/12,1)==41.7 and 7+3==10
assert 2+3+1==6 and 6/20==0.30                       # reference-list hygiene
assert 8-1-2==5 and 5/8==0.625                       # exercise 1

# ---- Method-transfer dataset (synthetic), n=30 -----------------------------
TPLAN = {
    "journal":   [("S",1)]*6 + [("S",0)]*2 + [("N",1)]*2 + [("F",0)]*2,
    "guideline": [("S",1)]*3 + [("S",0)] + [("N",1)] + [("F",0)],
    "dataset":   [("S",1)]*4 + [("S",0)] + [("N",1)],
    "webpage":   [("S",1)] + [("S",0)] + [("N",1)] + [("N",0)] + [("F",0)]*2,
}
trows, cid = [], 0
for stype, entries in TPLAN.items():
    for verdict, pin in entries:
        cid += 1
        trows.append({"citation_id": f"T{cid:02d}", "source_type": stype,
                      "exists": "no" if verdict=="F" else "yes",
                      "supports_claim": "" if verdict=="F" else ("yes" if verdict=="S" else "no"),
                      "pinpoint_recorded": "yes" if pin else "no"})
assert len(trows) == 30
with open(DATA/"transfer_reference_audit_synthetic.csv","w",newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(trows[0])); w.writeheader(); w.writerows(trows)
tvc = Counter(verdict_of(r) for r in trows)
assert tvc == {"exists_supports":19,"exists_no_support":6,"not_found":5}, tvc
assert round(100*19/30,1)==63.3 and 19/25==0.76
tp, tn = 19/30, 30
tden = 1+z*z/tn; tc=(tp+z*z/(2*tn))/tden
th = z*math.sqrt(tp*(1-tp)/tn + z*z/(4*tn*tn))/tden
twilson = (tc-th, tc+th)
assert tuple(round(v,3) for v in twilson)==(0.455,0.781), twilson
print("transfer usable 19/30 Wilson", [round(v,4) for v in twilson])

# ---- Figure CSVs (plotted with \\addplot table only) ------------------------
with open(DATA/"fig_audit12.csv","w",newline="") as f:
    f.write("x,support,nosupport,notfound\n1,7,nan,nan\n2,nan,3,nan\n3,nan,nan,2\n")
assert 7+3+2 == 12
with open(DATA/"fig_by_type.csv","w",newline="") as f:
    f.write("x,support,nosupport,notfound\n")
    for i,t in enumerate(["journal","guideline","dataset","webpage"],1):
        c = by_type[t]
        f.write(f"{i},{c['exists_supports']},{c.get('exists_no_support',0)},{c.get('not_found',0)}\n")
assert sum(sum(by_type[t].values()) for t in by_type) == 40
with open(DATA/"fig_ci.csv","w",newline="") as f:
    f.write("y,estimate,lo_err,hi_err\n")
    for i,ci in enumerate([wald,wilson,exact],1):
        f.write(f"{i},{p:.4f},{p-ci[0]:.4f},{ci[1]-p:.4f}\n")

# ---- Expected values file ---------------------------------------------------
lines = [
 "Topic 9.3 v1.4 expected values (synthetic data only; verify_T9_3_v14.py)",
 "audit12: support=7 nosupport=3 notfound=2 n=12 pass=58.3% misattrib=25.0% notfound=16.7% unusable=41.7%",
 "hygiene20: duplicates=2 incomplete=3 orphan=1 flagged=6 (30%)",
 "exercise8: usable=5 (62.5%), misattribution 2 > invention 1",
 "log40: n=40 support=24 nosupport=11 notfound=5 usable=60.0% support_among_existing=24/35=68.6% missing_supports=5",
 "by_type: journal 10/4/2 (16), guideline 5/3/0 (8), dataset 6/1/1 (8), webpage 3/3/2 (8)",
 f"CI95 usable: Wald ({wald[0]:.3f},{wald[1]:.3f}) Wilson ({wilson[0]:.3f},{wilson[1]:.3f}) exact Clopper-Pearson ({exact[0]:.3f},{exact[1]:.3f})",
 "pinpoint: yes 19/26=73.1%, no 5/14=35.7%",
 f"transfer30: support=19 nosupport=6 notfound=5 usable=63.3% support_among_existing=19/25=76.0% Wilson95 ({twilson[0]:.3f},{twilson[1]:.3f})",
]
(DATA/"T9_3_v14_expected_values.txt").write_text("\n".join(lines)+"\n")
print("\n".join(lines))
print("ALL CHECKS PASSED")
