"""Assert every number in Topic 2.2 v1.4 (run from topic folder: python3 data/verify_T2_2_v14.py)."""
import csv, statistics as s
from collections import Counter
rows=list(csv.DictReader(open("data/w02_survey_synthetic.csv")))
assert len(rows)==60 and len(rows[0])==6 and len(rows)*6==360
assert len({r["id"] for r in rows})==60
sleep=[float(r["sleep_hours"]) for r in rows if r["sleep_hours"] not in ("","unknown")]
assert sum(r["sleep_hours"]=="" for r in rows)==3 and sum(r["sleep_hours"]=="unknown" for r in rows)==1
comm=[int(r["commute_min"]) for r in rows]; valid=[x for x in comm if x!=-99]
assert len(sleep)==56 and len(valid)==58 and sum(1 for r in rows if r["sleep_hours"] not in ("","unknown") and int(r["commute_min"])!=-99)==54
assert abs(sum(sleep)-386.8)<1e-9 and round(s.mean(sleep),2)==6.91 and s.median(sleep)==7.0
assert round(s.stdev(sleep),2)==0.83 and (min(sleep),max(sleep))==(5.2,9.0)
assert sum(valid)==2636 and round(s.mean(valid),2)==45.45 and s.median(valid)==45.5
assert round(s.stdev(valid),2)==20.18 and (min(valid),max(valid))==(5,91)
assert round(s.mean(comm),2)==40.63 and s.median(comm)==45.0 and round(s.stdev(comm),2)==32.82
assert abs(2*(-99-s.mean(valid))/60 - (s.mean(comm)-s.mean(valid)))<1e-12
assert round(386.8/60,2)==6.45
fac=Counter(r["faculty"] for r in rows); yr=Counter(int(r["year"]) for r in rows)
sat=Counter(int(r["satisfaction_1to5"]) for r in rows)
assert sorted(fac.values(),reverse=True)==[13,13,11,10,7,6] and sum(fac.values())==60
assert [yr[k] for k in (1,2,3,4)]==[29,18,6,7]
assert [sat[k] for k in range(1,6)]==[4,8,15,16,17] and s.median([int(r["satisfaction_1to5"]) for r in rows])==4
assert s.mean([int(r["id"]) for r in rows])==30.5 and round(s.mean([int(r["year"]) for r in rows]),2)==1.85
h=[int(r["systolic_mmhg"]) for r in csv.DictReader(open("data/hospital_bp_synthetic.csv"))]
hv=[x for x in h if x!=999]; assert len(h)==40 and len(hv)==38 and s.mean(hv)==128.0
assert round(s.mean(h),2)==171.55 and abs(2*(999-128.0)/40-43.55)<1e-12
a=[int(r["pm25_ug_m3"]) for r in csv.DictReader(open("data/sha_tin_pm25_synthetic.csv"))]
av=[x for x in a if x!=-999]; assert len(a)==24 and len(av)==20 and s.mean(av)==30.0
assert s.mean(a)==-141.5 and sum(av)/24==25.0 and abs(5.0/30.0*100-16.6667)<1e-3
ex=list(csv.DictReader(open("data/exercise_library_synthetic.csv")))
assert len(ex)==12 and len(ex[0])==5
loan=[int(r["loan_days"]) for r in ex if r["loan_days"] not in ("","NA") and int(r["loan_days"])!=-99]
assert len(loan)==9 and sum(loan)==150 and round(s.mean(loan),2)==16.67 and s.median(loan)==16
assert sum(r["loan_days"]=="" for r in ex)==1 and sum(r["loan_days"]=="NA" for r in ex)==1 and sum(r["loan_days"]=="-99" for r in ex)==1
assert round(s.mean([int(r["loan_days"]) for r in ex if r["loan_days"] not in ("","NA")]),2)==5.10
br=Counter(r["branch"] for r in ex); mt=Counter(r["member_type"] for r in ex)
assert sorted(br.values(),reverse=True)==[5,4,3] and sorted(mt.values(),reverse=True)==[5,4,3]
assert s.mean([int(r["member_id"]) for r in ex])==106.5 and round(s.mean([int(r["satisfaction_1to5"]) for r in ex]),2)==3.83
assert s.mean([14,21,28])==21 and (63-99)/4==-9.0 and (-99-21)/4==-30.0
# --- Figure protocol (v1.4, 2026-12-10 15:51) automated checks ---
# Every statistical figure plots data/fig_*.csv written by code/make_figures.py
# from the shipped CSVs; diagrams (node/arrow TikZ) are exempt and have no axis.
import pathlib, re
tex = "\n".join(l for l in pathlib.Path("content.tex").read_text().splitlines()
                if not l.lstrip().startswith("%"))
