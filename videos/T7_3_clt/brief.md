# Brief — T7_3_clt (Topic 7.3, deck version v1.4) — v5 rebuild

Title: **When Averages Turn Bell-Shaped**
Archetype: B (concept build). M-codes: M1 (accumulation), M2 (morph/squeeze).

Insight: After this video, a student will understand that averaging many
independent observations melts skewness toward a bell shape centred at mu
with spread sigma/sqrt(n), even from a strongly skewed population — while
bias and the raw data are not fixed by averaging.
Why animation (M1/M2): sample means must be seen accumulating and the exact
density/histogram morphing and squeezing as n grows while the centre line
stays fixed; a static slide cannot show skew melting at a fixed centre.

Candidate insights and scores (misconception / motion / centrality / feasibility):
1. Skew melts as n grows; centre stays at mu; spread sigma/sqrt(n) (2/2/2/2 = 8) — CHOSEN
2. No magic n=30; far tails converge slowly (2/1/1/2 = 6) — trap beat only
3. CLT does not fix bias (2/1/1/2 = 6) — trap beat only
4. Commute tail calculation (1/1/1/2 = 5) — cut (ancillary, REBUILD-LIGHT)

Hook question: Bundle five very skewed service times and average them,
again and again — what silhouette emerges?
Misconceptions confronted (max 2): the data themselves become normal;
n=30 is a guarantee / more data fixes bias.
Values, formulas and graphs (with source): every value in values.json from
verify/compute.py, cross-checked against deck expected values; exact gamma
densities, seeded simulation (seed 7303, B=20,000), far-tail pricing
0.73% vs 0.31%, bias 7 SE. See SLIDE_VIDEO_CROSSWALK.csv.
Scheme (explicit on screen): independent draws from the exponential model,
reset each sample (iid; no finite-population replacement).
Target length: 237s (428 narration words), within 180-300s gate.
Closing: takeaway + harder variant posed unsolved; credits scene; NO
website link (Kan 2026-12-12, website not finalised). No publication.
Gated-answer check: none revealed. Exercise/answer frames F56-F64 unused;
harder variant (skewness target 0.1) posed without solution and not
computed in values.json.
Archive: rejected v1 preserved whole at videos/T7_3_clt_rejected_v1/.
