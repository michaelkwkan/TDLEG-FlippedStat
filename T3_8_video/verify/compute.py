#!/usr/bin/env python3
"""Verify Topic 3.8 video values from the deck's synthetic CSV + transfer CSV.

Every number shown is recomputed here and asserted against the deck's
verified values (content.tex reveal frames / outputs/*.txt, read in full).
Gated exercise answers are not used: exercise columns of the transfer CSV
are deliberately never read. Illustrative tool outputs (SD 0.82/0.80,
commute mean 40.63 with min -99, chart misreading) are labelled
illustrative in the video, exactly as the deck labels them; their
underlying variants are recomputed below.
"""
import csv, json, math, pathlib, statistics
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W03/T3_8"
rows = list(csv.DictReader(open(DECK / "data/w02_survey_synthetic.csv")))
assert len(rows) == 60
sleep_raw = [r["sleep_hours"].strip() for r in rows]
comm_raw = [r["commute_min"].strip() for r in rows]
assert sleep_raw.count("") == 3 and sleep_raw.count("unknown") == 1
assert comm_raw.count("-99") == 2
sleep = sorted(float(x) for x in sleep_raw if x not in ("", "unknown"))
comm = sorted(float(x) for x in comm_raw if x != "-99")
assert (len(sleep), len(comm)) == (56, 58)

def quantile(xs, p, method):
    n = len(xs)
    if method == "inclusive":      # R type 7 / Excel QUARTILE.INC / numpy linear
        h = (n - 1) * p
    elif method == "exclusive":    # R type 6 / Excel QUARTILE.EXC / numpy weibull
        h = (n + 1) * p - 1
    else:
        raise ValueError(method)
    lo = math.floor(h); frac = h - lo
    return xs[lo] + frac * (xs[min(lo + 1, n - 1)] - xs[lo])

