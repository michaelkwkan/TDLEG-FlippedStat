# 90-item quiz bank — coverage check against the OISD / IMS textbook database

**Date:** 2026-12-16 · **Scope:** FlippedStat rewrite, Weeks 7–9 only · **Rule applied:** Kan, 2026-12-16 ~16:23 HKT — refer to the OIS/IMS textbook database; if nothing applies, remove the sections with no content. Do not invent items.
**No draft was edited. Nothing was sent to Copilot. The live site and GitHub were not touched.**

## 1. Verdict in one paragraph

**The 90-item bank does not exist in the database, and it cannot be filled from the database as it stands.** The database holds plenty of exercise *material* — 399 exercises map to the 23 bank topics (186 from OpenIntro Statistics 4e in the frozen build, 213 from Introduction to Modern Statistics 2e) — but it holds **zero ready-made short quiz items**: every one of those exercises is a long, mostly multi-part textbook problem (123 of the 189 OISD items are multi-part; 72 need a figure or table), and only **105 of them carry an answer in the source at all** (the IMS appendix answers odd-numbered exercises only; OISD carries no answers anywhere in its layer). Five of the 23 bank topics have **nothing applicable at all** (8.9, 9.1, 9.2, 9.3, 9.4), two more have a single item each (8.7, 8.8), and the only items that already exist in the bank's own short format are the **15 distinct pooled items + 2 fixed items** displayed in the two source draws (seeds 163 and 157). A traceable candidate bank of **52 items (48 pooled for the 23 topics + 2 Block D items + 2 fixed)** is drafted in the companion file `QUIZ_BANK_CANDIDATE.md` — **CANDIDATE, unapproved**. That leaves **42 pooled items short of 90**. The 90-item claim in 9.5.2 / 9.6.1 must be removed or replaced; it cannot be kept as written.

## 2. What the "database" actually contains — two corrections to the brief

The brief described the database as "`window.OISD` (OpenIntro Statistics) and `window.BOOK` (IMS textbook material)". **The second half of that is wrong, and it matters:**

| Layer | What it actually is | Exercise/quiz items | Answers |
|---|---|---|---|
| `window.OISD` in the frozen build v11.33 (`FlippedStat_v11.33_standalone.html`, SHA-256 verified `cc9072a1…0e18`) | OpenIntro Statistics 4e (Diez, Çetinkaya-Rundel & Barr), 9 chapters: prose sections, worked examples, knowledge boxes, and end-of-section + chapter-review exercises | **385 exercises** in total; **189 in scope** (ch. 5–8: 37 + 50 + 58 + 44). Each has `num`, `id` (`xe-5-1` …), `title`, `html` question text. **No quiz-item structure anywhere** (the word "quiz" occurs twice in OISD section prose, both about gradebooks) | **None. Every exercise's `sol` field is the empty string** — 0 of 385 non-empty, verified by direct count. Worked-example objects carry only the question (`q`), not a solution |
| `window.BOOK` in the same build | **"Learning Statistics with jamovi" (Navarro & Foxcroft), NOT IMS** — 19 chapters of embedded HTML text | **Zero.** Chapters 8–13 (estimation, testing, categorical, two means, correlation/regression, ANOVA) contain no exercise or quiz section; each chapter ends in a "Summary". The only "quiz" hits are single passing words in prose (e.g. "we quizzed the first 180 people"). The frozen extracts' credit lines citing "jamovi … exercise and quiz" refer to the published jamovi book, not to content present in this layer | — (nothing to answer) |
| `~/workspace/user/files/IMS2_full.txt` (1,766,976 bytes) | Introduction to Modern Statistics, 2nd ed. (Çetinkaya-Rundel & Hardin), Quarto source, 36,420 lines | **368 exercises** in 21 exercise blocks. In-scope chapters (7, 11–14, 16–22): **216 exercises** | **Odd-numbered exercises only**, in the appendix (lines 35552–~36400): 108 of the 216 in-scope exercises have an appendix answer. Even-numbered exercises have no answer in the file |

Consequences:

- **BOOK contributes nothing to the bank.** Any bank item credited to jamovi would have to come from outside this database (the published jamovi book or its online quizzes), which was not in scope for this check.
- **OISD contributes question text only.** An OISD item can be used only if its answer is derived independently (worked by hand/R) — that is new authoring, not retrieval. Three such derived items are included in the candidate bank, clearly marked.
- **IMS is the only source that supplies both question and answer** — and only for odd-numbered exercises. The candidate bank is therefore built mainly on IMS odd-numbered items.
- **No source supplies short quiz items.** The bank's format is one-line questions with a short answer (often 4-option multiple choice). OISD/IMS exercises are long multi-part problems. Turning one into a bank item is adaptation, not copying; every adapted item in the candidate file is marked as such with its source id.

## 3. The bank as claimed vs what exists

The claim (frozen source, repeated in `draft_W9_v1.md` §9.5.2/§9.6.1): **"8 items sampled from 90 items in 23 topics, spread across the topics of this week"**, plus 2 fixed items on refusing an unsupported claim.

- **The 23 topics are:** 7.2–7.10 (9) + 8.1–8.9 (9) + 9.1–9.4 and 9.7 (5). Topics 7.1, 9.5 and 9.6 are the check instruments themselves, not bank content topics.
- **What the source actually displays:** two draws only — 9.5 Draw 1 (seed 163) and 9.6 Draw 1 (seed 157) — 8 pooled items each. One item appears in both draws (9.5-Q6 = 9.6-Q8, "removing one value changes p from 0.03 to 0.11"), so the source displays **15 distinct pooled items + 2 fixed items**. The remaining **75 pooled items are nowhere in the extracts, the frozen build, or the database**.
- **The 7.1 pre-check is a different pool and does not count here.** It draws "8 items sampled from 63 items in 16 topics" — the Block B pool (Weeks 5–6). Its 8 displayed items (dice, memoryless, simulation SE, independence, success–failure, combinations, expectation, conditional probability) are Block B items, not W7–9 items. The 2 fixed items are the same pair used in 9.5/9.6.
- **No other draw exists** in the W7/W8/W9 extracts (only 7.1 seed 150, 9.5 seed 163, 9.6 seed 157).

### Coverage summary (primary-topic assignment; each exercise counted once)

| Topic | OISD | IMS | Total | IMS with appendix answers | Verdict |
|---|---:|---:|---:|---:|---|
| 7.2 Sampling distributions | 4 | 7 | 11 | 3 | Covered |
| 7.3 Central limit theorem | 2 | 14 | 16 | 7 | Covered |
| 7.4 t, chi-square and F distributions | 2 | 2 | 4 | 1 | Thin |
| 7.5 Point estimation | 2 | 4 | 6 | 2 | Thin |
| 7.6 Confidence intervals and coverage | 8 | 9 | 17 | 7 | Covered |
| 7.7 Interval for a mean | 11 | 13 | 24 | 6 | Covered |
| 7.8 Interval for a proportion | 17 | 11 | 28 | 5 | Covered |
| 7.9 Intervals for differences | 23 | 27 | 50 | 15 | Covered |
| 7.10 Sample size | 5 | 1 | 6 | 1 | Thin |
| 8.1 Anatomy of a hypothesis test | 17 | 21 | 38 | 10 | Covered |
| 8.2 What p-values do not mean | 2 | 2 | 4 | 1 | Thin |
| 8.3 Errors, power and effect size | 4 | 11 | 15 | 5 | Covered |
| 8.4 t-tests | 21 | 31 | 52 | 13 | Covered |
| 8.5 Chi-square and exact tests | 14 | 17 | 31 | 9 | Covered |
| 8.6 One-way ANOVA | 11 | 13 | 24 | 7 | Covered |
| 8.7 Choosing a test | 1 | 1 | 2 | 0 | Very thin — no answered item |
| 8.8 Multiple comparisons | 1 | 0 | 1 | 0 | Very thin — no answered item |
| 8.9 Research integrity | 0 | 0 | **0** | 0 | **NOTHING** |
| 9.1 Copilot lab: a three-arm trial | 0 | 0 | **0** | 0 | **NOTHING** |
| 9.2 Audit lab: the age gap | 0 | 0 | **0** | 0 | **NOTHING** |
| 9.3 Fabricated sources | 0 | 0 | **0** | 0 | **NOTHING** |
| 9.4 Capstone: question and source scan | 0 | 0 | **0** | 0 | **NOTHING** |
| 9.7 Correlation and its limits | 41 | 29 | 70 | 13 | Covered |
| **Total, 23 bank topics** | **186** | **213** | **399** | **105** | |
| 9.6 Block D pre-check (not a bank topic; slope/intercept/R² items) | 3 | 3 | 6 | 3 | Adjacent only — see §5 |

