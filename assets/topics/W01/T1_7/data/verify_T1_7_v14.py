"""Assert every number on Topic 1.7 slides (v1.4). Run from topic folder."""
import csv, math, random, statistics as st, pathlib
D=pathlib.Path(__file__).parent
def col(f,c):
    with open(D/f) as fh: return [r[c] for r in csv.DictReader(fh)]
def nums(f,c): return [float(x) for x in col(f,c) if x.strip()!='']
def close(a,b,t=5e-3): assert abs(a-b)<t,(a,b)
out=[]
q=nums('w01_quiz_synthetic.csv','quiz_score'); assert len(col('w01_quiz_synthetic.csv','quiz_score'))==20 and len(q)==18
close(sum(q),1083); close(st.mean(q),60.17,0.01); close(st.median(q),61.0); close(st.stdev(q),10.46,0.01)
close(sum(q)/20,54.15)  # blanks-as-zero error
out+= [f"quiz n=18/20 sum=1083 mean={st.mean(q):.4f} median=61 sd={st.stdev(q):.4f} blank-as-zero=54.15"]
h=nums('hand_check_scores.csv','score'); close(st.mean(h),58.8); close(st.median(h),60); close(st.stdev(h),8.32,0.01)
close(sum((x-58.8)**2 for x in h),276.8); out.append("hand 58.8/60/8.32 ss=276.8")
# run-order trap + exercise (separate data)
close(st.mean([50,60,70]),60); close(st.mean([50,60,70,100]),70)
close(st.mean([40,55,70]),55); close(st.mean([40,55,70,95]),65)
b=nums('blank_rule_example.csv','value'); close(st.mean(b),65.0); close(st.median(b),65.0); close(st.stdev(b),7.07,0.01)
close(st.mean([45,75]),60.0)  # exercise 2 separate data
out.append("blank-rule 65.0/65.0/7.07 n=2; exercise2 60.0 n=2")
inc=nums('survey_income_synthetic.csv','monthly_income_hkd'); assert len(inc)==7
close(sum(inc),225000); close(st.mean(inc),32142.86,0.01); close(st.median(inc),30000); close(sum(inc)/8,28125)
pm=nums('shatin_pm25_synthetic.csv','pm25_ug_m3'); assert len(pm)==8
close(sum(pm),232); close(st.mean(pm),29.0); close(st.median(pm),29.5); close(sum(pm)/10,23.2); close(29.0-23.2,5.8)
out.append("survey 32142.86/30000 zero-error 28125; pm25 29.0/29.5 zero-error 23.2 diff 5.8")
for seed,exp in [(42,[0.6394,0.0250,0.2750,0.2232,0.7365]),(7,[0.3238,0.1508,0.6509,0.0724,0.5359])]:
    r=random.Random(seed); got=[round(r.random(),4) for _ in range(5)]; assert got==exp,(seed,got)
assign=col('clinic_randomisation_synthetic.csv','assignment')
assert ''.join(assign)=='BAABAABBABBA' and assign.count('A')==6
r=random.Random(20261210); assert round(r.random(),4)==0.8321
out.append("seeds 42/7 draws match; randomisation BAABAABBABBA 6A/6B first draw 0.8321")
# simple randomisation, n=12, p=1/2: P(split at least as unbalanced as 9:3)
p_imbalance=2*sum(math.comb(12,k) for k in range(0,4))/2**12
close(p_imbalance,0.146,0.001)
out.append(f"simple randomisation n=12 P(at least 9:3 imbalance)={p_imbalance:.4f} (14.6%)")
# None vs NaN in plain Python; pandas converts None to NaN then skips it
assert math.isnan(60+float('nan'))
try:
    60+None; raise AssertionError("None arithmetic should raise TypeError")
except TypeError:
    pass
import pandas as pd
s=pd.Series([60,70,None]); close(s.mean(),65.0); assert s.count()==2
out.append("plain Python float('nan') propagates, None raises TypeError; pandas converts None to NaN, mean 65.0 n=2")
# verbatim outputs contain the asserted numbers
for f in ['../outputs/run_code_summary_r.txt','../outputs/run_code_summary_python.txt']:
    t=(D/f).read_text(); assert '20' in t and '60.1666' in t and '10.46141' in t, f
out.append("outputs contain 20 rows, mean 60.1666..., sd 10.46141...")
print("\n".join(out)); print("ALL CHECKS PASSED")
