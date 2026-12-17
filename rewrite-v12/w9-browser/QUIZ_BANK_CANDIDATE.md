# Quiz bank — CANDIDATE (unapproved)

**Status: CANDIDATE, unapproved. Do not use as a live bank without Kan's approval and a full answer check.**
**Date:** 2026-12-16 · **Scope:** Weeks 7–9, FlippedStat rewrite · **Companion:** `QUIZ_BANK_COVERAGE.md` (coverage audit this file is drawn from).

## What this file is

A draft bank of **52 items: 50 pooled + 2 fixed**. The claimed bank is 90 pooled items in 23 topics; this file supplies **48 pooled items, mapped across 21 topics (9.1 and 9.4 have none) — 18 of those topics are database-backed (OISD/IMS exercises), the other three (8.9, 9.2, 9.3) appear only through displayed-draw items** (plus 2 Block D items that are *not* bank topics — see Part B, 9.6). **Shortfall: 42 pooled items.** Nothing here was invented from nothing: every item traces to a source id below.

- **Part A (17 items): verbatim from the frozen source** — the two displayed draws (9.5 Draw 1 seed 163; 9.6 Draw 1 seed 157), reproduced exactly with their options and answers. 15 distinct pooled items + the 2 fixed items. These are the only items that already exist in the bank's own short format.
- **Part B (32 items): adapted from IMS odd-numbered exercises** — question text distilled from the exercise into one short quiz item; answer from the IMS appendix (odd-numbered exercises only). Each entry names the adaptation and any figure the source item needed. US source contexts are kept where the numbers depend on them; the item is marked HK-adaptable only where the numbers do not depend on the context.
- **Part C (3 items): derived from OISD exercises** — OISD carries no answers, so the answers here were computed by Muse in R 4.3.3 and are marked **DERIVED**. They are not source answers.

## Coverage tally (pooled items only)

| Topic | Part A | Part B | Part C | Total | Note |
|---|---:|---:|---:|---:|---|
| 7.2 Sampling distributions | 2 | 2 | 0 | 4 | |
| 7.3 Central limit theorem | 0 | 2 | 0 | 2 | |
| 7.4 t, chi-square and F | 0 | 1 | 0 | 1 | No chi-square/F item in the database |
| 7.5 Point estimation | 0 | 2 | 0 | 2 | |
| 7.6 CIs and coverage | 0 | 2 | 0 | 2 | |
| 7.7 Interval for a mean | 0 | 2 | 0 | 2 | |
| 7.8 Interval for a proportion | 1 | 2 | 0 | 3 | |
| 7.9 Intervals for differences | 2 | 2 | 0 | 4 | |
| 7.10 Sample size | 1 | 0 | 1 | 2 | |
| 8.1 Anatomy of a hypothesis test | 0 | 2 | 0 | 2 | |
| 8.2 What p-values do not mean | 1 | 2 | 0 | 3 | |
| 8.3 Errors, power and effect size | 0 | 2 | 0 | 2 | |
| 8.4 t-tests | 0 | 2 | 0 | 2 | |
| 8.5 Chi-square and exact tests | 0 | 2 | 0 | 2 | |
| 8.6 One-way ANOVA | 0 | 2 | 0 | 2 | |
| 8.7 Choosing a test | 0 | 0 | 1 | 1 | Derived answer only |
| 8.8 Multiple comparisons | 1 | 0 | 1 | 2 | One displayed + one derived |
| 8.9 Research integrity | 3 | 0 | 0 | 3 | Displayed-draw items only; no database item |
| 9.1 Copilot lab: three-arm trial | 0 | 0 | 0 | 0 | Nothing in the database |
| 9.2 Audit lab: the age gap | 1 | 0 | 0 | 1 | Displayed-draw item only |
| 9.3 Fabricated sources | 1 | 0 | 0 | 1 | Displayed-draw item only |
| 9.4 Capstone | 0 | 0 | 0 | 0 | Nothing in the database |
| 9.7 Correlation and its limits | 2 | 3 | 0 | 5 | |
| **Bank-topic pooled total** | **15** | **30** | **3** | **48** | **of 90 claimed** |
| 9.6 Block D pre-check (not a bank topic) | 0 | 2 | 0 | 2 | Slope/intercept/R² items |
| Fixed items (every draw) | 2 | 0 | 0 | 2 | |
| **File total** | **17** | **32** | **3** | **52** | |

---