assert "coordinates {" not in tex, "hand-typed coordinates in content.tex"
assert r"\fill[" not in tex, "hand-drawn bar rectangle in content.tex"
addplots = re.findall(r"\\addplot.*?;", tex, re.S)
assert addplots and all("table[" in a and "data/fig_" in a for a in addplots), addplots
fig_files = sorted(set(re.findall(r"\{(data/fig_[^}]+\.csv)\}", tex)))
assert all(pathlib.Path(f).exists() for f in fig_files), fig_files
# Legends: none in this deck (direct labels inside the plotting area); if a
# legend is ever added it must not be placed outside / over the data.
assert "addlegendentry" not in tex and "legend style" not in tex
def fig(name):
    return list(csv.DictReader(open(f"data/{name}")))
def trapz(xs, ys):
    return sum((xs[i+1]-xs[i])*(ys[i]+ys[i+1])/2 for i in range(len(xs)-1))
# Density integral = 1 over plotted support (truncated tail allowed: <=1).
# This deck has no density figure; the check applies to any fig_*density*.csv.
density_files = [f for f in fig_files if "density" in f]
for f in density_files:
    d = fig(pathlib.Path(f).name)
    integral = trapz([float(r["x"]) for r in d], [float(r["density"]) for r in d])
    assert 0.90 < integral <= 1.001, (f, integral)
assert density_files == [], "new density figure: extend this check's support note"
# Bar counts: one bar per category; partition bars sum to n.
fac_fig = fig("fig_faculty_counts.csv")
assert len(fac_fig) == 6 and len({r["category"] for r in fac_fig}) == 6
assert [int(r["count"]) for r in fac_fig] == [13, 13, 11, 10, 7, 6]
assert sum(int(r["count"]) for r in fac_fig) == 60
seg_rows = {}
for i in range(1, 6):
    for r in fig(f"fig_partition_seg{i}.csv"):
        seg_rows.setdefault(int(r["row"]), []).append(int(r["count"]))
assert seg_rows[2] == [29, 18, 6, 7, 0]  # trailing 0: no 5th year segment and sum(seg_rows[2]) == 60   # year partition
assert seg_rows[1] == [4, 8, 15, 16, 17] and sum(seg_rows[1]) == 60  # satisfaction
assert fig("fig_partition_total_line.csv")[0]["x"] == "60"
prob = fig("fig_problem_cells.csv")
assert [int(r["count"]) for r in prob] == [3, 1, 2] and sum(int(r["count"]) for r in prob) == 6
assert len({r["row"] for r in prob}) == 3
usable = fig("fig_usable_n.csv")  # nested counts, not a partition
assert [int(r["count"]) for r in usable] == [54, 56, 60]
for name, want in [("fig_hospital_correct.csv", 128.0), ("fig_hospital_kept.csv", 171.55),
                   ("fig_pm25_kept.csv", -141.5), ("fig_pm25_zero.csv", 25.0),
                   ("fig_pm25_correct.csv", 30.0)]:
    d = fig(name); assert len(d) == 1 and float(list(d[0].values())[1]) == want, (name, d)
assert fig("fig_hospital_correct.csv")[0]["label"] == "128.0"
assert fig("fig_hospital_kept.csv")[0]["label"] == "171.55"
# Plotted points match shipped data exactly (order and multiset).
pts = [int(r["commute_min"]) for r in fig("fig_commute_valid.csv")]
assert pts == valid and sorted(pts) == sorted(valid) and len(pts) == 58
assert [int(r["commute_min"]) for r in fig("fig_commute_sentinel.csv")] == [-99, -99]
# Annotated values match outputs/*.txt (survey) and expected-values (hospital/PM2.5).
out_py = pathlib.Path("outputs/import_check_python.txt").read_text()
out_r = pathlib.Path("outputs/import_check_r.txt").read_text()
exp = pathlib.Path("data/T2_2_v14_expected_values.txt").read_text()
for token in ["45.45", "40.63"]:
    assert token in out_py and token in out_r and token in tex
assert float(fig("fig_commute_mean_valid.csv")[0]["x"]) == 45.45
assert float(fig("fig_commute_mean_wrong.csv")[0]["x"]) == 40.63
assert "usable both sleep+commute: 54" in out_py and "usable n by column: [60, 60, 60, 56, 58, 60]" in out_py
assert "sleep blank/unknown: 3 1" in out_py and "commute -99 codes: 2" in out_py
assert "'Arts': 13" in out_py and "'Science': 6" in out_py
for token in ["128.0", "43.55", "-141.5", "25.0", "30.0"]:
    assert token in exp and token in tex, token
assert "171.55" in exp and fig("fig_hospital_kept.csv")[0]["label"] == "171.55"  # plotted label
print(f"Figure protocol: {len(fig_files)} fig CSVs, {len(addplots)} addplot-table, "
      "0 density figures, bar/point/annotation checks pass")
print("Topic 2.2 v1.4: all numbers verified")
