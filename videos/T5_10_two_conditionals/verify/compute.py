#!/usr/bin/env python3
"""Verify T5_10 rebuild against Topic 5.10 deck frames F1-F2,F5-F17,F24-F25,F28-F31,F62-F63.
Deck AI summary is illustrative/invented synthetic (F2); casebook link A18 per DECISIONS.
All counts synthetic. Sequential-twist answer (F18) deliberately NOT computed."""
import json, pathlib
V=pathlib.Path(__file__).resolve().parent.parent
se,sp=0.95,0.90
def pop(prev,N=10000):
    d=round(prev*N); nd=N-d; tp=round(se*d); fn=d-tp; fp=round((1-sp)*nd); tn=nd-fp
    prior=prev/(1-prev); post=(se/(1-sp))*prior
    return dict(prevalence=prev,N=N,d=d,nd=nd,tp=tp,fn=fn,fp=fp,tn=tn,pos=tp+fp,neg=fn+tn,
                ppv=tp/(tp+fp),npv=tn/(tn+fn),accuracy=(tp+tn)/N,
                false_per_true=fp/tp,prior_odds=prior,posterior_odds=post,
                ppv_from_odds=post/(1+post))
A,B=pop(0.01),pop(0.20)
assert (A["tp"],A["fn"],A["fp"],A["tn"],A["pos"],A["neg"])==(95,5,990,8910,1085,8915)
assert (B["tp"],B["fn"],B["fp"],B["tn"],B["pos"],B["neg"])==(1900,100,800,7200,2700,7300)
assert abs(A["ppv"]-0.0876)<5e-5 and abs(B["ppv"]-0.7037)<5e-5
assert abs(A["npv"]-0.9994)<5e-5 and abs(B["npv"]-0.9863)<5e-5
assert abs(A["accuracy"]-0.9005)<1e-12 and abs(B["accuracy"]-0.9100)<1e-12
assert abs(A["false_per_true"]-10.42)<0.01 and abs(B["false_per_true"]-0.42)<0.01
for P in (A,B): assert abs(P["ppv"]-P["ppv_from_odds"])<1e-12
vals={"sensitivity":se,"specificity":sp,"false_positive_rate":1-sp,"lr_plus":se/(1-sp),"A":A,"B":B,
      "source":"deck F2 illustrative invented synthetic AI claim; F5-F17 counts/odds; casebook link A18 (DECISIONS.md)"}
assert abs(vals["lr_plus"]-9.5)<1e-9
(V/"values.json").write_text(json.dumps(vals,indent=1)+"\n")
print("T5_10 verify PASS: PPV A",round(A["ppv"],4),"B",round(B["ppv"],4),"LR+",vals["lr_plus"],
      "acc",A["accuracy"],B["accuracy"])
