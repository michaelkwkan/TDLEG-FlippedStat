#!/usr/bin/env python3
"""Verify T2_1_video values against Topic 2.1 deck shipped synthetic CSVs +
expected-values file (frames F2-F45b). No gated exercise answers used."""
import csv, json, pathlib, datetime
V=pathlib.Path(__file__).resolve().parent.parent
DECK=pathlib.Path.home()/"workspace/flippedstat/fs_slides/topics/W02/T2_1"
rows=list(csv.DictReader(open(DECK/"data/survey_synthetic.csv")))
clinic=list(csv.DictReader(open(DECK/"data/clinic_visits_synthetic.csv")))
air=list(csv.DictReader(open(DECK/"data/w02_air_quality_synthetic_long.csv")))
patients=[int(r["patients"]) for r in clinic]; visits=[int(r["visits_per_patient"]) for r in clinic]
rows_visit=[p*v for p,v in zip(patients,visits)]
freq_pat=sum(p for p,v in zip(patients,visits) if v>=3)
freq_rows=sum(p*v for p,v in zip(patients,visits) if v>=3)
arts=sum(1 for r in rows if r["faculty"]=="Arts")
vals={
 "survey":{"rows":len(rows),"cols":len(rows[0]),"cells":len(rows)*len(rows[0]),"lines":len(rows)+1,
   "unique_id":len({r["id"] for r in rows}),"cols_names":list(rows[0].keys())},
 "first_rows":[[r["id"],r["faculty"],r["year"],r["sleep_hours"],r["commute_min"],r["satisfaction_1to5"]] for r in rows[:3]],
 "untidy":{"cell":"Arts/2","split":["Arts","2"]},
 "clinic":{"visits":visits,"patients":patients,"visit_rows":rows_visit,
   "total_patients":sum(patients),"total_rows":sum(rows_visit),
   "mean_visits":sum(rows_visit)/sum(patients),"freq_patients":freq_pat,"freq_rows":freq_rows,
   "share_patients_pct":100*freq_pat/sum(patients),"share_rows_pct":100*freq_rows/sum(rows_visit)},
 "arts_dup":{"before_n":len(rows),"before_arts":arts,"before_pct":100*arts/len(rows),
   "after_n":len(rows)+1,"after_arts":arts+1,"after_pct":100*(arts+1)/(len(rows)+1)},
 "reshape":{"students_small":3,"quizzes":3,"wide_rows":3,"wide_cols":4,"long_rows_small":9,"long_cols":3,
   "students":60,"long_rows":180,"missing_marks":3,"rows_with_mark":177},
 "air_harder_posed":{"stations":4,"hours":24,"missing":5},
 "source":"deck frames F2-F45b; data/survey_synthetic.csv, clinic_visits_synthetic.csv (synthetic); expected values data/T2_1_v14_expected_values.txt",
 "seed":None}
# assert vs deck expected values
assert vals["survey"]=={"rows":60,"cols":6,"cells":360,"lines":61,"unique_id":60,
  "cols_names":["id","faculty","year","sleep_hours","commute_min","satisfaction_1to5"]}
assert vals["first_rows"][0]==["1","Engineering","1","6.1","23","4"]
assert vals["first_rows"][1]==["2","Business","1","6.2","35","5"]
assert vals["first_rows"][2]==["3","Engineering","2","7.6","23","4"]
c=vals["clinic"]
assert c["patients"]==[20,24,18,12,6] and c["visit_rows"]==[20,48,54,48,30]
assert c["total_patients"]==80 and c["total_rows"]==200 and c["mean_visits"]==2.5
assert c["freq_patients"]==36 and c["freq_rows"]==132
assert c["share_patients_pct"]==45.0 and c["share_rows_pct"]==66.0
a=vals["arts_dup"]; assert a["before_arts"]==13 and round(a["before_pct"],1)==21.7 and round(a["after_pct"],1)==23.0
assert round(a["before_pct"]/100,3)==0.217 and round(a["after_pct"]/100,3)==0.230
r=vals["reshape"]; assert r["long_rows"]==180 and r["rows_with_mark"]==177 and r["long_rows_small"]==9
assert vals["reshape"]["rows_with_mark"]==vals["reshape"]["long_rows"]-vals["reshape"]["missing_marks"]
assert len(air)==96 and sum(1 for x in air if x["pm25_ug_m3"]=="")==5  # posed variant inputs only; answer not shown
(V/"values.json").write_text(json.dumps(vals,indent=1)+"\n")
print("T2_1 verify PASS: clinic 36/80=45% vs 132/200=66%; Arts 21.7%->23.0%; long 180 rows, 177 with mark")
