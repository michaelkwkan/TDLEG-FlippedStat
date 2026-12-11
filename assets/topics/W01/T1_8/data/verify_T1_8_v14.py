#!/usr/bin/env python3
"""Topic 1.8 v1.4 verification: every number on the slides, from the CSVs in
this folder. All data are synthetic teaching data, invented for the probe.
Run: python3 data/verify_T1_8_v14.py  (from the topic folder)
"""
import csv, statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
lines = []
def show(s):
    lines.append(s); print(s)

def load(name, col):
    rows = list(csv.DictReader(open(HERE / name)))
    vals = [float(r[col]) for r in rows if r[col].strip() != ""]
    return rows, vals

def probe(label, name, col, bins, exp):
    rows, v = load(name, col)
    counts = [sum(a <= x < b for x in v) for a, b in bins]
    got = dict(rows=len(rows), missing=len(rows)-len(v), used=len(v),
               total=sum(v), mean=round(st.mean(v), 2), median=st.median(v),
               wrong=round(sum(v)/len(rows), 2), counts=counts)
    show(f"{label}: rows={got['rows']} missing={got['missing']} used={got['used']} "
         f"sum={got['total']:g} mean={got['mean']} median={got['median']} "
         f"wrong_blank_as_zero={got['wrong']} bins={counts} bin_total={sum(counts)}")
    assert sum(counts) == len(v), label
    for k, val in exp.items():
        assert got[k] == val, (label, k, got[k], val)
    return rows, v

# Main probe file: 20 rows, blanks in rows 7 and 14, study_hours 4.3 and 2.6.
rows, quiz = probe("quiz (marks)", "w01_quiz_synthetic.csv", "quiz_score",
                   [(30,40),(40,50),(50,60),(60,70),(70,80),(80,90)],
                   dict(rows=20, missing=2, used=18, total=1083, mean=60.17,
                        median=61.0, wrong=54.15, counts=[1,1,6,7,2,1]))
assert [r["id"] for r in rows if r["quiz_score"].strip() == ""] == ["7", "14"]
assert [rows[6]["study_hours"], rows[13]["study_hours"]] == ["4.3", "2.6"]
assert [rows[i]["quiz_score"] for i in range(5)] == ["82","68","56","66","53"]
assert [rows[i]["study_hours"] for i in range(5)] == ["4.0","4.5","3.6","5.4","4.0"]
srt = sorted(quiz)
show(f"quiz sorted: {[int(x) for x in srt]}")
assert (srt[8], srt[9]) == (60, 62)                 # 9th and 10th: median 61.0
sd_s, sd_p = st.stdev(quiz), st.pstdev(quiz)
show(f"quiz sample SD (n-1)={sd_s:.4f} -> {round(sd_s,2)}; "
     f"population SD (n)={sd_p:.4f} -> {round(sd_p,2)}; "
     f"mean-median={st.mean(quiz)-st.median(quiz):.2f}")
assert (round(sd_s, 2), round(sd_p, 2)) == (10.46, 10.17)
assert round(st.mean(quiz) - st.median(quiz), 2) == -0.83
assert round(1083/18 - 1083/20, 2) == 6.02
show(f"correct-wrong mean gap: {1083/18 - 1083/20:.2f} marks")

# Transfer worked examples (separate synthetic files).
probe("clinic waits (min)", "clinic_waits_synthetic.csv", "wait_min",
      [(0,10),(10,20),(20,30),(30,40),(40,50)],
      dict(rows=12, missing=1, used=11, total=225, mean=20.45,
           median=18, wrong=18.75, counts=[2,4,2,2,1]))
probe("HK bus journeys (min)", "bus_journeys_synthetic.csv", "journey_min",
      [(25,35),(35,45),(45,55),(55,65)],
      dict(rows=14, missing=2, used=12, total=504, mean=42.0,
           median=41.0, wrong=36.0, counts=[3,5,3,1]))
assert 42.0 - 36.0 == 6.0
probe("Sha Tin PM2.5 (ug/m3)", "shatin_pm25_synthetic.csv", "pm25_ug_m3",
      [(10,20),(20,30),(30,40),(40,50),(50,60),(60,70)],
      dict(rows=14, missing=2, used=12, total=382, mean=31.83,
           median=28.5, wrong=27.29, counts=[3,3,3,1,1,1]))

# Exercise 5 uses separate data from every worked example.
probe("canteen queue (min, exercise)", "canteen_queue_synthetic.csv", "queue_min",
      [(0,10),(10,20),(20,30)],
      dict(rows=12, missing=2, used=10, total=115, mean=11.5,
           median=10.5, wrong=9.58, counts=[4,5,1]))


# --- Figure protocol: plot tables generated from the CSVs by this script ---
# Slides plot these with \addplot table; no hand-typed bar heights/coordinates.
def write_hist(fname, name, col, bins):
    _, v = load(name, col)
    counts = [sum(a <= x < b for x in v) for a, b in bins]
    assert sum(counts) == len(v) and len(counts) == len(bins), fname
    with open(HERE / fname, "w") as f:
        f.write("center count\n")
        for (a, b), c in zip(bins, counts):
            f.write(f"{(a+b)/2:g} {c}\n")
    show(f"figure {fname}: bars={counts} sum={sum(counts)}=n PASS")

