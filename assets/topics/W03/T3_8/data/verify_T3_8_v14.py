"""Assert every number in Topic 3.8 v1.4 (run from the topic folder).

Data: data/w02_survey_synthetic.csv is an exact copy of
topics/W02/data/w02_survey_synthetic.csv (60-row synthetic Week 2 survey;
see data/DATA_NOTES.md). Transfer/exercise values are in
data/transfer_and_exercise_examples.csv. The Prompt-Code-Result outputs
in outputs/ are verbatim captures of running code/lab_summaries.R and
code/lab_summaries.py; this script checks their headline numbers too.
"""
import csv, hashlib, statistics as s

# MD5 over normalised text (LF endings, exactly one trailing newline) so the
# check is robust to CRLF conversion and trailing-newline differences.
raw = open("data/w02_survey_synthetic.csv", "rb").read()
normalised = raw.replace(b"\r\n", b"\n").replace(b"\r", b"\n").rstrip(b"\n") + b"\n"
assert hashlib.md5(normalised).hexdigest() == "0b364631a49a40b939202053d9d795fb"
rows = list(csv.DictReader(open("data/w02_survey_synthetic.csv")))
assert len(rows) == 60
sleep_raw = [r["sleep_hours"] for r in rows]
assert sleep_raw.count("") == 3 and sleep_raw.count("unknown") == 1
sleep = [float(v) for v in sleep_raw if v not in ("", "unknown")]
commute_all = [int(r["commute_min"]) for r in rows]
assert commute_all.count(-99) == 2
commute = [v for v in commute_all if v != -99]


def close(a, b, tol=5e-5):
    assert abs(a - b) < tol, (a, b)


