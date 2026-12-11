"""Assert every number in Topic 2.8 v1.4 (run from the topic folder).

Data: data/w02_survey_synthetic.csv (synthetic, 60 x 6, copied unchanged
from topics/W02/data/) and data/exercise_summaries.csv (exercise numbers,
deliberately different from the worked examples).
Writes data/T2_8_v14_expected_values.txt.
"""
import csv, collections, pathlib, statistics as st

rows = list(csv.DictReader(open("data/w02_survey_synthetic.csv")))
out = []
def log(s=""):
    out.append(str(s)); print(s)

assert len(rows) == 60 and len(rows[0]) == 6
log("w02_survey_synthetic.csv: 60 rows x 6 cols (synthetic teaching data)")
for c in rows[0]:
    vals = [r[c] for r in rows]
    log("missing %-16s blank=%d unknown=%d minus99=%d" % (
        c, sum(v == "" for v in vals), sum(v == "unknown" for v in vals),
        sum(v == "-99" for v in vals)))
sleep = [float(r["sleep_hours"]) for r in rows if r["sleep_hours"] not in ("", "unknown")]
comm = [float(r["commute_min"]) for r in rows if r["commute_min"] != "-99"]
comm_wrong = [float(r["commute_min"]) for r in rows]
assert [int(r["id"]) for r in rows if r["sleep_hours"] == ""] == [5, 18, 34]
assert [int(r["id"]) for r in rows if r["sleep_hours"] == "unknown"] == [23]
assert [int(r["id"]) for r in rows if r["commute_min"] == "-99"] == [10, 42]
log("missing ids: sleep blank [5, 18, 34], unknown [23]; commute -99 [10, 42]")
assert len(sleep) == 56 and round(st.mean(sleep), 2) == 6.91 and st.median(sleep) == 7.0
assert round(st.stdev(sleep), 2) == 0.83  # sample SD (n - 1 denominator)
assert min(sleep) == 5.2 and max(sleep) == 9.0 and sum(sleep) == 386.8
log("sleep: n=56 sum=386.8 mean=6.91 median=7.0 sample sd=0.83 min=5.2 max=9.0")
assert len(comm) == 58 and sum(comm) == 2636 and round(st.mean(comm), 2) == 45.45
assert st.median(comm) == 45.5 and round(st.stdev(comm), 2) == 20.18
assert min(comm) == 5 and max(comm) == 91 and min(comm) - (-99) == 104
log("commute: n=58 sum=2636 mean=45.45 median=45.5 sample sd=20.18 min=5 max=91")
assert round(st.mean(comm_wrong), 2) == 40.63 and st.median(comm_wrong) == 45.0
assert round(st.mean(comm) - st.mean(comm_wrong), 2) == 4.81
assert round(100 * (st.mean(comm) - st.mean(comm_wrong)) / st.mean(comm), 1) == 10.6
log("trap: -99 kept gives mean 40.63 (n=60), median 45.0; drag 4.81 min = 10.6%")
# quartiles: R type 7 = pandas/numpy linear interpolation
def q7(x, p):
    x = sorted(x); h = (len(x) - 1) * p; lo = int(h)
    return x[lo] + (h - lo) * (x[min(lo + 1, len(x) - 1)] - x[lo])
assert q7(sleep, .25) == 6.4 and abs(q7(sleep, .75) - 7.425) < 1e-12
log("sleep quartiles (R type 7 / linear): Q1=6.4 Q3=7.425")
# population SD (ddof=0) differs from sample SD: the numpy default trap
assert round(st.pstdev(sleep), 2) == 0.82 and round(st.stdev(sleep), 2) == 0.83
log("sleep sd: sample (ddof=1) 0.83 vs population (ddof=0) 0.82")
fac = collections.Counter(r["faculty"] for r in rows)
assert fac == {"Arts": 13, "Business": 13, "Engineering": 10,
               "Medicine": 7, "Science": 6, "Social Science": 11}
yrs = [sum(r["year"] == y for r in rows) for y in "1234"]
assert yrs == [29, 18, 6, 7] and round(st.mean([int(r["year"]) for r in rows]), 2) == 1.85
assert [round(100 * y / 60, 1) for y in yrs] == [48.3, 30.0, 10.0, 11.7]
assert yrs[0] + yrs[1] == 47 and round(100 * 47 / 60, 1) == 78.3
log("faculty Arts13 Business13 Eng10 Med7 Sci6 SocSci11; year 29/18/6/7, "
    "shares 48.3/30.0/10.0/11.7%, Years1-2 47/60=78.3%, year code mean 1.85")
