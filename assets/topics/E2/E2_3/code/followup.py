# Follow-up: "Now switch Yates off and add a Newcombe interval."
import math
from scipy import stats
tab = [[30, 170], [50, 150]]
for corr in (False, True):   # scipy default correction=True
    print(f"chi2 Yates {'ON' if corr else 'OFF'} p =",
          round(stats.chi2_contingency(tab, correction=corr).pvalue, 4))
def wilson(p, n, z=1.959964):
    den = 1 + z*z/n; cen = (p + z*z/(2*n)) / den
    half = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / den
    return cen - half, cen + half
l1, u1 = wilson(0.15, 200); l0, u0 = wilson(0.25, 200); rd = -0.10
lo = rd - math.sqrt((0.15-l1)**2 + (u0-0.25)**2)
hi = rd + math.sqrt((u1-0.15)**2 + (0.25-l0)**2)
print(f"RD 95% CI (Newcombe): {lo:.3f} to {hi:.3f}")
