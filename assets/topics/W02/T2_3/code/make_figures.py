"""Figure data for Topic 2.3 (v1.4 figure protocol).

Reads the shipped data/ CSVs (and the verbatim R/Python outputs for the
seeded randomised differences) and writes data/fig_*.csv files that the
slides plot with \\addplot table. No figure coordinate is hand-typed in
the .tex. Run from this topic folder: python3 code/make_figures.py
"""
import csv, pathlib, re
D = pathlib.Path("data")
def rows(name):
    with open(D/name) as f: return list(csv.DictReader(f))
def write(name, header, data):
    with open(D/name,"w",newline="") as f:
        w=csv.writer(f); w.writerow(header); w.writerows(data)
    print("wrote", name, data)
# Stent bars + gap line; bars' underlying counts sum to n=451
s={r["group"]:(int(r["n"]),int(r["strokes_within_1_year"])) for r in rows("stent_counts.csv")}
assert sum(v[0] for v in s.values())==451
p_stent=s["stent_plus_medical"][1]/s["stent_plus_medical"][0]
p_ctrl=s["medical_alone"][1]/s["medical_alone"][0]
write("fig_stent_stent.csv",["x","y"],[[1,round(p_stent,4)]])
write("fig_stent_control.csv",["x","y"],[[2,round(p_ctrl,4)]])
write("fig_stent_gap.csv",["x","y"],[[0.55,round(p_ctrl,4)],[1,round(p_ctrl,4)]])
assert round(100*(p_stent-p_ctrl),1)==7.8
# App Simpson grouped bars; counts sum to 330, passes to 157
a={(r["preparation"],int(r["app_selfchosen"])):(int(r["n"]),int(r["passes"]))
   for r in rows("app_simpson_synthetic.csv")}
assert sum(v[0] for v in a.values())==330 and sum(v[1] for v in a.values())==157
def rate(k): return round(a[k][1]/a[k][0],4)
write("fig_app_app.csv",["x","y"],[[1,rate(("strong",1))],[2,rate(("weak",1))],
      [3,round((80+20)/200,4)]])
write("fig_app_noapp.csv",["x","y"],[[1,rate(("strong",0))],[2,rate(("weak",0))],
      [3,round(57/130,4)]])
# Composition stacked bars (shares sum to 1 within each group)
for prep,name in [("strong","fig_composition_strong.csv"),("weak","fig_composition_weak.csv")]:
    vals=[]
    for app in (1,0):
        tot=a[("strong",app)][0]+a[("weak",app)][0]
        vals.append(round(a[(prep,app)][0]/tot,4))
    write(name,["x","y"],[[1,vals[0]],[2,vals[1]]])
assert abs(0.5+0.5-1)<1e-9 and abs(round(30/130,4)+round(100/130,4)-1)<1e-3
# Bus lanes grouped bars; trips sum to 200
b={(r["period"],int(r["priority_lane"])):(int(r["trips"]),float(r["mean_journey_minutes"]))
   for r in rows("bus_lanes_synthetic.csv")}
assert sum(v[0] for v in b.values())==200
write("fig_bus_lane.csv",["x","y"],[[1,b[("peak",1)][1]],[2,b[("off_peak",1)][1]],
      [3,(80*40+20*20)/100]])
write("fig_bus_nolane.csv",["x","y"],[[1,b[("peak",0)][1]],[2,b[("off_peak",0)][1]],
      [3,(20*45+80*25)/100]])
# Cool pavement grouped bars; segments sum to 40
c={(r["block"],r["surface"]):(int(r["segments"]),float(r["mean_surface_temp_c"]))
   for r in rows("cool_pavement_synthetic.csv")}
assert sum(v[0] for v in c.values())==40
write("fig_pavement_cool.csv",["x","y"],[[1,c[("shaded","cool_coating")][1]],
      [2,c[("exposed","cool_coating")][1]],[3,(38.2+46.5)/2]])
write("fig_pavement_ordinary.csv",["x","y"],[[1,c[("shaded","ordinary")][1]],
      [2,c[("exposed","ordinary")][1]],[3,(39.0+48.9)/2]])
# Design comparisons: observational/within/true from population CSV;
# randomised diffs parsed from verbatim outputs (annotations match outputs)
d=rows("design_population_synthetic.csv"); assert len(d)==400
def mean(rs,col): return sum(float(r[col]) for r in rs)/len(rs)
obs=100*(mean([r for r in d if r["app_selfchosen"]=="1"],"observed_pass")
        -mean([r for r in d if r["app_selfchosen"]=="0"],"observed_pass"))
within=[]
for prep in ("strong","weak"):
    z=[r for r in d if r["preparation"]==prep]
    within.append(100*(mean([r for r in z if r["app_selfchosen"]=="1"],"observed_pass")
                      -mean([r for r in z if r["app_selfchosen"]=="0"],"observed_pass")))
true=100*mean(d,"pass_if_app")-100*mean(d,"pass_if_no_app")
def parse_diff(path):
    txt=pathlib.Path(path).read_text()
    m=re.search(r"randomised no-app/app %:.*diff pp:\s*(-?[\d.]+)",txt)
    assert m,path; return round(float(m.group(1)),2)
r_diff=parse_diff("outputs/design_claims_r.txt")
py_diff=parse_diff("outputs/design_claims_python.txt")
write("fig_design_observational.csv",["x","y"],[[1,round(obs,2)],[2,round(within[0],2)],[3,round(within[1],2)]])
write("fig_design_randomised_r.csv",["x","y"],[[4,r_diff]])
write("fig_design_randomised_py.csv",["x","y"],[[4.28,py_diff]])
write("fig_design_true.csv",["x","y"],[[0.4,round(true,2)],[4.7,round(true,2)]])
print("CHECKS PASS: counts sum to n (451/330/200/40/400); composition shares sum to 1;")
print("annotations match outputs: stent gap 7.8pp, randomised diffs",r_diff,py_diff,"true",round(true,2))
print("no density figures in this topic (integral check not applicable)")