## Part A — Source-displayed items (verbatim)

Source: `w9-browser/W9_FROZEN_SOURCE_EXTRACT.txt`, topics 9.5 and 9.6. Options reproduced exactly as printed; the correct option is marked ★. Topic mapping is Muse's (primary topic only).

### A-9.5-1 · 9.5 Draw 1 (seed 163) Q1 → 7.8

The Wilson interval's main advantage is…
- ★ good coverage and stays in [0,1] for small n or extreme p̂
- always narrower
- no formula
- uses t\*

### A-9.5-2 · 9.5 Draw 1 (seed 163) Q2 → 7.2

To cut the SE to one-third, n must be multiplied by…
- 3
- 6
- √3
- ★ 9

### A-9.5-3 · 9.5 Draw 1 (seed 163) Q3 → 9.3

The most dangerous kind of bad citation is one that…
- has a small typo in the title
- ★ exists but doesn't support the claim
- is more than ten years old
- is a book rather than an article

### A-9.5-4 · 9.5 Draw 1 (seed 163) Q4 → 8.9

Choosing a one-sided test after seeing the data…
- is fine
- is required
- doubles power legitimately
- ★ halves p dishonestly

### A-9.5-5 · 9.5 Draw 1 (seed 163) Q5 → 7.9

Satisfaction (numeric) before/after for the same 30 people:
- ★ paired t
- Welch t
- a χ² test
- ANOVA

### A-9.5-6 · 9.5 Draw 1 (seed 163) Q6 → 8.9

If removing one value changes p from 0.03 to 0.11, you should…
- report only the lower p-value of the two
- report only the higher p-value of the two
- delete the value and keep the lower p
- ★ report both and call the evidence fragile

### A-9.5-7 · 9.5 Draw 1 (seed 163) Q7 → 8.8

Bonferroni for 10 tests at 0.05 uses…
- ★ 0.005
- 0.01
- 0.05
- 0.5

### A-9.5-8 · 9.5 Draw 1 (seed 163) Q8 → 9.7

The test of H₀: ρ = 0 has df…
- n
- n − 1
- n − 3
- ★ n − 2

### A-9.6-1 · 9.6 Draw 1 (seed 157) Q1 → 9.2 (closest; see note)

Which question fits observational data?
- Does exercise cause better sleep?
- ★ Is exercise associated with sleep quality?
- Will exercise fix sleep?
- Does sleep improve because of exercise?

*Note: this is a study-design item (observational vs experimental questions) from Block A/B material; within Weeks 7–9 its closest home is 9.2 (association vs causation in the audit lab). The draft itself calls the 9.6 draw a Block C readiness draw.*

### A-9.6-2 · 9.6 Draw 1 (seed 157) Q2 → 7.2

Which violation does a larger n NOT cure?
- ★ dependence between observations
- mild skew in the population
- a few small outliers in the data
- a non-normal population shape

### A-9.6-3 · 9.6 Draw 1 (seed 157) Q3 → 7.9

Same students measured twice →
- Welch
- chi-square
- ★ paired t
- ANOVA

### A-9.6-4 · 9.6 Draw 1 (seed 157) Q4 → 8.2

p = 0.03 means…
- 3% chance H₀ is true
- 97% chance the effect is real
- ★ 3% chance of data this extreme if H₀ true
- the effect is large

### A-9.6-5 · 9.6 Draw 1 (seed 157) Q5 → 9.7

r ≈ 0 means…
- no relationship of any kind
- ★ no linear relationship
- a perfect non-linear curve
- an error in the data

### A-9.6-6 · 9.6 Draw 1 (seed 157) Q6 → 7.10

Going from ±4 to ±2 points needs n multiplied by…
- 2
- 8
- √2
- ★ 4

### A-9.6-7 · 9.6 Draw 1 (seed 157) Q7 → 8.9

Using AI without disclosure, even if the numbers are correct, can be…
- fine when numbers are correct
- required by every journal
- ★ an academic-honesty breach
- a Type I error of reporting

### A-9.6-8 · 9.6 Draw 1 (seed 157) Q8 → 8.9

*Identical to A-9.5-6 (the same item appears in both draws).*

If removing one value changes p from 0.03 to 0.11, you should…
- report only the lower p-value of the two
- report only the higher p-value of the two
- delete the value and keep the lower p
- ★ report both and call the evidence fragile

### Fixed items (appear in every draw; not part of the 90)

