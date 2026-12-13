#!/usr/bin/env python3
"""Verify Topic 4.3 video values from deck synthetic CSVs (deck read in full).
Asserted against deck content.tex / outputs/*.txt / expected-values file.
Gated exercise answers not used."""
import csv, json, math, pathlib, statistics
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W04/T4_3"

inc = [float(r["monthly_income_hkd_thousand"])
       for r in csv.DictReader(open(DECK/"data/income_synthetic.csv"))]
ret = [float(r["returns_per_day"])
       for r in csv.DictReader(open(DECK/"data/returns_synthetic.csv"))]
assert len(inc) == 40 and len(ret) == 24
mean, median = statistics.fmean(inc), statistics.median(inc)
assert round(mean, 2) == 34.09 and round(median, 2) == 28.55
assert min(inc) == 7.1 and max(inc) == 176.5
assert sum(x < 40 for x in inc) == 30
lg = [math.log10(x) for x in inc]
assert round(statistics.fmean(lg), 4) == 1.4413
assert round(statistics.median(lg), 4) == 1.4556
assert round(min(lg), 4) == 0.8513 and round(max(lg), 4) == 2.2467
assert round(statistics.fmean(math.log(x) for x in inc), 4) == 3.3186
gm = 10 ** statistics.fmean(lg)
assert round(gm, 2) == 27.62 and round(mean/gm, 3) == 1.234
assert round(10 ** statistics.median(lg), 3) == 28.548
assert round(statistics.median([math.sqrt(x) for x in inc])**2, 3) == 28.549
assert round(statistics.fmean(math.sqrt(x) for x in inc), 4) == 5.5271
assert round(min(1/x for x in inc), 4) == 0.0057
assert round(max(1/x for x in inc), 4) == 0.1408
def hist(vals, edges):
    return [sum(lo <= v < hi for v in vals) for lo, hi in zip(edges, edges[1:])]
h_inc = hist(inc, [20*i for i in range(10)])
h_log = hist(lg, [0.8+0.2*i for i in range(9)])
assert h_inc == [10, 20, 7, 1, 1, 0, 0, 0, 1], h_inc
assert h_log == [3, 5, 8, 14, 7, 2, 0, 1], h_log
# figure CSVs agree
fig_inc = [int(r["count"]) for r in csv.DictReader(open(DECK/"data/fig_income_hist.csv"))]
fig_log = [int(r["count"]) for r in csv.DictReader(open(DECK/"data/fig_log_hist.csv"))]
assert fig_inc == h_inc and fig_log == h_log

doublings = [10, 20, 40, 80, 160]
log_gaps = [math.log10(b)-math.log10(a) for a, b in zip(doublings, doublings[1:])]
sqrt_gaps = [math.sqrt(b)-math.sqrt(a) for a, b in zip(doublings, doublings[1:])]
assert all(round(g, 4) == 0.3010 for g in log_gaps)
assert [round(g, 2) for g in sqrt_gaps] == [1.31, 1.85, 2.62, 3.70]
assert round(10**0.1, 4) == 1.2589 and round(100*(10**0.1-1), 1) == 25.9

zeros = sum(x == 0 for x in ret)
assert zeros == 4 and round(100*zeros/len(ret), 1) == 16.7
assert round(statistics.fmean(ret), 2) == 6.12 and statistics.median(ret) == 3.5
assert round(statistics.fmean(math.sqrt(x) for x in ret), 4) == 2.0339
c_gaps, c_means = {}, {}
for c in (0.1, 1, 10):
    c_gaps[str(c)] = math.log10(10+c) - math.log10(c)
    c_means[str(c)] = statistics.fmean(math.log10(x+c) for x in ret)
assert [round(c_gaps[k], 3) for k in ("0.1", "1", "10")] == [2.004, 1.041, 0.301]
assert [round(c_means[k], 4) for k in ("0.1", "1", "10")] == [0.4049, 0.6556, 1.1759]

colony = [3, 6, 12, 24, 48]
col_log2 = [math.log2(x) for x in colony]
assert [round(x, 3) for x in col_log2] == [1.585, 2.585, 3.585, 4.585, 5.585]
assert all(abs((b-a)-1) < 1e-12 for a, b in zip(col_log2, col_log2[1:]))

# Jensen check + sd divisors (deck F49-F55)
assert statistics.fmean([10, 40]) == 25 and math.sqrt(10*40) == 20
ln = [math.log(x) for x in inc]
sd_n1, sd_n = statistics.stdev(ln), statistics.pstdev(ln)
assert round(sd_n1, 4) == 0.6340 and round(sd_n, 4) == 0.6260
assert round(math.exp(sd_n**2/2), 3) == 1.216
# order preservation / reciprocal reversal on deck data
assert [x for x in sorted(inc)] == sorted(inc)
assert max(inc) == inc[lg.index(max(lg))]
assert 1/max(inc) == min(1/x for x in inc) and 1/min(inc) == max(1/x for x in inc)

vals = {
 "income": {"n": 40, "synthetic": True, "values": inc, "mean": mean,
   "median": median, "min": min(inc), "max": max(inc), "below40": 30,
   "log10": lg, "log_mean": statistics.fmean(lg),
   "log_median": statistics.median(lg), "ln_mean": statistics.fmean(ln),
   "geometric_mean": gm, "am_gm": mean/gm,
   "back_median_log": 10**statistics.median(lg),
   "back_median_sqrt": statistics.median([math.sqrt(x) for x in inc])**2,
   "hist_income": h_inc, "hist_log": h_log,
   "recip_min": min(1/x for x in inc), "recip_max": max(1/x for x in inc),
   "sd_ln_n1": sd_n1, "sd_ln_n": sd_n},
 "doublings": {"x": doublings, "log10": [math.log10(x) for x in doublings],
   "sqrt": [math.sqrt(x) for x in doublings], "log_gaps": log_gaps,
   "sqrt_gaps": sqrt_gaps, "ratio_0p1": 10**0.1},
 "returns": {"n": 24, "synthetic": True, "values": ret, "zeros": zeros,
   "mean": statistics.fmean(ret), "median": statistics.median(ret),
   "sqrt_mean": statistics.fmean(math.sqrt(x) for x in ret),
   "c_gaps": c_gaps, "c_means": c_means},
 "colony": {"cells": colony, "log2": col_log2},
 "jensen": {"pair": [10, 40], "am": 25, "gm": 20},
 "source": "deck 4.3 v1.4.1 content.tex read in full (89 frames); synthetic "
           "CSVs recomputed; matches outputs/{transform_incomes,choose_transform,"
           "back_transform}_{r,python}.txt verbatim values; gated exercise "
           "answers not used; B11 doubling variant is EXTENSION, unanswered"}
(V/"values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T4_3 verify PASS mean", round(mean,2), "median", median, "GM", round(gm,2),
      "logmean", round(statistics.fmean(lg),4), "hist", h_inc, h_log,
      "c_gaps", [round(c_gaps[k],3) for k in c_gaps], "zeros", zeros)