write_hist("plot_quiz_hist.dat", "w01_quiz_synthetic.csv", "quiz_score",
           [(30,40),(40,50),(50,60),(60,70),(70,80),(80,90)])
write_hist("plot_clinic_hist.dat", "clinic_waits_synthetic.csv", "wait_min",
           [(0,10),(10,20),(20,30),(30,40),(40,50)])
write_hist("plot_bus_hist.dat", "bus_journeys_synthetic.csv", "journey_min",
           [(25,35),(35,45),(45,55),(55,65)])
write_hist("plot_pm25_hist.dat", "shatin_pm25_synthetic.csv", "pm25_ug_m3",
           [(10,20),(20,30),(30,40),(40,50),(50,60),(60,70)])

# Dot plot: one point per recorded score, duplicates stacked.
_, qv = load("w01_quiz_synthetic.csv", "quiz_score")
seen = {}
with open(HERE / "plot_quiz_dot.dat", "w") as f:
    f.write("score stack\n")
    for x in sorted(qv):
        seen[x] = seen.get(x, 0) + 1
        f.write(f"{x:g} {seen[x]}\n")
assert sum(seen.values()) == 18 and sorted(qv) == sorted(quiz)
show(f"figure plot_quiz_dot.dat: 18 points match CSV scores PASS")

# Mean-comparison bars: values must match outputs/*.txt exactly.
for fname, val in [("plot_mean_wrong.dat", round(sum(qv)/20, 2)),
                   ("plot_mean_correct.dat", round(st.mean(qv), 2))]:
    xpos = 0 if "wrong" in fname else 1
    (HERE / fname).write_text(f"x mean\n{xpos} {val}\n")
out_r = (HERE.parent / "outputs" / "capability_probe_r.txt").read_text()
out_py = (HERE.parent / "outputs" / "capability_probe_python.txt").read_text()
for token in ["mean: 60.17", "sample SD (n-1): 10.46",
              "wrong blanks-as-zero mean: 54.15"]:
    assert token in out_r and token in out_py, token
show("figure plot_mean_*.dat: 54.15 vs 60.17 match outputs/*.txt PASS")
show("annotated mean 60.17 / median 61.0 / SD 10.46 match outputs PASS")

# --- Stage 3 tester fixes: fingerprint statistics and transfer checks ---
# Blanks-as-zero fingerprints for the quiz file (20 values incl. two zeros).
wrong_quiz = quiz + [0.0, 0.0]
assert sorted(wrong_quiz)[9:11] == [58.0, 60.0]
assert st.median(wrong_quiz) == 59.0
assert round(st.stdev(wrong_quiz), 2) == 21.0    # sample SD, denominator n-1
assert round(st.pstdev(wrong_quiz), 2) == 20.47  # population SD, denominator n
show(f"quiz blanks-as-zero fingerprints: mean={st.mean(wrong_quiz):.2f} "
     f"median={st.median(wrong_quiz)} sample SD (n-1)={st.stdev(wrong_quiz):.4f} -> 21.0; "
     f"population SD (n)={st.pstdev(wrong_quiz):.4f} -> 20.47")
# Clinic: invented zero falls inside [0,10), first bin 2 -> 3, total 12.
_, clinic = load("clinic_waits_synthetic.csv", "wait_min")
clinic_bins = [(0,10),(10,20),(20,30),(30,40),(40,50)]
assert [sum(a <= x < b for x in clinic + [0.0]) for a, b in clinic_bins] == [3,4,2,2,1]
show("clinic blanks-as-zero bins=[3, 4, 2, 2, 1] total=12 (first bin inflated)")
# Bus: median fingerprint 39.0 vs correct 41.0.
_, bus = load("bus_journeys_synthetic.csv", "journey_min")
assert st.median(bus) == 41.0 and st.median(bus + [0.0, 0.0]) == 39.0
show("bus median correct=41.0 blanks-as-zero=39.0 (middle pair 38, 40)")
# PM2.5 tail: illustrative cut 35 (not an official standard).
_, pm = load("shatin_pm25_synthetic.csv", "pm25_ug_m3")
assert sum(x >= 35 for x in pm) == 4
assert round(4/12*100, 1) == 33.3 and round(4/14*100, 1) == 28.6
show("pm25 illustrative cut >=35: 4/12=33.3% correct vs 4/14=28.6% diluted")
# Canteen exercise fingerprint median.
_, canteen = load("canteen_queue_synthetic.csv", "queue_min")
assert st.median(canteen + [0.0, 0.0]) == 9.5
show("canteen blanks-as-zero median=9.5 (correct 10.5)")
# Pooled class runs: illustrative arithmetic only, labelled as such on slides.
assert 60 * 3 == 180 and round(18/180, 2) == 0.10
show("pooled illustrative example: 60x3=180 runs, 18/180=0.10 (illustrative only)")

# Rubric marks sum to 10 per run.
assert 2 + 3 + 1 + 2 + 1 + 1 == 10
show("rubric: 2+3+1+2+1+1 = 10 marks per run")
show("ALL CHECKS PASSED")
(HERE / "T1_8_v14_expected_values.txt").write_text(
    "Generated by verify_T1_8_v14.py from the synthetic CSVs in this folder.\n"
    + "\n".join(lines) + "\n")