**F-1.** AI: "The survey of 300 gym members shows HK adults exercise 5 hours a week." Accept?
- Accept
- ★ Refuse: sample does not represent HK adults
- Accept with a footnote
- Refuse: n too small

**F-2.** AI: "Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning." Accept?
- Accept
- ★ Refuse: association from observational data; temperature confounds
- Accept if p < 0.05
- Refuse: r must be 1

---

## Part B — Adapted from IMS odd-numbered exercises (appendix answers)

Each item gives: topic, source id (IMS chapter-exercise, `IMS2_full.txt` line), the distilled quiz item, and the answer as the appendix states it. "Adaptation" says what was changed from the source exercise. Items needing a source figure were used only where the needed numbers are stated in the text.

### 7.2 Sampling distributions

**B-7.2-1 · IMS13-ex15 "Repeated water samples" (line 17938).**
A nonprofit draws 1,000 random samples of 800 homes and records the fraction with elevated lead in each. (a) What is the resulting distribution called? (b) What is the name of its variability? (c) If each sample had only 250 homes, would that variability be larger or smaller?
*Answer (appendix):* (a) Sampling distribution. (b) Standard error. (c) Larger — fewer observations per sample give a more variable distribution. (The appendix also notes the shape is symmetric when the success–failure condition holds, here with the true proportion between 5% and 30%.)
*Adaptation:* parts (a), (c), (d) condensed; the shape sub-question folded into the note.

**B-7.2-2 · IMS16-ex13 "Vegetarian college students" (line 20033).**
Suppose 8% of college students are vegetarians. True or false: (a) The distribution of sample proportions in random samples of size 60 is approximately normal because n ≥ 30. (b) The distribution in samples of size 50 is right-skewed. (c) Increasing the sample size from 125 to 250 halves the standard error.
*Answer (appendix):* (a) False — the success–failure condition fails (60 × 0.08 = 4.8 < 10). (b) True — p̂ is bounded below by 0 but can stretch well above 0.08. (c) False — the SE falls by a factor of 1/√2, not 1/2. (Appendix, same item: p̂ = 0.12 in n = 125 is only 1.65 SEs from 0.08, not unusual; in n = 250 it is 2.32 SEs away, unusual.)
*Adaptation:* parts (a), (b), (e) taken as the item; parts (c)–(d) summarised in the answer note.

### 7.3 Central limit theorem

**B-7.3-1 · IMS13-ex01 "Area under the curve, Part I" (line 17690).**
For a standard normal distribution, what percent lies in each region: (a) Z < −1.35; (b) Z > 1.48; (c) −0.4 < Z < 1.5; (d) |Z| > 2?
*Answer:* (a) 8.85%; (b) 6.94%; (c) 58.86%; (d) 4.55%. *Caveat:* the appendix solution contains unevaluated R code (`` `r pnorm(...)` ``) rather than numbers; the values above were computed in R 4.3.3 from that code.
*Adaptation:* the "draw a graph" instruction dropped; the four regions kept as one item.

**B-7.3-2 · IMS13-ex03 "GRE scores, Z scores" (line 17720).**
Sophia scored 160 on GRE Verbal (mean 151, SD 7) and 157 on GRE Quantitative (mean 153, SD 7.67). What are her Z scores, and on which section did she do better relative to other test takers?
*Answer (appendix):* Z_VR = (160 − 151)/7 = 1.29; Z_QR = (157 − 153)/7.67 = 0.52. She did better on Verbal (about the 90th percentile, vs about the 70th on Quantitative). *Context:* US (GRE) — retained, since the numbers depend on it.
*Adaptation:* parts (b) and (d) kept; parts (a), (c), (e)–(h) omitted.

### 7.4 t, chi-square and F distributions

**B-7.4-1 · IMS19-ex07 "Identify the critical t" (line 24136).**
An independent random sample comes from an approximately normal population with unknown SD. Give df and t\* for: (a) n = 6, 90%; (b) n = 21, 98%; (c) n = 29, 95%; (d) n = 12, 99%.
*Answer (appendix):* (a) df 5, t\* = 2.02; (b) df 20, t\* = 2.53; (c) df 28, t\* = 2.05; (d) df 11, t\* = 3.11. (Verified in R 4.3.3: 2.015, 2.528, 2.048, 3.106.)
*Adaptation:* none — the exercise is already in short form.

### 7.5 Point estimation

