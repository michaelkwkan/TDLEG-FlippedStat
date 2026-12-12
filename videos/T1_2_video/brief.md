# Brief — T1_2_video (deck 1.2, deck version v1.4)

Title (Path 2, Kan redo directive 2026-12-11 22:18): **Why the Sample Mean Misses**
Archetype: B (concept build). M-codes: M1 (accumulation), M5 (linked views).

Insight: After this video, a student will understand that x-bar is centred
correctly — averaged over every possible sample it equals mu (unbiased) — yet
any single sample mean usually misses mu, because of sampling variability.
Why animation (M1/M5): This needs motion because the insight is the contrast
between individual landings and their collective centre; tokens must be seen
extracting, fusing at midpoints, stacking into bins, then balancing level.

Candidate insights and scores (misconception / motion / centrality / feasibility):
1. Sample mean centred on mu yet usually missing it, tiny population {2,4,6,8} (2/2/2/2 = 8) — CHOSEN
2. Same mean, different spread (sleep groups) (2/1/1/2 = 6) — cut by redo directive
3. Descriptive vs inferential scope of one number (2/0/1/1 = 4) — cut by redo directive
4. Statistical-question sharpening / reporting rules (1/0/1/1 = 3) — cut by redo directive

Hook question: Pick any two of {2,4,6,8} without replacement and average them;
how often does that average land exactly on mu = 5?
Expected student guess and true answer: most guess "usually / every time"
(because the estimator is "right on average"); true answer 2 of 6.
Misconceptions confronted (max 2): (i) unbiased/centred implies a single
sample mean should equal mu; (ii) a miss implies an arithmetic mistake.
Values, formulas and graphs (with source): population {2,4,6,8}, mu = 5,
six n = 2 sample means 3,4,5,5,6,7, 2/6 hit, misses by 1 or 2,
average of means 30/6 = 5, variance 10/6 ≈ 1.67, SD ≈ 1.29, each population
value in 3 of 6 samples — deck F35–F39, recomputed by verify/compute.py
from data/tiny_population.csv into values.json. No other dataset is used.
Omitted scope (explicitly cut, crosswalk marks "not covered (video focus)"):
sleep comparison, reporting-rule boxes, n = 120 survey, 18-score quiz,
descriptive/inferential scope, statistical questions, notation table,
Prompt/Code/Result and exercises (F1–F32, F34, F40–F92).
Target length and reason: ~4:00 (3:00–5:00 gate); one insight, six kinetic
draws need breathing silence, not more content.
Closing pointer (website path, deck frames): one-sentence takeaway plus
[website link removed — Kan 2026-12-12, website not finalised] on screen.
URL evidence: route `#t/1.2` appears in website_rebuild/build/verify_site.js
(route list `['#home', '#t/1.2', '#t/5.3', '#t/E5.1', '#modules', '#release']`),
and the parent task confirms the URL resolves. Deck frames F35–F39.
Gated-answer check: none revealed. Harder variant (samples of 3 from the same
four values, exact-hit frequency) is posed unsolved and is not computed in
values.json.
