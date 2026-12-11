"""Assert every number quoted on the E2.3 slides; write expected values.
Run from the topic folder: python3 data/verify_E2_3_v14.py"""
import math
from scipy import stats
from scipy.stats.contingency import odds_ratio as _or
z = 1.959964
lines = []
def rec(name, value, expected, tol=0.005):
    ok = abs(value-expected) <= tol
    lines.append(f"{name} = {value:.6g} (expected {expected}) {'OK' if ok else 'MISMATCH'}")
    assert ok, (name, value, expected)
def measures(a,b,c,d):
    p1,p0 = a/(a+b), c/(c+d); rd, rr, orr = p1-p0, p1/p0, a*d/(b*c)
    se_rd = math.sqrt(p1*(1-p1)/(a+b)+p0*(1-p0)/(c+d))
    pp = (a+c)/(a+b+c+d)
    se_pool = math.sqrt(pp*(1-pp)*(1/(a+b)+1/(c+d)))
    se_lrr = math.sqrt(1/a-1/(a+b)+1/c-1/(c+d))
    se_lor = math.sqrt(1/a+1/b+1/c+1/d)
    def wilson(p,n):
        den=1+z*z/n; cen=(p+z*z/(2*n))/den
        half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
        return cen-half, cen+half
    l1,u1 = wilson(p1,a+b); l0,u0 = wilson(p0,c+d)
    return dict(p1=p1,p0=p0,rd=rd,rr=rr,orr=orr,
        rd_wald=(rd-z*se_rd, rd+z*se_rd),
        rd_newc=(rd-math.sqrt((p1-l1)**2+(u0-p0)**2),
                 rd+math.sqrt((u1-p1)**2+(p0-l0)**2)),
        pooled_z=rd/se_pool, pooled_p=2*stats.norm.sf(abs(rd/se_pool)),
        chi2=stats.chi2_contingency([[a,b],[c,d]],correction=False),
        chi2_y=stats.chi2_contingency([[a,b],[c,d]],correction=True),
        fisher_p=stats.fisher_exact([[a,b],[c,d]]).pvalue,
        rr_ci=(math.exp(math.log(rr)-z*se_lrr), math.exp(math.log(rr)+z*se_lrr)),
        or_ci=(math.exp(math.log(orr)-z*se_lor), math.exp(math.log(orr)+z*se_lor)),
        nnt=1/abs(rd))
r = measures(30,170,50,150)   # reminder trial (synthetic)
rec("reminder p1",r["p1"],0.15); rec("reminder p0",r["p0"],0.25)
rec("reminder RD",r["rd"],-0.10); rec("reminder RR",r["rr"],0.60)
rec("reminder OR",r["orr"],0.529); rec("reminder 1/OR",1/r["orr"],1.89)
rec("reminder odds1",30/170,0.176); rec("reminder odds0",50/150,0.333)
rec("reminder NNT",r["nnt"],10); rec("transport RD p0=0.05",0.05*(0.6-1),-0.02)
rec("transport NNT p0=0.05",1/0.02,50)
rec("RD Wald CI lo",r["rd_wald"][0],-0.178); rec("RD Wald CI hi",r["rd_wald"][1],-0.022)
rec("RD Newcombe CI lo",r["rd_newc"][0],-0.177); rec("RD Newcombe CI hi",r["rd_newc"][1],-0.022)
rec("pooled z",r["pooled_z"],-2.50); rec("pooled p",r["pooled_p"],0.0124)
rec("chi2 no Yates",r["chi2"].statistic,6.25); rec("chi2 Yates",r["chi2_y"].statistic,5.64)
rec("chi2 Yates p",r["chi2_y"].pvalue,0.0175); rec("Fisher p",r["fisher_p"],0.0172)
rec("RR Wald log CI lo",r["rr_ci"][0],0.399); rec("RR Wald log CI hi",r["rr_ci"][1],0.902)
rec("OR Wald log CI lo",r["or_ci"][0],0.320); rec("OR Wald log CI hi",r["or_ci"][1],0.876)
rec("NNT CI lo (invert RD Wald)",1/abs(r["rd_wald"][0]),5.6,0.05)
rec("NNT CI hi (invert RD Wald)",1/abs(r["rd_wald"][1]),45.0,0.1)
s = measures(45,179,28,199)   # stent counts quoted from IMS Ch.1
rec("stent p1",s["p1"],0.201); rec("stent p0",s["p0"],0.123)
rec("stent RD",s["rd"],0.0775); rec("stent RR",s["rr"],1.63)
rec("stent OR",s["orr"],1.79); rec("stent NNH",s["nnt"],12.9,0.05)
rec("stent RD Wald CI lo",s["rd_wald"][0],0.0098); rec("stent RD Wald CI hi",s["rd_wald"][1],0.145)
rec("stent RR Wald log CI lo",s["rr_ci"][0],1.06,0.01); rec("stent RR Wald log CI hi",s["rr_ci"][1],2.51,0.01)
rec("stent OR Wald log CI lo",s["or_ci"][0],1.07,0.01); rec("stent OR Wald log CI hi",s["or_ci"][1],2.98,0.01)
rec("stent Fisher p",s["fisher_p"],0.0296)
for p0,lab in [(0.01,2.02),(0.05,2.11),(0.10,2.25),(0.25,3.00),(0.40,6.00)]:
    rec(f"OR at RR=2 p0={p0}",2*(1-p0)/(1-2*p0),lab,0.005)