**B-7.5-1 · IMS11-ex01 "Identify the parameter, I" (line 15046).**
For each situation, is the parameter of interest a mean or a proportion? (a) 100 students asked how many hours per week they spend on the Internet. (b) 100 students asked what percentage of their Internet time is coursework. (c) 100 students asked whether they cited Wikipedia in their papers. (d) 100 students asked what percentage of weekly spending is on alcoholic beverages. (e) In a sample of 100 recent graduates, 85% expect a job within a year.
*Answer (appendix):* (a) Mean. (b) Mean — each student reports a number (a percentage), which can be averaged. (c) Proportion — Yes/No. (d) Mean. (e) Proportion.
*Adaptation:* none — the exercise is already in short form.

**B-7.5-2 · IMS19-ex01 "Statistics vs. parameters: one mean" (line 23997).**
For each scenario, state the statistic and the parameter in words: (a) a sample of 25 New Yorkers asked how much sleep they get per night; (b) researchers at two California universities collected undergraduates' heights.
*Answer (appendix):* (a) Average sleep of the 25 sampled vs average sleep of all New Yorkers. (b) Average height of the students in the study vs average height of all undergraduates.
*Adaptation:* none.

### 7.6 Confidence intervals and coverage

**B-7.6-1 · IMS12-ex01 "Outside YouTube videos" (line 15846).**
From a random sample of 128 YouTube videos, 37 take place outdoors (p̂ = 0.289). A bootstrap distribution of p̂ is centred at 0.289 and gives a 90% interval of roughly (0.22, 0.35). (a) What are the statistic and the parameter, in notation? (b) Interpret the interval.
*Answer (appendix):* (a) Statistic p̂ = 0.289; parameter p (unknown). (b) We are 90% confident that between 22% and 35% of all YouTube videos take place outdoors.
*Adaptation:* the interval is stated as given (the source reads it off a bootstrap histogram); the bootstrap-mechanics sub-questions were dropped. Note the method here is bootstrapping, while FlippedStat 7.6 teaches the mathematical interval — the interpretation point is the same.

**B-7.6-2 · IMS19-ex13 "Interpreting confidence intervals for population mean" (line 24308).**
A 95% CI for mean annual soda consumption per US adult is (440, 520) cans. True or false: (a) 95% of US adults consume between 440 and 520 cans a year. (b) There is a 95% probability the true mean is between 440 and 520. (c) The true mean is between 440 and 520, with 95% confidence. (d) The average of the sampled people is between 440 and 520, with 95% confidence.
*Answer (appendix):* (a) False. (b) False. (c) True. (d) False.
*Adaptation:* none — the exercise is already in short form.

### 7.7 Interval for a mean

**B-7.7-1 · IMS19-ex03 "Heights of adults" (line 24015).**
Heights of 507 physically active adults: mean 171.1 cm, median 170.3 cm, SD 9.4 cm. (a) What is the SE of the mean? (b) Is 180 cm unusually tall? Is 155 cm unusually short?
*Answer (appendix):* (a) SE = 9.4/√507 ≈ 0.42 cm. (b) Z_180 = 0.95, Z_155 = −1.71 — neither is more than 2 SDs away, so neither is unusual.
*Adaptation:* summary values stated as given (the source histogram omitted); parts (a)–(c) and (e) condensed, part (d) dropped.

**B-7.7-2 · IMS19-ex11 "Length of gestation, confidence interval" (line 24216).**
A bootstrap distribution for mean gestation length (n = 1,000 births) has SE ≈ 0.1 weeks. The 99% bootstrap percentile interval is roughly (38.45, 38.85) weeks. Interpret the interval.
*Answer (appendix):* We are 99% confident the true average gestation length is between about 38.45 and 38.85 weeks. (The appendix also gives the 99% SE interval (38.49, 38.91).)
*Adaptation:* the SE and interval are stated as given (the source reads them off bootstrap histograms); the method is bootstrapping, the interpretation point is the same as for the mathematical interval.

### 7.8 Interval for a proportion

**B-7.8-1 · IMS16-ex17 "Sex equality" (line 20093).**
A GSS sample of 1,390 Americans: 82% say promoting equality between men and women should be the government's responsibility; margin of error 2% at 95%. True or false: (a) We are 95% confident 80–84% of Americans *in this sample* think so. (b) We are 95% confident 80–84% of *all* Americans think so. (c) In repeated samples, 95% of such intervals would contain the true proportion. (d) To halve the margin of error to 1%, quadruple n. (e) There is sufficient evidence a majority think so.
*Answer (appendix):* (a) False — a CI estimates the population, not the sample. (b) True. (c) True, by the definition of the confidence level. (d) True — quadrupling n halves SE and ME. (e) True — the interval lies entirely above 50%.
*Adaptation:* none. *Context:* US (GSS) — retained, since the numbers depend on it.

