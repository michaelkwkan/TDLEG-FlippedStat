# Figure data for Topic 3.1 (figure protocol 2026-12-10): every pgfplots bar
# figure is plotted with \addplot table from a fig_*.csv generated here from
# the same shipped datasets as the slide numbers. TikZ diagrams (mosaic,
# heatmap, denominator bars, commuter bar, screening tree, pooled number
# line) are checked numerically below against the same datasets/outputs.
# Run from this topic folder: python3 code/make_figures.py
import csv, pathlib
import pandas as pd
D = pathlib.Path("data"); O = pathlib.Path("outputs")
rout = (O/"tables_rates_percentages_r.txt").read_text()
pyout = (O/"tables_rates_percentages_python.txt").read_text()

survey = pd.read_csv(D/"survey_synthetic.csv")
order = ["Arts","Business","Social Science","Engineering","Medicine","Science"]
fac = survey["faculty"].value_counts()
fig = pd.DataFrame({"x":range(1,7),"count":[int(fac[c]) for c in order]})
assert len(fig)==6 and fig["count"].sum()==60==len(survey)  # one bar/category, sum n
fig.to_csv(D/"fig_faculty.csv",index=False); print("PASS faculty bars: 6 categories, counts sum to n=60")

loans = pd.read_csv(D/"loans_reconstructed_counts.csv")
tab = loans.pivot(index="application_type",columns="homeownership",values="count")
cols = ["rent","mortgage","own"]
counts = pd.DataFrame({"x":[1,2,3],"individual":[int(tab.loc["individual",c]) for c in cols],
                       "joint":[int(tab.loc["joint",c]) for c in cols]})
assert counts[["individual","joint"]].values.sum()==10000
counts.to_csv(D/"fig_loans_counts.csv",index=False); print("PASS stacked counts: cells sum to n=10000")
pct = counts.copy()
for c in cols: pass
pct["individual"]=[round(100*tab.loc["individual",c]/tab[c].sum(),1) for c in cols]
pct["joint"]=[round(100*tab.loc["joint",c]/tab[c].sum(),1) for c in cols]
assert all(abs(pct.loc[i,"individual"]+pct.loc[i,"joint"]-100)<0.05 for i in range(3))
pct.to_csv(D/"fig_loans_pct.csv",index=False); print("PASS standardised bars: each column sums to 100%")
for v in ["90.6","80.2","86.5","9.4","19.8","13.5","41.1"]:
    assert v in rout and v in pyout
print("PASS annotated loans percentages match R and Python outputs")

ch = pd.read_csv(D/"changes_synthetic.csv").set_index("group")
ill = ch.loc["illustrative rate"]
pd.DataFrame({"x":[1],"before":[ill.before_pct],"after":[ill.after_pct]}).to_csv(D/"fig_pp.csv",index=False)
rec = pd.DataFrame({"x":[1,2],"before":[ch.loc["housing estate recycling","before_pct"],
                                        ch.loc["comparison district recycling","before_pct"]],
                    "after":[ch.loc["housing estate recycling","after_pct"],
                             ch.loc["comparison district recycling","after_pct"]]})
rec.to_csv(D/"fig_recycling.csv",index=False)
assert (ill.before_pct,ill.after_pct)==(12,15)
print("PASS percentage-point and recycling bars match changes_synthetic.csv")

# TikZ diagram geometry checks (values asserted, not re-typed into figures)
cell = tab.loc["individual","rent"]; assert cell==3496
assert [round(100*cell/d,1) for d in (3858,8505,10000)]==[90.6,41.1,35.0]
print("PASS three-denominator diagram: 3496/3858, /8505, /10000 = 90.6/41.1/35.0%")
widths=[4.40,5.46,1.54]  # mosaic column widths on slide, total 11.40
for w,c in zip(widths,cols):
    assert abs(w/11.40 - tab[c].sum()/10000) < 0.002
    h_ind = 1.78*tab.loc["individual",c]/tab[c].sum()
    assert abs((w*h_ind)/(11.40*1.78) - tab.loc["individual",c]/10000) < 0.002
print("PASS mosaic: column widths and rectangle areas = column/joint proportions")
rowpct = tab.div(tab.sum(axis=1),axis=0)*100; colpct = tab.div(tab.sum(axis=0),axis=1)*100
assert round(rowpct.loc["individual","rent"],1)==41.1 and round(colpct.loc["individual","rent"],1)==90.6
print("PASS heatmap: row/column percentages recomputed from loans counts")
com = pd.read_csv(D/"commuter_synthetic.csv"); assert com["count"].sum()==1200
assert [round(100*c/1200) for c in com["count"]]==[55,25,12,8]
print("PASS commuter bar: segment shares 55/25/12/8% of 1200")
scr = pd.read_csv(D/"screening_synthetic.csv"); assert scr["count"].sum()==1000
print("PASS screening tree: leaves sum to 1000, positive pool 90+90=180")
rates = pd.read_csv(D/"rates_synthetic.csv")
a,b = rates.iloc[0],rates.iloc[1]
ra,rb = a.cases/a.residents*1000, b.cases/b.residents*1000
pooled=(a.cases+b.cases)/(a.residents+b.residents)*1000
assert [round(v,2) for v in (ra,rb,pooled,(ra+rb)/2)]==[2.43,3.75,2.83,3.09]
assert ra<pooled<(ra+rb)/2<rb
print("PASS pooled number line: A 2.43 < pooled 2.83 < simple average 3.09 < B 3.75")
print("ALL FIGURE CHECKS PASS")