Notes on the counts: "Covered" means the topic has several applicable exercises including answered ones; it does **not** mean the topic has 4 ready short quiz items — see §6. OISD counts include chapter-review exercises. IMS counts are primary-topic assignments; a few exercises could serve a second topic (e.g. IMS17-ex19 "Active learning" is a paired-proportion item counted under 8.5 but also serves 7.9). Topics 9.1–9.4 and 8.9 have zero items under any assignment, not just primary: no OISD exercise and no IMS exercise in any in-scope chapter addresses a three-arm AI-supervised trial, an age-gap/Simpson's audit, fabricated sources, capstone planning, or research-integrity practices (p-hacking, preregistration, AI disclosure). The nearest material is adjacent only: Simpson's paradox is discussed in IMS ch. 3 (Applications: Data) with two ch. 4 exercises footnoted to it (IMS4-ex05/ex06, categorical exploration, Block A/B level) — not W7–9 inference material, and not drafted into the candidate bank.

## 4. Per-topic coverage lists

Every applicable item, with its source identifier and one-line description (the exercise's own title). "(review)" = OISD chapter-review exercise. "No answer in layer" = OISD `sol` is empty. "No appendix answer: even-numbered" = IMS answers odd-numbered exercises only. Assignment is primary-topic; see §7 for method.
### 7.2 Sampling distributions — 4 OISD + 7 IMS = 11 items (3 IMS with appendix answers; 0 OISD with answers)

- OISD-5.3 `xe-5-3` — Quality control _(no answer in layer)_
- OISD-5.4 `xe-5-4` — Unexpected expense _(no answer in layer)_
- OISD-5.5 `xe-5-5` — Repeated water samples _(no answer in layer)_
- OISD-5.6 `xe-5-6` — Repeated student samples _(no answer in layer)_
- IMS12-ex04 — Bootstrap distributions of $\hat{p}$, I _(no appendix answer: even-numbered)_
- IMS12-ex05 — Bootstrap distributions of $\hat{p}$, II _(answer in IMS appendix: odd-numbered)_
- IMS12-ex06 — Bootstrap distributions of $\hat{p}$, III _(no appendix answer: even-numbered)_
- IMS13-ex15 — Repeated water samples _(answer in IMS appendix: odd-numbered)_
- IMS13-ex16 — Repeated student samples _(no appendix answer: even-numbered)_
- IMS16-ex07 — If I fits, I sits, standard errors _(answer in IMS appendix: odd-numbered)_
- IMS16-ex08 — Legalization of marijuana, standard errors _(no appendix answer: even-numbered)_

### 7.3 Central limit theorem — 2 OISD + 14 IMS = 16 items (7 IMS with appendix answers; 0 OISD with answers)

- OISD-5.34 `xe-5-34` (review) — CLT for proportions _(no answer in layer)_
- OISD-7.51 `xe-7-51` (review) — Hen eggs _(no answer in layer)_
- IMS13-ex01 — Area under the curve, Part I _(answer in IMS appendix: odd-numbered)_
- IMS13-ex02 — Area under the curve, Part II _(no appendix answer: even-numbered)_
- IMS13-ex03 — GRE scores, Z scores _(answer in IMS appendix: odd-numbered)_
- IMS13-ex04 — Triathlon times, Z scores _(no appendix answer: even-numbered)_
- IMS13-ex05 — GRE scores, cutoffs _(answer in IMS appendix: odd-numbered)_
- IMS13-ex06 — Triathlon times, cutoffs _(no appendix answer: even-numbered)_
- IMS13-ex07 — LA weather, Fahrenheit _(answer in IMS appendix: odd-numbered)_
- IMS13-ex08 — CAPM _(no appendix answer: even-numbered)_
- IMS13-ex09 — LA weather, Celsius _(answer in IMS appendix: odd-numbered)_
- IMS13-ex10 — Find the SD _(no appendix answer: even-numbered)_
- IMS16-ex12 — CLT for proportions _(no appendix answer: even-numbered)_
- IMS16-ex13 — Vegetarian college students _(answer in IMS appendix: odd-numbered)_
- IMS16-ex14 — Young Americans, American dream _(no appendix answer: even-numbered)_
- IMS16-ex15 — Orange tabbies _(answer in IMS appendix: odd-numbered)_

### 7.4 t, chi-square and F distributions — 2 OISD + 2 IMS = 4 items (1 IMS with appendix answers; 0 OISD with answers)

- OISD-7.1 `xe-7-1` — Identify the critical \(t\) _(no answer in layer)_
- OISD-7.2 `xe-7-2` — \(t\)-distribution _(no answer in layer)_
- IMS19-ex07 — Identify the critical $t$ _(answer in IMS appendix: odd-numbered)_
- IMS19-ex08 — $t$-distribution _(no appendix answer: even-numbered)_

### 7.5 Point estimation — 2 OISD + 4 IMS = 6 items (2 IMS with appendix answers; 0 OISD with answers)

- OISD-5.1 `xe-5-1` — Identify the parameter, Part I _(no answer in layer)_
- OISD-5.2 `xe-5-2` — Identify the parameter, Part II _(no answer in layer)_
- IMS11-ex01 — Identify the parameter, I _(answer in IMS appendix: odd-numbered)_
- IMS11-ex02 — Identify the parameter, II _(no appendix answer: even-numbered)_
- IMS19-ex01 — Statistics vs. parameters: one mean _(answer in IMS appendix: odd-numbered)_
- IMS19-ex02 — Statistics vs. parameters: one mean _(no appendix answer: even-numbered)_

### 7.6 Confidence intervals and coverage — 8 OISD + 9 IMS = 17 items (7 IMS with appendix answers; 0 OISD with answers)

- OISD-5.10 `xe-5-10` — Twitter users and news, Part II _(no answer in layer)_
- OISD-5.11 `xe-5-11` — Waiting at an ER, Part I _(no answer in layer)_
- OISD-5.12 `xe-5-12` — Mental health _(no answer in layer)_
- OISD-5.13 `xe-5-13` — Website registration _(no answer in layer)_
- OISD-5.14 `xe-5-14` — Coupons driving visits _(no answer in layer)_
- OISD-5.7 `xe-5-7` — Chronic illness, Part I _(no answer in layer)_
- OISD-5.8 `xe-5-8` — Twitter users and news, Part I _(no answer in layer)_
- OISD-5.9 `xe-5-9` — Chronic illness, Part II _(no answer in layer)_
- IMS12-ex01 — Outside YouTube videos _(answer in IMS appendix: odd-numbered)_
- IMS12-ex02 — Chronic illness _(no appendix answer: even-numbered)_
- IMS12-ex03 — Social media users and news, bootstrapping _(answer in IMS appendix: odd-numbered)_
- IMS12-ex07 — Cyberbullying rates _(answer in IMS appendix: odd-numbered)_
- IMS12-ex08 — Waiting at an ER _(no appendix answer: even-numbered)_
- IMS13-ex11 — Chronic illness _(answer in IMS appendix: odd-numbered)_
- IMS16-ex09 — Statistics and employment, describe the bootstrap _(answer in IMS appendix: odd-numbered)_
- IMS16-ex11 — Statistics and employment, use the bootstrap _(answer in IMS appendix: odd-numbered)_
- IMS19-ex13 — Interpreting confidence intervals for population mean _(answer in IMS appendix: odd-numbered)_

### 7.7 Interval for a mean — 11 OISD + 13 IMS = 24 items (6 IMS with appendix answers; 0 OISD with answers)

- OISD-5.27 `xe-5-27` (review) — Relaxing after work _(no answer in layer)_
- OISD-7.10 `xe-7-10` — \(t^\star\) vs. \(z^\star\) _(no answer in layer)_
- OISD-7.14 `xe-7-14` — SAT scores _(no answer in layer)_
- OISD-7.5 `xe-7-5` — Working backwards, Part I _(no answer in layer)_
- OISD-7.50 `xe-7-50` (review) — College credits _(no answer in layer)_
- OISD-7.52 `xe-7-52` (review) — Forest management _(no answer in layer)_
- OISD-7.55 `xe-7-55` (review) — Exclusive relationships _(no answer in layer)_
- OISD-7.56 `xe-7-56` (review) — Age at first marriage, Part I _(no answer in layer)_
- OISD-7.6 `xe-7-6` — Working backwards, Part II _(no answer in layer)_
- OISD-7.7 `xe-7-7` — Sleep habits of New Yorkers _(no answer in layer)_
- OISD-7.8 `xe-7-8` — Heights of adults _(no answer in layer)_
- IMS19-ex03 — Heights of adults _(answer in IMS appendix: odd-numbered)_
- IMS19-ex04 — Heights of adults, standard error _(no appendix answer: even-numbered)_
- IMS19-ex05 — Heights of adults vs. kindergartners _(answer in IMS appendix: odd-numbered)_
- IMS19-ex06 — Heights of adults, bootstrap interval _(no appendix answer: even-numbered)_
- IMS19-ex11 — Length of gestation, confidence interval _(answer in IMS appendix: odd-numbered)_
- IMS19-ex12 — Length of gestation, hypothesis test _(no appendix answer: even-numbered)_
- IMS19-ex15 — Working backwards, I _(answer in IMS appendix: odd-numbered)_
- IMS19-ex16 — Working backwards, II _(no appendix answer: even-numbered)_
- IMS19-ex17 — Sleep habits of New Yorkers _(answer in IMS appendix: odd-numbered)_
- IMS19-ex18 — Find the mean _(no appendix answer: even-numbered)_
- IMS19-ex19 — $t^\star$ for the correct confidence level _(answer in IMS appendix: odd-numbered)_
- IMS19-ex20 — Possible bootstrap samples _(no appendix answer: even-numbered)_
- IMS19-ex22 — Auto exhaust and lead exposure _(no appendix answer: even-numbered)_

### 7.8 Interval for a proportion — 17 OISD + 11 IMS = 28 items (5 IMS with appendix answers; 0 OISD with answers)

- OISD-5.28 `xe-5-28` (review) — Minimum wage, Part II _(no answer in layer)_
- OISD-5.33 `xe-5-33` (review) — Nutrition labels _(no answer in layer)_
- OISD-6.1 `xe-6-1` — Vegetarian college students _(no answer in layer)_
- OISD-6.10 `xe-6-10` — Legalization of marijuana, Part I _(no answer in layer)_
- OISD-6.11 `xe-6-11` — National Health Plan, Part I _(no answer in layer)_
- OISD-6.12 `xe-6-12` — Is college worth it? Part I _(no answer in layer)_
- OISD-6.13 `xe-6-13` — Taste test _(no answer in layer)_
- OISD-6.2 `xe-6-2` — Young Americans, Part I _(no answer in layer)_
- OISD-6.3 `xe-6-3` — Orange tabbies _(no answer in layer)_
- OISD-6.4 `xe-6-4` — Young Americans, Part II _(no answer in layer)_
- OISD-6.45 `xe-6-45` (review) — Life after college _(no answer in layer)_
- OISD-6.49 `xe-6-49` (review) — Browsing on the mobile device _(no answer in layer)_
- OISD-6.5 `xe-6-5` — Gender equality _(no answer in layer)_
- OISD-6.6 `xe-6-6` — Elderly drivers _(no answer in layer)_
- OISD-6.7 `xe-6-7` — Fireworks on July 4\(^{\text{th}}\) _(no answer in layer)_
- OISD-6.8 `xe-6-8` — Life rating in Greece _(no answer in layer)_
- OISD-6.9 `xe-6-9` — Study abroad _(no answer in layer)_
- IMS13-ex12 — Social media users and news, mathematical model _(no appendix answer: even-numbered)_
- IMS16-ex10 — National Health Plan, simulated null hypothesis _(no appendix answer: even-numbered)_
- IMS16-ex16 — Young Americans, starting a family _(no appendix answer: even-numbered)_
- IMS16-ex17 — Sex equality _(answer in IMS appendix: odd-numbered)_
- IMS16-ex18 — Elderly drivers _(no appendix answer: even-numbered)_
- IMS16-ex19 — Fireworks on July 4$^{\text{th}}$ _(answer in IMS appendix: odd-numbered)_
- IMS16-ex20 — Proof of COVID-19 vaccination _(no appendix answer: even-numbered)_
- IMS16-ex21 — Study abroad _(answer in IMS appendix: odd-numbered)_
- IMS16-ex27 — Quality control _(answer in IMS appendix: odd-numbered)_
- IMS16-ex29 — Website registration _(answer in IMS appendix: odd-numbered)_
- IMS16-ex30 — Coupons driving visits _(no appendix answer: even-numbered)_

### 7.9 Intervals for differences — 23 OISD + 27 IMS = 50 items (15 IMS with appendix answers; 0 OISD with answers)

- OISD-6.17 `xe-6-17` — Social experiment, Part I _(no answer in layer)_
- OISD-6.18 `xe-6-18` — Heart transplant success _(no answer in layer)_
- OISD-6.19 `xe-6-19` — Gender and color preference _(no answer in layer)_
- OISD-6.20 `xe-6-20` — Government shutdown _(no answer in layer)_
- OISD-6.21 `xe-6-21` — National Health Plan, Part III _(no answer in layer)_
- OISD-6.22 `xe-6-22` — Sleep deprivation, CA vs. OR, Part I _(no answer in layer)_
- OISD-6.23 `xe-6-23` — Offshore drilling, Part I _(no answer in layer)_
- OISD-6.24 `xe-6-24` — Sleep deprivation, CA vs. OR, Part II _(no answer in layer)_
- OISD-6.25 `xe-6-25` — Offshore drilling, Part II _(no answer in layer)_
- OISD-6.26 `xe-6-26` — Full body scan, Part I _(no answer in layer)_
- OISD-6.27 `xe-6-27` — Sleep deprived transportation workers _(no answer in layer)_
- OISD-6.28 `xe-6-28` — Prenatal vitamins and Autism _(no answer in layer)_
- OISD-6.29 `xe-6-29` — HIV in sub-Saharan Africa _(no answer in layer)_
- OISD-6.30 `xe-6-30` — An apple a day keeps the doctor away _(no answer in layer)_
- OISD-7.15 `xe-7-15` — Air quality _(no answer in layer)_
- OISD-7.16 `xe-7-16` — True / False: paired _(no answer in layer)_
- OISD-7.17 `xe-7-17` — Paired or not? Part I _(no answer in layer)_
- OISD-7.18 `xe-7-18` — Paired or not? Part II _(no answer in layer)_
- OISD-7.19 `xe-7-19` — Global warming, Part I _(no answer in layer)_
- OISD-7.20 `xe-7-20` — High School and Beyond, Part I _(no answer in layer)_
- OISD-7.21 `xe-7-21` — Global warming, Part II _(no answer in layer)_
- OISD-7.22 `xe-7-22` — High school and beyond, Part II _(no answer in layer)_
- OISD-7.49 `xe-7-49` (review) — Sample size and pairing _(no answer in layer)_
- IMS17-ex03 — Disaggregating Asian American tobacco use, confidence interval _(answer in IMS appendix: odd-numbered)_
- IMS17-ex04 — Malaria vaccine effectiveness, confidence interval _(no appendix answer: even-numbered)_
- IMS17-ex05 — COVID-19 and degree completion _(answer in IMS appendix: odd-numbered)_
- IMS17-ex06 — Renewable energy _(no appendix answer: even-numbered)_
- IMS17-ex07 — HIV in sub-Saharan Africa _(answer in IMS appendix: odd-numbered)_
- IMS17-ex08 — Supercommuters _(no appendix answer: even-numbered)_
- IMS17-ex09 — National Health Plan _(answer in IMS appendix: odd-numbered)_
- IMS17-ex10 — Sleep deprivation, CA vs _(no appendix answer: even-numbered)_
- IMS17-ex11 — Gender pay gap in medicine _(answer in IMS appendix: odd-numbered)_
- IMS17-ex12 — Sleep deprivation, CA vs _(no appendix answer: even-numbered)_
- IMS17-ex13 — Is yawning contagious? _(answer in IMS appendix: odd-numbered)_
- IMS17-ex14 — Heart transplant success _(no appendix answer: even-numbered)_
- IMS17-ex15 — Government shutdown _(answer in IMS appendix: odd-numbered)_
- IMS17-ex16 — Online harassment _(no appendix answer: even-numbered)_
- IMS17-ex20 — An apple a day keeps the doctor away _(no appendix answer: even-numbered)_
- IMS17-ex22 — Diabetes and unemployment _(no appendix answer: even-numbered)_
- IMS20-ex05 — Diamonds, bootstrap interval _(answer in IMS appendix: odd-numbered)_
- IMS20-ex07 — Weight loss _(answer in IMS appendix: odd-numbered)_
- IMS20-ex11 — Diamonds, mathematical interval _(answer in IMS appendix: odd-numbered)_
- IMS20-ex13 — Difference of means _(answer in IMS appendix: odd-numbered)_
- IMS21-ex01 — Air quality _(answer in IMS appendix: odd-numbered)_
- IMS21-ex03 — Paired or not? _(answer in IMS appendix: odd-numbered)_
- IMS21-ex04 — Paired or not? _(no appendix answer: even-numbered)_
- IMS21-ex08 — High School and Beyond, bootstrap interval _(no appendix answer: even-numbered)_
- IMS21-ex09 — Global warming, bootstrap interval _(answer in IMS appendix: odd-numbered)_
- IMS21-ex12 — High school and beyond, mathematical interval _(no appendix answer: even-numbered)_
- IMS21-ex13 — Global warming, mathematical interval _(answer in IMS appendix: odd-numbered)_

### 7.10 Sample size — 5 OISD + 1 IMS = 6 items (1 IMS with appendix answers; 0 OISD with answers)

- OISD-6.14 `xe-6-14` — Is college worth it? Part II _(no answer in layer)_
- OISD-6.15 `xe-6-15` — National Health Plan, Part II _(no answer in layer)_
- OISD-6.16 `xe-6-16` — Legalize Marijuana, Part II _(no answer in layer)_
- OISD-6.43 `xe-6-43` (review) — College smokers _(no answer in layer)_
- OISD-7.13 `xe-7-13` — Car insurance savings _(no answer in layer)_
- IMS21-ex05 — Sample size and pairing _(answer in IMS appendix: odd-numbered)_

### 8.1 Anatomy of a hypothesis test — 17 OISD + 21 IMS = 38 items (10 IMS with appendix answers; 0 OISD with answers)

- OISD-5.15 `xe-5-15` — Identify hypotheses, Part I _(no answer in layer)_
- OISD-5.16 `xe-5-16` — Identify hypotheses, Part II _(no answer in layer)_
- OISD-5.17 `xe-5-17` — Online communication _(no answer in layer)_
- OISD-5.18 `xe-5-18` — Married at 25 _(no answer in layer)_
- OISD-5.19 `xe-5-19` — Cyberbullying rates _(no answer in layer)_
- OISD-5.20 `xe-5-20` — Waiting at an ER, Part II _(no answer in layer)_
- OISD-5.21 `xe-5-21` — Minimum wage, Part I _(no answer in layer)_
- OISD-5.22 `xe-5-22` — Getting enough sleep _(no answer in layer)_
- OISD-5.23 `xe-5-23` — Working backwards, Part I _(no answer in layer)_
- OISD-5.24 `xe-5-24` — Working backwards, Part II _(no answer in layer)_
- OISD-5.25 `xe-5-25` — Testing for Fibromyalgia _(no answer in layer)_
- OISD-5.26 `xe-5-26` — Which is higher _(no answer in layer)_
- OISD-5.31 `xe-5-31` (review) — Unemployment and relationship problems _(no answer in layer)_
- OISD-5.32 `xe-5-32` (review) — Nearsighted _(no answer in layer)_
- OISD-6.42 `xe-6-42` (review) — The Civil War _(no answer in layer)_
- OISD-6.44 `xe-6-44` (review) — Acetaminophen and liver damage _(no answer in layer)_
- OISD-6.48 `xe-6-48` (review) — 2010 Healthcare Law _(no answer in layer)_
- IMS11-ex03 — Hypotheses _(answer in IMS appendix: odd-numbered)_
- IMS11-ex04 — True null hypothesis _(no appendix answer: even-numbered)_
- IMS11-ex05 — Identify hypotheses, I _(answer in IMS appendix: odd-numbered)_
- IMS11-ex06 — Identify hypotheses, II _(no appendix answer: even-numbered)_
- IMS11-ex07 — Side effects of Avandia _(answer in IMS appendix: odd-numbered)_
- IMS11-ex08 — Heart transplants _(no appendix answer: even-numbered)_
- IMS13-ex13 — Interpreting a Z score from a sample proportion _(answer in IMS appendix: odd-numbered)_
- IMS13-ex14 — Mental health _(no appendix answer: even-numbered)_
- IMS14-ex05 — Online communication _(answer in IMS appendix: odd-numbered)_
- IMS16-ex01 — Do aliens exist? _(answer in IMS appendix: odd-numbered)_
- IMS16-ex02 — Married at 25 _(no appendix answer: even-numbered)_
- IMS16-ex03 — Defund the police _(answer in IMS appendix: odd-numbered)_
- IMS16-ex04 — Assisted reproduction _(no appendix answer: even-numbered)_
- IMS16-ex05 — If I fits, I sits, simulated null hypothesis _(answer in IMS appendix: odd-numbered)_
- IMS16-ex06 — Legalization of marijuana, simulated null hypothesis _(no appendix answer: even-numbered)_
- IMS16-ex22 — Legalization of marijuana, mathematical interval _(no appendix answer: even-numbered)_
- IMS16-ex23 — National Health Plan, mathematical inference _(answer in IMS appendix: odd-numbered)_
- IMS16-ex24 — Is college worth it? _(no appendix answer: even-numbered)_
- IMS16-ex25 — Taste test _(answer in IMS appendix: odd-numbered)_
- IMS16-ex26 — Will the coronavirus bring the world closer together? _(no appendix answer: even-numbered)_
- IMS16-ex28 — Nearsighted children _(no appendix answer: even-numbered)_

### 8.2 What p-values do not mean — 2 OISD + 2 IMS = 4 items (1 IMS with appendix answers; 0 OISD with answers)

- OISD-5.30 `xe-5-30` (review) — True or false _(no answer in layer)_
- OISD-5.35 `xe-5-35` (review) — Practical vs. statistical significance _(no answer in layer)_
- IMS14-ex09 — Practical importance vs. statistical discernibility _(answer in IMS appendix: odd-numbered)_
- IMS19-ex14 — Interpreting p-values for population mean _(no appendix answer: even-numbered)_

### 8.3 Errors, power and effect size — 4 OISD + 11 IMS = 15 items (5 IMS with appendix answers; 0 OISD with answers)

- OISD-5.29 `xe-5-29` (review) — Testing for food safety _(no answer in layer)_
- OISD-5.36 `xe-5-36` (review) — Same observation, different sample size _(no answer in layer)_
- OISD-7.33 `xe-7-33` — Increasing corn yield _(no answer in layer)_
- OISD-7.34 `xe-7-34` — Email outreach efforts _(no answer in layer)_
- IMS14-ex01 — Testing for Fibromyalgia _(answer in IMS appendix: odd-numbered)_
- IMS14-ex02 — Testing for food safety _(no appendix answer: even-numbered)_
- IMS14-ex03 — Which is higher? _(answer in IMS appendix: odd-numbered)_
- IMS14-ex04 — True / False _(no appendix answer: even-numbered)_
- IMS14-ex06 — Same observation, different sample size _(no appendix answer: even-numbered)_
- IMS14-ex07 — Estimating $\pi$ _(answer in IMS appendix: odd-numbered)_
- IMS14-ex08 — Fermenting yeast _(no appendix answer: even-numbered)_
- IMS14-ex10 — Hypothesis statements _(no appendix answer: even-numbered)_
- IMS17-ex17 — Decision errors and comparing proportions I _(answer in IMS appendix: odd-numbered)_
- IMS17-ex18 — Decision errors and comparing proportions II _(no appendix answer: even-numbered)_
- IMS17-ex21 — Malaria vaccine effectiveness, effect size _(answer in IMS appendix: odd-numbered)_

### 8.4 t-tests — 21 OISD + 31 IMS = 52 items (13 IMS with appendix answers; 0 OISD with answers)

- OISD-5.37 `xe-5-37` (review) — Gender pay gap in medicine _(no answer in layer)_
- OISD-7.11 `xe-7-11` — Play the piano _(no answer in layer)_
- OISD-7.12 `xe-7-12` — Auto exhaust and lead exposure _(no answer in layer)_
- OISD-7.23 `xe-7-23` — Friday the 13\(^{\text{th}}\), Part I _(no answer in layer)_
- OISD-7.24 `xe-7-24` — Diamonds, Part I _(no answer in layer)_
- OISD-7.25 `xe-7-25` — Friday the 13\(^{\text{th}}\), Part II _(no answer in layer)_
- OISD-7.26 `xe-7-26` — Diamonds, Part II _(no answer in layer)_
- OISD-7.27 `xe-7-27` — Chicken diet and weight, Part I _(no answer in layer)_
- OISD-7.28 `xe-7-28` — Fuel efficiency of manual and automatic cars, Part I _(no answer in layer)_
- OISD-7.29 `xe-7-29` — Chicken diet and weight, Part II _(no answer in layer)_
- OISD-7.3 `xe-7-3` — Find the p-value, Part I _(no answer in layer)_
- OISD-7.30 `xe-7-30` — Fuel efficiency of manual and automatic cars, Part II _(no answer in layer)_
- OISD-7.31 `xe-7-31` — Prison isolation experiment, Part I _(no answer in layer)_
- OISD-7.32 `xe-7-32` — True / False: comparing means _(no answer in layer)_
- OISD-7.4 `xe-7-4` — Find the p-value, Part II _(no answer in layer)_
- OISD-7.47 `xe-7-47` (review) — Gaming and distracted eating, Part I _(no answer in layer)_
- OISD-7.48 `xe-7-48` (review) — Gaming and distracted eating, Part II _(no answer in layer)_
- OISD-7.53 `xe-7-53` (review) — Experiment resizing _(no answer in layer)_
- OISD-7.57 `xe-7-57` (review) — Online communication _(no answer in layer)_
- OISD-7.58 `xe-7-58` (review) — Age at first marriage, Part II _(no answer in layer)_
- OISD-7.9 `xe-7-9` — Find the mean _(no answer in layer)_
- IMS17-ex01 — Disaggregating Asian American tobacco use, hypothesis testing _(answer in IMS appendix: odd-numbered)_
- IMS17-ex02 — Malaria vaccine effectiveness, hypothesis test _(no appendix answer: even-numbered)_
- IMS19-ex09 — Find the p-value, I _(answer in IMS appendix: odd-numbered)_
- IMS19-ex10 — Find the p-value, II _(no appendix answer: even-numbered)_
- IMS19-ex21 — Play the piano _(answer in IMS appendix: odd-numbered)_
- IMS20-ex01 — Experimental baker _(answer in IMS appendix: odd-numbered)_
- IMS20-ex02 — Fill in the blanks _(no appendix answer: even-numbered)_
- IMS20-ex03 — Diamonds, randomization test _(answer in IMS appendix: odd-numbered)_
- IMS20-ex04 — Lizards running, randomization test _(no appendix answer: even-numbered)_
- IMS20-ex06 — Lizards running, bootstrap interval _(no appendix answer: even-numbered)_
- IMS20-ex08 — Possible randomized means _(no appendix answer: even-numbered)_
- IMS20-ex09 — Diamonds, mathematical test _(answer in IMS appendix: odd-numbered)_
- IMS20-ex10 — A/B testing _(no appendix answer: even-numbered)_
- IMS20-ex12 — True / False: comparing means _(no appendix answer: even-numbered)_
- IMS20-ex14 — Mindfulness intervention for nurses _(no appendix answer: even-numbered)_
- IMS20-ex15 — Chicken diet: horsebean vs. linseed _(answer in IMS appendix: odd-numbered)_
- IMS20-ex16 — Fuel efficiency in the city _(no appendix answer: even-numbered)_
- IMS20-ex17 — Chicken diet: casein vs. soybean _(answer in IMS appendix: odd-numbered)_
- IMS20-ex18 — Fuel efficiency on the highway _(no appendix answer: even-numbered)_
- IMS20-ex19 — Gaming, distracted eating, and intake _(answer in IMS appendix: odd-numbered)_
- IMS20-ex20 — Gaming, distracted eating, and recall _(no appendix answer: even-numbered)_
- IMS21-ex02 — True / False: paired _(no appendix answer: even-numbered)_
- IMS21-ex06 — High School and Beyond, randomization test _(no appendix answer: even-numbered)_
- IMS21-ex07 — Global warming, randomization test _(answer in IMS appendix: odd-numbered)_
- IMS21-ex10 — High School and Beyond, mathematical test _(no appendix answer: even-numbered)_
- IMS21-ex11 — Global warming, mathematical test _(answer in IMS appendix: odd-numbered)_
- IMS21-ex14 — Possible paired randomized differences _(no appendix answer: even-numbered)_
- IMS21-ex15 — Study environment _(answer in IMS appendix: odd-numbered)_
- IMS21-ex16 — Friday the 13th, traffic _(no appendix answer: even-numbered)_
- IMS21-ex17 — Friday the 13th, accidents _(answer in IMS appendix: odd-numbered)_
- IMS21-ex18 — Forest management _(no appendix answer: even-numbered)_

### 8.5 Chi-square and exact tests — 14 OISD + 17 IMS = 31 items (9 IMS with appendix answers; 0 OISD with answers)

- OISD-6.31 `xe-6-31` — True or false, Part I _(no answer in layer)_
- OISD-6.32 `xe-6-32` — True or false, Part II _(no answer in layer)_
- OISD-6.33 `xe-6-33` — Open source textbook _(no answer in layer)_
- OISD-6.34 `xe-6-34` — Barking deer _(no answer in layer)_
- OISD-6.35 `xe-6-35` — Quitters _(no answer in layer)_
- OISD-6.36 `xe-6-36` — Full body scan, Part II _(no answer in layer)_
- OISD-6.37 `xe-6-37` — Offshore drilling, Part III _(no answer in layer)_
- OISD-6.38 `xe-6-38` — Parasitic worm _(no answer in layer)_
- OISD-6.39 `xe-6-39` (review) — Active learning _(no answer in layer)_
- OISD-6.40 `xe-6-40` (review) — Website experiment _(no answer in layer)_
- OISD-6.41 `xe-6-41` (review) — Shipping holiday gifts _(no answer in layer)_
- OISD-6.46 `xe-6-46` (review) — Diabetes and unemployment _(no answer in layer)_
- OISD-6.47 `xe-6-47` (review) — Rock-paper-scissors _(no answer in layer)_
- OISD-6.50 `xe-6-50` (review) — Coffee and Depression _(no answer in layer)_
- IMS17-ex19 — Active learning _(answer in IMS appendix: odd-numbered)_
- IMS18-ex01 — Quitters _(answer in IMS appendix: odd-numbered)_
- IMS18-ex02 — Act on climate change _(no appendix answer: even-numbered)_
- IMS18-ex03 — Lizard habitats, data _(answer in IMS appendix: odd-numbered)_
- IMS18-ex04 — Disaggregating Asian American tobacco use, data _(no appendix answer: even-numbered)_
- IMS18-ex05 — Lizard habitats, randomize once _(answer in IMS appendix: odd-numbered)_
- IMS18-ex06 — Disaggregating Asian American tobacco use, randomize once _(no appendix answer: even-numbered)_
- IMS18-ex07 — Lizard habitats, randomization test _(answer in IMS appendix: odd-numbered)_
- IMS18-ex08 — Disaggregating Asian American tobacco use, randomization test _(no appendix answer: even-numbered)_
- IMS18-ex09 — Lizard habitats, larger data _(answer in IMS appendix: odd-numbered)_
- IMS18-ex10 — Disaggregating Asian American tobacco use, smaller data _(no appendix answer: even-numbered)_
- IMS18-ex11 — True / False, I _(answer in IMS appendix: odd-numbered)_
- IMS18-ex12 — True / False, II _(no appendix answer: even-numbered)_
- IMS18-ex13 — Sleep deprived transportation workers _(answer in IMS appendix: odd-numbered)_
- IMS18-ex14 — Parasitic worm _(no appendix answer: even-numbered)_
- IMS18-ex15 — Shipping holiday gifts _(answer in IMS appendix: odd-numbered)_
- IMS18-ex16 — Coffee and depression _(no appendix answer: even-numbered)_

### 8.6 One-way ANOVA — 11 OISD + 13 IMS = 24 items (7 IMS with appendix answers; 0 OISD with answers)

- OISD-7.35 `xe-7-35` — Fill in the blank _(no answer in layer)_
- OISD-7.37 `xe-7-37` — Chicken diet and weight, Part III _(no answer in layer)_
- OISD-7.38 `xe-7-38` — Teaching descriptive statistics _(no answer in layer)_
- OISD-7.39 `xe-7-39` — Coffee, depression, and physical activity _(no answer in layer)_
- OISD-7.40 `xe-7-40` — Student performance across discussion sections _(no answer in layer)_
- OISD-7.41 `xe-7-41` — GPA and major _(no answer in layer)_
- OISD-7.42 `xe-7-42` — Work hours and education _(no answer in layer)_
- OISD-7.43 `xe-7-43` — True / False: ANOVA, Part I _(no answer in layer)_
- OISD-7.44 `xe-7-44` — Child care hours _(no answer in layer)_
- OISD-7.46 `xe-7-46` — True / False: ANOVA, Part II _(no answer in layer)_
- OISD-7.54 `xe-7-54` (review) — Torque on a rusty bolt _(no answer in layer)_
- IMS22-ex01 — Fill in the blank _(answer in IMS appendix: odd-numbered)_
- IMS22-ex03 — Cuckoo bird egg lengths, randomize once _(answer in IMS appendix: odd-numbered)_
- IMS22-ex04 — Cuckoo bird egg lengths, randomization test _(no appendix answer: even-numbered)_
- IMS22-ex05 — Chicken diet and weight, many groups _(answer in IMS appendix: odd-numbered)_
- IMS22-ex06 — Teaching descriptive statistics _(no appendix answer: even-numbered)_
- IMS22-ex07 — Coffee, depression, and physical activity _(answer in IMS appendix: odd-numbered)_
- IMS22-ex08 — Student performance across discussion sections _(no appendix answer: even-numbered)_
- IMS22-ex09 — GPA and major _(answer in IMS appendix: odd-numbered)_
- IMS22-ex10 — Work hours and education _(no appendix answer: even-numbered)_
- IMS22-ex11 — True / False: ANOVA, I _(answer in IMS appendix: odd-numbered)_
- IMS22-ex12 — True / False: ANOVA, II _(no appendix answer: even-numbered)_
- IMS22-ex13 — Matching observed data with randomized F statistics _(answer in IMS appendix: odd-numbered)_
- IMS22-ex14 — Child care hours _(no appendix answer: even-numbered)_

### 8.7 Choosing a test — 1 OISD + 1 IMS = 2 items (0 IMS with appendix answers; 0 OISD with answers)

- OISD-7.36 `xe-7-36` — Which test _(no answer in layer)_
- IMS22-ex02 — Which test? _(no appendix answer: even-numbered)_

### 8.8 Multiple comparisons — 1 OISD + 0 IMS = 1 items (0 IMS with appendix answers; 0 OISD with answers)

- OISD-7.45 `xe-7-45` — Prison isolation experiment, Part II _(no answer in layer)_

### 8.9 Research integrity — 0 OISD + 0 IMS = 0 items (0 IMS with appendix answers; 0 OISD with answers)

_No applicable item in OISD, BOOK or IMS._

### 9.1 Copilot lab: a three-arm trial — 0 OISD + 0 IMS = 0 items (0 IMS with appendix answers; 0 OISD with answers)

_No applicable item in OISD, BOOK or IMS._

### 9.2 Audit lab: the age gap — 0 OISD + 0 IMS = 0 items (0 IMS with appendix answers; 0 OISD with answers)

_No applicable item in OISD, BOOK or IMS._

### 9.3 Fabricated sources — 0 OISD + 0 IMS = 0 items (0 IMS with appendix answers; 0 OISD with answers)

_No applicable item in OISD, BOOK or IMS._

### 9.4 Capstone: question and source scan — 0 OISD + 0 IMS = 0 items (0 IMS with appendix answers; 0 OISD with answers)

_No applicable item in OISD, BOOK or IMS._

### 9.6 Block D pre-check (slope/intercept/R² — not a bank topic) — 3 OISD + 3 IMS = 6 items (3 IMS with appendix answers; 0 OISD with answers)

- OISD-8.17 `xe-8-17` — Units of regression _(no answer in layer)_
- OISD-8.23 `xe-8-23` — The Coast Starlight, Part II _(no answer in layer)_
- OISD-8.24 `xe-8-24` — Body measurements, Part III _(no answer in layer)_
- IMS7-ex15 — Units of regression _(answer in IMS appendix: odd-numbered)_
- IMS7-ex21 — The Coast Starlight, regression _(answer in IMS appendix: odd-numbered)_
- IMS7-ex23 — Poverty and unemployment _(answer in IMS appendix: odd-numbered)_

### 9.7 Correlation and its limits — 41 OISD + 29 IMS = 70 items (13 IMS with appendix answers; 0 OISD with answers)

- OISD-8.1 `xe-8-1` — Visualize the residuals _(no answer in layer)_
- OISD-8.10 `xe-8-10` — Guess the correlation _(no answer in layer)_
- OISD-8.11 `xe-8-11` — The Coast Starlight, Part I _(no answer in layer)_
- OISD-8.12 `xe-8-12` — Crawling babies, Part I _(no answer in layer)_
- OISD-8.13 `xe-8-13` — Body measurements, Part I _(no answer in layer)_
- OISD-8.14 `xe-8-14` — Body measurements, Part II _(no answer in layer)_
- OISD-8.15 `xe-8-15` — Correlation, Part I _(no answer in layer)_
- OISD-8.16 `xe-8-16` — Correlation, Part II _(no answer in layer)_
- OISD-8.18 `xe-8-18` — Which is higher _(no answer in layer)_
- OISD-8.19 `xe-8-19` — Over-under, Part I _(no answer in layer)_
- OISD-8.2 `xe-8-2` — Trends in the residuals _(no answer in layer)_
- OISD-8.20 `xe-8-20` — Over-under, Part II _(no answer in layer)_
- OISD-8.21 `xe-8-21` — Tourism spending _(no answer in layer)_
- OISD-8.22 `xe-8-22` — Nutrition at Starbucks, Part I _(no answer in layer)_
- OISD-8.25 `xe-8-25` — Murders and poverty, Part I _(no answer in layer)_
- OISD-8.26 `xe-8-26` — Cats, Part I _(no answer in layer)_
- OISD-8.27 `xe-8-27` — Outliers, Part I _(no answer in layer)_
- OISD-8.28 `xe-8-28` — Outliers, Part II _(no answer in layer)_
- OISD-8.29 `xe-8-29` — Urban homeowners, Part I _(no answer in layer)_
- OISD-8.3 `xe-8-3` — Identify relationships, Part I _(no answer in layer)_
- OISD-8.30 `xe-8-30` — Crawling babies, Part II _(no answer in layer)_
- OISD-8.31 `xe-8-31` — Body measurements, Part IV _(no answer in layer)_
- OISD-8.32 `xe-8-32` — Beer and blood alcohol content _(no answer in layer)_
- OISD-8.33 `xe-8-33` — Husbands and wives, Part II _(no answer in layer)_
- OISD-8.34 `xe-8-34` — Urban homeowners, Part II _(no answer in layer)_
- OISD-8.35 `xe-8-35` — Murders and poverty, Part II _(no answer in layer)_
- OISD-8.36 `xe-8-36` — Babies _(no answer in layer)_
- OISD-8.37 `xe-8-37` (review) — True / False _(no answer in layer)_
- OISD-8.38 `xe-8-38` (review) — Trees _(no answer in layer)_
- OISD-8.39 `xe-8-39` (review) — Husbands and wives, Part III _(no answer in layer)_
- OISD-8.4 `xe-8-4` — Identify relationships, Part II _(no answer in layer)_
- OISD-8.40 `xe-8-40` (review) — Cats, Part II _(no answer in layer)_
- OISD-8.41 `xe-8-41` (review) — Nutrition at Starbucks, Part II _(no answer in layer)_
- OISD-8.42 `xe-8-42` (review) — Helmets and lunches _(no answer in layer)_
- OISD-8.43 `xe-8-43` (review) — Match the correlation, Part III _(no answer in layer)_
- OISD-8.44 `xe-8-44` (review) — Rate my professor _(no answer in layer)_
- OISD-8.5 `xe-8-5` — Exams and grades _(no answer in layer)_
- OISD-8.6 `xe-8-6` — Husbands and wives, Part I _(no answer in layer)_
- OISD-8.7 `xe-8-7` — Match the correlation, Part I _(no answer in layer)_
- OISD-8.8 `xe-8-8` — Match the correlation, Part II _(no answer in layer)_
- OISD-8.9 `xe-8-9` — Speed and height _(no answer in layer)_
- IMS7-ex01 — Visualizing residuals _(answer in IMS appendix: odd-numbered)_
- IMS7-ex02 — Trends in residuals _(no appendix answer: even-numbered)_
- IMS7-ex03 — Identify relationships, I _(answer in IMS appendix: odd-numbered)_
- IMS7-ex04 — Identify relationships, II _(no appendix answer: even-numbered)_
- IMS7-ex05 — Midterms and final _(answer in IMS appendix: odd-numbered)_
- IMS7-ex06 — Meat consumption and life expectancy _(no appendix answer: even-numbered)_
- IMS7-ex07 — Match the correlation, I _(answer in IMS appendix: odd-numbered)_
- IMS7-ex08 — Match the correlation, II _(no appendix answer: even-numbered)_
- IMS7-ex09 — Body measurements, correlation _(answer in IMS appendix: odd-numbered)_
- IMS7-ex10 — Compare correlations _(no appendix answer: even-numbered)_
- IMS7-ex11 — The Coast Starlight, correlation _(answer in IMS appendix: odd-numbered)_
- IMS7-ex12 — Crawling babies, correlation _(no appendix answer: even-numbered)_
- IMS7-ex13 — Meat and carbohydrate consumption _(answer in IMS appendix: odd-numbered)_
- IMS7-ex14 — Graduate degrees and salaries _(no appendix answer: even-numbered)_
- IMS7-ex16 — Which is higher? _(no appendix answer: even-numbered)_
- IMS7-ex17 — Over-under, I _(answer in IMS appendix: odd-numbered)_
- IMS7-ex18 — Over-under, II _(no appendix answer: even-numbered)_
- IMS7-ex19 — Starbucks, calories, and protein _(answer in IMS appendix: odd-numbered)_
- IMS7-ex20 — Starbucks, calories, and carbs _(no appendix answer: even-numbered)_
- IMS7-ex22 — Body measurements, regression _(no appendix answer: even-numbered)_
- IMS7-ex24 — Cat weights _(no appendix answer: even-numbered)_
- IMS7-ex25 — Outliers, I _(answer in IMS appendix: odd-numbered)_
- IMS7-ex26 — Outliers, II _(no appendix answer: even-numbered)_
- IMS7-ex27 — Urban homeowners, outliers _(answer in IMS appendix: odd-numbered)_
- IMS7-ex28 — Crawling babies, outliers _(no appendix answer: even-numbered)_
- IMS7-ex29 — True / False _(answer in IMS appendix: odd-numbered)_
- IMS7-ex30 — Cherry trees _(no appendix answer: even-numbered)_
- IMS7-ex31 — Match the correlation, III _(answer in IMS appendix: odd-numbered)_
- IMS7-ex32 — Helmets and lunches _(no appendix answer: even-numbered)_

## 5. Per-topic verdicts

**Covered (material exists, including answered items) — 7.2, 7.3, 7.6, 7.7, 7.8, 7.9, 8.1, 8.3, 8.4, 8.5, 8.6, 9.7.** Each has 11–70 applicable exercises and 3–15 with IMS appendix answers. Caveat: most are long multi-part problems and many need figures/tables (72 of the 189 OISD items need a figure or table); converting them into short quiz items is adaptation work, not retrieval. The candidate bank takes 2–3 per topic from these.

**Thin (material exists but sparse, or almost no answered item) — 7.4, 7.5, 7.10, 8.2, 8.7, 8.8.**

- **7.4** (4 items): only OISD-7.1/7.2 (t-distribution shape, critical t) and IMS19-ex07/ex08. The chi-square and F distributions have no dedicated exercise items in the database — chi-square/F appear only inside 8.5/8.6 items. One answered item (IMS19-ex07).
- **7.5** (6 items): parameter-identification items only (OISD-5.1/5.2, IMS11-ex01/02, IMS19-ex01/02). Two answered.
- **7.10** (6 items): OISD-6.14/6.15/6.16, OISD-7.13, OISD-6.43(R), IMS21-ex05 (sample size and pairing). One answered (IMS21-ex05). The source-displayed 9.6-Q6 ("±4 to ±2 needs n ×4") is the only short item.
- **8.2** (4 items): OISD-5.30(R)/5.35(R), IMS14-ex09, IMS19-ex14. One answered (IMS14-ex09). The source-displayed 9.6-Q4 ("p = 0.03 means…") is the only short item.
- **8.7** (2 items, **0 answered**): OISD-7.36 ("Which test" — 4-group means) and IMS22-ex02 ("Which test?" — majors and study time, even-numbered, no appendix answer). Both are usable as quiz items only with a derived answer; the candidate bank includes OISD-7.36 with a derived answer (one-way ANOVA).
- **8.8** (1 item, **0 answered**): OISD-7.45 only (prison-isolation ANOVA + pairwise tests; needs its ANOVA table, which is in the text). The source-displayed 9.5-Q7 (Bonferroni 10 tests → 0.005) is the only short Bonferroni item. The candidate bank includes OISD-7.45 with a derived answer (Bonferroni: only Tr1 vs Tr3 differs, p = 0.015 < 0.0167).

**NOTHING applicable — 8.9, 9.1, 9.2, 9.3, 9.4.** No OISD, BOOK or IMS exercise addresses these topics. Detail:

- **8.9 Research integrity** (p-hacking, HARKing, selective reporting, preregistration, AI disclosure): FlippedStat-original content. The closest database items are IMS14-ex09 (practical vs statistical discernibility, counted under 8.2) and the decision-error items (8.3). None is about research integrity as such. The topic is covered in the *displayed draws only* (9.5-Q4 one-sided after seeing data; 9.5-Q6/9.6-Q8 fragile p; 9.6-Q7 AI without disclosure) — 3 distinct sourced items, 0 database items.
- **9.1 Copilot lab: a three-arm trial** (supervising an AI's ANOVA): ANOVA *concept* items exist under 8.6, but none is about a three-arm trial or about supervising AI. 0 direct items.
- **9.2 Audit lab: the age gap** (Simpson's paradox / confounding / standardisation): no Simpson's-paradox exercise exists in OISD (0 mentions in any exercise) and none in the IMS in-scope chapters. Simpson's paradox is discussed in IMS ch. 3 (Applications: Data, line 3517) with two ch. 4 categorical-exploration exercises footnoted to it — Block A/B level, about two-way tables, not an audit lab. 0 direct items. The source-displayed 9.6-Q1 ("Which question fits observational data?") is the closest sourced item and is mapped here with a note.
- **9.3 Fabricated sources** (bad citations, citation checking): no database item. The source-displayed 9.5-Q3 ("The most dangerous kind of bad citation is one that exists but doesn't support the claim") is the only sourced item.
- **9.4 Capstone: question and source scan**: no database item; a planning topic, not an exercise topic.

**9.6 Block D pre-check (not a bank topic, recorded for the draft's open item):** 6 items on slope/intercept/R²/residuals exist — OISD-8.17 (units of regression), OISD-8.23/8.24 (Coast Starlight / body measurements, regression) and IMS7-ex15 (units of regression), IMS7-ex21 (Coast Starlight regression), IMS7-ex23 (poverty and unemployment) — 3 with appendix answers. The draft's open item ("whether the 9.6 bank needs Block D-specific items") can be answered from the database: **yes, 6 exist**, and 2 are drafted in the candidate bank. Note the draft's own observation stands: the displayed 9.6 draw (seed 157) contains only one Block D item (Q5, r ≈ 0).

## 6. Removal recommendations (Kan's rule: remove sections with no content)

The bank-dependent sections are **9.5.2 (Post-Check, the quiz draw)** and **9.6.1 (Ten Items, the pre-check draw)** in `draft_W9_v1.md`. Nothing else in Weeks 7–9 depends on the 90-item bank (7.1 draws on the separate Block B pool; 9.5.1 hand-worked items are sourced and stay).

1. **Remove the "90 items in 23 topics" claim from both sections.** It is not true of any source in the database: 75 of the 90 pooled items exist nowhere, and 5 of the 23 topics have no applicable item at all. Do not ship a random-draw widget fed by a bank that has not been built.
2. **9.5.2 — replace the draw with a fixed, sourced post-check, or remove the quiz block.** The two displayed draws are the only sourced draw material. Recommendation: keep the displayed Draw 1 (seed 163) as a *fixed* 10-item post-check (it is verbatim source material with answers), delete the "8 items sampled from 90" draw mechanic and its widget, and state that the post-check is fixed, not drawn. If a drawn post-check is wanted, it needs the candidate bank (48 pooled items) *and* a corrected pool-size statement — that is Kan's decision, not an edit to make silently.
3. **9.6.1 — same treatment, plus the Block D gap.** Keep the displayed Draw 1 (seed 157) as a *fixed* 10-item pre-check, delete the draw mechanic, and record that the draw as displayed is a Block C readiness draw (only Q5 touches Block D). If Kan wants Block D-specific items in the pre-check, 6 exist in the database (§5) and 2 are drafted in the candidate bank — but that is a new fixed pre-check, not a draw from the 90-item pool.
4. **Drop 8.9, 9.1, 9.2, 9.3, 9.4 from the bank's topic list.** The topics themselves stay as taught topics; only their representation in the bank is removed, because there is nothing to draw from. (Exception: keep the already-displayed sourced items that touch 8.9/9.2/9.3 as *fixed* items in the two displayed checks — 9.5-Q3, 9.5-Q4, 9.5-Q6, 9.6-Q1, 9.6-Q7, 9.6-Q8 — they are source material, not bank draws.)
5. **Keep 8.7 and 8.8 in the bank, flagged thin.** They have 2 and 1 traceable items respectively and no answered item; the candidate bank supplies one derived-answer item each. Do not claim broader coverage for them.
6. **Do not invent the missing 42 items.** The candidate bank supplies 48 pooled items for the 23 topics. Reaching 90 would require 42 newly authored items (or 42 more adaptations with derived answers). That is new content creation, outside the "refer to the database" instruction, and needs Kan's explicit go-ahead with a stated target (90 vs a smaller, real bank).
7. **If Kan prefers a smaller real bank instead of removal:** the honest pool size is **48 pooled items across 18 topics** (7.2–7.10, 8.1–8.8, 9.7, excluding 8.9/9.1–9.4) + 2 fixed items, as drafted in `QUIZ_BANK_CANDIDATE.md`. The draw text would then read "8 items sampled from 48 items in 18 topics" — a decision for Kan, not taken here.

## 7. Method, sources and caveats

- **Sources parsed (offline, stdlib only):** `build/FlippedStat_v11.33_standalone.html` (SHA-256 `cc9072a1ffba27abf07d6f320cda6e47e8d4ccc638337dc61f6bf5540a6c0e18`, verified by `sha256sum`); `window.OISD` and `window.BOOK` parsed with the same `parse_window_json` approach as `rewrite/tools/inventory_parse.py`; `~/workspace/user/files/IMS2_full.txt` (1,766,976 bytes, 36,420 lines) parsed by line scan. Frozen extracts: `w7-browser/W7_FROZEN_SOURCE_EXTRACT.txt`, `w8-browser/W8_FROZEN_SOURCE_EXTRACT.txt`, `w9-browser/W9_FROZEN_SOURCE_EXTRACT.txt`.
- **Counts:** OISD exercise counts are direct counts of `ex` arrays + `review` arrays per chapter; `sol` non-emptiness checked on all 385 exercises (0 non-empty). BOOK chapter HTML scanned for exercise/quiz headings and for the words "quiz"/"Exercises". IMS exercise counts are counts of numbered items (`N.  **Title**`) inside each `## Exercises` block; appendix-answer counts are counts of solution items per `## Chapter N` solutions section (odd-numbered only, by the book's own statement).
- **Primary-topic assignment:** each exercise is counted once, under the FlippedStat topic its source section serves (using the frozen extracts' own "Adapted and rewritten" credit lines as the primary guide, e.g. OISD §5.1 → 7.2/7.3/7.5, §7.5 → 8.6/8.7/8.8, §8.1–8.4 → 9.7/9.6). Review exercises were assigned individually. A few exercises could serve a second topic; those are noted in §3, not double-counted.
- **What was NOT counted as applicable:** OISD ch. 9 and IMS ch. 8/9/24/25/26 (multiple and logistic regression, inference for SLR/multiple/logistic) — later-course material, outside Weeks 7–9 (IMS ch. 24 slope-inference items are adjacent to 9.7 only because the correlation test *is* the slope test; they were not counted). IMS ch. 1/2/4/5 (data, design, exploration) — earlier-course material, except the Simpson's footnotes noted in §3. FSA absorbed lessons were not separately inventoried: they are adaptations of the same OISD/jamovi material, and the inventory parser already established they carry `fsr-r` blocks, not quiz items.
- **Answer-quality caveats in IMS:** (a) the IMS13-ex01 appendix solution contains *unevaluated R code* (`` `r pnorm(...)` ``) rather than numbers — the values in the candidate bank (8.85%, 6.94%, 58.86%, 4.55%) were computed in R 4.3.3 and match the code; (b) the IMS19-ex14 appendix solution covers parts (a)–(d) only — part (e) has no appendix answer and is not used in the candidate bank; (c) the IMS17-ex03 appendix solution text contains a copy error ("in the control vaccine group" inside a tobacco-use exercise) — the interval numbers were used, the wording was not relied on; (d) IMS appendix answers are for odd-numbered exercises only — even-numbered exercises were never treated as answered (an earlier extraction pass that mapped even numbers to the neighbouring odd solution was caught and discarded).
- **Contexts:** most OISD/IMS items are US-set (GSS, Rasmussen, SAT, Los Angeles, US polls). The candidate bank keeps source contexts where the numbers depend on them and says so; Hong Kong re-contexting of an item is adaptation, and was done only where the source permits (see candidate file).
- **What this check did not do:** it did not verify the IMS appendix answers independently beyond the R spot-checks noted (IMS13-ex01, IMS19-ex07, IMS19-ex09, IMS19-ex21, OISD-6.16, OISD-7.45); it did not read every one of the 399 exercises in full — titles and section placement were used for mapping, with full text read only for the items selected for the candidate bank. Any item promoted from this coverage list into a live bank needs its full text and answer checked at that point.

## 8. Companion file

- `QUIZ_BANK_CANDIDATE.md` (same folder) — **CANDIDATE, unapproved**: 52 items (17 verbatim from the two source draws — 15 distinct pooled + 2 fixed; 32 adapted from IMS odd-numbered exercises with appendix answers; 3 derived from OISD with answers computed in R and marked as derived). Per-topic candidate counts: 7.2: 4, 7.3: 2, 7.4: 1, 7.5: 2, 7.6: 2, 7.7: 2, 7.8: 3, 7.9: 4, 7.10: 2, 8.1: 2, 8.2: 3, 8.3: 2, 8.4: 2, 8.5: 2, 8.6: 2, 8.7: 1, 8.8: 2, 8.9: 3 (displayed-draw items only), 9.1: 0, 9.2: 1 (displayed-draw item only), 9.3: 1 (displayed-draw item only), 9.4: 0, 9.6: 2 (Block D items, not bank topics), 9.7: 5. Bank-topic pooled total: **48 of 90**.