**B-7.8-2 · IMS16-ex19 "Fireworks on July 4th" (line 20119).**
56% of 600 randomly sampled Kansas residents planned to set off fireworks on 4 July. Find the margin of error for the 56% point estimate at 95% confidence, using a mathematical model.
*Answer (appendix):* ME = 1.96 × √(0.56 × 0.44/600) = 0.0397 ≈ 4%.
*Adaptation:* none. *Context:* US — retained; HK-adaptable in principle (any local proportion with the same n and p̂ gives the same ME).

### 7.9 Intervals for differences

**B-7.9-1 · IMS17-ex03 "Disaggregating Asian American tobacco use, confidence interval" (line 21215).**
A bootstrap distribution for the difference in current-smoking proportions (Filipino Americans minus Chinese Americans) has SE ≈ 0.00625, centred near 0.065. Give a 95% bootstrap SE interval and interpret it.
*Answer (appendix):* 0.065 ± 1.96 × 0.00625 ≈ (0.053, 0.077) — we are 95% confident the true proportion of Filipino Americans who smoke is about 5.3 to 7.7 percentage points higher than that of Chinese Americans. *Caveat:* the appendix solution text contains a copy error ("higher in the control vaccine group") inside a tobacco-use exercise; the interval numbers (5.28–7.72 pp) are as printed and were used, the wording was not relied on.
*Adaptation:* the SE and centre are stated as given (the source reads them off a bootstrap histogram); part (c) (percentile interval) omitted.

**B-7.9-2 · IMS21-ex03 "Paired or not? I" (line 26813).**
Are the data paired? (a) Pre- and post-test scores of the same students. (b) Salaries of randomly sampled men vs randomly sampled women. (c) Artery thickness at baseline and after 2 years of vitamin E for the same patients. (d) Before/after weights of subjects on a diet regimen.
*Answer (appendix):* (a) Paired — same students. (b) Not paired — no correspondence between the two groups. (c) Paired — same patients. (d) Paired — same subjects.
*Adaptation:* none.

### 8.1 Anatomy of a hypothesis test

**B-8.1-1 · IMS11-ex03 "Hypotheses" (line 15075).**
For each research statement, is it a null-hypothesis claim or an alternative-hypothesis claim? (a) Hours of homework predict future test success. (b) King cheetahs run the same speed as spotted cheetahs on average. (c) A student's chance of answering a 5-option MCQ correctly is larger than 0.2. (d) Mean African elephant tusk length has changed over 100 years. (e) The risk of facial clefts is equal for babies of mothers taking folic acid vs not. (f) Caffeine intake during pregnancy affects mean birth weight. (g) The chance of a car accident is the same with or without a cell phone.
*Answer (appendix):* (a) Alternative. (b) Null. (c) Alternative. (d) Alternative. (e) Null. (f) Alternative. (g) Null.
*Adaptation:* none.

**B-8.1-2 · IMS16-ex01 "Do aliens exist?" (line 19628).**
YouGov asked 4,839 Great Britain adults; 29% said they don't think aliens exist. You want to test whether more than 25% think aliens don't exist. A friend proposes H₀: p̂ = 0.29, H_A: p̂ > 0.29. What errors are in these hypotheses?
*Answer (appendix):* Two errors: hypotheses must be about the population proportion p, not the sample proportion p̂; and the null value must be the tested value 0.25, not the observed 0.29. Correct: H₀: p = 0.25, H_A: p > 0.25.
*Adaptation:* none. *Context:* GB (YouGov) — retained.

### 8.2 What p-values do not mean

**B-8.2-1 · IMS14-ex09 "Practical importance vs. statistical discernibility" (line 18566).**
True or false: "With large sample sizes, even small differences between the null value and the observed point estimate can be statistically discernible."
*Answer (appendix):* True — as n grows the SE shrinks, so tiny differences can become discernible (without becoming practically important).
*Adaptation:* none.