def halves(x):
    xs = sorted(x); n = len(xs)
    return s.median(xs[:n // 2]), s.median(xs[n // 2:])


# Verified lab answers (reveal table) and quartile conventions
assert len(sleep) == 56 and len(commute) == 58
close(s.mean(sleep), 6.9071); assert s.median(sleep) == 7.00
close(s.stdev(sleep), 0.8307); close(s.pstdev(sleep), 0.8233)
assert (min(sleep), max(sleep)) == (5.2, 9.0)
close(s.mean(commute), 45.4483); assert s.median(commute) == 45.50
close(s.stdev(commute), 20.1783); close(s.pstdev(commute), 20.0036)
assert (min(commute), max(commute)) == (5, 91)
for x, inc, exc, half in [
    (sleep, (6.40, 7.425), (6.40, 7.475), (6.40, 7.45)),
    (commute, (32.50, 59.75), (31.75, 60.25), (32.00, 60.00)),
]:
    qi = s.quantiles(x, n=4, method="inclusive")   # R type 7 / numpy linear
    qe = s.quantiles(x, n=4, method="exclusive")   # R type 6 / numpy weibull
    close(qi[0], inc[0]); close(qi[2], inc[1])
    close(qe[0], exc[0]); close(qe[2], exc[1])
    assert halves(x) == half
close(7.425 - 6.40, 1.025); close(7.475 - 6.40, 1.075)      # sleep IQRs
close(59.75 - 32.50, 27.25); close(60.25 - 31.75, 28.50)    # commute IQRs
close(6.91 - s.mean(sleep), 0.0029)                          # rounding gap

# Illustrative-error recomputations (labelled illustrative on slides)
filled = sleep + [s.mean(sleep)] * 4
assert len(filled) == 60
close(s.mean(filled), s.mean(sleep), 1e-12); close(s.stdev(filled), 0.8021)
close(s.mean(commute_all), 40.6333); assert min(commute_all) == -99
close(s.mean(commute_all) - s.mean(commute), -4.8149)

# Histogram counts with the specified bins
def hist(x, edges):
    return [sum(1 for v in x if edges[i] <= v < edges[i + 1])
            for i in range(len(edges) - 1)]
assert hist(sleep, [5, 6, 7, 8, 9, 10]) == [7, 19, 25, 4, 1]
assert hist(commute, [0, 20, 40, 60, 80, 100]) == [6, 16, 21, 13, 2]
assert 6 + 16 == 22  # recorded commutes under 40 min (chart-misreading example)

# Transfer examples and exercises (separate data, from the CSV)
data = {}
for r in csv.DictReader(open("data/transfer_and_exercise_examples.csv")):
    data.setdefault(r["dataset"], []).append(float(r["value"]))
clinic = data["clinic_waiting_min"]; codes = data["clinic_missing_code"]
assert len(clinic) == 10 and codes == [-1.0, -1.0]
assert s.mean(clinic) == 32.0 and s.median(clinic) == 31.0
assert s.mean(clinic + codes) == 26.5
bus = data["bus_headway_min"]
close(s.mean(bus), 6.8333); assert s.median(bus) == 6.0
assert s.quantiles(bus, n=4, method="inclusive") == [4.75, 6.0, 8.25]
assert s.quantiles(bus, n=4, method="exclusive") == [4.25, 6.0, 8.75]
lib = data["exercise_library_hours"]                       # Exercise I
close(s.mean(lib), 7.0833); assert s.median(lib) == 6.5
assert s.quantiles(lib, n=4, method="inclusive") == [4.0, 6.5, 9.25]
assert s.quantiles(lib, n=4, method="exclusive") == [4.0, 6.5, 9.75]
steps = data["exercise_steps_thousands"]                   # Exercise II
assert len(steps) == 8
close(s.mean(steps), 6.7375); assert s.median(steps) == 6.7
close(s.stdev(steps), 1.7320)
close(s.stdev(steps + [s.mean(steps)] * 2), 1.5275)
wait = data["exercise_waiting_min"]                        # Exercises III-IV
assert s.mean(wait) == 7.3 and s.median(wait) == 7.0
close(s.stdev(wait), 2.4967)
assert s.quantiles(wait, n=4, method="inclusive") == [5.25, 7.0, 8.75]
assert s.quantiles(wait, n=4, method="exclusive") == [5.0, 7.0, 9.25]

# Verbatim Prompt-Code-Result outputs contain the verified numbers
for f in ["outputs/lab_summaries_r.txt", "outputs/lab_summaries_python.txt"]:
    t = open(f).read()
    for needle in ["rows read: 60", "blank 3", "unknown 1", "-99 code 2",
                   "n=56 mean=6.9071", "n=58 mean=45.4483",
                   "7.425", "7.475", "7.450", "32.500", "59.750",
                   "31.750", "60.250"]:
        assert needle in t, (f, needle)
# --- Figure data (figure protocol): every statistical figure plots from a
# CSV generated here, by the same script that asserts the slide numbers.
# No hand-typed coordinates/bar heights in content.tex; conceptual
# diagrams (route/log/C.R.O.S.S. chains) are exempt. This deck has no
# density figures, so the integrate-to-1 check is not applicable.
def write_fig(name, rows):
    with open(f"data/{name}", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["x", "y", "label"])
        w.writerows([(round(x, 6), y, lab) for x, y, lab in rows])

q3_inc = s.quantiles(sleep, n=4, method="inclusive")[2]
q3_exc = s.quantiles(sleep, n=4, method="exclusive")[2]
write_fig("fig_sleep_q3.csv", [(q3_inc, 1, "7.425"), (halves(sleep)[1], 2, "7.45"),
                               (q3_exc, 3, "7.475")])
write_fig("fig_sleep_sd_variants.csv",
          [(s.stdev(filled), 1, "0.802 manufactured"),
           (s.pstdev(sleep), 2, "0.823 divisor"),
           (s.stdev(sleep), 3, "0.831 correct")])
write_fig("fig_sleep_hist.csv",
          [(5.5 + i, c, c) for i, c in enumerate(hist(sleep, [5, 6, 7, 8, 9, 10]))])
write_fig("fig_sleep_median_line.csv", [(s.median(sleep), 0, ""), (s.median(sleep), 31, "median 7.0")])
write_fig("fig_clinic_means.csv",
          [(s.mean(clinic + codes), 1, "26.5 (n=12)"), (-1, 1, "min -1"),
           (s.mean(clinic), 2, "32.0 (n=10)")])
bus_inc = s.quantiles(bus, n=4, method="inclusive")
bus_exc = s.quantiles(bus, n=4, method="exclusive")
write_fig("fig_bus_iqr_exclusive.csv", [(bus_exc[0], 1, ""), (bus_exc[2], 1, "")])
write_fig("fig_bus_iqr_inclusive.csv", [(bus_inc[0], 2, ""), (bus_inc[2], 2, "")])
sl_inc = s.quantiles(sleep, n=4, method="inclusive")
sl_exc = s.quantiles(sleep, n=4, method="exclusive")
write_fig("fig_sleep_iqr_exclusive.csv", [(sl_exc[0], 1, ""), (sl_exc[2], 1, "")])
write_fig("fig_sleep_iqr_inclusive.csv", [(sl_inc[0], 2, ""), (sl_inc[2], 2, "")])
write_fig("fig_commute_hist.csv",
          [(10 + 20 * i, c, c) for i, c in enumerate(hist(commute, [0, 20, 40, 60, 80, 100]))])
write_fig("fig_commute_median_line.csv",
          [(s.median(commute), 0, ""), (s.median(commute), 25, "median 45.5")])
from collections import Counter
write_fig("fig_exercise_waiting_hist.csv",
          [(v, Counter(wait)[v], Counter(wait)[v]) for v in sorted(set(wait))])

# Automated figure checks: read the CSVs back and compare with the data.
def read_fig(name):
    return [(float(r["x"]), float(r["y"]), r["label"])
            for r in csv.DictReader(open(f"data/{name}"))]
# bar counts sum to n, one bar per category/bin
for name, n in [("fig_sleep_hist.csv", 56), ("fig_commute_hist.csv", 58),
                ("fig_exercise_waiting_hist.csv", 10)]:
    bars = read_fig(name)
    assert sum(y for _, y, _ in bars) == n, name
    assert len({x for x, _, _ in bars}) == len(bars), name  # one bar per category
# plotted points match shipped data / recomputed values
assert [x for x, _, _ in read_fig("fig_sleep_q3.csv")] == [7.425, 7.45, 7.475]
sd_pts = [x for x, _, _ in read_fig("fig_sleep_sd_variants.csv")]
close(sd_pts[0], 0.8021); close(sd_pts[1], 0.8233); close(sd_pts[2], 0.8307)
assert [x for x, _, _ in read_fig("fig_clinic_means.csv")] == [26.5, -1.0, 32.0]
assert [x for x, _, _ in read_fig("fig_bus_iqr_exclusive.csv")] == [4.25, 8.75]
assert [x for x, _, _ in read_fig("fig_bus_iqr_inclusive.csv")] == [4.75, 8.25]
assert [x for x, _, _ in read_fig("fig_sleep_iqr_exclusive.csv")] == [6.4, 7.475]
assert [x for x, _, _ in read_fig("fig_sleep_iqr_inclusive.csv")] == [6.4, 7.425]
assert read_fig("fig_sleep_median_line.csv")[0][0] == 7.0
assert read_fig("fig_commute_median_line.csv")[0][0] == 45.5
# annotations match the verbatim outputs
out = open("outputs/lab_summaries_r.txt").read() + open("outputs/lab_summaries_python.txt").read()
for needle in ["7.425", "7.450", "7.475", "median=7.00", "median=45.50"]:
    assert needle in out, needle
print("ALL CHECKS PASSED: Topic 3.8 v1.4 (including figure-data checks)")