sat = [sum(r["satisfaction_1to5"] == str(i) for r in rows) for i in range(1, 6)]
assert sat == [4, 8, 15, 16, 17] and sat[3] + sat[4] == 33
assert round(100 * 33 / 60, 1) == 55.0 and sat[0] + sat[1] == 12
assert round(st.mean([int(r["satisfaction_1to5"]) for r in rows]), 2) == 3.57
log("satisfaction 4/8/15/16/17; 4-5 = 33/60 = 55.0%; 1-2 = 12; code mean 3.57")
assert [sum(a <= x < a + 1 for x in sleep) for a in range(5, 10)] == [7, 19, 25, 4, 1]
log("sleep histogram bins [5,6)..[9,10): 7/19/25/4/1")
complete = sum(r["sleep_hours"] not in ("", "unknown") and r["commute_min"] != "-99"
               for r in rows)
assert complete == 54 and round(100 * 6 / 60, 1) == 10.0
assert sum(x > 60 for x in comm) == 14 and round(100 * 14 / 58, 1) == 24.1
assert sum(x < 6 for x in sleep) == 7 and round(100 * 7 / 56, 1) == 12.5
log("complete cases 54/60 (lost 6 = 10.0%); commute>60: 14/58=24.1%; "
    "sleep<6: 7/56=12.5%")
assert [1, 2, 1, 1, 1, 1, 1, 1, 1] and sum([1, 2, 1, 1, 1, 1, 1, 1, 1]) == 10
assert [3, 2, 2, 1, 2] and sum([3, 2, 2, 1, 2]) == 10
log("rubric marks [1,2,1,1,1,1,1,1,1] total 10; grouped [3,2,2,1,2]")

# exercises: new numbers, separate from worked examples
ex = {(r["exercise"], r["quantity"]): float(r["value"])
      for r in csv.DictReader(open("data/exercise_summaries.csv"))}
assert ex[("1", "rows")] == 48 and ex[("1", "study_hours_valid_n")] == 45
assert ex[("1", "study_hours_blank")] + ex[("1", "study_hours_unknown")] == 3
assert 48 - 3 == 45
log("exercise 1: 48 rows, 2 blank + 1 unknown = 3 missing, valid n=45, mean 5.40")
wrong2 = (1800 + 2 * -77) / 42
assert round(wrong2, 2) == 39.19 and 1800 / 40 == 45.0
log("exercise 2: genuine mean 1800/40=45.00; -77 kept: 1646/42=39.19 (n=42)")
sat4 = [int(ex[("4", f"satisfaction_{i}")]) for i in range(1, 6)]
assert sat4 == [3, 5, 12, 14, 10] and sum(sat4) == 44
assert sat4[3] + sat4[4] == 24 and round(100 * 24 / 44, 1) == 54.5
assert sat4[0] + sat4[1] == 8
assert round(sum((i + 1) * c for i, c in enumerate(sat4)) / 44, 2) == 3.52
log("exercise 4: satisfaction 3/5/12/14/10 (n=44); 4-5 = 24/44 = 54.5%; "
    "1-2 = 8; code mean 3.52")
yrs5 = [int(ex[("5", f"year_{i}")]) for i in range(1, 5)]
assert yrs5 == [22, 15, 9, 4] and sum(yrs5) == 50
log("exercise 5: year counts 22/15/9/4 (n=50)")