**B-8.2-2 · IMS19-ex14 "Interpreting p-values for population mean" (line 24325).**
You test whether mean cereal per 10 oz box exceeds 10 oz (n = 50) and get p = 0.23. True or false: (a) The probability the population mean is 10 oz is 0.23. (b) The probability the population mean is greater than 10 oz is 0.23. (c) Because p = 0.23, the population mean is 10 oz. (d) Because the p-value is small, the population mean must be just barely above 10 oz.
*Answer (appendix):* (a) False. (b) False. (c) True. (d) False. *Caution:* (c) is marked True in the appendix, but strictly a non-significant p-value does not *prove* H₀ — it only fails to reject it. Flag for review before live use; the appendix's marking is reported as printed. *Also:* the appendix covers parts (a)–(d) only; part (e) of the source ("If H₀ is true, the probability of another sample as or more extreme is 0.23" — true by definition) has no appendix answer and is omitted.
*Adaptation:* parts (a)–(d) kept; part (e) omitted for lack of an appendix answer.

### 8.3 Errors, power and effect size

**B-8.3-1 · IMS14-ex01 "Testing for Fibromyalgia" (line 18469).**
Diana, diagnosed with fibromyalgia, is sceptical that anti-depressants will help. After two months she feels better and concludes they work. (a) State H₀ and H_A in words for her sceptical position. (b) What is a Type I error here? (c) What is a Type II error here?
*Answer (appendix):* (a) H₀: anti-depressants do not affect fibromyalgia symptoms; H_A: they do affect symptoms. (b) Concluding they help or worsen symptoms when they actually do neither. (c) Concluding they do not affect symptoms when they actually do.
*Adaptation:* none.

**B-8.3-2 · IMS14-ex03 "Which is higher?" (line 18502).**
Which is higher, (i) or (ii), or are they equal? (a) SE of p̂ with n = 125 vs n = 500. (b) Margin of error at 90% vs 80% confidence. (c) p-value for Z = 2.5 with n = 500 vs n = 1,000. (d) P(Type II error) when α = 0.05 vs α = 0.10 (H_A true).
*Answer (appendix):* (a) (i) higher. (b) (i) higher — a higher confidence level gives a larger margin of error. (c) Equal — n does not enter the p-value for a given Z. (d) (i) higher — a harder-to-reject test misses true effects more often.
*Adaptation:* none.

### 8.4 t-tests

**B-8.4-1 · IMS19-ex09 "Find the p-value, I" (line 24185).**
An independent random sample comes from an approximately normal population with unknown SD. Find the two-sided p-value and say whether H₀ is rejected at α = 0.05: (a) n = 11, T = 1.91; (b) n = 17, T = −3.45; (c) n = 7, T = 0.83; (d) n = 28, T = 2.13.
*Answer (appendix):* (a) p = 0.085, do not reject. (b) p = 0.003, reject. (c) p = 0.438, do not reject. (d) p = 0.042, reject. (Verified in R 4.3.3: 0.0852, 0.0033, 0.4383, 0.0424.)
*Adaptation:* none.

**B-8.4-2 · IMS19-ex21 "Play the piano" (line 24400).**
Georgianna claims the average child in a small city takes less than 5 years of piano lessons. A random sample of 20 children has mean 4.6 years, SD 2.2 years. (a) Test H₀: μ = 5 vs H_A: μ ≠ 5 at α = 0.05. (b) Give the 95% CI for μ. (c) Do the test and interval agree?
*Answer (appendix):* (a) SE = 0.492, T = −0.81 on 19 df, two-sided p ≈ 0.42 — do not reject; no strong evidence against μ = 5. (b) (3.57, 5.63) years. (c) Yes — 5 lies in the interval. *Note:* the appendix tests two-sided although the claim is one-sided ("less than 5"); the one-sided p-value is 0.21, same conclusion. (Verified in R 4.3.3.)
*Adaptation:* none.

### 8.5 Chi-square and exact tests

**B-8.5-1 · IMS18-ex01 "Quitters" (line 22254).**
300 smokers were randomised: 150 to patch + weekly support group, 150 to patch only. 40 in the support group quit vs 30 in the patch-only group. Under H₀ (support group makes no difference), how many in the patch + support group would you expect to quit, and how many in the patch-only group would you expect NOT to quit? Are the expected values higher or lower than observed?
*Answer (appendix):* Expected quitters in patch + support = 150 × 70/300 = 35 (lower than observed 40); expected non-quitters in patch-only = 150 × 230/300 = 115 (lower than observed 120). (Two-way table: quit 40/30, not quit 110/120, totals 70/230.)
*Adaptation:* part (a) (draw the table) folded into the answer note; part (b) kept.

