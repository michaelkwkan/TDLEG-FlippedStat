#!/usr/bin/env python3
"""Recompute T4_5 values from deck synthetic CSVs; assert vs deck outputs."""
import csv, json, math, pathlib, statistics as st
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path("/home/hatch/workspace/flippedstat/fs_slides/topics/W04/T4_5")

def rows(name):
    with open(DECK / "data" / name) as f:
        return list(csv.DictReader(f))

# truncated axes
p = rows("pass_rates_synthetic.csv")
rates = [float(r["pass_rate_pct"]) for r in p]
assert rates == [82.0, 85.0]
gap = rates[1] - rates[0]
true_ratio = rates[1] / rates[0]
visible_ratio = (rates[1] - 81) / (rates[0] - 81)
assert gap == 3.0 and round(true_ratio, 3) == 1.037 and visible_ratio == 4.0
assert round(100 * gap / rates[0], 1) == 3.7
# visible ratio grows without bound as origin approaches smaller value
assert (85 - 81.9) / (82 - 81.9) > visible_ratio
trend = [float(r["pass_rate_pct"]) for r in rows("pass_trend_synthetic.csv")]
assert trend == [82.0, 83.0, 84.0, 85.0]

# three groups, n=15 each
g = rows("group_scores_synthetic.csv")
groups = {}
for name in "ABC":
    scores = [int(r["score"]) for r in g if r["group"] == name]
    xs = [float(r["plot_x"]) for r in g if r["group"] == name]
    groups[name] = {"n": len(scores), "scores": scores, "plot_x": xs,
                    "mean": round(st.mean(scores), 1),
                    "sd_n_1": round(st.stdev(scores), 1),
                    "sd_ddof0": round(st.pstdev(scores), 1),
                    "median": st.median(scores),
                    "min": min(scores), "max": max(scores)}
assert [groups[k]["n"] for k in "ABC"] == [15, 15, 15]
assert [groups[k]["mean"] for k in "ABC"] == [63.7, 66.7, 59.8]
assert [groups[k]["sd_n_1"] for k in "ABC"] == [5.8, 10.6, 5.1]
assert [groups[k]["sd_ddof0"] for k in "ABC"] == [5.6, 10.2, 4.9]
assert [groups[k]["median"] for k in "ABC"] == [63, 67, 61]
assert (groups["B"]["min"], groups["B"]["max"]) == (43, 85)

# classes P/Q identical mean and median
pq = rows("classes_pq_synthetic.csv")
classes = {}
for name in "PQ":
    s = [int(r["score"]) for r in pq if r["class"] == name]
    classes[name] = {"scores": s, "mean": st.mean(s), "median": st.median(s),
                     "sd_n_1": round(st.stdev(s), 2)}
assert classes["P"]["mean"] == classes["Q"]["mean"] == 62
assert classes["P"]["median"] == classes["Q"]["median"] == 62
assert classes["P"]["sd_n_1"] == 3.16 and classes["Q"]["sd_n_1"] == 16.32

# dual axes
d = rows("dual_series_synthetic.csv")
a = [float(r["series_a"]) for r in d]; b = [float(r["series_b"]) for r in d]
assert a == [100, 110, 121, 133, 146] and b == [50, 52, 51, 55, 54]
growth_a = 100 * (a[-1] / a[0] - 1); growth_b = 100 * (b[-1] / b[0] - 1)
assert growth_a == 46.0 and round(growth_b, 6) == 8.0
beta = (a[-1] - a[0]) / (b[-1] - b[0]); alpha = a[0] - beta * b[0]
assert beta == 11.5 and alpha == -475.0
rescaled = [alpha + beta * y for y in b]
assert rescaled == [100.0, 123.0, 111.5, 157.5, 146.0]
index_a = [100 * x / a[0] for x in a]; index_b = [100 * y / b[0] for y in b]
assert index_a == [100.0, 110.0, 121.0, 133.0, 146.0]
assert index_b == [100.0, 104.0, 102.0, 110.0, 108.0]

