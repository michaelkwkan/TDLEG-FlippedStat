"""Assert every number in Topic 3.1 v1.4 (run from topic folder)."""
import csv
from collections import Counter

def rows(name):
    return list(csv.DictReader(open(f"data/{name}")))

def pct(a, b, dp=1):
    return round(100 * a / b, dp)

# survey: faculty frequency / relative frequency; satisfaction exercise
s = rows("survey_synthetic.csv")
fac = Counter(r["faculty"] for r in s)
assert len(s) == 60
assert fac == {"Arts": 13, "Business": 13, "Social Science": 11,
               "Engineering": 10, "Medicine": 7, "Science": 6}
assert [pct(fac[f], 60) for f in
        ["Arts", "Business", "Social Science", "Engineering", "Medicine",
         "Science"]] == [21.7, 21.7, 18.3, 16.7, 11.7, 10.0]
sat = Counter((r["year_group"], r["satisfaction_high"]) for r in s)
assert sat[("Year 1-2", "yes")] == 27 and sat[("Year 3-4", "yes")] == 6
assert pct(27, 47) == 57.4 and pct(6, 13) == 46.2
assert round(100 * 27 / 47 - 100 * 6 / 13, 1) == 11.3
assert round((27 / 47) / (6 / 13) - 1, 2) == 0.24  # about 24% higher

# commuters (synthetic counts)
c = {r["mode"]: int(r["count"]) for r in rows("commuter_synthetic.csv")}
assert sum(c.values()) == 1200
assert [pct(c[m], 1200, 0) for m in ["MTR", "bus", "minibus", "walk/other"]] \
    == [55, 25, 12, 8]

# loans reconstructed counts: cells, margins, joint, row %, column %
loans = {(r["application_type"], r["homeownership"]): int(r["count"])
         for r in rows("loans_reconstructed_counts.csv")}
assert loans == {("individual", "rent"): 3496, ("individual", "mortgage"): 3839,
                 ("individual", "own"): 1170, ("joint", "rent"): 362,
                 ("joint", "mortgage"): 950, ("joint", "own"): 183}
row = {a: sum(v for (x, _), v in loans.items() if x == a)
       for a in ["individual", "joint"]}
col = {h: sum(v for (_, y), v in loans.items() if y == h)
       for h in ["rent", "mortgage", "own"]}
assert row == {"individual": 8505, "joint": 1495}
assert col == {"rent": 3858, "mortgage": 4789, "own": 1353}
assert sum(loans.values()) == 10000
assert pct(3496, 10000, 2) == 34.96 and pct(1495, 10000, 2) == 14.95
assert pct(3858, 10000, 2) == 38.58 and pct(3839, 10000) == 38.4
assert pct(362, 10000) == 3.6 and pct(950, 10000) == 9.5
assert pct(1170, 10000) == 11.7 and pct(183, 10000) == 1.8
assert [pct(loans[("individual", h)], row["individual"])
        for h in ["rent", "mortgage", "own"]] == [41.1, 45.1, 13.8]
assert [pct(loans[("joint", h)], row["joint"])
        for h in ["rent", "mortgage", "own"]] == [24.2, 63.5, 12.2]
assert [pct(loans[("individual", h)], col[h])
        for h in ["rent", "mortgage", "own"]] == [90.6, 80.2, 86.5]
assert [pct(loans[("joint", h)], col[h])
        for h in ["rent", "mortgage", "own"]] == [9.4, 19.8, 13.5]
assert round(24.2 + 63.5 + 12.2, 1) == 99.9  # rounding check in R output
assert abs((3496 / 3858) * (3858 / 10000) / (8505 / 10000)
           - 3496 / 8505) < 1e-12  # conditioning identity 0.906x0.3858/0.8505
# AI-claim audit numbers: 19.8 vs 13.5 -> +6.3 pp, about +47% relative
assert round(100 * 950 / 4789 - 100 * 183 / 1353, 1) == 6.3
assert round(100 * ((950 / 4789) / (183 / 1353) - 1)) == 47