**B-8.5-2 · IMS18-ex11 "True / False, I" (line 22739).**
True or false: (a) The chi-square distribution, like the normal, has two parameters, mean and SD. (b) The chi-square distribution is always right-skewed, whatever the df. (c) The chi-square statistic is always ≥ 0. (d) As df increases, the chi-square distribution becomes more skewed.
*Answer (appendix):* (a) False — one parameter, df. (b) True. (c) True. (d) False — it becomes more symmetric.
*Adaptation:* none.

### 8.6 One-way ANOVA

**B-8.6-1 · IMS22-ex01 "Fill in the blank" (line 28051).**
Fill in the blank: When doing an ANOVA, you observe large differences in means between groups. Within the ANOVA framework, this would most likely be interpreted as evidence strongly favouring the ______ hypothesis.
*Answer (appendix):* Alternative.
*Adaptation:* none.

**B-8.6-2 · IMS22-ex11 "True / False: ANOVA, I" (line 28428).**
True or false in ANOVA: (a) As the number of groups increases, the modified (Bonferroni) significance level for pairwise tests increases. (b) As total n increases, the residual df increases. (c) The constant-variance condition can be relaxed somewhat when group sizes are similar. (d) The independence assumption can be relaxed when total n is large.
*Answer (appendix):* (a) False — more comparisons, so the level decreases. (b) True. (c) True. (d) False — independence is needed regardless of sample size.
*Adaptation:* none.

### 9.6 Block D pre-check (not bank topics — slope, intercept, R², residuals)

**B-9.6-1 · IMS7-ex15 "Units of regression" (line 10164).**
A regression predicts calories (cal) from brownie width (cm). What are the units of the correlation coefficient, the intercept and the slope?
*Answer (appendix):* Correlation — no units. Intercept — cal. Slope — cal/cm.
*Adaptation:* none.

