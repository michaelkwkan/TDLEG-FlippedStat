#!/usr/bin/env python3
"""Recompute T4_8 values from deck synthetic CSVs; assert vs deck outputs."""
import csv, json, pathlib, statistics as st
V=pathlib.Path(__file__).resolve().parent.parent
DECK=pathlib.Path("/home/hatch/workspace/flippedstat/fs_slides/topics/W04/T4_8")
def rows(name):
    with open(DECK/"data"/name) as f: return list(csv.DictReader(f))
a=rows("exhibit_a_monthly_visits_synthetic.csv")
months=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
visits=[int(r["visits"]) if r["visits"]!="" else None for r in a]
rec=[x for x in visits if x is not None]
assert len(a)==12 and len(rec)==10 and visits[3] is None and visits[8] is None
assert rec==[25,22,27,34,18,18,41,30,18,96] and sum(rec)==329
exhibit_a={
 "months":months,"visits":visits,"rows":12,"recorded":10,"missing":2,
 "missing_months":["Apr","Sep"],"total":sum(rec),
 "mean_recorded":st.mean(rec),"median_recorded":st.median(rec),
 "mean_zero":sum(rec)/12,"median_zero":st.median([x or 0 for x in visits]),
 "shrink_factor":10/12,"shrink_pct":100*(1-10/12),
 "december":96,"december_share_pct":round(100*96/sum(rec),1),
 "december_over_median":round(96/st.median(rec),2),
 "december_over_next":round(96/41,2),
 "mean_excl_december":round(st.mean([x for x in rec if x!=96]),4),
 "n_excl_december":9,"threshold":30,
 "non_dec_range":[18,41],
 "sensitivity_low":round((329+2*18)/12,4),
 "sensitivity_high":round((329+2*41)/12,4),
}
assert exhibit_a["mean_recorded"]==32.9 and exhibit_a["median_recorded"]==26.0
assert round(exhibit_a["mean_zero"],4)==27.4167 and exhibit_a["median_zero"]==23.5
assert exhibit_a["december_share_pct"]==29.2
assert round(exhibit_a["mean_excl_december"],1)==25.9
assert round(exhibit_a["sensitivity_low"],1)==30.4
assert exhibit_a["sensitivity_high"]==34.25  # deck reports 34.3 (half-up)
b=rows("exhibit_b_waits_reconstruction_synthetic.csv")
waits=[float(r["wait_minutes"]) if r["wait_minutes"]!="" else None for r in b]
wrec=[x for x in waits if x is not None]
bins=[sum(1 for x in wrec if lo<=x<lo+5) for lo in range(0,45,5)]
exhibit_b={
 "rows":len(b),"recorded":len(wrec),"missing":len(b)-len(wrec),
 "missing_pct":round(100*(len(b)-len(wrec))/len(b),1),
 "median_recorded":st.median(wrec),
 "above_20_4":sum(x>20.4 for x in wrec),
 "share_above_pct":round(100*sum(x>20.4 for x in wrec)/len(wrec),1),
 "recon_mean":round(st.mean(wrec),2),"recon_max":max(wrec),
 "bins":bins,
 "mean_zero":round(sum(wrec)/len(b),2),
 "median_zero":st.median([x or 0 for x in waits]),
 "share_above_zero_pct":round(100*sum(x>20.4 for x in wrec)/len(b),1),
 "shrink_factor":round(len(wrec)/len(b),4),
}
assert exhibit_b["rows"]==220 and exhibit_b["recorded"]==199 and exhibit_b["missing"]==21
assert exhibit_b["median_recorded"]==10.7 and exhibit_b["above_20_4"]==20
assert exhibit_b["share_above_pct"]==10.1 and exhibit_b["recon_mean"]==12.13
assert exhibit_b["recon_max"]==43.9 and bins==[13,75,61,29,12,5,2,1,1]
assert exhibit_b["mean_zero"]==10.97 and exhibit_b["median_zero"]==10.0
assert exhibit_b["share_above_zero_pct"]==9.1 and exhibit_b["missing_pct"]==9.5
py=(DECK/"outputs/audit_exhibits_python.txt").read_text()
r=(DECK/"outputs/audit_exhibits_r.txt").read_text()
for s in ["Exhibit A rows: 12 missing: 2","mean, pandas default skipna=True: 32.9",
 "recorded median: 26.0","zero-filled mean: 27.4167 median: 23.5",
 "December share %: 29.2","Exhibit B rows: 220 missing: 21",
 "recorded n: 199 median: 10.7","above 20.4: 20 share %: 10.1",
 "recon. mean: 12.13 recon. max: 43.9","zero-filled mean: 10.97 median: 10.0",
 "zero-filled share above 20.4 %: 9.1","numpy mean with NaN kept: nan"]:
    assert s in py,s
assert "32.9" in r and "27.4167" in r
vals={"exhibit_a":exhibit_a,"exhibit_b":exhibit_b,
 "workflow":{"r_default":"mean(a$visits) = NA (na.rm=FALSE)",
             "pandas_default":"a[\"visits\"].mean() = 32.9 (skipna=True)",
             "numpy_default":"np.mean with NaN kept: nan",
             "zero_fill_python":".fillna(0)","zero_fill_r":"ifelse(is.na(...), 0, ...)"},
 "source":"deck 4.8 v1.4 content.tex read in full (75 frames incl. title); synthetic CSVs recomputed; matches outputs/audit_exhibits_{r,python}.txt verbatim values; Exhibit B reconstruction labelled, 21 blanks lab-added; gated exercise/model-memo answers not used; B12 documented-closure variant is EXTENSION, unanswered"}
(V/"values.json").write_text(json.dumps(vals,indent=1)+"\n")
print("T4_8 verify PASS A",exhibit_a,"B",exhibit_b)