def halves(xs, p):
    half = xs[:len(xs) // 2] if p < 0.5 else xs[len(xs) // 2:]
    return statistics.median(half)

def quartiles(xs):
    out = {}
    for m in ("inclusive", "exclusive"):
        out[m] = {"q1": quantile(xs, 0.25, m), "q3": quantile(xs, 0.75, m)}
    out["halves"] = {"q1": halves(xs, 0.25), "q3": halves(xs, 0.75)}
    for m in out.values():
        m["iqr"] = m["q3"] - m["q1"]
    return out

def summary(xs):
    mean = statistics.fmean(xs)
    ss = sum((x - mean) ** 2 for x in xs)
    return {"n": len(xs), "mean": mean, "median": statistics.median(xs),
            "ss": ss, "sd_n_1": math.sqrt(ss / (len(xs) - 1)),
            "sd_n": math.sqrt(ss / len(xs)),
            "min": min(xs), "max": max(xs), "range": max(xs) - min(xs),
            "quartiles": quartiles(xs)}

S, C = summary(sleep), summary(comm)
# Deck verified reveal table + verbatim R/Python outputs
assert round(S["mean"], 4) == 6.9071 and S["median"] == 7.00
assert round(S["sd_n_1"], 4) == 0.8307 and round(S["sd_n"], 4) == 0.8233
assert (S["min"], S["max"], round(S["range"], 1)) == (5.2, 9.0, 3.8)
assert round(C["mean"], 4) == 45.4483 and C["median"] == 45.50
assert round(C["sd_n_1"], 4) == 20.1783 and round(C["sd_n"], 4) == 20.0036
assert (C["min"], C["max"], C["range"]) == (5.0, 91.0, 86.0)
assert [round(S["quartiles"][m]["q1"], 3) for m in S["quartiles"]] == [6.4, 6.4, 6.4]
assert [round(S["quartiles"][m]["q3"], 3) for m in
        ("inclusive", "halves", "exclusive")] == [7.425, 7.450, 7.475]
assert round(S["quartiles"]["inclusive"]["iqr"], 3) == 1.025
assert round(S["quartiles"]["exclusive"]["iqr"], 3) == 1.075
assert [round(C["quartiles"][m]["q1"], 3) for m in
        ("inclusive", "halves", "exclusive")] == [32.5, 32.0, 31.75]
assert [round(C["quartiles"][m]["q3"], 3) for m in
        ("inclusive", "halves", "exclusive")] == [59.75, 60.0, 60.25]

# Illustrative variants: mean-filling (H1) and -99 kept as data (H1)
sd_filled = math.sqrt(S["ss"] / 59)          # 4 filled at mean, divisor 59
assert round(sd_filled, 4) == 0.8021
assert round(sd_filled ** 2 / S["sd_n_1"] ** 2, 6) == round(55 / 59, 6)
comm_kept = [float(x) for x in comm_raw]
kept_mean = statistics.fmean(comm_kept)
assert len(comm_kept) == 60 and min(comm_kept) == -99
assert round(kept_mean, 4) == 40.6333
assert round(kept_mean - C["mean"], 4) == -4.8149
rounding_gap = abs(6.91 - S["mean"])
assert round(rounding_gap, 4) == 0.0029 and rounding_gap < 0.005

# Histogram bin counts with the prompt's specified bins [a,b)
sleep_hist = [sum(1 for x in sleep if lo <= x < lo + 1) for lo in (5, 6, 7, 8, 9)]
comm_hist = [sum(1 for x in comm if lo <= x < lo + 20) for lo in (0, 20, 40, 60, 80)]
assert sleep_hist == [7, 19, 25, 4, 1] and sum(sleep_hist) == 56
assert comm_hist == [6, 16, 21, 13, 2] and sum(comm_hist) == 58
assert sum(comm_hist[:2]) == 22              # recorded commutes under 40 min

vals = {
 "counts": {"file_rows": 60, "sleep_blank": 3, "sleep_unknown": 1,
            "sleep_missing": 4, "commute_code": -99, "commute_missing": 2,
            "sleep_n": 56, "commute_n": 58, "synthetic": True},
 "sleep": S, "commute": C,
 "sd_variants": {"sd_n_1": S["sd_n_1"], "sd_n": S["sd_n"],
                 "sd_mean_filled": sd_filled, "n_filled": 60,
                 "filled_count": 4, "ss": S["ss"],
                 "variance_factor": 55 / 59, "illustrative": True},
 "commute_code": {"code": -99, "n_kept": 60, "mean_kept": kept_mean,
                  "min_kept": -99, "mean_verified": C["mean"],
                  "n_verified": 58, "shift": kept_mean - C["mean"],
                  "illustrative": True},
 "rounding": {"reported": 6.91, "verified": S["mean"], "gap": rounding_gap,
              "half_unit_2dp": 0.005},
 "hist": {"sleep_bins": [[5, 6], [6, 7], [7, 8], [8, 9], [9, 10]],
          "sleep_counts": sleep_hist,
          "commute_bins": [[0, 20], [20, 40], [40, 60], [60, 80], [80, 100]],
          "commute_counts": comm_hist, "commute_under_40": 22},
 "source": "deck fs38 frames (see crosswalk); data/w02_survey_synthetic.csv "
           "recomputed; verified values match deck reveal table and verbatim "
           "outputs/lab_summaries_r.txt + lab_summaries_python.txt; "
           "illustrative outputs labelled illustrative; synthetic labels "
           "preserved; gated exercise answers not used"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T3_8 verify PASS: sleep n=56 mean", round(S["mean"], 4),
      "sd", round(S["sd_n_1"], 4), round(S["sd_n"], 4), round(sd_filled, 4),
      "Q3", [round(S["quartiles"][m]["q3"], 3) for m in
             ("inclusive", "halves", "exclusive")],
      "commute", round(kept_mean, 2), "vs", round(C["mean"], 2),
      "hist", sleep_hist, comm_hist)
