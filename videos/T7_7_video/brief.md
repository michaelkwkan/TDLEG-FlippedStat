# Brief — T7_7_video (Topic 7.7, deck v1.4) — pilot-v5 standard

Title: **Two Uncertainties, One Interval**. Archetype: concept (two
uncertainties -> t pivot -> heavier tails -> inversion -> commute worked
example -> interpretation traps -> width law -> conditions -> what breaks
-> robustness simulation) + workflow (deck Prompt/Code/Result/C.R.O.S.S.,
mercury).
Insight (ONE): a t interval prices two uncertainties — the mean wobbles,
and sigma is only estimated — so the multiplier is t star, wider than
1.96, and the 95% promise holds only while the conditions hold.
Distinct from T7_6 coverage (95% is a long-run property of the procedure,
intervals raining on a fixed truth) and T7_2 SE (standard error is the SD
of the statistic, sigma/sqrt(n)): here the procedure itself is built for
one mean — the pivot is inverted, the multiplier is priced, and the
promise is audited against skew. The commute z-margin 4.90 vs t-margin
5.16 is the same contrast T7_6 showed for a different deck, now derived
from the pivot rather than simulated.
Why animation: misconception (z instead of t; 95% of individuals;
synthetic data proving safety), motion (t curve fattening vs normal,
pivot algebra rearranging, interval bracket growing from SE and t star,
coverage bars falling below the 95% line as skew grows), centrality
(W7.3 outcome), feasibility.
Static-slide test: deck figures are static; only motion shows the pivot
inverting, the multiplier shrinking with df, and coverage decaying with
skew at fixed n.
Hook: illustrative AI answer F58, labelled illustrative/invented on
screen and in narration; commute/mercury/battery material synthetic
(F3, F33, F35), labelled synthetic on screen. The hook claim's z
interval (0.317, 0.415) and "Hong Kong fish are safe" are audited, never
endorsed.
Licence: mercury setting adapts IMS Ch.19 (CC BY-SA 3.0, deck F72);
attribution + share-alike on credits scene AND in description.txt. Hong
Kong context/data/wording/figures are deck's own synthetic teaching
material; no real fish-safety claim.
Five-clause contract frames (Topic 1.4 HOLD) not reproduced; workflow
shows generic prompt ingredients only, no prompt verbatim.
Workflow: earns its place — mercury interval built twice (R t.test,
Python stats.t.interval), conditions checked on the same file, two
default traps that change the answer (ddof=1 vs STDEV.P 0.1091; adjusted
skewness 0.3961 vs scipy bias=True 0.3658) and the same-seed-different-
stream lesson. Simulated generic chat + console (no proprietary UI/logos),
live typing, verbatim output lines only. The 90% CI lines present in the
verbatim outputs are WITHHELD: they are the gated Exercise III answer.
Values: verify/compute.py -> values.json, asserted vs shipped figure
CSVs, synthetic CSV and verbatim R/Python outputs (read-only; the
week-level verify_T7_7_T7_9.py is RETIRED/stale, so it is NOT run). Deck
maths audit: all checked values correct (t crits, commute 5.16 /
(37.44, 47.76), z margin 4.90, ratio 0.48, battery 0.51 / (7.91, 8.93),
coverage 95.1/94.8, 90.3/93.4, 84.2/89.2, MC SE 0.15pp, mercury
0.3660/0.1119/0.0250/2.093/0.0524/(0.3136, 0.4184), skew 0.3961,
max 2.18 SDs, 6.8% wider). No deck defect found; nothing logged in
DECK_ISSUES.md, deck not edited.
Gated exercise answers (F62, F64, F66, F68, F71: Ex I 99% CI, Ex II
exact n=73, Ex III 90% mercury CI, Ex IV transfer) not used or revealed.
Omitted by design: waiting-times example F24-F26 (duration; judgement
message carried by conditions/robustness beats), battery transfer F33-F34
as narration (kept as an on-screen chip in B09), options/resampling F31
(beyond this video), prompt card/appendix F73-F77 (ingredients echoed
generically in B13). B15 harder variant EXTENSION posed unanswered (deck
F60 predict scheme; the 99% margin is NOT computed).
Target 180-300s, retimed to measured TTS. No website link. No publication.
