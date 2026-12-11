#!/usr/bin/env python3
"""Assert every number on Topic 4.8 v1.4 slides; generate figure CSVs.

Exhibit A: synthetic monthly visits (illustrative lab scenario).
Exhibit B: synthetic reconstruction calibrated ONLY to the specification
summaries (199 recorded, median 10.7, one in ten above 20.4) plus 21
lab-added blank rows. Reconstruction mean/max/shape are not original facts.
Figure CSVs are written here from the shipped data and plotted with
\\addplot table; no bar height is hand-typed in content.tex.
"""
import csv
import os
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
out = []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.append(s)


def close(a, b, tol=5e-3):
    assert abs(a - b) <= tol, (a, b)


def read(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# ---- Exhibit A -------------------------------------------------------------
rows = read("exhibit_a_monthly_visits_synthetic.csv")
vals = [int(r["visits"]) if r["visits"] != "" else None for r in rows]
rec = [v for v in vals if v is not None]
zf = [v if v is not None else 0 for v in vals]
missing = [r["month"] for r in rows if r["visits"] == ""]
assert (len(rows), len(rec), missing) == (12, 10, ["2026-04", "2026-09"])
assert sum(rec) == 329
close(st.mean(rec), 32.9)
assert st.median(rec) == 26.0
close(st.mean(zf), 27.4167)
assert st.median(zf) == 23.5
close(st.mean(zf), 10 / 12 * st.mean(rec), 1e-12)
close(100 * (1 - 10 / 12), 16.7, 0.05)
exdec = [v for r, v in zip(rows, vals)
         if v is not None and r["month"] != "2026-12"]
assert len(exdec) == 9
close(st.mean(exdec), 25.8889)
assert (min(exdec), max(exdec)) == (18, 41)
close(100 * 96 / 329, 29.2, 0.05)
close(96 / 26, 3.69, 0.01)
close(96 / 41, 2.34, 0.01)
close((329 + 36) / 12, 30.4167)
close((329 + 82) / 12, 34.25)
assert (329 + 36) / 12 > 30  # sensitivity lower bound above invented 30
# Figure CSV: one row per recorded month; bar heights are the data values.
fig_a = [(i + 1, v) for i, v in enumerate(vals) if v is not None]
write_csv("fig_exhibit_a_monthly.csv", ["month_index", "visits"], fig_a)
assert len(fig_a) == 10 and sum(v for _, v in fig_a) == 329  # bars sum to n total
assert [v for _, v in fig_a] == rec  # plotted points match shipped data
p("Exhibit A rows/recorded/missing", len(rows), len(rec), missing,
  "sum", sum(rec), "mean", st.mean(rec), "median", st.median(rec),
  "zero-filled mean", round(st.mean(zf), 4), "median", st.median(zf),
  "exclDec mean", round(st.mean(exdec), 4),
  "Dec share%", round(100 * 96 / 329, 1),
  "ratios", round(96 / 26, 2), round(96 / 41, 2),
  "sensitivity", round((329 + 36) / 12, 2), round((329 + 82) / 12, 2))

# ---- Exhibit B reconstruction ----------------------------------------------
brows = read("exhibit_b_waits_reconstruction_synthetic.csv")
waits = [float(r["wait_minutes"]) for r in brows if r["wait_minutes"] != ""]
n_miss = sum(r["wait_minutes"] == "" for r in brows)
assert (len(brows), len(waits), n_miss) == (220, 199, 21)
assert st.median(waits) == 10.7
above = sum(w > 20.4 for w in waits)
assert above == 20
close(100 * above / 199, 10.1, 0.05)
close(st.mean(waits), 12.13, 0.01)
assert max(waits) == 43.9  # reconstruction only, labelled as such on slides
bins = [sum(a <= w < a + 5 for w in waits) for a in range(0, 45, 5)]
assert bins == [13, 75, 61, 29, 12, 5, 2, 1, 1] and sum(bins) == 199
fig_b = [(a + 2.5, c) for a, c in zip(range(0, 45, 5), bins)]
write_csv("fig_exhibit_b_histogram.csv", ["bin_centre", "visits"], fig_b)
assert sum(c for _, c in fig_b) == 199 and len(fig_b) == 9  # one bar per bin
wz = [0.0] * n_miss + waits
close(st.mean(wz), 10.97, 0.01)
assert st.median(wz) == 10.0
close(100 * above / 220, 9.1, 0.05)
close(100 * n_miss / 220, 9.5, 0.05)
close(st.mean(wz), 199 / 220 * st.mean(waits), 1e-12)
p("Exhibit B reconstruction recorded/missing/total", 199, n_miss, 220,
  "median", st.median(waits), "above20.4", above,
  "share%", round(100 * above / 199, 1),
  "recon mean", round(st.mean(waits), 2), "recon max", max(waits),
  "bins", bins, "zero-filled mean", round(st.mean(wz), 2),
  "median", st.median(wz), "share%", round(100 * above / 220, 1))

# ---- Exercise 1 (library loans, synthetic, separate from worked examples) --
erows = read("exercise_library_loans_synthetic.csv")
erec = [int(r["loans"]) for r in erows if r["loans"] != ""]
assert (len(erows), len(erec), sum(erec)) == (6, 4, 174)
assert st.mean(erec) == 43.5 and sum(erec) / 6 == 29.0
p("Exercise 1 library loans recorded mean", st.mean(erec),
  "zero-filled", sum(erec) / 6)

# ---- Annotated values must match the verbatim outputs ----------------------
for name, needles in [
    ("audit_exhibits_r.txt",
     ["R version 4.3.3", "missing: 2", "na.rm=FALSE: NA", "32.9",
      "27.4167", "29.2", "missing: 21", "median: 10.7", "above 20.4: 20",
      "10.1", "12.13", "43.9", "10.97", "9.1"]),
    ("audit_exhibits_python.txt",
     ["Python 3.12.3", "pandas 2.1.4", "numpy 1.26.4", "missing: 2",
      "skipna=True: 32.9", "27.4167", "29.2", "missing: 21",
      "median: 10.7", "above 20.4: 20", "10.1", "12.13", "43.9",
      "10.97", "9.1", "nan"]),
]:
    text = open(os.path.join(TOPIC, "outputs", name)).read()
    for needle in needles:
        assert needle in text, (name, needle)
p("Output files contain every annotated slide value: OK")
p("Figure checks: Exhibit A bars 10, sum 329; Exhibit B bins 9, sum 199: OK")

with open(os.path.join(HERE, "T4_8_v14_expected_values.txt"), "w") as f:
    f.write("Topic 4.8 v1.4 expected values "
            "(asserted by data/verify_T4_8_v14.py)\n")
    f.write("\n".join(out) + "\n")
print("ALL CHECKS PASSED (assertions, not prints)")
