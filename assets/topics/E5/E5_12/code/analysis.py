# E5.12 synthetic teaching data analysis. AI-generated code, checked by running.
# Python 3.12.3, standard library only. Seed 2869 used in data generation.
import csv, statistics
rows=list(csv.DictReader(open("data/synthetic.csv")))
y=[float(r["y"]) for r in rows]
print("n =",len(y),"missing =",sum(1 for r in rows if r["y"]==""))
print("mean = %.3f  sd (ddof=1) = %.3f" % (statistics.mean(y), statistics.stdev(y)))
lag1=sum((y[i]-statistics.mean(y))*(y[i-1]-statistics.mean(y)) for i in range(1,len(y)))/sum((v-statistics.mean(y))**2 for v in y)
print("lag-1 autocorrelation = %.3f" % lag1)
for g in ("A","B"):
    v=[float(r["y"]) for r in rows if r["group"]==g]
    print("group",g,"n =",len(v),"mean = %.3f"%statistics.mean(v))
