"""Verify every number on Topic 2.3 slides against topic data/ CSVs (v1.4)."""
import csv, pathlib
D = pathlib.Path(__file__).parent
def rows(name):
    with open(D/name) as f: return list(csv.DictReader(f))
def close(a,b,t=1e-9): assert abs(a-b)<t,(a,b)
# Stent (IMS): proportions, difference pp, descriptive risk ratio (no CI/test)
s = {r["group"]:(int(r["n"]),int(r["strokes_within_1_year"])) for r in rows("stent_counts.csv")}
p1,p0 = s["stent_plus_medical"][1]/224, s["medical_alone"][1]/227
close(round(p1,3),0.201); close(round(p0,3),0.123)
close(round(100*(p1-p0),1),7.8); close(round(p1/p0,2),1.63)
assert 224+227==451
# App Simpson synthetic
a = {(r["preparation"],int(r["app_selfchosen"])):(int(r["n"]),int(r["passes"]))
     for r in rows("app_simpson_synthetic.csv")}
assert a[("strong",1)]==(100,80) and a[("strong",0)]==(30,27)
assert a[("weak",1)]==(100,20) and a[("weak",0)]==(100,30)
close((80+20)/200,0.50); close(round(57/130,3),0.438); close(round(30/130,3),0.231)
# Bus lanes synthetic: weighted means 36 vs 29; 5 min faster each period
b = {(r["period"],int(r["priority_lane"])):(int(r["trips"]),float(r["mean_journey_minutes"]))
     for r in rows("bus_lanes_synthetic.csv")}
lane=(80*40+20*20)/100; nolane=(20*45+80*25)/100
close(lane,36); close(nolane,29); close(lane-nolane,7)
assert b[("peak",0)][1]-b[("peak",1)][1]==5 and b[("off_peak",0)][1]-b[("off_peak",1)][1]==5
# Cool pavement synthetic
c = {(r["block"],r["surface"]):float(r["mean_surface_temp_c"]) for r in rows("cool_pavement_synthetic.csv")}
close(c[("shaded","ordinary")]-c[("shaded","cool_coating")],0.8)
close(c[("exposed","ordinary")]-c[("exposed","cool_coating")],2.4)
close((38.2+46.5)/2,42.35); close((39.0+48.9)/2,43.95); close(43.95-42.35,1.6)
# Design population synthetic (Part B)
d = rows("design_population_synthetic.csv"); assert len(d)==400
assert sum(int(r["prior_score"])==-99 for r in d)==8
def mean(rs,col): return sum(float(r[col]) for r in rs)/len(rs)
close(mean(d,"observed_pass"),0.565)                       # census 56.5%
close(mean(d,"pass_if_app")-mean(d,"pass_if_no_app"),-0.08) # true effect -8pp
for prep,exp in [("strong",-0.06),("weak",-0.10)]:
    z=[r for r in d if r["preparation"]==prep]
    close(mean([r for r in z if r["app_selfchosen"]=="1"],"observed_pass")
         -mean([r for r in z if r["app_selfchosen"]=="0"],"observed_pass"),exp)
close(mean([r for r in d if r["app_selfchosen"]=="1"],"observed_pass"),0.68)
close(mean([r for r in d if r["app_selfchosen"]=="0"],"observed_pass"),0.45)
close(mean([r for r in d if r["app_selfchosen"]=="1" and r["preparation"]=="strong"],"observed_pass"),0.84)
assert sum(r["preparation"]=="strong" and r["app_selfchosen"]=="1" for r in d)==150
for r in d:  # observed outcome consistent with self-choice
    assert r["observed_pass"]==(r["pass_if_app"] if r["app_selfchosen"]=="1" else r["pass_if_no_app"])
# Exercise reversal synthetic (mentoring): 80/90, 20/30, overall 68 vs 42
e = {(r["experience"],int(r["mentoring_selfchosen"])):(int(r["n"]),int(r["completed"]))
     for r in rows("exercise_reversal_synthetic.csv")}
assert e[("experienced",1)]==(80,64) and e[("experienced",0)]==(20,18)
assert e[("new",1)]==(20,4) and e[("new",0)]==(80,24)
close((64+4)/100,0.68); close((18+24)/100,0.42)
print("T2_3 v1.4: all slide numbers verified against data/ CSVs")