**B-9.6-2 · IMS7-ex21 "The Coast Starlight, regression" (line 10262).**
Coast Starlight: mean travel time 129 min (SD 113), mean distance 108 miles (SD 99), r = 0.636. (a) Write the regression line for predicting travel time from distance. (b) Interpret the slope and intercept. (c) Find R² and interpret it. (d) Predict the time for 103 miles (Santa Barbara–Los Angeles). (e) The actual time is 168 min — find the residual and say what it means. (f) Can the line predict a stop 500 miles from Los Angeles?
*Answer (appendix):* (a) ŷ = 51 + 0.726 × distance (b₁ = 0.636 × 113/99 = 0.726; b₀ = 51). (b) Slope: each extra mile predicts 0.726 more minutes; intercept 51 min at 0 miles is meaningless by itself (it only adjusts the line's height). (c) R² = 0.40 — about 40% of the variation in travel time is accounted for by distance. (d) ≈ 126 min. (e) Residual = 168 − 126 = 42 min — the model underestimates. (f) No — extrapolation.
*Adaptation:* summary values stated as given (the source scatterplot omitted). *Context:* US (Amtrak) — retained, since the numbers depend on it.

### 9.7 Correlation and its limits

**B-9.7-1 · IMS7-ex13 "Meat and carbohydrate consumption" (line 10144).**
What would the correlation be between per-capita meat and carbohydrate consumption if, for each country, people always consumed (a) 3 kg more meat than carbohydrates; (b) 2 kg less meat than carbohydrates; (c) half as much meat as carbohydrates?
*Answer (appendix):* r = 1 in all three — each is an exact positive linear relationship.
*Adaptation:* none.

**B-9.7-2 · IMS7-ex17 "Over-under, I" (line 10173).**
A regression predicts an apple's shelf life from its weight. Predicted shelf life 4.6 days; residual −0.6 days. Did the model over- or under-estimate?
*Answer (appendix):* Over-estimate — residual = observed − predicted, so a negative residual means the prediction exceeded the observation.
*Adaptation:* none.

**B-9.7-3 · IMS7-ex29 "True / False" (line 10539).**
True or false: (a) A correlation of −0.90 indicates a stronger linear relationship than a correlation of 0.5. (b) Correlation is a measure of the association between any two variables.
*Answer (appendix):* (a) True. (b) False — correlation measures the *linear* association between two *numerical* variables.
*Adaptation:* none.

---

## Part C — Derived from OISD (answers computed by Muse, NOT source answers)

OISD carries no answers (`sol` is empty for all 385 exercises). The three answers below were computed by Muse in R 4.3.3 from the exercise text and are marked **DERIVED**. They must be independently checked before live use.

### 7.10 Sample size

**C-7.10-1 · OISD-6.16 "Legalize Marijuana, Part II" (`xe-6-16`).**
The General Social Survey found about 61% of US residents think marijuana should be made legal. About how many Americans must be surveyed to limit the margin of error of a 95% confidence interval to 2%?
*Answer (DERIVED):* n = (1.96/0.02)² × 0.61 × 0.39 = 2,285 (round up). With the conservative p = 0.5, n = 2,401.
*Adaptation:* the exercise as printed asks only the sample-size question; the 61% comes from OISD-6.10 as cited in the exercise. *Context:* US (GSS) — retained.

### 8.7 Choosing a test

**C-8.7-1 · OISD-7.36 "Which test" (`xe-7-36`).**
We want to test whether students in social sciences, natural sciences, arts and humanities, and other fields spend the same amount of time studying for this course. What test should we use, and why?
*Answer (DERIVED):* One-way ANOVA — one numerical response (study time) compared across four or more independent groups; the null is that all group means are equal.
*Adaptation:* none — the exercise is already in short form.

### 8.8 Multiple comparisons

**C-8.8-1 · OISD-7.45 "Prison isolation experiment, Part II" (`xe-7-45`).**
Prison-isolation experiment, 3 treatments, n = 14 each. ANOVA: F = 3.33 on (2, 39) df, p = 0.0461. Group means 6.21, 2.86, −3.21; s_pooled = 9.793. (a) State the hypotheses and the conclusion at 5%. (b) With Bonferroni (α = 0.05/3), which pairs differ?
*Answer (DERIVED):* (a) H₀: all three treatment means equal; H_A: at least one differs. Reject H₀ (p = 0.046 < 0.05). (b) SE of a pairwise difference = 9.793 × √(2/14) = 3.70. Tr1 vs Tr2: t = 0.91, p = 0.37. Tr1 vs Tr3: t = 2.54, p = 0.015. Tr2 vs Tr3: t = 1.64, p = 0.11. At Bonferroni α = 0.0167, only Tr1 vs Tr3 differs. (Pairwise p-values computed in R 4.3.3.)
*Adaptation:* the ANOVA table and group summaries are stated as given in the exercise text; the pairwise step is the exercise's own follow-up.

---

## What is still missing (42 pooled items)

Per topic, to bring every topic to 4 items (4 × 23 = 92 items, i.e. 2 above the claimed 90) from the candidate counts above: 7.3 needs 2 more, 7.4 needs 3, 7.5 needs 2, 7.6 needs 2, 7.7 needs 2, 7.8 needs 1, 7.10 needs 2, 8.1 needs 2, 8.2 needs 1, 8.3 needs 2, 8.4 needs 2, 8.5 needs 2, 8.6 needs 2, 8.7 needs 3, 8.8 needs 2, 9.1 needs 4, 9.2 needs 3, 9.3 needs 3, 9.4 needs 4 — 44 items to reach 4 per topic, of which 42 would close the gap to the claimed 90. (7.2, 7.9 and 9.7 already meet 4; 8.9's 3 are displayed-draw items only.)

The database has further mappable exercises for most of the thin-but-covered topics (see `QUIZ_BANK_COVERAGE.md` §4 — e.g. 7.3 has 14 more, 8.4 has 50 more, 9.7 has 65 more), so additional adapted items *can* be drafted from the database for those topics, with answers for the odd-numbered IMS ones and derived answers for the rest. **No further items exist in the database for 8.9, 9.1, 9.2, 9.3 or 9.4** — those would have to be newly authored, which is outside Kan's "refer to the database" instruction.

## Before live use

1. Kan's approval of this file as a candidate (it is not approved).
2. A full-text + answer check of every item promoted to the live bank — including the three DERIVED answers and the two flagged appendix issues (B-8.2-2 part (c) marking; B-7.9-1 appendix wording error).
3. A decision on the pool size (90 as claimed vs 48 as traceable) and on the draw mechanic in 9.5.2/9.6.1 (see coverage file §6).
4. Hong Kong re-contexting decisions where marked (US contexts retained here only because the numbers depend on them).
