#!/usr/bin/env python3
"""Verify Topic 3.1 video values against deck CSVs (fs31 frames in crosswalk)."""
import csv, json, pathlib
V=pathlib.Path(__file__).resolve().parent.parent
DECK=pathlib.Path.home()/"workspace/flippedstat/fs_slides/topics/W03/T3_1"
def rows(name):
    with open(DECK/"data"/name) as f: return list(csv.DictReader(f))
# Loans reconstructed counts (fs31-loans-table, fs31-4, fs31-21, fs31-23)
cells={(r["application_type"],r["homeownership"]):int(r["count"]) for r in rows("loans_reconstructed_counts.csv")}
rent=cells[("individual","rent")]+cells[("joint","rent")]
indiv=cells[("individual","rent")]+cells[("individual","mortgage")]+cells[("individual","own")]
mort=cells[("individual","mortgage")]+cells[("joint","mortgage")]
own=cells[("individual","own")]+cells[("joint","own")]
N=sum(cells.values()); cell=cells[("individual","rent")]
loans=dict(cells={f"{a}_{b}":c for (a,b),c in cells.items()},cell=cell,rent_total=rent,individual_total=indiv,
 mortgage_total=mort,own_total=own,N=N,p_indiv_given_rent=cell/rent,p_rent_given_indiv=cell/indiv,
 joint_share_all=cell/N,joint_mortgage=cells[("joint","mortgage")]/mort,
 joint_rent=cells[("joint","rent")]/rent,joint_own=cells[("joint","own")]/own,
 joint_counts=dict(rent=cells[("joint","rent")],mortgage=cells[("joint","mortgage")],own=cells[("joint","own")]))
assert (N,rent,indiv,mort,own,cell)==(10000,3858,8505,4789,1353,3496)
assert [round(100*loans[k],1) for k in ("p_indiv_given_rent","p_rent_given_indiv","joint_share_all","joint_mortgage","joint_rent","joint_own")]==[90.6,41.1,35.0,19.8,9.4,13.5]
# Screening synthetic (fs31-24..28)
sc={(r["condition"],r["test_result"]):int(r["count"]) for r in rows("screening_synthetic.csv")}
screening=dict(tp=sc[("condition","positive")],fn=sc[("condition","negative")],fp=sc[("no condition","positive")],tn=sc[("no condition","negative")])
screening.update(N=sum(sc.values()),positive_total=screening["tp"]+screening["fp"],condition_total=screening["tp"]+screening["fn"],no_condition_total=screening["fp"]+screening["tn"],sensitivity=screening["tp"]/(screening["tp"]+screening["fn"]),
 p_condition_given_positive=screening["tp"]/(screening["tp"]+screening["fp"]),prevalence=(screening["tp"]+screening["fn"])/sum(sc.values()))
assert screening["N"]==1000 and screening["sensitivity"]==0.9 and screening["p_condition_given_positive"]==0.5 and screening["prevalence"]==0.1
# District rates synthetic, A/B only - exercise towns excluded (fs31-districts, fs31-34/35)
rd={r["district"]:(int(r["cases"]),int(r["residents"])) for r in rows("rates_synthetic.csv") if r["district"] in ("A","B")}
rates=dict(A=dict(cases=rd["A"][0],residents=rd["A"][1],per1000=rd["A"][0]/rd["A"][1]*1000),
 B=dict(cases=rd["B"][0],residents=rd["B"][1],per1000=rd["B"][0]/rd["B"][1]*1000))
rates["ratio_B_A"]=rates["B"]["per1000"]/rates["A"]["per1000"]
rates["pooled"]=(rd["A"][0]+rd["B"][0])/(rd["A"][1]+rd["B"][1])*1000
rates["simple_average"]=(rates["A"]["per1000"]+rates["B"]["per1000"])/2
rates["cases_total"]=rd["A"][0]+rd["B"][0]; rates["residents_total"]=rd["A"][1]+rd["B"][1]
assert [round(rates["A"]["per1000"],2),round(rates["B"]["per1000"],2),round(rates["ratio_B_A"],2),round(rates["pooled"],2),round(rates["simple_average"],2)]==[2.43,3.75,1.54,2.83,3.09]
# Illustrative change (fs31-36..38)
ch=[r for r in rows("changes_synthetic.csv") if r["group"]=="illustrative rate"][0]
before,after=float(ch["before_pct"]),float(ch["after_pct"])
change=dict(before=before,after=after,pp=after-before,rel_up=(after-before)/before,rel_down=(before-after)/after)
assert (change["pp"],change["rel_up"],change["rel_down"])==(3,0.25,-0.2)
vals=dict(loans=loans,screening=screening,rates=rates,change=change,
 source="deck fs31-4/16/17/23/24-28/31-38; data/loans_reconstructed_counts.csv (IMS2 adapted, CC BY-SA 3.0, aggregate), screening_synthetic.csv, rates_synthetic.csv (A/B), changes_synthetic.csv (illustrative); synthetic/illustrative labels preserved")
(V/"values.json").write_text(json.dumps(vals,indent=1)+"\n")
print("T3_1 verify PASS",round(100*loans["p_indiv_given_rent"],1),round(100*loans["p_rent_given_indiv"],1),screening["p_condition_given_positive"],round(rates["pooled"],2))