# colour groups + relative luminance (greyscale check, no compliance claim)
cg = rows("colour_groups_synthetic.csv")
ga = [float(r["group_a"]) for r in cg]; gb = [float(r["group_b"]) for r in cg]
assert ga == [58, 61, 63, 66, 68] and gb == [66, 64, 65, 62, 60]
def luminance(hexs):
    rgb = [int(hexs[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
pal = rows("palette_synthetic.csv")
lum = [round(luminance(r["hex"]), 3) for r in pal]
assert [r["hex"] for r in pal] == ["276FBF", "B46A00"] and lum == [0.156, 0.200]

# alt-text reasons
alt = rows("missed_tutorial_synthetic.csv")
reasons = [r["reason"] for r in alt]; counts = [int(r["count"]) for r in alt]
n_alt = sum(counts); shares = [100 * c / n_alt for c in counts]
assert n_alt == 200 and shares == [26.0, 23.0, 19.0, 18.0, 14.0]

# faculty failure rates / small groups
fac = rows("faculty_failures_synthetic.csv")
faculty = []
for r in fac:
    failed, n = int(r["failed"]), int(r["n"]); phat = failed / n
    faculty.append({"faculty": r["faculty"], "failed": failed, "n": n,
                    "rate_pct": round(100 * phat, 1),
                    "one_person_points": round(100 / n, 1),
                    "wald_plugin_se_points": round(100 * math.sqrt(phat * (1 - phat) / n), 1)})
assert [(f["faculty"], f["rate_pct"], f["one_person_points"],
         f["wald_plugin_se_points"]) for f in faculty] == [
    ("Science", 10.0, 2.5, 4.7), ("Arts", 8.6, 2.9, 4.7),
    ("Medicine", 100.0, 100.0, 0.0)]
assert round(100 * math.sqrt(0.1 * 0.9 / 40), 1) == 4.7
assert round(100 * math.sqrt(0.1 * 0.9 / 100), 1) == 3.0
assert round(100 * math.sqrt(0.1 * 0.9), 1) == 30.0

# verbatim output artefacts present in deck outputs
py_out = (DECK / "outputs/chart_audit_python.txt").read_text()
r_out = (DECK / "outputs/chart_audit_r.txt").read_text()
for s in ["true ratio: 1.037", "visible ratio, axis from 81: 4.0",
          "B n: 15 mean: 66.7 sd (ddof=1): 10.6",
          "8.000000000000007", "alpha: -475.0 beta: 11.5",
          "luminance A (blue): 0.156 B (amber): 0.2",
          "shares (%): 26.0, 23.0, 19.0, 18.0, 14.0",
          "illustrative small-group flag (n < 5, course rule only): Medicine"]:
    assert s in py_out, s
assert "visible ratio, axis from 81: 4" in r_out and "B growth (%): 8" in r_out

vals_out = {
 "pass_rates": {"rates": rates, "axis_origin": 81, "gap_points": gap,
   "true_ratio": round(true_ratio, 3), "visible_ratio": visible_ratio,
   "relative_gap_pct": round(100 * gap / rates[0], 1), "synthetic": True},
 "pass_trend": {"terms": [1, 2, 3, 4], "rates": trend, "axis": [80, 88]},
 "groups": groups, "classes_pq": classes,
 "dual": {"periods": [1, 2, 3, 4, 5], "series_a": a, "series_b": b,
   "growth_a_pct": growth_a, "growth_b_pct": round(growth_b, 6),
   "alpha": alpha, "beta": beta, "rescaled_b": rescaled,
   "index_a": index_a, "index_b": index_b},
 "colour": {"weeks": [1, 2, 3, 4, 5], "group_a": ga, "group_b": gb,
   "hex": [r["hex"] for r in pal], "luminance": lum},
 "alt_reasons": {"n": n_alt, "reasons": reasons, "counts": counts,
   "shares": shares, "synthetic": True},
 "faculty": faculty,
 "source": "deck 4.5 v1.4 content.tex read in full (95 frames); synthetic "
           "CSVs recomputed; matches outputs/chart_audit_{r,python}.txt "
           "verbatim values; gated exercise answers not used; B12 "
           "origin-sliding variant is EXTENSION, unanswered"}
(V / "values.json").write_text(json.dumps(vals_out, indent=1) + "\n")
print("T4_5 verify PASS rates", rates, "true", round(true_ratio, 3),
      "visible", visible_ratio, "means", [groups[k]["mean"] for k in "ABC"],
      "sds", [groups[k]["sd_n_1"] for k in "ABC"], "alpha/beta", alpha, beta,
      "lum", lum, "shares", shares, "faculty", faculty)