rec("rare OR 2/1000 vs 4/1000",(2*996)/(998*4),0.499)
rec("common OR 40/100 vs 60/100",(40*40)/(60*60),0.444)
f = measures(18,282,30,270)   # flu-shot exercise (synthetic)
rec("flu RD",f["rd"],-0.04); rec("flu RR",f["rr"],0.60)
rec("flu OR",f["orr"],0.57,0.005); rec("flu NNT",f["nnt"],25)
rec("flu Fisher p",f["fisher_p"],0.097)
g = measures(80,20,50,50)     # gardening exercise (synthetic)
rec("garden RR",g["rr"],1.6); rec("garden OR",g["orr"],4.0)
rec("garden correction factor",0.5/0.2,2.5)
t = measures(12,138,24,126)   # workshop transfer (synthetic)
rec("transfer p1",t["p1"],0.08); rec("transfer p0",t["p0"],0.16)
rec("transfer RD",t["rd"],-0.08); rec("transfer RR",t["rr"],0.50)
rec("transfer OR",t["orr"],0.457); rec("transfer NNT",t["nnt"],12.5)
rec("transfer RD Wald CI lo",t["rd_wald"][0],-0.153); rec("transfer RD Wald CI hi",t["rd_wald"][1],-0.007)
rec("transfer RR Wald log CI lo",t["rr_ci"][0],0.260); rec("transfer RR Wald log CI hi",t["rr_ci"][1],0.963)
rec("transfer OR Wald log CI lo",t["or_ci"][0],0.219); rec("transfer OR Wald log CI hi",t["or_ci"][1],0.951)
rec("transfer chi2 no Yates p",t["chi2"].pvalue,0.0330)
rec("transfer chi2 Yates p",t["chi2_y"].pvalue,0.0507)
rec("transfer Fisher p",t["fisher_p"],0.0495)
_e=_or([[30,170],[50,150]]); _ci=_e.confidence_interval()
rec("OR exact conditional estimate",_e.statistic,0.530)
rec("OR exact conditional CI lo",_ci.low,0.308); rec("OR exact conditional CI hi",_ci.high,0.900)
_e=_or([[45,179],[28,199]]); _ci=_e.confidence_interval()
rec("stent OR exact conditional CI lo",_ci.low,1.04,0.01); rec("stent OR exact conditional CI hi",_ci.high,3.11,0.01)
with open("data/expected_values.txt","w") as fh:
    fh.write("\n".join(lines)+f"\n{len(lines)} values asserted.\n")
print("\n".join(lines)); print(len(lines),"values asserted.")