# screening (synthetic): sensitivity 90%, P(condition|positive) 50%
scr = {(r["condition"], r["test_result"]): int(r["count"])
       for r in rows("screening_synthetic.csv")}
assert scr[("condition", "positive")] == 90 and scr[("condition", "negative")] == 10
assert scr[("no condition", "positive")] == 90
assert scr[("no condition", "negative")] == 810
assert 90 / 100 == 0.9 and 90 / 180 == 0.5 and 100 / 1000 == 0.1

# bank defaults (synthetic): 8.0% vs 2.0%, half of defaults, 3.2% overall
bank = {(r["segment"], r["default"]): int(r["count"])
        for r in rows("bank_loans_synthetic.csv")}
assert bank[("SME", "default")] / 400 == 0.08
assert bank[("retail", "default")] / 1600 == 0.02
assert 32 / 64 == 0.5 and 64 / 2000 == 0.032

# rates per 1,000, pooled rate, exercise towns
r = {x["district"]: (int(x["cases"]), int(x["residents"]))
     for x in rows("rates_synthetic.csv")}
rate = {k: round(1000 * a / b, 2) for k, (a, b) in r.items()}
assert rate["A"] == 2.43 and rate["B"] == 3.75
assert round(rate["B"] / rate["A"], 2) == 1.54
assert round(1000 * (45 + 30) / (18500 + 8000), 2) == 2.83
assert round((2.43 + 3.75) / 2, 2) == 3.09  # wrong simple average
assert rate["C (exercise)"] == 3.00 and rate["D (exercise)"] == 2.00
assert round(1000 * 58 / 26000, 2) == 2.23

# strikers: goals per 90 minutes
st = {x["group"]: (int(x["numerator"]), int(x["denominator"]))
      for x in rows("small_examples.csv")}
assert st["A"][0] / st["A"][1] * 90 == 0.75
assert st["B"][0] / st["B"][1] * 90 == 1.25

# percentage-point vs relative change
ch = {x["group"]: (float(x["before_pct"]), float(x["after_pct"]))
      for x in rows("changes_synthetic.csv")}
assert ch["housing estate recycling"] == (18, 24)
assert 24 - 18 == 6 and round(100 * 6 / 18, 1) == 33.3
assert 3 - 2 == 1 and 100 * 1 / 2 == 50.0
assert 15 - 12 == 3 and 100 * 3 / 12 == 25.0 and 100 * -3 / 15 == -20.0
assert 2 - 1 == 1  # 1% to 2%: doubling, +1 pp (remark)

# exercises I: new residence/transport numbers (not in worked examples)
ex = {(x["residence"], x["mode"]): int(x["count"])
      for x in rows("exercises_synthetic.csv")}
assert ex[("on-campus", "MTR")] + ex[("on-campus", "bus")] \
    + ex[("on-campus", "walk")] == 240
assert ex[("off-campus", "MTR")] + ex[("off-campus", "bus")] \
    + ex[("off-campus", "walk")] == 360
assert round(96 / 240, 3) == 0.400 and round(96 / 312, 3) == 0.308
assert round(60 / 240, 3) == 0.250 and round(60 / 96, 3) == 0.625

# shipped verbatim outputs contain the headline numbers
for f in ["outputs/tables_rates_percentages_r.txt",
          "outputs/tables_rates_percentages_python.txt"]:
    t = open(f).read()
    for needle in ["41.1", "90.6", "2.43", "3.75", "2.83", "33.3", "21.7"]:
        assert needle in t, (f, needle)
assert "R version 4.3.3" in open(
    "outputs/tables_rates_percentages_r.txt").read()
assert "Python 3.12.3" in open(
    "outputs/tables_rates_percentages_python.txt").read()
print("ALL CHECKS PASSED: Topic 3.1 v1.4")