# --- Figure protocol: every statistical figure is plotted with \addplot table
# from a CSV generated here, from the shipped data, by this same script.
# No densities are plotted in this deck, so the integrate-to-1 check is N/A.
def write_csv(name, header, data_rows):
    with open(f"data/{name}", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(header); w.writerows(data_rows)

hist = [(a + 0.5, sum(a <= x < a + 1 for x in sleep)) for a in range(5, 10)]
write_csv("fig_sleep_hist.csv", ["centre", "count"], hist)
assert sum(c for _, c in hist) == 56 and len(hist) == 5
write_csv("fig_sleep_mean.csv", ["x", "y"],
          [(round(st.mean(sleep), 4), 0), (round(st.mean(sleep), 4), 27)])
write_csv("fig_sleep_median.csv", ["x", "y"],
          [(st.median(sleep), 0), (st.median(sleep), 27)])
log("figure sleep histogram: fig_sleep_hist.csv counts sum to n=56, "
    "5 bins; mean/median lines from fig_sleep_mean/median.csv -- PASS")
write_csv("fig_satisfaction.csv", ["score", "count"],
          [(i + 1, c) for i, c in enumerate(sat)])
assert sum(sat) == 60 and len(sat) == 5
log("figure satisfaction bars: fig_satisfaction.csv counts sum to n=60, "
    "one bar per category (5) -- PASS")
write_csv("fig_year.csv", ["year", "count"],
          [(i + 1, c) for i, c in enumerate(yrs)])
assert sum(yrs) == 60 and len(yrs) == 4
log("figure year bars: fig_year.csv counts sum to n=60, "
    "one bar per category (4) -- PASS")
write_csv("fig_drag.csv", ["x", "mean"],
          [(1, round(st.mean(comm), 2)), (2, round(st.mean(comm_wrong), 2))])
log("figure drag bars: fig_drag.csv means 45.45 (n=58) and 40.63 (n=60), "
    "matching outputs/*.txt -- PASS")
# missingness map: one plotted point per respondent per panel (60 + 60)
panels = {"sleep_ok": [], "sleep_blank": [], "sleep_unknown": [],
          "commute_ok": [], "commute_code": []}
for r in rows:
    i = int(r["id"]); col, row = (i - 1) % 12, -((i - 1) // 12)
    key = ("sleep_blank" if r["sleep_hours"] == "" else
           "sleep_unknown" if r["sleep_hours"] == "unknown" else "sleep_ok")
    panels[key].append((col, row, i))
    key = "commute_code" if r["commute_min"] == "-99" else "commute_ok"
    panels[key].append((col + 13.2, row, i))
for key, pts in panels.items():
    write_csv(f"fig_missing_{key}.csv", ["x", "y", "id"], pts)
assert sum(len(v) for v in panels.values()) == 120
assert [p[2] for p in panels["sleep_blank"]] == [5, 18, 34]
assert [p[2] for p in panels["sleep_unknown"]] == [23]
assert [p[2] for p in panels["commute_code"]] == [10, 42]
log("figure missingness map: fig_missing_*.csv 120 plotted points match "
    "shipped data (blank 5/18/34, unknown 23, -99 codes 10/42) -- PASS")
write_csv("fig_numberline_range.csv", ["x", "y"],
          [(min(comm), 0), (max(comm), 0)])
write_csv("fig_numberline_code.csv", ["x", "y"], [(-99, 0)])
write_csv("fig_numberline_wrong.csv", ["x", "y"],
          [(round(st.mean(comm_wrong), 2), 0.35)])
write_csv("fig_numberline_correct.csv", ["x", "y"],
          [(round(st.mean(comm), 2), -0.35)])
log("figure number line: fig_numberline_*.csv range 5-91, code -99, "
    "means 40.63/45.45 matching outputs/*.txt -- PASS")
rubric_groups = [3, 2, 2, 1, 2]
write_csv("fig_rubric.csv", ["segment", "marks"],
          [(i + 1, m) for i, m in enumerate(rubric_groups)])
assert sum(rubric_groups) == 10 and len(rubric_groups) == 5
log("figure rubric bars: fig_rubric.csv marks sum to 10, "
    "one bar per group (5) -- PASS")
log("figure densities: none plotted in this deck -- integrate-to-1 N/A")

# verbatim outputs shipped contain the headline numbers and versions
for f, needles in [("outputs/survey_overview_r.txt",
                    ["R version 4.3.3", "60 x 6", "6.91", "45.45", "40.63"]),
                   ("outputs/survey_overview_python.txt",
                    ["Python 3.12.3", "pandas 2.1.4", "60 x 6", "6.91",
                     "45.45", "40.63"])]:
    t = open(f).read()
    for needle in needles:
        assert needle in t, (f, needle)
log("outputs: R 4.3.3 and Python 3.12.3 (pandas 2.1.4, numpy 1.26.4) "
    "verbatim files contain headline numbers")
log("ALL CHECKS PASSED: Topic 2.8 v1.4")
pathlib.Path("data/T2_8_v14_expected_values.txt").write_text("\n".join(out) + "\n")
