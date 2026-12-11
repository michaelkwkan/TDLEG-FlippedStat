#!/usr/bin/env python3
"""Generate E1.11 synthetic CSVs/figure CSVs and assert every slide number."""
import csv, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent
def close(a,b,tol=1e-9): assert abs(a-b)<tol,(a,b)
def write(name, header, rows):
    with open(HERE/name,'w',newline='') as f:
        w=csv.writer(f); w.writerow(header); w.writerows(rows)
    with open(HERE/name,newline='') as f:  # read back asserted
        back=list(csv.reader(f)); assert len(back)==len(rows)+1 and back[0]==header
# Main worked example (preserved verified numbers)
year=[1,2,3,4]; W=[.30,.30,.20,.20]; inv=[480,480,320,320]
n=[180,240,160,220]; y=[.60,.55,.50,.45]
write('survey_by_year_synthetic.csv',
 ['year','pop_share','invited','respondents','support_respondents'],
 [[year[i],f"{W[i]:.2f}",inv[i],n[i],f"{y[i]:.2f}"] for i in range(4)])
rates=[n[i]/inv[i] for i in range(4)]; w=[W[i]/(n[i]/sum(n)) for i in range(4)]
unw=sum(n[i]*y[i] for i in range(4))/sum(n); wtd=sum(W[i]*y[i] for i in range(4))
deff=sum(n[i]*w[i]**2 for i in range(4))/sum(n); neff=sum(n)/deff
margin=1.96*math.sqrt(wtd*(1-wtd)/neff)
sens={d:sum(W[i]*(y[i]-d*(1-rates[i])) for i in range(4)) for d in (.05,.10,.15)}
wt=[min(x,1.20) for x in w]
trim=sum(n[i]*wt[i]*y[i] for i in range(4))/sum(n[i]*wt[i] for i in range(4))
deff_trim=(sum(n[i]*wt[i]**2 for i in range(4))/sum(n))/(sum(n[i]*wt[i] for i in range(4))/sum(n))**2
close(sum(W),1); assert sum(inv)==1600 and sum(n)==800
for a,b in zip(rates,[.375,.5,.5,220/320]): close(a,b)
for a,b in zip(w,[4/3,1,1,8/11]): close(a,b)
close(unw,.52375); close(wtd,.535); close(deff,1.0454545454545454)
close(neff,765.2173913043479); close(margin*100,3.53400388755767,1e-9)
close(sens[.05],.510); close(sens[.10],.485); close(sens[.15],.460)
close(trim,.5329896907216495); close(deff_trim,1.0303481193055004)
close(sum(n[i]*w[i] for i in range(4))/sum(n),1.0)
# Bias identity headline example + bounds + MNAR + exercises
close(.4*.55+.6*.40,.46); close(.6*(.55-.40),.09)
close(.4*.55,.22); close(.22+.6,.82)
close(.4*.60+.6*.45,.51); close(.60-.51,.09)
close(.25*.70+.75*.50,.55); close(.75*.20,.15)
close(.25*.70,.175); close(.175+.75,.925)
mw=(.5+1+1+2)/4; mw2=(.25+1+1+4)/4; close(mw,1.125); close(mw2,1.5625)
close(mw2/mw**2,1.2345679012345678)
# Extreme weight example
close((64+99)/100/((8+99)/100)**2,1.4237,1e-4); close(100/1.4237,70.24,.01)
# Transfer dataset (original synthetic, separate from worked example)
fac=['Arts','Science','Business']; W2=[.50,.30,.20]; inv2=[600,360,240]
n2=[240,180,150]; y2=[.62,.54,.48]
write('transfer_library_survey_synthetic.csv',
 ['faculty','pop_share','invited','respondents','support_respondents'],
 [[fac[i],f"{W2[i]:.2f}",inv2[i],n2[i],f"{y2[i]:.2f}"] for i in range(3)])
w2=[W2[i]/(n2[i]/sum(n2)) for i in range(3)]
unw2=sum(n2[i]*y2[i] for i in range(3))/sum(n2); wtd2=sum(W2[i]*y2[i] for i in range(3))
deff2=sum(n2[i]*w2[i]**2 for i in range(3))/sum(n2); neff2=sum(n2)/deff2
margin2=1.96*math.sqrt(wtd2*(1-wtd2)/neff2)
sens2=sum(W2[i]*(y2[i]-.10*(1-n2[i]/inv2[i])) for i in range(3))
for a,b in zip(w2,[1.1875,.95,.76]): close(a,b)
close(unw2,.5578947368421052); close(wtd2,.568); close(deff2,1.03075)
close(neff2,552.9953917050691); close(margin2*100,4.128681264713952,1e-9)
close(sens2,.5155)
# Figure CSVs (plotted via \addplot table; checks asserted here)
write('fig_headline.csv',['x','respondents_pct','population_pct'],
 [[1,55,'nan'],[2,'nan',46]])
assert 55-46==9
write('fig_bias_curve.csv',['response_rate_pct','bias_pp'],
 [[r,round((1-r/100)*15,4)] for r in range(0,101,10)])
for r in range(0,101,10): close((1-r/100)*15,[15,13.5,12,10.5,9,7.5,6,4.5,3,1.5,0][r//10])
write('fig_weights.csv',['year','weight'],[[year[i],f"{w[i]:.6f}"] for i in range(4)])
write('fig_sensitivity.csv',['scenario','support_pct'],
 [[1,53.5],[2,51.0],[3,48.5],[4,46.0]])
assert [53.5,51.0,48.5,46.0]==sorted([53.5,51.0,48.5,46.0],reverse=True)
lines=[
 f"rates={rates} weights={w}", f"unweighted_pct={unw*100:.4f} weighted_pct={wtd*100:.4f}",
 f"DEFF_w={deff:.6f} n_eff={neff:.4f} margin_pp={margin*100:.4f}",
 f"sensitivity_pct minus5={sens[.05]*100:.2f} minus10={sens[.10]*100:.2f} minus15={sens[.15]*100:.2f}",
 f"trim_cap1.20_pct={trim*100:.4f} DEFF_trim={deff_trim:.6f}",
 f"headline true=46 bias=9 bounds=22..82 MNAR true=51 returned=60",
 f"exercise true=55 bias=15 bounds=17.5..92.5 DEFF={mw2/mw**2:.4f} extreme_DEFF=1.4237",
 f"transfer weights={w2} unw_pct={unw2*100:.4f} wtd_pct={wtd2*100:.4f} DEFF={deff2:.5f} n_eff={neff2:.2f} margin_pp={margin2*100:.4f} sens10_pct={sens2*100:.2f}",
 "figure checks: headline bars 55/46 diff 9; bias curve (1-r)*15 at r=40 gives 9; weights sum respondent-mean 1; sensitivity 53.5/51.0/48.5/46.0 monotone",
 "ALL CHECKS PASS"]
(HERE/'E1_11_v14_expected_values.txt').write_text("\n".join(lines)+"\n")
print("\n".join(lines))
