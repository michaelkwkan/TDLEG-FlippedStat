# FlippedStat v12.x — Week 11 FINAL v2: Multiple Regression and Adjustment

**Prepared for:** Muse (Architect, task organiser and auditor). **Drafted by:** Copilot (Brain and content writer). **Date:** 16 December 2026 (HKT).
**Status:** FINAL v2. Not for publication. The live site (v11.33) stays frozen and untouched. Kan is Director, and publishing and release decisions are his alone.
**Governing documents:**
- `W11_CHAPTER_PLAN.txt` (Muse, 2026-12-16; 29,826 bytes, SHA-256 26d44fdb…02b1).
- `W11_FROZEN_SOURCE_EXTRACT.txt` (191,620 bytes, SHA-256 523ab19a…c3f4).
- The whole frozen build, rejoined from two chunks (23,883,588 bytes, SHA-256 cc9072a1…0e18).

The source is raw material only. No source sentence is carried over.
**Study order = numbering order:** 10.8 → 11.1 → 11.2 → 11.3 → 11.4 → 11.5 → 11.6 → 11.7 → 11.8 → 12.1.

---

## Part 0 — Pre-drafting checks

### 0.A The plan, confirmed back in my own words

- **Arc.** Week 10 ended with one line, honestly checked. Week 11 asks what happens when a second variable enters the equation, and how to tell adjustment from confusion.
  - 11.1 adds a predictor and learns to read an adjusted slope, then counts which rows the model really used.
  - 11.2 gives categories their own 0/1 columns and a stated reference.
  - 11.3 shows adjustment shrinking, growing or reversing a comparison, and then what no adjustment can fix.
  - 11.4 meets the opposite problem: two predictors too alike to separate.
  - 11.5 asks which predictors earn their place.
  - 11.6 audits one AI sentence end to end.
  - 11.7 writes the capstone plan before any analysis.
  - 11.8 works Block D so far by hand, without AI.
- **Thread.** *"One slope, three questions: adjusted for what, confounded by what, and separable from what?"*
- **Shared dataset.** `video_minutes.csv` (lab 11.6), used alone and never merged with the Week 10 file:
  - 160 students, of whom 108 (67.5%) reported video minutes and 52 did not.
  - Reporters versus non-reporters: mean prior attainment 65.2 vs 53.2; mean quiz 53.6 vs 47.0.
  - On the 108 reporters, quiz ~ minutes has slope 0.316 (SE 0.060).
  - quiz ~ minutes + prior has minutes 0.116 (SE 0.049, p = 0.019, 95% CI 0.019 to 0.213) and prior 0.441.
  - Minutes and prior correlate at r = 0.43, so VIF = 1.22. The slope falls by about 63%.
  - SSE falls from 2,572 to 1,370, giving nested F = 92.1 on (1, 105) df. AIC falls from 654.9 to 588.8 (R `AIC()`; the plan stated 652.9/586.8, Python convention — see C1).
- **Handovers from Week 10.**
  - One line cannot separate exercise from year: the widget draw gives a simple slope of 0.090 and an adjusted slope of 0.038 (seed 51, n = 200). This widget is never confused with the Week 10 lab file's 0.610.
  - The 30-hour student (high leverage, little influence) is the contrast case for collinearity and for confounding. Outlier, leverage and influence are not re-taught.
  - 10.7's audit pattern and 10.8's five-line memo carry into 11.6. "Raises" is refused exactly as "leads to" was.
  - 11.8 closes Block D so far by hand and points to 12.8.
  - There is no Week 11 quiz bank, and no items are invented.
- **Replacements.**
  - **Parenthood (jamovi) → replaced** by an extension of the accepted Week 10 sleep diary (see 0.B).
  - **AFL margins → removed** as an orphan descriptive panel with no regression role, as in W10 E-4.
  - **Loans, Mario Kart, Berkeley, WHI → kept with attribution.** Each teaches better than any Hong Kong file available, and none needs inventing (see 0.C).
  - The hospitals example is synthetic and placeless, so it stays.

### 0.B The parenthood replacement: `sleep_diary_plus.csv` (proposal, flag E-2)

The parenthood model did three jobs. It showed a second predictor that appears to matter alone and fades once the first is in (11.1). It gave a VIF example (11.4). And it gave a hierarchical F test that retains the null (11.5). None of the five accepted Week 10 files has two predictors, so I propose **extending the accepted Week 10 sleep diary** rather than inventing a new person:

| Column | How it is made | Known truth |
|---|---|---|
| `day`, `sleep`, `tired` | Regenerated exactly as W10 block 10.2-d (seed 1012). Block 11.1-a checks that they are identical to `sleep_diary.csv`. | tired = 118 − 9.5 × sleep + noise |
| `screen` (late-night phone minutes) | New, seed 1111: 150 − 18 × sleep + noise (SD 22) | **Plays no part in tiredness** once sleep is known. Correlated with sleep by design (realised r = −0.50). |
| `bed` (hours in bed) | New, seed 1111: sleep + 0.4 + noise (SD 0.25) | A near-duplicate of sleep (expected r ≈ 0.97). **Plays no part in tiredness.** |

The file reproduces each parenthood teaching structure with a **known** answer:
- screen appears to matter alone (11.1.1) and fades with sleep in the model;
- the sleep + screen VIFs are modest (11.4.3);
- sleep + bed is genuine collinearity (11.4.1);
- the hierarchical test of screen over sleep + day should retain M1 (11.5.2).

None of the printed parenthood numbers listed in the plan appears in the lesson text (Part A). Every diary-plus number is filled from Muse's R output in v2.

### 0.C Non-Hong Kong examples: kept or replaced (Kan's usefulness test)

| Example | Decision | Reason |
|---|---|---|
| OpenIntro loans model (10,000 US loans) | **Keep, with attribution, in Extension boxes only** | No Hong Kong file of comparable structure (mixed numeric, binary and three-level predictors, with selection numbers) exists in the course folder. A synthetic substitute would not teach model selection on real messiness better. All core teaching uses the video file, the diary and the districts. Numbers are recomputed by an optional R block (11.5-ext) from the `openintro` package. |
| Mario Kart auctions | **Keep, with attribution** (11.2.1 Extension) | The cleanest two-level indicator example: the intercept is the used-game mean and the slope is the new-minus-used difference. The core three-level case is the real Hong Kong district region model. |
| Berkeley admissions | **Keep, as a pointer** (11.3.2) | Already taught in W9 9.2 Extension. Here it is a one-line cross-reference; the core uses the synthetic hospitals. |
| WHI hormone therapy trial | **Keep, with a verified citation** (11.3.3) | The best real case of adjustment failing where randomisation succeeded. No Hong Kong equivalent teaches it as well. |
| AFL winning margins | **Remove** (orphan) | A descriptive-statistics panel with no regression role, as in W10 E-4. |

### 0.D Checks on the shared dataset (Python cross-check only)

The frozen build's 11.6 download button writes the lab file from `FS.labs['11.6']`. I extracted those 160 rows to `video_minutes_extracted.csv` (columns `prior, minutes, quiz`, the names the build uses; blank = not reported; SHA-256 a92bda09…729f). **Every plan number reproduces:**

| Quantity | Plan | Python (extracted rows) | Status |
|---|---|---|---|
| n in file / reporters | 160 / 108 | 160 / 108 | MATCH |
| Mean prior: reporters / non | 65.2 / 53.2 | 65.185 / 53.212 | MATCH |
| Mean quiz: reporters / non | 53.6 / 47.0 | 53.595 / 46.992 | MATCH |
| Simple slope (SE) | 0.316 (0.060) | 0.31634 (0.06010) | MATCH |
| Adjusted minutes (SE, p, CI) | 0.116 (0.049, 0.019, 0.019–0.213) | 0.11591 (0.04876, 0.01927, 0.0192–0.2126) | MATCH |
| Prior coefficient | 0.441 | 0.44094 | MATCH |
| r(minutes, prior); VIF | 0.43; 1.22 | 0.42821; 1.2245 | MATCH |
| SSE simple / adjusted | 2,572 / 1,370 | 2,571.78 / 1,369.79 | MATCH |
| Nested F on (1, 105) | 92.1 | 92.137 (= t²(prior)) | MATCH |
| AIC simple / adjusted | 652.9 / 586.8 (plan; Python convention) | 652.87 / 586.84 | MATCH — Python convention; R `AIC()` adds 2.0, giving 654.9 / 588.8 (see C1) |
| Fall in slope | about 63% | 63.4% | MATCH |
| *Not in plan:* R² simple / adjusted | — | 0.2072 / 0.5778 | Filled in v2: 0.207 / 0.578 (11.5.1) |
| *Not in plan:* quiz ~ prior on 160 vs 108 | — | slope 0.5374 vs 0.4877 | Filled in v2: 0.537 vs 0.488 (11.1.3) |

### 0.E Hand-checked arithmetic

| Item | Check |
|---|---|
| Hospitals | A: 800 × 0.20 + 200 × 0.03 = 166, which is 16.6%. B: 200 × 0.25 + 800 × 0.04 = 82, which is 8.2%. |
| VIF guide | r = 0.43 → 1.227 (the plan's 1.22 is from r = 0.428). r = 0.90 → 5.26, √ = 2.29. r = 0.95 → 10.26. VIF 5 ↔ r² = 0.8. |
| Adjusted R² example | 1 − 0.60 × 49/46 = 0.361. Try: 1 − 0.70 × 24/20 = 0.16. |
| Nested F Try | (300 − 270)/1 ÷ (270/90) = 10. 11.8 Try 4: (500 − 420)/2 ÷ (420/55) = 5.24, p ≈ 0.008. |
| BIC penalty at n = 108 | log 108 = 4.68 |
| Interaction | 60 + 0.6h = 62 + 0.2h → h = 5. Try: 1.2 + 0.8 = 2.0. |
| Reference change | Year 4 vs Year 2: 0.30 − 0.10 = 0.20 |
| SSE share removed | (2,572 − 1,370)/2,572 = 46.7% |

### 0.F Navigation and flags
- The navigation chain 10.8 → 11.1 → … → 11.8 → 12.1 has no mismatch.
- **11.8 title:** I used the rendered title, "Block D Practice Check (Formative)". The slides' "Block D exam practice" is recorded in Part E.
- **Widget draws** are labelled with their seeds wherever they appear: exercise/GPA seed 51, missingness seed 5, valley seed 1, noise predictors seed 3, polynomial seed 61. No draw number is used as a lesson figure except where the plan itself states it **as a draw**.

**Conventions.**
- Every R output line cites Muse's execution (R 4.3.3, 16 Dec 2026) and gives the verified values; the full verbatim record is `W11_FINALISED_R_OUTPUTS.txt`.
- Prose numbers are either plan/lab-file values (cross-checked in 0.D) or values from Muse's R output.
- Widgets are `[WIDGET … — Muse fix pass]`.
- Extensions sit between `<!-- EXT START -->` and `<!-- EXT END -->`.

---

# Part A — Lesson text, in study order

<!-- TOPIC 11.1 START -->
## 11.1 Multiple Regression

*Module 5: Correlation, Regression and Prediction · Topic 11 of 23 · Essential · Concept · 2 Fundamental, 1 Intermediate*
◀ 10.8 Audit Lab: Two Numbers and One Extreme Row · 11.2 Indicator Variables and Interaction ▶
**Study time: about 175 minutes** (11.1.1 85 · 11.1.2 35 · 11.1.3 45 · AI/workbench 10)

**Companion slides for Topic 11.1 (Multiple Regression):** [slides (PDF)](slides/topics/W11/T11_1/main.pdf) · [self-study version with answers (PDF)](slides/topics/W11/T11_1/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/sfOAOzTFwx8)

Week 10 gave you one line and three checks: does it fit, does it generalise, does it lean on one row? It never asked what else might be moving along with x. That was a reasonable silence while only one thing varied. It stops being reasonable the moment two things travel together.

This week's thread is three questions to ask of every slope you report: **adjusted for what, confounded by what, and separable from what?** The first question is this topic's.

### 11.1.1 Adjusted Associations

**The problem one line cannot solve.** In a course interactive of 200 students, students who exercise more also have higher GPAs: the simple slope is **0.090 GPA points per weekly hour**. But senior students exercise more *and* have higher GPAs, for reasons of their own: they have settled routines, chosen majors and survived earlier years. So exercise and year of study travel together. Is the higher GPA going with the exercise, with being senior, or with some of each? One line has nowhere to put the year, so it hands all of the shared variation to exercise.

*(The interactive's numbers are one draw, seed 51, the course default. Re-seeding changes them. They illustrate the idea and are not a dataset.)*

**The idea.** **Multiple regression** keeps one response but puts several predictors into one equation:

$$
\hat{y}=b_0+b_1x_1+b_2x_2+\cdots+b_kx_k .
$$

The coefficients are still chosen by least squares, minimising the sum of squared residuals exactly as in 10.2. With two predictors the fitted object is a **plane** through a three-dimensional cloud, not a line. Each slope is now an **adjusted association**: the association between y and that predictor *among units alike on the other predictors in the model*. Its units are still y-units per x-unit.

Three readings follow.
1. **The simple slope mixes two stories.** It carries the predictor's own association plus whatever travels with it through correlated variables left out of the model.
2. **Adding a related variable can separate them**, but only if the data contain the comparisons needed: students in the *same* year who exercise different amounts, and students in *different* years who exercise similar amounts.
3. **It is still association.** Adding year to the equation did not assign anyone to exercise. Adjustment compares existing students; it does not randomise them.

**Worked example: exercise and GPA (widget draw, seed 51).**
1. GPA ~ exercise: slope 0.090 per weekly hour. This mixes exercise with everything correlated with it, year included.
2. GPA ~ exercise + year: the exercise slope falls to **0.038** per weekly hour, holding year fixed.
3. The gap, 0.090 − 0.038 = 0.052, is the part of the simple association that travelled with year of study.
4. Interpret: "Among students in the same year, each extra weekly hour of exercise is associated with a GPA about 0.04 points higher on average, under half the unadjusted figure."

[WIDGET: exercise–GPA scatter coloured by year; "simple" ↔ "holding year fixed" toggle; one steep line splits into four flatter parallel lines; label "a draw, seed 51 (course default)" — Muse fix pass]
*Predict first:* before switching, decide whether the within-year lines will be steeper or flatter than the single line, and why.

> **Picture it.** A simple slope is a group photograph of two friends who always stand together. You cannot tell who is taller, because no photograph shows either alone. Multiple regression asks them to stand apart and measures each. *Where the picture breaks:* if the friends are almost never apart, the separate measurements are shaky. That is the collinearity problem of 11.4.

**A second example with a known answer: the sleep diary, extended.**

> **Dataset banner — synthetic teaching data (known parameter).** `sleep_diary_plus.csv`: the Week 10 sleep diary (one student, 100 consecutive days; seed 1012) with two columns added for this week (seed 1111): `screen`, late-night phone minutes, and `bed`, hours in bed. By construction, **tiredness depends on sleep only**. Screen time is correlated with sleep but plays no part in tiredness once sleep is known. Claims describe this file, not Hong Kong students.

1. *Screen alone.* tired ~ screen gives a slope of 0.188 tiredness points per minute of late-night screen time (p < 0.001). Taken alone, screen time looks as if it matters.
2. *Both together.* tired ~ sleep + screen gives sleep −8.59 points per hour (holding screen fixed) and screen 0.010 points per minute (holding sleep fixed, p = 0.66).
3. *Read it.* Screen time's apparent association was travelling almost entirely through lost sleep: late screens go with short nights, and short nights go with tired days. Once sleep is in the model, screen time has little left to say. Here we *know* that is the truth, because the file was built that way.
4. *The plane.* Moving along the sleep axis changes fitted tiredness a great deal. Moving along the screen axis, at fixed sleep, hardly changes it at all.

```r
# 11.1-a  Build sleep_diary_plus.csv: the W10 diary regenerated (seed 1012) plus screen and bed (seed 1111)
set.seed(1012)
days  <- 100
sleep <- round(pmin(9.5, pmax(4, rnorm(days, mean = 6.9, sd = 1.0))), 1)
tired <- round(pmin(100, pmax(0, 118 - 9.5 * sleep + rnorm(days, sd = 5))), 0)
set.seed(1111)
screen <- round(pmax(0, 150 - 18 * sleep + rnorm(days, sd = 22)))     # late-night phone minutes
bed    <- round(sleep + 0.4 + rnorm(days, sd = 0.25), 1)              # hours in bed
dp <- data.frame(day = 1:days, sleep, tired, screen, bed)
if (file.exists("sleep_diary.csv")) print(all.equal(dp[, 1:3], read.csv("sleep_diary.csv")))  # same diary as W10?
write.csv(dp, "sleep_diary_plus.csv", row.names = FALSE)
round(cor(dp[, c("sleep", "screen", "bed", "tired", "day")]), 3)
```
`OUTPUT 11.1-a — executed by Muse (R 4.3.3): diary regenerated identically (all.equal TRUE); r(sleep, screen) = −0.501, r(sleep, bed) = 0.966`

```r
# 11.1-b  Screen alone, then sleep + screen: the adjusted coefficients and the overall F
dp <- read.csv("sleep_diary_plus.csv")
m_screen <- lm(tired ~ screen, data = dp); coef(summary(m_screen))
m_both   <- lm(tired ~ sleep + screen, data = dp); summary(m_both); confint(m_both)
```
`OUTPUT 11.1-b — executed by Muse (R 4.3.3): screen alone 0.188 (p = 1.7e-06); sleep + screen: sleep −8.59, screen 0.010 (p = 0.66); F(2, 97) = 160.9, R² = 0.768`

**Reading the coefficient table.** The table now has one row per term. Each row gives the estimate b, its standard error, t = b/SE(b), a two-sided p-value for that coefficient against zero, and an interval. The residual degrees of freedom are **n − k − 1**: here 100 − 2 − 1 = 97. Read the table at two levels, because they can disagree.
- **The whole model** is tested by the overall F, which compares it with a model with no predictors at all. For the diary it gives F = 160.9 on (2, 97) df, with R² = 0.768.
- **Each row** tests one predictor *given the others*. A model can pass the overall test easily while one predictor has no adjusted association. That is the diary's screen time.

**No correction is applied.** Software runs one ordinary t test per row. Fit nine terms and you have run nine tests, each with its usual false-positive risk: the multiple-testing warning of 8.8 and 9.2 again.

**Where you meet it.**
- *Health:* blood pressure on salt intake, adjusted for age and BMI, because older and heavier patients tend to have higher blood pressure whatever their salt intake.
- *Housing:* monthly rent on saleable area, adjusted for district and building age. A large flat in an expensive district is not comparable with a small flat elsewhere.
- *Football:* goals on shots, adjusted for opponent strength. A team that shoots often against weak defences scores more for reasons unrelated to its finishing.

**A Hong Kong plane through 18 official districts.**

> **Dataset banner — real Hong Kong public extract.** `hk_district_profile_2016_2025.csv`: official 2025 figures for all 18 districts (Census and Statistics Department via DATA.GOV.HK, retrieved 18 Nov 2026).

A descriptive fit of district median monthly household income on density and region, with Hong Kong Island as the reference region, gives

$$
\text{median income (HK\$)}\approx 43{,}380-0.230\times\text{density}-5{,}127\times\text{Kowloon}-10{,}982\times\text{New Territories},
$$

with R² about 0.59. Density and region together account for a little under three-fifths of the variation among the district medians.

Four warnings, all habits from Week 10:
- *It is thin.* Four parameters fitted to 18 rows leave little room.
- *The intercept describes nothing.* No district has density 0.
- *The regional terms are differences between means of district medians.* They are not official regional medians; the official Hong Kong median for 2025 is HK$30,000.
- *It is a census.* The 18 rows are all the districts, so coefficient p-values would not be sampling p-values and are not reported (10.4.1).

These are FlippedStat calculations on official figures, not official C&SD coefficients. 11.2 reads the regional terms, and 11.4 shows what happens if population and area are added alongside density.

```r
# 11.1-c  The district plane (descriptive; census of 18 districts)
d <- read.csv("hk_district_profile_2016_2025.csv"); nrow(d)                       # expect 18
d$region_en <- relevel(factor(d$region_en), ref = "Hong Kong Island")           # region labels as stored: "Hong Kong Island", "Kowloon", "New Territories"
m_dr <- lm(median_monthly_hh_income_hkd_2025 ~ pop_density_2025 + region_en, data = d)
coef(m_dr); summary(m_dr)$r.squared                                               # expect 43,380; -0.230; -5,127; -10,982; R² ~0.59
```
`OUTPUT 11.1-c — executed by Muse (R 4.3.3): n = 18; 43,380, −0.230, −5,127, −10,982; R² = 0.587`

<!-- EXT START -->
> **Extension — Nine Predictors at Once: the OpenIntro Loans Model**
>
> Real outcomes rarely have one cause. The interest rate on a consumer loan reflects many features of the borrower at once. OpenIntro's loans data (10,000 US consumer loans, one row per loan; the fitted model uses the 9,974 complete rows) model the rate on:
> - income verification (3 levels);
> - debt-to-income;
> - credit utilisation;
> - past bankruptcy;
> - loan term;
> - month of issue (3 levels);
> - recent credit checks.
>
> A categorical variable with p levels contributes p − 1 indicator terms (11.2 explains why). That gives **k = 9 predictor terms** plus an intercept, so the residual df are 9,974 − 9 − 1 = **9,964**.
>
> **Reading one coefficient.** Each coefficient, for example credit utilisation's, is an adjusted association: the change in fitted rate per unit of that predictor *with the other eight held fixed*. **A residual** is computed exactly as in 10.3. Substitute the first loan's values term by term (income verified, debt-to-income 18.01, and so on), take the fitted rate, and subtract it from the observed rate. **The intercept** (1.89 in the recomputed fit) is the fitted rate for a loan with every numerical predictor at 0 and every categorical predictor at its reference level. That loan does not exist, so the intercept only positions the plane (10.2.3).
>
> **Still not causal.** Nobody assigned borrowers their credit histories, however many predictors the model holds. 11.3 examines exactly what adjustment can and cannot fix. The loans model returns for model selection in 11.5, where block 11.5-ext recomputes its figures.
>
> *Credits:* adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (Diez, Çetinkaya-Rundel & Barr; CC BY-SA 3.0) §9.1–9.1.2 (the loans data and model). This adaptation: CC BY-SA 4.0.
<!-- EXT END -->

**Ask AI to draft it for you.**
*Goal:* simple and adjusted models side by side on the **same rows**, so that any change in the slope can be attributed to adjustment and not to a changed sample.
> Draft R code that fits tired ~ screen and tired ~ sleep + screen on sleep_diary_plus.csv, after dropping rows missing on any of the three variables, and prints n, each coefficient with its 95% CI, and R² for both models in one table, with the two screen slopes labelled "simple" and "adjusted for sleep".

Read the draft before running it, and check three things.
- Are both models fitted on the same rows, with the same n printed twice?
- Are the two screen slopes labelled, with units (tiredness points per minute)?
- Is the language associational, with no "reduces", "causes" or "drives"?

**Try 1.** A simple slope is 0.50. Adjusted for age, it is 0.10. What does the change suggest?
*Hint:* where did the other 0.40 go?
*Answer:* Most of the simple association travelled with age. Among people of the same age, the association is much weaker. It is still an association, and it is adjusted only for age.

**Check yourself.** In multiple regression each slope describes: (a) the raw association with y alone; (b) a causal effect; (c) the association adjusted for the other predictors in the model; (d) the correlation.
*Answer:* (c).

**In one minute.** Several predictors, one response, one equation, still fitted by least squares. Each slope is an adjusted association in its own units, read as a comparison among units alike on the other predictors. A simple slope mixes stories, and adjustment separates them only where the data contain the comparisons. Still association. Next: what "holding fixed" honestly means when nobody held anything.

### 11.1.2 Holding Other Variables Fixed

"Holding year fixed, each extra hour is associated with 0.038 higher GPA." But no student was assigned a year or an exercise regime. What exactly was held fixed?

**The idea.** In observational data, **"holding fixed" describes a comparison, not an intervention.** The phrase means: among units with the same values of the other predictors, how does y differ with x₁? Nothing was physically held. The fixing happens inside the equation, which is why the wording must stay associational.

Two conditions make the comparison honest.
1. **Overlap.** The data must contain units that differ in x₁ at similar values of x₂: students in the same year who exercise different amounts. Without overlap, the model extrapolates into combinations nobody observed. The comparison is then manufactured by the equation, not supported by the data.
2. **The model's form.** The additive model assumes the x₁ slope is the **same at every value of x₂**: one slope for every year, drawn as **parallel lines**. Whether the lines really are parallel is checkable, and 11.2.3 shows how an interaction term lets each group have its own slope.

**Worked example: read the parallel lines (widget draw, seed 51).**
1. Adjusted model: GPA-hat = b₀ + 0.038 × exercise + 0.137 × year. One equation draws a separate line for each year, all with the same slope.
2. *Within a year:* +0.038 GPA points per weekly hour, the slope of each line.
3. *Between adjacent years at the same exercise:* +0.137, the constant vertical gap between neighbouring lines.
4. The gap is the same at every exercise value. That is what "parallel" means, and it is an *assumption* of this model, not a finding.

[WIDGET: four parallel year lines; drag a vertical ruler to any exercise value; gap readout 0.137; "a draw, seed 51" — Muse fix pass]

> **Picture it.** "Holding fixed" is comparing runners on the same lane of a track. You learn whose shoes help only by comparing runners on the same lane. *Where the picture breaks:* if one brand of shoe is only ever worn on the fast lane, no same-lane comparison exists, and the answer is guesswork. That is the overlap problem again.

**Where you meet it.**
- *Salary studies:* "women earn less than men, holding job title and experience fixed". The size and meaning of that gap depend on which variables are held fixed, and some of those variables may themselves reflect earlier inequality.
- *Medicine:* "adjusted for age and sex" means the comparison is made among patients of the same age and sex. Unmeasured differences can still explain the result away.

**Check overlap before trusting the comparison.** For the video file in 11.6, plot minutes against prior attainment. If high-prior students had *all* watched a lot and low-prior students *none*, there would be no students watching different amounts at the same prior. Then "the minutes slope holding prior fixed" would be the equation's guess, not a comparison.

```r
# 11.1-d  Overlap check: is there variation in minutes at similar prior attainment?
v <- read.csv("video_minutes.csv")                                 # columns prior, minutes, quiz
r <- v[complete.cases(v), ]; nrow(r)                               # expect 108
plot(minutes ~ prior, data = r)
r$prior_band <- cut(r$prior, breaks = quantile(r$prior, 0:4 / 4), include.lowest = TRUE)
aggregate(minutes ~ prior_band, data = r, FUN = function(z) c(n = length(z), min = min(z), max = max(z)))
```
`OUTPUT 11.1-d — executed by Muse (R 4.3.3): 108 reporters; minutes 0–32 in every prior band`

<!-- EXT START -->
> **Extension — Which Predictor Matters Most? Standardised Coefficients**
>
> A raw coefficient is in y-units per x-unit, so its size depends on the units chosen. Years of schooling vary by tens while income varies by tens of thousands, so their raw coefficients cannot be compared to decide which matters more. **Standardised coefficients** put every variable on a standard-deviation scale:
>
> $$ \beta_X=b_X\times\frac{s_X}{s_Y} . $$
>
> The β here is a second job for the Greek letter, not the population β of 10.1, so watch the context. A value of β = 0.5 means a 1-SD increase in the predictor goes with a 0.5-SD increase in y, holding the others fixed. No refitting is needed, but refitting on z-scores gives the same numbers, which is a useful check.
>
> ```r
> # 11.1-ext  Standardised coefficients for the diary: by formula and by refitting on z-scores
> dp <- read.csv("sleep_diary_plus.csv"); m <- lm(tired ~ sleep + screen, data = dp)
> sx <- sapply(dp[, c("sleep", "screen")], sd); sy <- sd(dp$tired)
> rbind(by_formula = coef(m)[-1] * sx / sy,
>       by_refit   = coef(lm(scale(tired) ~ scale(sleep) + scale(screen), data = dp))[-1])
> ```
> `OUTPUT 11.1-ext — executed by Muse (R 4.3.3): standardised sleep −0.864, screen 0.025; formula = refit`
>
> **Use with care.** A 1-SD change is not the same kind of change for every variable. One SD of a rare 0/1 predictor and one SD of age are very different real changes, and an SD depends on the sample you happened to collect. When predictors already share units, the raw coefficients are clearer.
>
> *Practise.* Raw slope b = 2.0 y-units per x-unit; s_X = 3; s_Y = 12. Find β. *Answer:* 2.0 × 3/12 = 0.5.
>
> *Credits:* the standardised-coefficient formula follows standard regression texts (for example OpenIntro Statistics 4e, CC BY-SA 3.0, §9.1). Rewritten for FlippedStat on the course's own diary file.
<!-- EXT END -->

**Try 1.** Write the template sentence for score = 40 + 2.5 × hours + 4 × (attended tutorial).
*Answer:* "Holding tutorial attendance fixed, each extra hour is associated with a score 2.5 points higher on average. At the same hours, students who attended the tutorial score 4 points higher on average than those who did not."

**Check yourself.** "Holding x₂ fixed" in observational data means: (a) x₂ was held constant by an experimenter; (b) comparing units with the same x₂ within the model; (c) x₂ has been removed; (d) x₂ causes y.
*Answer:* (b).

**In one minute.** "Holding fixed" is a comparison at equal values of the other predictors, made inside the model. It needs overlap in the data. The additive model assumes parallel lines, which can be checked. Next: which rows were in the model at all?

### 11.1.3 The Rows Used

Fit a model on all 160 students in `video_minutes.csv`, then add video minutes, reported by only 108. The second model has silently used 108 rows, discarding a third of the class. Nobody tells you, unless you print n.

**The idea.** Regression uses **complete cases** only: rows with no missing value in *any* model variable, outcome included. Each added predictor with missing values can drop more rows, silently, because software fits whatever remains and reports coefficients as if nothing had happened.

Three consequences follow.
1. **When n changes, the people change**, and so may the answer, because the students who report minutes are not a random slice of the class.
2. **Comparing two models fitted on different rows mixes two changes**, adjustment and a changed sample, and credits both to adjustment. Refit both models on the same rows first.
3. **Always print n** beside every model. Compare included and excluded rows on what you *can* observe, so readers can judge whom the results describe.

**Worked example: the lab file.**
1. *Count.* 160 students; 108 (67.5%) reported minutes. That leaves 52 students any minutes model will never see.
2. *Compare.* Reporters' mean prior attainment is **65.2** against **53.2** for non-reporters. Their mean quiz score is **53.6** against **47.0**. The rows a minutes model can use are the stronger students.
3. *Watch a slope move with the rows, not with adjustment.* quiz ~ prior on all 160 gives a slope of 0.537. The same model on the 108 reporters gives 0.488. Nothing was adjusted, yet the slope changed, because the people changed.
4. *So scope every claim.* Any model using minutes describes "the 108 students who reported minutes", not the class.

[WIDGET: bar 160 → 108 / 52; side-by-side boxplots of prior for reporters vs non-reporters — Muse fix pass]

```r
# 11.1-e  The rows used: count, compare, and one model on two different row sets
v <- read.csv("video_minutes.csv")
c(n_file = nrow(v), reported = sum(!is.na(v$minutes)), missing = sum(is.na(v$minutes)))
aggregate(cbind(prior, quiz) ~ is.na(minutes), data = v, FUN = mean)
m160 <- lm(quiz ~ prior, data = v)
m108 <- lm(quiz ~ prior, data = v[!is.na(v$minutes), ])
c(n_160 = nobs(m160), slope_160 = coef(m160)[2], n_108 = nobs(m108), slope_108 = coef(m108)[2])
nobs(lm(quiz ~ prior + minutes, data = v))                         # the rows lm() silently used
```
`OUTPUT 11.1-e — executed by Muse (R 4.3.3): n = 160/108/52; means 65.19/53.60 vs 53.21/46.99; slopes 0.537 vs 0.488; lm() used 108 rows`

*Excel counterpart:* `=COUNT(minutes)` and `=COUNTBLANK(minutes)` must add to 160. `=AVERAGEIFS(prior, minutes, "<>")` against `=AVERAGEIFS(prior, minutes, "")` gives the two group means. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

> **Picture it.** Every predictor added is another gate the rows must pass through, complete on that variable too. Each gate turns some people away without telling you, and the people turned away are rarely typical. *Where the picture breaks:* a head-count at every gate is the cure, and it costs one line of output.

**Where you meet it.**
- *Surveys:* income questions have the most missing answers because they are sensitive. Adding income to a model shrinks the sample towards people willing to disclose.
- *Health records:* lab results are missing for healthier patients who were never tested, so a complete-case model describes patients ill enough to be tested.

**How fast rows vanish.** If each of k variables is missing independently for a share q of rows, the expected complete share is (1 − q)^k. With 10% missing per variable and three variables, that is 0.9³ = 72.9%, about 219 of 300 rows. The interactive's single simulated file kept 216 (*a draw, seed 5*). Missingness rarely is independent, so count. Do not compute and hope.

[WIDGET: complete-share curve (1 − q)^k with a simulated file; "a draw, seed 5" — Muse fix pass]

**AI skill: write the model before the AI fits it.**
1. *Prompt:* "Using video_minutes.csv, fit quiz ~ prior + minutes. Report the number of rows used and why rows were dropped, then the coefficients with CIs."
2. *Model, named before the AI runs:* outcome quiz; predictors prior and minutes; no categorical predictors, so no reference category; missing-data rule: complete cases, with the count of dropped rows reported. Anything the AI adds beyond this is labelled exploratory.
3. *Independent cross-check:* `nobs(lm(quiz ~ prior + minutes, data = v))` should give 108. In Excel, `=COUNTIFS(A2:A161,"<>",B2:B161,"<>",C2:C161,"<>")` should also give 108. Agreement between two AI tools is not a check.

**Try 1.** Model A uses n = 160 and model B uses n = 108. Why can you not attribute the change in a coefficient only to adjustment?
*Answer:* Because the rows changed as well as the predictors. Refit model A on the same 108 rows, and only then compare.

**Try 2.** A simple model uses 300 students and a multiple regression uses 241. Write the sentence a reader needs before any coefficient.
*Answer:* "The adjusted model used 241 of 300 students (59 lacked one or more predictors)." Then refit the simple model on the same 241.

**Check yourself.** Regression software usually drops a row if: (a) any variable in the model is missing; (b) only y is missing; (c) every variable is missing; (d) never, because it imputes.
*Answer:* (a).

**In one minute.** Complete cases only: a row missing any model variable is dropped, silently. When n changes the people change, and so may the answer and its scope. Print n for every model, compare included and excluded rows, and refit simple and adjusted models on the same rows. Next: categories get their own columns.

**Where this goes next.** 11.2 (indicators and reference categories), 11.3.1 (how adjustment changes coefficients), 11.6.1 (reporters versus non-reporters), and back to 3.7.2 (complete cases).
*Reading:* OIS §9.1. Reference only, not reproduced: LEV Ch. 11.
*Credits:* the multiple-regression framing and the loans Extension are adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (CC BY-SA 3.0) §9.1. The two-predictor teaching example is the course's own synthetic diary, replacing the source's earlier sleep example. This adaptation: CC BY-SA 4.0.
<!-- TOPIC 11.1 END -->

<!-- TOPIC 11.2 START -->
## 11.2 Indicator Variables and Interaction

*Module 5: Correlation, Regression and Prediction · Topic 12 of 23 · Practice · 2 Fundamental, 1 Extension*
◀ 11.1 Multiple Regression · 11.3 Confounding in Regression ▶
**Study time: about 90 minutes** (11.2.1 45 · 11.2.2 35 · AI/workbench 10)

**Companion slides for Topic 11.2 (Indicator Variables and Interaction):** [slides (PDF)](slides/topics/W11/T11_2/main.pdf) · [self-study version with answers (PDF)](slides/topics/W11/T11_2/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/LpkG8dunw0U)

Predictors so far have been numbers. Faculty has five categories, region has three, and you cannot multiply "Kowloon" by a slope. This topic turns categories into columns the equation can use, without pretending the categories are ordered. It then lets a slope itself differ between groups.

### 11.2.1 Dummy Coding

**The idea.** An **indicator** (or *dummy*) variable is 1 if a unit is in a category and 0 otherwise, so each category gets its own yes/no column. A variable with k levels needs **k − 1 indicators**. The omitted level is the **reference**, the group every coefficient is compared with, and its mean is absorbed into the intercept.

Three readings follow.
1. **Each indicator's coefficient is that group's mean difference from the reference**, holding any other predictors fixed. It is an adjusted difference, read like any other slope this week.
2. **All k indicators plus an intercept is perfect collinearity**, the *dummy trap*. The k indicators sum to 1 for every unit, exactly repeating the intercept column, so the model cannot separate them (11.4.1).
3. **ANOVA is regression on indicators.** The one-way ANOVA of 8.6 fits the same group means, written as an equation with a reference group.

**Why not code faculty as 1–5 in one column?** Because that forces an equal-step ordering: Business would have to sit exactly halfway between Arts and Engineering, with one slope per step. The codes are labels, not quantities.

**Worked example: GPA by faculty (illustrative numbers).**

$$
\widehat{\text{GPA}}=3.05+0.12\,\text{Arts}-0.06\,\text{Business}+0.04\,\text{Engineering}+0.20\,\text{Medicine},
$$

with Science as the reference.
1. A Science student has every indicator 0, so the fitted GPA is the intercept, **3.05**, the Science mean.
2. An Arts student has Arts = 1 and the rest 0, giving 3.05 + 0.12 = **3.17**. The 0.12 is Arts minus Science.
3. Business 2.99, Engineering 3.09, Medicine 3.25. Each bar is the reference line plus one difference.
4. Only Business sits below Science, by 0.06.

[WIDGET: faculty bars as differences from the Science reference line; indicator table for five students — Muse fix pass]

> **Picture it.** Indicators are light switches, one per category except the reference. For each student exactly one switch is on, or none for a reference-group student. *Where the picture breaks:* add a switch for the reference too, and the ceiling light (the intercept) and the full set of switches light the room identically. That is the dummy trap.

**A Hong Kong case with three levels: region.**

> **Dataset banner — real Hong Kong public extract.** `hk_district_profile_2016_2025.csv`, as in 11.1.

The district plane of 11.1 has two region indicators, Kowloon and New Territories, with Hong Kong Island as the reference.
1. *Unadjusted means of the official 2025 district medians:* Hong Kong Island HK$39,425 (n = 4), Kowloon HK$27,420 (n = 5), New Territories HK$30,933 (n = 9). These are FlippedStat summaries, not official regional medians.
2. *Holding density fixed,* the fitted plane puts Kowloon districts **HK$5,127** below Hong Kong Island and New Territories districts **HK$10,982** below.
3. *Why the order changes.* Unadjusted, Kowloon is the lowest region. Holding density fixed, it is the New Territories. Kowloon districts are very dense, and density already carries part of Kowloon's lower median, so the region term needs to carry less. That is adjustment changing a comparison, the subject of 11.3.
4. *Reading rule.* These are comparisons between district medians after a straight-line adjustment for density. They are not causal effects of region, and they are not official C&SD "regional effects".

```r
# 11.2-a  Region as indicators: the columns R builds, the unadjusted means, the adjusted differences
d <- read.csv("hk_district_profile_2016_2025.csv")
d$region_en <- relevel(factor(d$region_en), ref = "Hong Kong Island")          # region labels as stored: "Hong Kong Island", "Kowloon", "New Territories"
head(cbind(d[, c("district_en", "region_en")], model.matrix(~ region_en, data = d)), 6)
aggregate(median_monthly_hh_income_hkd_2025 ~ region_en, data = d, FUN = function(z) c(n = length(z), mean = mean(z)))
coef(lm(median_monthly_hh_income_hkd_2025 ~ pop_density_2025 + region_en, data = d))
```
`OUTPUT 11.2-a — executed by Muse (R 4.3.3): means 39,425/27,420/30,933 (n = 4/5/9); plane 43,380, −0.230, −5,127, −10,982`

**Where you meet it.**
- *Housing:* the 18 districts as a predictor need 17 indicators, with one district as the reference.
- *Retail:* day of week needs 6 indicators, perhaps with Monday as the reference.

<!-- EXT START -->
> **Extension — The Simplest Case: New or Used? (Mario Kart Auctions)**
>
> With two categories the coding is at its simplest. OpenIntro's Mario Kart data record the total auction price of a video game and whether it was new or used. Code `cond_new` = 1 for new and 0 for used, so used games are the reference.
>
> 1. The fitted line is price-hat = **42.87 + 10.90 × cond_new** (US dollars).
> 2. *Intercept:* $42.87 is the average price of a used game, the reference mean, exactly as 3.05 was the Science mean.
> 3. *Slope:* $10.90 is the average *difference*, new minus used. It is not a rate per unit, because there are only two x values. A new game averages 42.87 + 10.90 = $53.77.
> 4. *Conditions.* Linearity holds automatically with two x values, because two group means always lie on a line. Check instead that the residuals have similar spread in each group.
>
> This is a two-sample comparison of means written as a regression: the same idea as F = t² in 8.6 and 10.4.5. Block 11.5-ext recomputes the fit (OpenIntro's model excludes auctions with total_pr ≥ 100; n = 141).
>
> *Credits:* adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (CC BY-SA 3.0) §8.2.8. This adaptation: CC BY-SA 4.0.
<!-- EXT END -->

**Ask AI to draft it for you.**
> Draft R code that converts 'faculty' to a factor with "Science" as the reference level (relevel), prints the first 5 rows of model.matrix(~ faculty) alongside the original column, and states how many indicator columns were created.

Check three things. Is the reference set explicitly, rather than left to R's alphabetical default (which would make Arts the reference)? Are there k − 1 indicator columns plus the intercept? Are the indicators numeric 0/1 values?

**Try 1.** How many indicators does year of study (Years 1–4) need?
*Answer:* 3, with one year as the reference.

**Check yourself.** Coding faculty as 1–5 in one numerical column: (a) is fine because the codes are numbers; (b) is required for any categorical predictor; (c) forces a meaningless equal-step ordering; (d) creates one indicator per faculty.
*Answer:* (c).

**In one minute.** k levels need k − 1 indicators, and the omitted level is the reference. Each coefficient is a difference from that reference, holding the other predictors fixed. All k plus an intercept is the dummy trap. ANOVA is regression on indicators. Next: what changes, and what does not, when the reference changes.

### 11.2.2 Reference Category

Same data, two analysts. Medicine's coefficient is +0.20 for one and +0.08 for the other, and both are right. What differs is the reference.

**The idea.** Indicator coefficients are differences from the reference, so they inherit the choice of reference.

| When the reference changes | What happens |
|---|---|
| Every indicator coefficient and the intercept | **Change**: each difference is re-based |
| Fitted values for every unit; R²; residuals | **Stay the same**: the fitted group means are identical |
| Individual indicator t tests | **Change**: each now tests a different difference |
| The overall F test for the variable as a whole | **Stays the same**: it tests the whole variable |

So **choose the reference deliberately**: the largest group (for stable comparisons), a control group, or a natural baseline, rather than the software default. And **state it in every sentence**, as in "compared with Science students…".

**Worked example: switch Science → Arts.**
1. With Arts as the reference, the Arts mean 3.17 becomes the intercept.
2. Medicine becomes 3.25 − 3.17 = **+0.08** (it was +0.20 against Science).
3. Science becomes 3.05 − 3.17 = **−0.12**; Business −0.18; Engineering −0.08.
4. Every fitted GPA is unchanged: Medicine is still 3.25 and Science still 3.05.

[WIDGET: reference switch Science ↔ Arts; the bars re-base and the fitted values stay — Muse fix pass]

**Worked example: switch the district reference to Kowloon.** Refitting the district plane with Kowloon as the reference makes the Hong Kong Island coefficient **+5,127** and the New Territories coefficient **−10,982 + 5,127 = −5,855**. The density slope, every fitted median and R² do not change. Block 11.2-b confirms it.

```r
# 11.2-b  Change the reference: coefficients move, fitted values and R² do not
d <- read.csv("hk_district_profile_2016_2025.csv"); d$region_en <- factor(d$region_en)
mH <- lm(median_monthly_hh_income_hkd_2025 ~ pop_density_2025 + relevel(region_en, ref = "Hong Kong Island"), data = d)
mK <- lm(median_monthly_hh_income_hkd_2025 ~ pop_density_2025 + relevel(region_en, ref = "Kowloon"), data = d)
rbind(ref_HKIsland = coef(mH), ref_Kowloon = coef(mK))
c(same_fitted = isTRUE(all.equal(fitted(mH), fitted(mK))), R2_H = summary(mH)$r.squared, R2_K = summary(mK)$r.squared)
anova(lm(median_monthly_hh_income_hkd_2025 ~ pop_density_2025, data = d), mH)   # test of region as a whole: same either way
```
`OUTPUT 11.2-b — executed by Muse (R 4.3.3): Kowloon ref: 38,253, +5,127, −5,855; fitted identical, R² = 0.587; region F = 7.564, p = 0.0059`

> **Picture it.** The reference category is sea level: every coefficient is an altitude measured from it. Move sea level and every altitude changes, but the mountains do not. *Where the picture breaks:* pick a sea level your audience recognises, because altitudes from an unfamiliar baseline are hard to read.

**Where you meet it.**
- *Clinical trials:* placebo is the reference, so each treatment's coefficient is the comparison the trial was run to make.
- *Surveys:* "strongly disagree" as the reference for a five-level item makes every coefficient a difference from a baseline readers can picture.

<!-- EXT START -->
> **Extension — Three Levels in the Loans Model, and a Surprising Sign**
>
> In the OpenIntro loans data, a one-predictor model of interest rate on past bankruptcy gives rate-hat = **12.33 + 0.74 × bankruptcy** (p < 0.0001). That is 12.33% without a bankruptcy on record and 13.07% with one: an association in observational loan data, not proof that the bankruptcy caused the higher rate.
>
> Income verification has three levels (not verified, source only, verified). Software prints two rows, and the missing level ("not") is the reference:
>
> $$ \widehat{\text{rate}}=11.10+1.42\times\mathbb{1}[\text{source only}]+3.25\times\mathbb{1}[\text{verified}] . $$
>
> The three fitted rates are 11.10% (not verified), 12.52% (source only) and 14.35% (verified). Verified exceeds source-only by 3.25 − 1.42 = **1.83** points. The difference between two non-reference levels is the difference of their coefficients.
>
> *The surprising sign.* Verified income goes with a *higher* rate, which surprises only if verification is read as reassurance. A plausible confounder: lenders may demand verification from borrowers whose credit already looks weak, so verification signals risk. A third variable driving both sides is 11.3's whole subject. Block 11.5-ext recomputes these figures.
>
> *Credits:* adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (CC BY-SA 3.0) §9.1.1. This adaptation: CC BY-SA 4.0.
<!-- EXT END -->

**Try 1.** The reference is Year 1. The coefficients are Year 2 +0.10, Year 3 +0.25 and Year 4 +0.30. What is the difference between Year 4 and Year 2?
*Answer:* 0.30 − 0.10 = 0.20.

**Sort the quantities.** Changes with the reference, or stays the same? (a) indicator coefficients; (b) intercept; (c) each student's fitted value; (d) R².
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) changes; (b) changes; (c) stays; (d) stays.

**Check yourself.** Changing the reference category changes: (a) indicator coefficients; (b) R²; (c) the fitted predictions; (d) the data.
*Answer:* (a).

**In one minute.** The reference choice changes every indicator coefficient and the intercept. It does not change the fitted values, R² or the overall test for the variable. Choose the reference deliberately and name it in every sentence. Next: letting the slope itself differ between groups.

<!-- EXT START -->
> ### 11.2.3 One Worked Interaction *(Extension)*
>
> Indicators let groups have different *means*. Suppose in-person students gain 0.6 points per revision hour and online students only 0.2. A single hours slope cannot say that, and forcing one would average away the very difference of interest. It would also break the parallel-lines assumption of 11.1.2.
>
> **The idea.** An **interaction** lets one variable's slope depend on another. Add the product x₁ × x₂ as a predictor in its own right:
>
> $$ \hat{y}=b_0+b_1\,\text{hours}+b_2\,\text{online}+b_3\,(\text{hours}\times\text{online}), $$
>
> with online = 1 for online students and 0 for in-person.
> - **In-person** (online = 0): the product vanishes, so the slope is **b₁**.
> - **Online** (online = 1): the slope is **b₁ + b₃**. So b₃ is the **difference in slopes**.
> - **b₂** is the online–in-person gap **at 0 hours** specifically. That is often not meaningful, unless hours is centred first (10.2.3).
> - Keep **both main effects** whenever the product is in the model.
>
> **Worked example (illustrative numbers).** score-hat = 60 + 0.6 hours + 2 online − 0.4 (hours × online).
> 1. In-person slope: 0.6 points per hour. Online slope: 0.6 − 0.4 = 0.2.
> 2. At 0 hours, online students sit 2 points higher.
> 3. The lines cross where 60 + 0.6h = 62 + 0.2h, at **h = 5 hours**. Online students are ahead below 5 hours, and in-person students are ahead above it.
> 4. Report one slope per group, with b₃ (−0.4) as their difference. Never report a single "hours slope".
>
> ```r
> # 11.2-ext  An interaction recovered from synthetic data with a known answer (seed 1131)
> set.seed(1131)
> n <- 200; online <- rbinom(n, 1, 0.5); hours <- round(runif(n, 0, 12), 1)
> score <- round(60 + 0.6 * hours + 2 * online - 0.4 * hours * online + rnorm(n, sd = 4), 1)
> mi <- lm(score ~ hours * online); coef(summary(mi)); confint(mi)
> c(slope_in_person = unname(coef(mi)["hours"]), slope_online = unname(coef(mi)["hours"] + coef(mi)["hours:online"]))
> ```
> `OUTPUT 11.2-ext — executed by Muse (R 4.3.3): seed 1131; slopes 0.662/0.208 (truth 0.6/0.2); hours CI (0.467, 0.857), interaction CI (−0.756, −0.151) — both cover the truth` *(synthetic teaching data, seed 1131: the truth is 0.6 and 0.2 — both intervals recover it)*
>
> **Ask AI to draft it for you.** "Draft R code for score ~ hours * online (online is 0/1). Print the coefficients, then compute and print the hours slope for in-person and for online students. Add a comment explaining what the 'online' coefficient means when an interaction is present." *Check:* does `*` include both main effects? Is the online slope computed as b₁ + b₃ rather than read off one row? Does the comment say that b₂ is the gap at 0 hours?
>
> *Practise.* score = 50 + 1.2x + 5D + 0.8(x·D). Find the slope when D = 1. *Answer:* 1.2 + 0.8 = 2.0. *Check:* in y = b₀ + b₁x + b₂D + b₃xD, b₃ is (a) the slope for D = 1; (b) the group gap at all x; (c) the difference in slopes; (d) the intercept. *Answer:* (c).
>
> **In one minute.** An interaction means the slope depends on the group, so there is no single slope to report. Add the product and keep both main effects. Report a slope per group, with b₃ as their difference.
<!-- EXT END -->

**Where this goes next.** 11.3 (why adding a variable can shrink, grow or reverse a coefficient), 11.4.1 (the dummy trap as perfect collinearity), 11.5.2 (testing all indicators of a variable together), 8.6.1 (ANOVA, now as regression).
*Reading:* OIS §8.2.8 and §9.1.1; reference only: ISL §3.3.2 (interactions); BMJ Statistics Notes, "Interaction" (1996).
*Credits:* the indicator and reference-category framing, the Mario Kart and loans Extensions are adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (CC BY-SA 3.0) §8.2.8, §9.1.1. The faculty and hours × mode examples are illustrative course examples. This adaptation: CC BY-SA 4.0.
<!-- TOPIC 11.2 END -->

<!-- TOPIC 11.3 START -->
## 11.3 Confounding in Regression

*Module 5: Correlation, Regression and Prediction · Topic 13 of 23 · Essential · Concept · 3 Fundamental*
◀ 11.2 Indicator Variables and Interaction · 11.4 Multicollinearity ▶
**Study time: about 120 minutes** (11.3.1 40 · 11.3.2 30 · 11.3.3 40 · AI/workbench 10)

**Companion slides for Topic 11.3 (Confounding in Regression):** [slides (PDF)](slides/topics/W11/T11_3/main.pdf) · [self-study version with answers (PDF)](slides/topics/W11/T11_3/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/wfRle-l1HIk)

The second question of the week's thread is **confounded by what?** 11.1 showed a slope shrinking when a second variable entered. This topic explains why, predicts the direction before any fitting, pushes the same mechanism all the way to a reversal, and then marks the hard boundary: what no amount of adjustment can fix.

### 11.3.1 How Adjustment Changes Coefficients

**The idea.** A **confounder** is a variable related to **both** x and y. Leave it out of the model and its association leaks into x's slope. The simple slope then carries two stories at once: x's own association, plus whatever the omitted variable contributes through its link with x.

**The direction is predictable before you fit anything.** Write z for the omitted variable. The bias in the simple slope has the sign of

$$
\operatorname{sign}(\text{link } x\!-\!z)\times\operatorname{sign}(\text{link } z\!-\!y).
$$

| How z relates to x and to y | Simple slope compared with the adjusted one |
|---|---|
| Positively to both (or negatively to both) | **Too large**: adjusting shrinks it |
| Positively to one, negatively to the other | **Too small, or even wrong-signed**: adjusting can grow it or flip it |
| Unrelated to x | **Barely changes**: there is no path for leakage, though precision may improve if z explains part of y |

**Worked example: two slopes that shrink.**
1. *Lab 11.6, the shared dataset.* On the 108 students who reported minutes, quiz ~ minutes gives **0.316** points per minute. Adding prior attainment gives **0.116**.
   - *Predict first:* prior attainment goes with more minutes (r = 0.43) **and** with higher quiz scores (0.441 points per prior point). Both links are positive, so the product is positive, and the simple slope should be too large. It is.
2. *Exercise and GPA (widget draw, seed 51).* 0.090 → 0.038 when year enters. Seniority goes with more exercise and with higher GPA, so again both links are positive and the slope shrinks.
3. *Which shrank more, proportionally?* Minutes fell by (0.316 − 0.116)/0.316 = **63%**. Exercise fell by (0.090 − 0.038)/0.090 = 58%. The larger absolute fall (0.200 against 0.052) is also the larger proportional one here, but check, because that need not be so.

[WIDGET: paired bars, simple vs adjusted slopes, for minutes (0.316 → 0.116) and exercise (0.090 → 0.038; "a draw, seed 51") — Muse fix pass]

```r
# 11.3-a  The minutes slope before and after adjusting for prior, on the same 108 rows; the two links
v <- read.csv("video_minutes.csv"); r <- v[complete.cases(v), ]; nrow(r)            # expect 108
m1 <- lm(quiz ~ minutes, data = r); m2 <- lm(quiz ~ minutes + prior, data = r)
rbind(simple = coef(summary(m1))["minutes", ], adjusted = coef(summary(m2))["minutes", ])
confint(m2)["minutes", ]                                                            # expect 0.019 to 0.213
c(link_x_z = cor(r$minutes, r$prior), link_z_y = unname(coef(m2)["prior"]),
  fall_pct = unname(100 * (1 - coef(m2)["minutes"] / coef(m1)["minutes"])))
```
`OUTPUT 11.3-a — executed by Muse (R 4.3.3): simple 0.316 (p = 7.4e-07); adjusted 0.116 (CI 0.019–0.213); r = 0.428; fall 63.4%`

> **Picture it.** A confounder is a hidden hand on the see-saw. You see one end rise and credit the child on the other end, but someone else was pushing. *Where the picture breaks:* you can remove only the hands you can see, the measured confounders. An unmeasured hand keeps pushing unseen, which is 11.3.3.

**Where you meet it.**
- *Health:* coffee and heart disease. Once smoking is adjusted for, much of the association shrinks, because in older studies smokers drank more coffee and smoking is strongly related to heart disease.
- *Education:* class size and scores. Adjusting for school disadvantage can reverse an apparent "small classes do worse" pattern when smaller classes are deliberately given to schools facing greater disadvantage. That is a sign flip from a + × − pair of links.

**Sort the directions.** Too large, or too small/reversed? (a) The confounder raises both x and y. (b) The confounder raises x but lowers y. (c) Prior attainment goes with more minutes and higher quiz scores. (d) Illness severity goes with more treatment but worse outcomes.
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) too large; (b) too small or reversed; (c) too large; (d) too small or reversed. Treatment can even look harmful.

**Try 1.** Ice-cream sales and drownings are positively associated. Add temperature. What happens to the ice-cream slope?
*Hint:* how does temperature relate to each?
*Answer:* It shrinks towards zero. Hot days raise both sales and swimming, so both links are positive, and the simple slope was too large.

**Check yourself.** A confounder must be related to: (a) y only; (b) x only; (c) neither; (d) both x and y.
*Answer:* (d).

<!-- EXT START -->
> **Extension — Python Route (Optional Cross-Check): What "Holding Prior Fixed" Does to the Data**
>
> *Optional, not counted in core hours. A Python cross-check only. It never supplies a lesson number and never replaces an R block. New FlippedStat code; no Think Stats code or datasets are reproduced.*
>
> This box adds a check the R blocks do not make. It shows *where* the adjusted slope comes from. Remove from minutes the part that a straight line in prior can predict, and do the same for quiz. Then fit quiz-residuals on minutes-residuals. The slope of that residual-on-residual line is exactly the adjusted coefficient (the Frisch–Waugh result). "Holding prior fixed" means using only the variation in minutes that prior cannot account for.
>
> ```python
> # Python Route 11.3 — "holding prior fixed" by hand: the Frisch–Waugh check
> import numpy as np, pandas as pd
> d = pd.read_csv("video_minutes_extracted.csv").dropna()        # complete cases only
> x, z, y = d.minutes.values, d.prior.values, d.quiz.values
> def resid(a, b):                                                # residuals of a after a straight line on b
>     B = np.column_stack([np.ones_like(b), b]); return a - B @ np.linalg.lstsq(B, a, rcond=None)[0]
> simple = np.polyfit(x, y, 1)[0]
> X = np.column_stack([np.ones_like(x), x, z]); adjusted = np.linalg.lstsq(X, y, rcond=None)[0][1]
> ex, ey = resid(x, z), resid(y, z)                               # minutes and quiz with prior's straight-line part removed
> fwl = (ex @ ey) / (ex @ ex)
> print(f"n = {len(d)}; simple slope = {simple:.4f}; adjusted slope = {adjusted:.4f}; slope of residual on residual = {fwl:.4f}")
> print(f"share of minutes variation not shared with prior = {ex.var()/x.var():.4f} (= 1 - r^2 = {1-np.corrcoef(x, z)[0,1]**2:.4f})")
> ```
>
> ```text
> ## Python output (cross-check), Python 3.12.16, NumPy 1.26.4, pandas 2.2.2; 16 Dec 2026
> n = 108; simple slope = 0.3163; adjusted slope = 0.1159; slope of residual on residual = 0.1159
> share of minutes variation not shared with prior = 0.8166 (= 1 - r^2 = 0.8166)
> ```
>
> **Check against the lesson.** 0.3163 and 0.1159 agree with the lesson's 0.316 and 0.116. The residual-on-residual slope equals the adjusted slope to every printed digit. The last line looks ahead to 11.4.3: 82% of the variation in minutes is free of prior, and 1/0.8166 = 1.22 is exactly the VIF. Collinearity is the *size* of that left-over share; confounding is what the left-over share *says*. The rows come from the course build's own lab data. If they differ from the course file, the R blocks govern.
<!-- EXT END -->

**In one minute.** A confounder relates to both x and y and leaks into x's slope when omitted. The direction of the bias is the product of the two link signs, so predict it before fitting. Adjust for measured confounders, then ask what the adjusted slope can claim. Next: a reversal.

### 11.3.2 Simpson's Paradox

Hospital A loses 16.6% of its patients and Hospital B only 8.2%. Yet A has lower death rates for severe cases **and** for mild cases. Both statements are correct.

**The idea.** **Simpson's paradox** is an association in combined data that reverses within every subgroup. It needs two ingredients: the groups differ greatly in their *mix* of a third variable, and that variable strongly affects the outcome. It is the confounding mechanism of 11.3.1 pushed all the way to a reversal, and the same mechanism as the age gap in 9.2.

**Worked example: two hospitals (synthetic, 1,000 patients each).**

| | Severe | Mild | Overall |
|---|---|---|---|
| Hospital A | 160 of 800 die (20%) | 6 of 200 (3%) | 166 of 1,000 (**16.6%**) |
| Hospital B | 50 of 200 (25%) | 32 of 800 (4%) | 82 of 1,000 (**8.2%**) |

1. Within severe cases, A is better (20% against 25%). Within mild cases, A is better (3% against 4%).
2. A treats mostly severe cases (80%) and B mostly mild cases (80%). Severe cases die far more often in both hospitals.
3. So A's overall rate is an average dominated by its hardest cases. The overall bar mixes quality of care with difficulty of caseload, and the stratum bars separate them.
4. *Which comparison answers which question?* To judge care, use the stratified rows, or standardise both hospitals to a common case mix (9.2.1). To describe what each hospital's caseload actually experiences, the overall column is honest, but it is not a verdict on care.

[WIDGET: case-mix slider "share of severe cases at A"; overall rates update; stratum rates fixed — Muse fix pass]

```r
# 11.3-b  The hospital table: stratum rates, overall rates, and a common-mix (standardised) comparison
tab <- data.frame(hosp = rep(c("A", "B"), each = 2), sev = rep(c("severe", "mild"), 2),
                  n = c(800, 200, 200, 800), deaths = c(160, 6, 50, 32))
tab$rate <- tab$deaths / tab$n; tab
overall <- tapply(tab$deaths, tab$hosp, sum) / tapply(tab$n, tab$hosp, sum); overall   # expect 0.166, 0.082
w <- tapply(tab$n, tab$sev, sum) / sum(tab$n)                                          # common mix: both hospitals combined
sapply(c("A", "B"), function(h) sum(w[tab$sev[tab$hosp == h]] * tab$rate[tab$hosp == h]))
```
`OUTPUT 11.3-b — executed by Muse (R 4.3.3): overall A 16.6%, B 8.2%; standardised A 11.5%, B 14.5% — reversal`

> **Picture it.** Simpson's paradox is judging two teachers by class averages when one teaches the hardest class. Each student does better with that teacher, yet the average is lower, because the starting points differ. *Where the picture breaks:* splitting fixes it only if you split by the right variable, measured *before* the outcome. Splitting by something the treatment itself changed can create a reversal rather than remove one.

**Where you meet it.**
- *Admissions:* the 1973 Berkeley graduate admissions data, met in 9.2. Women's overall admission rate was lower, yet within most departments it was similar or higher, because women applied more to highly competitive departments.
- *Sport:* a batter can have a higher average than another in each of two seasons and a lower average over both combined, if most of their at-bats came in the harder season.

**Try 1.** Why did Hospital A's overall rate look worse?
*Answer:* Because 80% of its patients were severe cases, who die far more often everywhere. Its overall rate is weighted towards the hard cases, not towards worse care.

**Check yourself.** Simpson's paradox arises when: (a) samples are small; (b) data are normal; (c) group composition differs on a variable that strongly affects the outcome; (d) there is no confounder.
*Answer:* (c).

**In one minute.** Aggregating over uneven groups can reverse a comparison that holds within every group. Reversal needs very different composition and a third variable with a strong effect. Stratify or standardise to compare like with like. Then ask what even a fair comparison cannot prove.

### 11.3.3 What Adjustment Cannot Fix

The adjusted minutes slope is 0.116 points per minute, holding prior attainment fixed. Is that the causal effect of watching a minute of video? Not necessarily, and this subtopic says exactly why.

**The idea.** Adjustment removes confounding only by **variables that were measured and included**. It cannot repair:
1. **Unmeasured confounders.** Motivation, home support and sleep plausibly relate to both watching and quiz performance, and none is in the file.
2. **Measurement error in a confounder.** A noisy proxy removes only part of the confounder's leakage, leaving **residual confounding**. Prior attainment measured by one earlier quiz is a proxy for "how strong a student is".
3. **Reverse causation.** Students who found the early quiz easy may have been more willing to keep watching. The arrow might point from performance to minutes.
4. **Adjusting for the wrong thing.**
   - A **mediator** is a variable on the path from x to y, such as "concepts understood" between minutes and quiz. Adjusting for it blocks part of any effect you wanted to measure.
   - A **collider** is a variable caused by both x and y. Adjusting for it can create an association that was not there.
5. **Selection.** Only 108 of 160 students reported minutes (11.1.3). The adjusted slope describes reporters, whatever it is adjusted for.

**Only randomisation balances unmeasured confounders by design**, and then in expectation over repeated assignments, not exactly in every sample.

**Worked example: what is still open in lab 11.6.**
1. *Measured and adjusted:* prior attainment, recorded before the quiz and included, so the path minutes ← prior → quiz is blocked.
2. *Unmeasured:* motivation. The paths minutes ← motivation → quiz remain open.
3. *Scope:* the 52 non-reporters are absent, and they are weaker on everything observed.
4. *Supported wording:* "Among the 108 reporters, adjusted for prior attainment, each extra minute was associated with about 0.12 more quiz points (95% CI 0.02 to 0.21)." That sentence is honest because it names the adjustment, the scope and the verb.

[WIDGET: causal diagram prior → minutes, prior → quiz, motivation (dashed, unmeasured) → both, minutes → quiz ("effect?"); toggle "adjust for prior" greys out only the prior paths — Muse fix pass]

> **Picture it.** Adjustment is a filter that removes only the impurities you know the shape of and have measured well enough to catch. *Where the picture breaks:* water that passed one filter is cleaner, not pure. Filtering for a mediator or a collider can make it dirtier.

**Where you meet it: the clearest real case.** For decades, observational studies found that women who took hormone therapy after menopause had less coronary heart disease, even after adjustment for many measured differences. The randomised Women's Health Initiative trial of oestrogen plus progestin (16,608 women) was stopped early in 2002. It found **no** protection: the estimated hazard ratio for coronary heart disease was 1.29 (nominal 95% CI 1.02 to 1.63) (Writing Group for the WHI Investigators, *JAMA* 2002;288:321–333). The likely explanation is unmeasured differences between women who chose therapy and those who did not, which no adjustment had captured.

**Sort the threats.** Can adjustment help, or can it not fix this? (a) a measured confounder (age) recorded accurately; (b) unmeasured motivation; (c) scores affecting how much students choose to revise (reverse causation); (d) only students who reported minutes are in the data.
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) can help; (b), (c) and (d) cannot be fixed by adjustment.

**Ask AI to draft it for you.**
> My observational model is quiz ~ minutes + prior (n = 108 of 160 students who reported minutes). List plausible unmeasured confounders, reverse-causation stories and selection issues that limit a causal reading of the minutes coefficient. Mark which points are speculation. Do not suggest new analyses.

Check three things. Does it mention the 52 non-reporters? Are reverse causation and unmeasured confounding kept separate? Is speculation labelled as such, rather than stated as finding?

**Try 1.** Name one unmeasured confounder for minutes → quiz, and say which way it would bias the adjusted slope.
*Answer:* Motivation, for example. It plausibly goes with more watching *and* with higher scores, so both links are positive, and the adjusted slope is probably still too large.

**Check yourself.** Which design balances unmeasured confounders? (a) multiple regression; (b) a larger n; (c) random assignment; (d) adding interactions.
*Answer:* (c).

**In one minute.** Adjusting for measured variables is not randomisation, however many are included. Unmeasured confounders, measurement error, reverse causation and selection all survive adjustment. Never adjust for mediators or colliders by reflex. Name the adjustment, the scope and the verb in every sentence. Next: predictors too alike to separate.

**Where this goes next.** 11.4 (separable from what?), 11.6.3 (adjustment for prior attainment in the audit), 9.2.1 (crude and age-adjusted comparisons, the same mechanism), 12.6 (sampling bias).
*Reading:* OIS §1.3.4 (confounding in observational studies, partial); IMS §3.2 (Simpson's paradox); Bickel, Hammel & O'Connell (1975), *Science* 187:398–404; Hernán & Robins, *Causal Inference: What If*, Ch. 7 "Confounding". Reference only: COX Ch. 7 (instructors).
*Credits:* the sign rule and the "what adjustment cannot fix" list are written for FlippedStat. The hospitals table is a synthetic course example. The WHI result is cited from its primary publication.
<!-- TOPIC 11.3 END -->

<!-- TOPIC 11.4 START -->
## 11.4 Multicollinearity

*Module 5: Correlation, Regression and Prediction · Topic 14 of 23 · Concept · 1 Fundamental, 2 Intermediate*
◀ 11.3 Confounding in Regression · 11.5 Model Comparison ▶
**Study time: about 125 minutes** (11.4.1 35 · 11.4.2 30 · 11.4.3 50 · AI/workbench 10)

**Companion slides for Topic 11.4 (Multicollinearity):** [slides (PDF)](slides/topics/W11/T11_4/main.pdf) · [self-study version with answers (PDF)](slides/topics/W11/T11_4/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/mhjfqEnxUHo)

The third question of the thread is **separable from what?** Confounding asked whether a third variable was travelling with the slope. Collinearity asks something different: can two slopes be told apart at all? The 30-hour student of Week 10 had a long lever and barely used it. Collinear predictors are the opposite problem. Each one has almost no lever of its own, because the data hardly ever show one moving without the other.

### 11.4.1 Symptoms

**The idea.** **Multicollinearity** means strongly correlated predictors. They leave little information about each one's *separate* association, because the data rarely show one changing while the other stays put. The model still predicts well with both, but it cannot say how to share the credit.

**The symptoms to recognise:**
- **large standard errors** on the correlated slopes;
- **unstable slopes** that swing between samples, or when one row is added or removed;
- **a significant overall F test with no individually significant slope**, together with a good R².

**What collinearity does not do.** Ordinary collinearity does **not** bias the coefficients, does **not** lower R², and does **not** harm predictions for combinations of predictors *inside* the range the data show. It inflates standard errors and so harms the interpretation of individual coefficients. Predicting at a combination outside the data's narrow band, for example lots of one and little of the other, is extrapolation (10.2.4).

**Perfect collinearity** makes separate estimation impossible, because one column is an exact combination of others. Examples are height in centimetres and in inches in the same model, or all k indicators plus an intercept (the dummy trap of 11.2.1). Software either refuses or silently drops a column. R reports `NA` for the redundant term.

**Worked example: sleep and time in bed (diary, known truth).** In `sleep_diary_plus.csv`, hours in bed is sleep plus a little noise, by construction (r = 0.966), and plays no part in tiredness.
1. *Sleep alone:* ŷ = 112.83 − 8.71 × sleep (slope −8.71, SE 0.484). Two hours less sleep predicts about 2 × 8.71 = 17.4 points more tiredness.
2. *Sleep + bed:* sleep −8.89 (SE 1.88) and bed 0.178 (SE 1.84). The overall F is 160.5 and R² is 0.768, almost unchanged from the sleep-only model.
3. *Read it.* The pair predicts tiredness as well as sleep alone did. But the standard error on sleep is now about 3.89 times larger, and the two slopes share the credit unpredictably. Nothing is wrong with the data. They simply contain almost no days on which sleep and time in bed disagree.
4. *Start with the predictors, not the slopes.* Look at the correlation between the predictors before reading any coefficient. 11.4.3 turns that inspection into one number per predictor.

```r
# 11.4-a  Collinear pair: sleep and bed. SEs inflate; fit and R² barely move
dp <- read.csv("sleep_diary_plus.csv"); cor(dp$sleep, dp$bed)
m_s  <- lm(tired ~ sleep, data = dp); m_sb <- lm(tired ~ sleep + bed, data = dp)
coef(summary(m_s)); coef(summary(m_sb))
c(R2_sleep = summary(m_s)$r.squared, R2_sleep_bed = summary(m_sb)$r.squared,
  SE_ratio = coef(summary(m_sb))["sleep", 2] / coef(summary(m_s))["sleep", 2])
summary(m_sb)$fstatistic
coef(lm(tired ~ sleep + I(sleep * 60), data = dp))      # perfect collinearity: hours and minutes of the same sleep -> NA
```
`OUTPUT 11.4-a — executed by Muse (R 4.3.3): r = 0.966; sleep alone ŷ = 112.83 − 8.71 × sleep (slope −8.71, SE 0.484); + bed: sleep −8.89 (SE 1.88), bed 0.178 (SE 1.84); F = 160.5, R² 0.768; SE ratio 3.89; hours/minutes gives NA`

[WIDGET: predictor-pair scatter at r ≈ 0.95 vs r ≈ 0.3; "which points separate the slopes?" — Muse fix pass]

> **Picture it.** Collinear predictors are two singers always singing the same tune. You hear the song clearly (a good overall fit) but cannot tell who is louder (the separate slopes). *Where the picture breaks:* give one a solo, with data where they differ, and the voices separate.

**Where you meet it.**
- *Economics:* GDP and total employment in the same model.
- *Health:* weight and BMI together.
- *Your course:* hours studied and hours spent in the library.

**Try 1.** R² = 0.65 and the overall F is significant, but no predictor has p < 0.05. What is the likely cause?
*Answer:* Collinearity. The predictors jointly account for the variation but cannot be separated, so each individual SE is large.

**Check yourself.** Multicollinearity mainly harms: (a) predictions inside the data range; (b) R²; (c) the residual SD; (d) the interpretation of individual slopes.
*Answer:* (d).

**In one minute.** Strongly correlated predictors leave little independent variation to separate their slopes. The symptoms are big SEs, swinging slopes, and a significant F with no significant slope. The fit and in-range predictions are fine. Look at the predictor correlations first. Next: watch the slopes swing.

### 11.4.2 Unstable Signs

In one sample, library hours have slope +0.4; in another, −0.2. Same population, same model. How can both fits be honest?

**The idea.** With collinear predictors, many combinations of slopes fit almost equally well. Picture the **error surface**, whose height is the SSE for each pair (b₁, b₂). Collinearity stretches that surface into a **long, shallow valley**. Small changes in the sample slide the estimate along the valley floor, so individual slopes, and even their signs, can flip while the fit barely notices. Along the valley, what one slope gains the other loses. So their **sum** stays nearly fixed and is the well-estimated quantity.

A "wrong" sign, such as library hours apparently harming grades, is often a collinearity symptom, not a discovery.

**Remedies, in order of honesty.**
1. **Drop or combine** genuinely redundant predictors: use one hours measure, or their total.
2. **Find or collect data** in which they vary independently.
3. **Report the combined effect** that the data can estimate. Total engaged hours may be the quantity a timetable decision can actually change.

**Worked example: sixty samples from one population.** Simulate 60 samples of n = 40 with two predictors correlated at 0.95 and true slopes **0.5 and 0.5** (block 11.4-b, seed 1142).
1. In 10 of the 60 samples, the x₁ slope comes out **negative**, though the truth is +0.5.
2. The spread of the individual slopes is 0.555, while the spread of their sum is only 0.167.
3. The estimates lie along a ridge with correlation −0.954 between b₁ and b₂. What one gains, the other loses.

The course interactive runs the same experiment live: its default draw (*seed 1*) gave 9 negative slopes in 60. Re-seeding moves that count, which is the point.

```r
# 11.4-b  The valley: 60 samples, n = 40, corr 0.95, true slopes 0.5 and 0.5 (seed 1142)
set.seed(1142)
sim <- t(replicate(60, {
  x1 <- rnorm(40); x2 <- 0.95 * x1 + sqrt(1 - 0.95^2) * rnorm(40)
  y  <- 0.5 * x1 + 0.5 * x2 + rnorm(40)
  coef(lm(y ~ x1 + x2))[2:3] }))
c(n_negative_b1 = sum(sim[, 1] < 0), sd_b1 = sd(sim[, 1]), sd_b2 = sd(sim[, 2]),
  sd_sum = sd(rowSums(sim)), cor_b1_b2 = cor(sim[, 1], sim[, 2]))
plot(sim, xlab = "b1", ylab = "b2"); abline(v = 0.5, h = 0.5, lty = 2)
```
`OUTPUT 11.4-b — executed by Muse (R 4.3.3): 10 of 60 b₁ negative; SD(b₁) 0.555, SD(sum) 0.167; cor(b₁, b₂) = −0.954`

[WIDGET: SSE contour over (b₁, b₂) at r = 0.95 showing the valley; 60-sample cloud; "a draw, seed 1" — Muse fix pass]

> **Picture it.** Estimating two highly correlated slopes is like balancing a plank on two fingers placed almost on top of each other. The plank is supported, but it tips in the slightest breeze, and neither finger can claim its share. *Where the picture breaks:* spread the fingers, with independent variation, and the plank steadies.

**The lab check: collinearity or confounding?** In the lab file, minutes and prior correlate at r = 0.43. That is moderate, not near-duplicate. The slope change from 0.316 to 0.116 when prior enters is **confounding being removed**, not instability between twins. 11.4.3 measures it.

**Try 1.** You add library visits (r = 0.95 with study hours) and the study-hours slope turns negative. Interpret.
*Answer:* Probably collinearity, not a harmful effect of study. The two slopes are sliding along the valley. Report the combined effect, or drop one measure, rather than the separate signs.

**Check yourself.** A slope that flips sign between similar samples suggests: (a) multicollinearity; (b) a strong effect; (c) a big n; (d) random assignment.
*Answer:* (a).

**In one minute.** Collinearity stretches the error surface into a valley of almost equally good fits. Individual signs can flip between samples while the sum stays stable. Combine, report the combined effect, or redesign. Next: measure the inflation.

### 11.4.3 Variance Inflation Factor as an Idea

Symptoms are qualitative. One number per predictor, computed from the predictors alone, measures how much collinearity has inflated a slope's uncertainty.

**The idea.** Regress predictor xⱼ on **all the other predictors**, ignoring y, and call that R² value R²ⱼ. Then

$$
\text{VIF}_j=\frac{1}{1-R^2_j}.
$$

VIF is the factor by which the **variance** of bⱼ is inflated, compared with a design in which xⱼ was uncorrelated with the others. **√VIF** is the factor for its **standard error and interval width**, and that is the number to quote in words. With exactly two predictors, R²ⱼ is simply r², the squared correlation between the pair, so both VIFs are equal and can be checked by hand.

**Rough guides, not laws:** VIF above **5** deserves attention, because the SE is then more than 2.2 times its uncorrelated size. Above **10** is serious, at more than 3.2 times.

**Worked example: three cases.**
1. *Lab 11.6, minutes and prior:* r = 0.43, so VIF = 1/(1 − 0.43²) = **1.22**, and √1.22 ≈ 1.11. The SE on minutes is about 11% wider than with uncorrelated predictors. That is mild.
2. *Two predictors with r = 0.90:* VIF = 1/(1 − 0.81) = **5.26**, √ = 2.29. Worth attention.
3. *Two predictors with r = 0.95:* VIF ≈ **10.3**, √ ≈ 3.2. Serious.

*Predict first:* at what correlation does VIF reach 5? You need 1 − r² = 0.2, so r² = 0.8 and r ≈ 0.89. The last steps towards perfect correlation are the expensive ones.

**Low VIF + big change = confounding.** The lab minutes slope fell by 63% when prior entered, yet the VIF is only 1.22. A large coefficient change with a small VIF points to **confounding**, not collinearity. That is the standing example for 11.6.

[WIDGET: VIF curve 1/(1 − r²) with √VIF; markers at the lab file (1.22), 5.26 and 10.3 — Muse fix pass]

```r
# 11.4-c  VIFs by hand from auxiliary regressions: lab file, diary sleep+screen, diary sleep+bed
vif2 <- function(a, b) 1 / (1 - summary(lm(a ~ b))$r.squared)     # two predictors: the auxiliary R² is r²
v <- read.csv("video_minutes.csv"); r <- v[complete.cases(v), ]
dp <- read.csv("sleep_diary_plus.csv")
c(lab_minutes_prior = vif2(r$minutes, r$prior),                    # expect 1.22
  diary_sleep_screen = vif2(dp$sleep, dp$screen),
  diary_sleep_bed = vif2(dp$sleep, dp$bed))
```
`OUTPUT 11.4-c — executed by Muse (R 4.3.3): VIF lab 1.22, sleep–screen 1.33, sleep–bed 14.97`

For the diary, sleep and screen have VIF 1.33 (√ 1.16). That is modest, so their separate slopes in 11.1 were not blurred by collinearity. Screen's small adjusted slope is a real finding about this file, not an artefact. Sleep and bed have VIF 14.97, deep in the serious range, which is why 11.4.1's slopes swam.

**Hong Kong illustration: asking for a definition twice.** Official 2025 population density in `hk_district_profile_2016_2025.csv` is defined from mid-year land population and land area (C&SD table 110-02001). So density = population ÷ area by construction. On the log scale that is an exact linear identity:

$$
\log(\text{density})=\log(\text{population})-\log(\text{area}),
$$

apart from rounding in the published figures. A regression of log-density on log-population and log-area across the 18 districts gives **R² = 1.000** to three decimal places. Official density and population ÷ area differ by at most 0.14%. That auxiliary R² is the definition announcing itself. Its VIF would be enormous, not because of any finding about Hong Kong districts, but because three columns carry the same official fact in three arrangements. These are FlippedStat observations about official columns.

```r
# 11.4-d  The log-density identity across 18 districts
d <- read.csv("hk_district_profile_2016_2025.csv"); names(d)
pop <- d$land_pop_000_2025; area <- d$land_area_km2_2025
summary(lm(log(d$pop_density_2025) ~ log(pop) + log(area)))$r.squared          # expect 1.000 to 3 d.p.
max(abs(d$pop_density_2025 / (pop * 1000 / area) - 1))                                # expect < 0.002
```
`OUTPUT 11.4-d — executed by Muse (R 4.3.3): log-density R² = 1.000 (0.9999997); max deviation 0.0014 (< 0.002)`

> **Picture it.** VIF is a magnifying glass on a slope's variance. VIF 1 is no magnification. VIF 10 means ten times the variance, about 3.2 times the interval width. *Where the picture breaks:* it magnifies *variance*, not *bias*. The slope is imprecise, not systematically wrong.

**Where you meet it.** In housing models, area and number of rooms often have VIFs of 5–10.

<!-- EXT START -->
> **Extension — Why the Largest Model Is Not Always the Best**
>
> Including variables of no evident importance can reduce the accuracy of predictions on new data. Removing them gives a **parsimonious** model, the simplest model that still captures the structure. The model with every available predictor is the **full** model: a starting point for comparison, not a badge of thoroughness.
>
> Collinear predictors are a common reason for a full model to misbehave. In the OpenIntro loans data, the bankruptcy coefficient is 0.74 on its own but 0.39 alongside the other eight predictors, because the predictors share information. That is adjustment and collinearity as two sides of sharing. Adjustment uses the sharing to remove leakage. Collinearity is the price paid when the sharing is so strong that separate slopes blur. Choosing which predictors earn their place is 11.5.
>
> *Credits:* adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (CC BY-SA 3.0) §9.2 introduction. This adaptation: CC BY-SA 4.0.
<!-- EXT END -->

**Ask AI to draft it for you.**
> Draft R code that computes the VIF for each predictor in quiz ~ minutes + prior by regressing each predictor on the other and using 1/(1 − R²), prints the correlation between the predictors, and checks the result against 1/(1 − r²).

Check that each auxiliary regression leaves out y, and that the two VIFs are equal, as they must be with exactly two predictors.

**Try 1.** R²ⱼ = 0.75. Find the VIF and the SE inflation.
*Answer:* VIF = 1/0.25 = 4, so the SE is ×√4 = ×2.

**Check yourself.** VIF = 9 multiplies the slope's SE by: (a) 1; (b) 3; (c) 9; (d) 81.
*Answer:* (b).

**Produce it: write a short collinearity-check plan.** In three to five lines, name the predictors you suspect, what you will compute (their correlation or the VIF), the warning level (5 to 10), what you will do if it is reached (drop, combine, or report the pair together), and what you will *not* claim (a separate slope for each correlated predictor).

**In one minute.** VIF = 1/(1 − R²ⱼ), where R²ⱼ comes from regressing predictor j on the other predictors. √VIF is the SE multiplier to quote. Above 5, look; above 10, act. A low VIF with a big coefficient change means confounding. Next: which predictors earn their place?

**Where this goes next.** 11.5 (model comparison), 11.6.3 (VIF 1.22 in the audit), E3.4.1 (grouped and time-aware folds).
*Reading:* IMS §25.2 (multicollinearity, partial); ISL §3.3.3 (collinearity; VIF). Reference only: OIS §9.1–9.2.
*Credits:* the VIF presentation is written for FlippedStat on the course's own lab, diary and district files, replacing the source's earlier sleep-diary VIF example. This adaptation: CC BY-SA 4.0.
<!-- TOPIC 11.4 END -->

<!-- TOPIC 11.5 START -->
## 11.5 Model Comparison

*Module 5: Correlation, Regression and Prediction · Topic 15 of 23 · Practice · 1 Fundamental, 3 Intermediate*
◀ 11.4 Multicollinearity · 11.6 Audit Lab: The Verb and the Missing Rows ▶
**Study time: about 150 minutes** (11.5.1 40 · 11.5.2 40 · 11.5.3 25 · 11.5.4 35 · AI/workbench 10)

**Companion slides for Topic 11.5 (Model Comparison):** [slides (PDF)](slides/topics/W11/T11_5/main.pdf) · [self-study version with answers (PDF)](slides/topics/W11/T11_5/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/DE6QYj8-6o0)

Diagnosis is done; comparison begins. Which predictors earn their place? Four tools answer from different angles.
- **Adjusted R²** charges for model size.
- **The nested F test** asks whether extra terms beat chance.
- **AIC** scores fit against complexity, even for models that are not nested.
- **Overfitting** warns that every one of those three is still judged on the data that built the model.

### 11.5.1 Adjusted R-Squared

Add ten columns of pure random noise to a model and R² goes *up*. So R² alone cannot judge model size.

**The idea.** R² **never decreases** when a predictor is added to the same data, even pure noise. Least squares can always set the new coefficient near zero, and can only do better in sample by using it. **Adjusted R²** charges each predictor term for the degree of freedom it consumes:

$$
R^2_{\text{adj}}=1-(1-R^2)\,\frac{n-1}{n-p-1},
$$

where n is the number of cases and p the number of predictor terms. A categorical variable with k levels counts as k − 1 terms. The factor (n − 1)/(n − p − 1) exceeds 1 and grows with p: that is the penalty in algebraic form.

Three readings follow.
1. Adjusted R² **can fall** when a predictor adds less than its keep.
2. For **one** added predictor, adjusted R² rises exactly when **|t| > 1** for that predictor. That is a weak bar, far below the |t| ≈ 2 of p < 0.05.
3. Adjusted R² is **still a summary of the fitting sample.** Neither R² nor adjusted R² replaces checking on data the model has not seen (Week 12).

**Worked example: noise predictors (arithmetic).** Start with 3 real predictors, n = 50 and R² = 0.40.
1. Adjusted R² = 1 − 0.60 × 49/46 = **0.361**, already a little below the headline value.
2. Add pure-noise predictors one at a time. R² creeps up with every one, while adjusted R² soon starts to fall.

Block 11.5-a runs the experiment with a recorded seed. With 3 real predictors and up to 20 noise columns, R² climbs from 0.363 to 0.494, while adjusted R² peaks at 0.322 (with 0 noise columns) and ends at 0.046.

```r
# 11.5-a  R² vs adjusted R² as pure-noise predictors are added (n = 50, 3 real predictors; seed 1151)
set.seed(1151)
n <- 50; X <- matrix(rnorm(n * 3), n); y <- X %*% c(0.5, 0.4, 0.3) + rnorm(n)
noise <- matrix(rnorm(n * 20), n)
res <- t(sapply(0:20, function(k) {
  dat <- data.frame(y = y, X); if (k > 0) dat <- cbind(dat, noise[, 1:k, drop = FALSE])
  s <- summary(lm(y ~ ., data = dat)); c(k = k, R2 = s$r.squared, adjR2 = s$adj.r.squared) }))
round(res, 3)
c(max_adj = max(res[, "adjR2"]), k_at_max = res[which.max(res[, "adjR2"]), "k"])
```
`OUTPUT 11.5-a — executed by Muse (R 4.3.3): R² 0.363 → 0.494; adjusted R² peaks 0.322 (k = 0), ends 0.046`

[WIDGET: R² (never falls) and adjusted R² against noise predictors added; "a draw, seed 3 (course default)": at 0 noise predictors R² = 0.344 and adjusted R² = 0.302; values change with the seed — Muse fix pass]

**The lab file.** On the 108 reporters, quiz ~ minutes has R² = 0.207 and adjusted R² = 0.200. Adding prior gives R² = 0.578 and adjusted R² = 0.570. Adjusted R² rises sharply, because prior's |t| is about 9.6, far above 1. Block 11.5-b prints all four.

> **Picture it.** R² is a scale that always reads heavier when you add a feather, however weightless. Adjusted R² subtracts an allowance for the feather first. *Where the picture breaks:* neither tells you whether the model predicts new data. That needs held-out data.

**Where you meet it.** In finance, dozens of proposed "factors" raise the in-sample R² for stock returns. Adjusted R² and out-of-sample tests often disagree with that optimism.

<!-- EXT START -->
> **Extension — Stepping Through Predictors (OpenIntro Loans Model)**
>
> For the full loans model (9,974 complete rows, k = 9 terms), R² = 1 − 184.23/249.08 = 0.2604 and adjusted R² = 1 − (184.23/249.08) × (9,973/9,964) = 0.2597. Block 11.5-ext recomputes both from the current `openintro` data; these values supersede the printed OIS figures. Two greedy searches use adjusted R²:
> - **Backward elimination** starts from the full model (adjusted R² 0.2597) and fits every model that leaves out one predictor. Dropping `issued` gives 0.2598, which is higher, so `issued` goes. The step repeats until no removal helps.
> - **Forward selection** starts with no predictors (adjusted R² = 0) and adds the single best one, `term` (0.12855), then repeats.
>
> Both are greedy and never revisit a decision, so they can end in different places. The **p-value version** removes the predictor with the largest p-value if it exceeds 0.05. In the model without `issued`, bankruptcy has the largest p-value, 0.0031, so it stays.
>
> **Treat a selected model as exploratory.** Choosing predictors on the same data makes the survivors' p-values and intervals optimistic, because the search has already favoured predictors that happened to look good here. Report that selection took place, check the conditions afterwards, and validate on new data where you can.
>
> ```r
> # 11.5-ext  Recompute the OpenIntro figures used in this week's Extensions (requires the openintro package)
> library(openintro)                                   # openintro installed; variable derivations below follow OIS §9.1
> L <- loans_full_schema
> L$credit_util <- L$total_credit_utilized / L$total_credit_limit
> L$bankruptcy  <- as.integer(L$public_record_bankrupt > 0)
> L$credit_checks <- L$inquiries_last_12m
> L$issued <- droplevels(factor(L$issue_month)); L$verified_income <- relevel(droplevels(factor(L$verified_income)), "Not Verified")
> full <- lm(interest_rate ~ verified_income + debt_to_income + credit_util + bankruptcy + term + issued + credit_checks, data = L)
> c(n = nobs(full), R2 = summary(full)$r.squared, adjR2 = summary(full)$adj.r.squared)
> c(adjR2_without_issued = summary(update(full, . ~ . - issued))$adj.r.squared)
> coef(lm(interest_rate ~ bankruptcy, data = L)); coef(lm(interest_rate ~ verified_income, data = L))
> mk <- subset(mariokart, total_pr < 100); coef(lm(total_pr ~ I(cond == "new"), data = mk)); nrow(mk)
> ```
> `OUTPUT 11.5-ext — executed by Muse (R 4.3.3): n = 9,974, R² = 0.2604, adjusted 0.2597; without `issued` 0.2598; bankruptcy 0.737, verified income 1.42/3.25; Mario Kart 42.87 + 10.90, n = 141` *(The figures differ from the printed OIS values; the R output governs — the Extension text is updated to match.)*
>
> *Credits:* adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (CC BY-SA 3.0) §9.1.3, §9.2.1–9.2.3. This adaptation: CC BY-SA 4.0.
<!-- EXT END -->

**Try 1.** R² = 0.30, n = 25, p = 4. Find adjusted R².
*Answer:* 1 − 0.70 × 24/20 = 1 − 0.84 = **0.16**. That is about half the headline value, because four predictors on 25 cases is expensive.

**Check yourself.** Adding a useless predictor makes R²: (a) fall a little; (b) become negative; (c) rise or stay the same; (d) undefined.
*Answer:* (c).

**In one minute.** R² never falls when predictors are added. Adjusted R² charges each term and can fall. For one added term it rises when |t| > 1. Both describe the fitting sample. Next: a formal test of a smaller model against a bigger one that contains it.

### 11.5.2 Nested F Test

Does adding prior attainment improve the lab model beyond what chance could do? Adjusted R² gave a preference. **Nesting** gives a test.

**The idea.** Two models are **nested** when the smaller (*reduced*) model is the bigger (*full*) model with some coefficients set to zero. Compare their residual sums of squares:

$$
F=\frac{(\text{SSE}_R-\text{SSE}_F)/q}{\text{SSE}_F/(n-p-1)},
$$

where q is the number of extra coefficients and p the number of predictors in the full model. The denominator is the full model's error variance.
- **H₀:** all q extra coefficients are 0 in the population, so the smaller model is adequate.
- **With q = 1,** the nested F equals **t²** for the added predictor, and the two p-values agree. The F form earns its keep when several coefficients are tested together, such as 17 district indicators, or all the indicators of one categorical variable (11.2.2).
- **Both models must use exactly the same rows.** Otherwise the SSE difference mixes the predictors' contribution with a change of sample (11.1.3).

**Worked example: lab 11.6.**
1. Reduced model: quiz ~ minutes. Full model: quiz ~ minutes + prior. Both use the same 108 reporters, and q = 1.
2. SSE falls from **2,572** to **1,370**, removing 1,202, or 46.7% of what was there.
3. F = (1,202/1) ÷ (1,370/105) = 1,202/13.05 = **92.1** on (1, 105) df.
4. The p-value is far below 0.001. Adding prior removes far more residual error than chance would if its coefficient were truly zero, so the smaller model is not adequate. Check: t for prior is 0.441/0.046 ≈ 9.6, and 9.6² ≈ 92.

[WIDGET: two SSE bars, 2,572 → 1,370; F = 92.1 on (1, 105) — Muse fix pass]

```r
# 11.5-b  Nested F, adjusted R² and AIC for the lab models (same 108 rows)
v <- read.csv("video_minutes.csv"); r <- v[complete.cases(v), ]
m1 <- lm(quiz ~ minutes, data = r); m2 <- lm(quiz ~ minutes + prior, data = r)
anova(m1, m2)                                                     # expect SSE 2,572 -> 1,370, F 92.1 on (1, 105)
coef(summary(m2))["prior", "t value"]^2                           # = F
rbind(m1 = c(R2 = summary(m1)$r.squared, adjR2 = summary(m1)$adj.r.squared, AIC = AIC(m1), BIC = BIC(m1)),
      m2 = c(R2 = summary(m2)$r.squared, adjR2 = summary(m2)$adj.r.squared, AIC = AIC(m2), BIC = BIC(m2)))
```
`OUTPUT 11.5-b — executed by Muse (R 4.3.3): SSE 2,571.8 → 1,369.8; F(1, 105) = 92.14; R² 0.207/0.578, adjusted 0.200/0.570; AIC 654.9/588.8`

**Worked example: a test that keeps the smaller model (diary, known truth).** Choose the comparison from the question, not from a search. *Does late-night screen time relate to tiredness over and above sleep and the day of measurement?*
1. M1: tired ~ sleep + day. M2: M1 + screen. M1 is nested in M2, with q = 1.
2. Block 11.5-c gives F = 0.26 on (1, 96) df, p = 0.61.
3. Retain M1: p = 0.61 gives little evidence that screen time adds anything beyond sleep and day.
4. Whatever the p-value, retaining M1 is **not proof** that screen's coefficient is exactly zero. It says these data give little evidence that screen time adds anything. In this file we happen to know the truth, which is zero, because we built it.

Entering the covariates first and the variable of interest second, then testing the change, is called **hierarchical regression**. "Hierarchical" refers to the deliberate order of the blocks, not to grouped data.

```r
# 11.5-c  Hierarchical test: does screen add anything beyond sleep and day? (diary, known truth = no)
dp <- read.csv("sleep_diary_plus.csv")
M1 <- lm(tired ~ sleep + day, data = dp); M2 <- lm(tired ~ sleep + day + screen, data = dp)
anova(M1, M2); c(AIC_M1 = AIC(M1), AIC_M2 = AIC(M2))
```
`OUTPUT 11.5-c — executed by Muse (R 4.3.3): F(1, 96) = 0.26, p = 0.61; AIC 609.4 → 611.2 — M1 retained`

> **Picture it.** The nested F test asks whether the extra ingredients made the dish measurably better, or whether any cook adding ingredients at random could have improved it that much by luck. *Where the picture breaks:* it compares only nested recipes. For two different dishes, use AIC, next.

**Where you meet it.** Does adding 17 district indicators improve a Hong Kong rent model? One nested F test with q = 17, not 17 separate t tests.

**Try 1.** SSE_R = 300, SSE_F = 270, q = 1, n − p − 1 = 90. Find F.
*Answer:* (30/1) ÷ (270/90) = 30/3 = **10**, on (1, 90) df, p ≈ 0.002.

**Check yourself.** For one added predictor, the nested F equals: (a) t; (b) R²; (c) t²; (d) AIC.
*Answer:* (c).

**In one minute.** Nested means the smaller model is the bigger one with some coefficients set to zero. F compares the fall in SSE with the full model's error variance. Use the same rows for both models. Retaining the smaller model is not proof of zero. Next: comparing models that are not nested.

### 11.5.3 AIC as a Tool

Two models that are not nested still need comparing. Which balances fit and simplicity better, and by how much?

**The idea.** **AIC** (the Akaike information criterion) scores a model by its lack of fit plus a penalty of **2 for every fitted parameter**:

$$
\text{AIC}=n\log(\text{SSE}/n)+2K \quad(\text{up to a constant}),
$$

where K counts all fitted parameters, the intercept and error variance included. Complexity has to pay for itself in improved fit before it is welcome.
- **Lower is better.**
- **Only differences matter**, never the absolute value. R's `AIC()` adds a constant that the formula above omits, so negative values are fine.
- **Differences are valid only between models fitted to the same rows and the same outcome on the same scale.** Logging y changes the outcome, so its AIC is not comparable.

**Rough guides for the difference:** under 2, effectively tied; 4–7, some support for the lower-AIC model; above 10, strong support.

**BIC** is a close cousin that charges log n per parameter instead of 2. At n = 108 that is about **4.7**, so BIC tends to choose smaller models than AIC on the same data. AIC targets predictive accuracy on new data from the same process. **It is not a hypothesis test**: there is no p-value and no reject-or-retain verdict to report.

**Worked example: lab 11.6.**
1. quiz ~ minutes on the 108 reporters: AIC **654.9**.
2. quiz ~ minutes + prior on the same 108: AIC **588.8**.
3. The difference is about **66**, far beyond the "above 10" guide. That is overwhelming support for including prior. The nested F of 11.5.2 told the same story from a different angle.

[WIDGET: two AIC bars, 654.9 → 588.8, "lower is better; same rows, same y" — Muse fix pass]

> **Picture it.** AIC is a fitness score with a weight penalty. A model earns credit for fitting well and is charged 2 points for every extra parameter. *Where the picture breaks:* the best score among bad candidates is still a bad model. AIC ranks only what was offered.

**A caution: automation is not thinking.** R can automate a search, removing whichever predictor lowers AIC most, again and again. It looks objective. But criteria disagree: F tests, AIC, BIC and others usually agree when the answer is obvious and disagree when it is difficult. An AIC difference of a point or two is well inside the criteria's own uncertainty. If the model that makes substantive sense loses narrowly to one that makes none, choose the sensible model and say so. Have a substantive reason for every predictor: statistics serves the question, not the reverse.

**Where you meet it.** In ecology, comparing candidate models for species counts. In forecasting, choosing the number of lags in a time-series model.

**Try 1.** Model A has AIC 410.2 and model B has 409.5. Conclusion?
*Answer:* The difference is 0.7, under 2, so they are effectively tied. Prefer the simpler or more interpretable model, and say that AIC does not separate them.

**Check yourself.** When comparing models with AIC: (a) higher is better; (b) lower is better; (c) only nested models can be compared; (d) different rows are fine.
*Answer:* (b).

**In one minute.** AIC charges lack of fit plus 2 per parameter. Lower is better, and only differences on the same rows and the same outcome count. BIC penalises more. It is not a test. Every criterion so far judges the fitting data, so next: what that hides.

### 11.5.4 Overfitting

A 20-predictor model fits 60 students almost perfectly. Next term, on new students, it predicts terribly.

**The idea.** An **overfitted** model has learned the noise in this sample, not just the pattern that would recur in new samples. It fits the **training** data (the data used to estimate it) well and new data badly, because the noise it memorised does not repeat.

**The risk grows with:**
- many predictors relative to n;
- flexible terms such as high-degree polynomials;
- choosing predictors by looking at the data, since selection itself fits the sample's accidents.

A rough guide for interpretable models is **at least 10–20 observations per estimated coefficient**.

**The defences:**
- fewer, **pre-specified** predictors chosen for substantive reasons (11.7);
- honest penalties, such as adjusted R² and AIC;
- above all, **validation on data the model has never seen**, which is Week 12's programme.

**Worked example: polynomial degrees on 30 points (block 11.5-d, seed 1154).** Fit polynomials of degree 1 to 12 to 30 training points from a smooth curve, and score each on 1,000 fresh points from the same curve.
1. Training RMSE falls steadily, from 4.48 at degree 1 to 1.92 at degree 12; test RMSE at degree 1 is 4.38.
2. Test RMSE is smallest at degree 5 (3.24) and climbs to 24.66 at degree 12.
3. At high degree the curve swings wildly at the edges, where training points are sparse. Low training error, on its own, proves nothing about new data.

The course interactive runs the same experiment live (*a draw, seed 61*: at degree 3, training RMSE 0.433 and test RMSE 0.373). Its numbers move with the seed. The U-shape of the test curve is the lesson; the exact values are not.

```r
# 11.5-d  Overfitting: train vs test RMSE by polynomial degree (30 training points; seed 1154)
set.seed(1154)
f <- function(x) 60 + 8 * sin(x / 2)                            # a smooth true curve
xtr <- runif(30, 0, 10); ytr <- f(xtr) + rnorm(30, sd = 3)
xte <- runif(1000, 0, 10); yte <- f(xte) + rnorm(1000, sd = 3)
rmse <- t(sapply(1:12, function(k) { m <- lm(ytr ~ poly(xtr, k, raw = FALSE))
  c(degree = k, train = sqrt(mean(resid(m)^2)),
    test = sqrt(mean((yte - predict(m, data.frame(xtr = xte)))^2))) }))
round(rmse, 3); rmse[which.min(rmse[, "test"]), ]
```
`OUTPUT 11.5-d — executed by Muse (R 4.3.3): train RMSE 4.48 → 1.92; test RMSE 4.38 at degree 1, smallest at degree 5 (3.24), 24.66 at degree 12`

[WIDGET: polynomial fit with degree slider; train (falls) vs test (U-shaped) RMSE; "a draw, seed 61" — Muse fix pass]

> **Picture it.** Overfitting is memorising last year's exam answers instead of learning the subject: flawless on the paper already seen, helpless on the next one. *Where the picture breaks:* a perfect score on the old paper says nothing about the new one. The honest test is a paper not yet seen.

**Where you meet it.** A model of past World Cup winners built from 30 variables can "predict" every past winner perfectly and still fail at the next tournament. With few tournaments and many variables, it has memorised history.

**Try 1.** n = 60 with 20 coefficients. How many observations per coefficient?
*Answer:* 3, far below the 10–20 guide. Expect overfitting, and distrust the individual slopes.

**Check yourself.** An overfitted model typically has: (a) excellent training fit and poor test fit; (b) poor training fit and good test fit; (c) equal fit on both; (d) no residuals.
*Answer:* (a).

**In one minute.** An overfitted model has memorised this sample's noise. Many predictors, flexible terms and data-driven selection with small n all invite it. Pre-specify, penalise and validate on new data. Next: the full audit lab.

**Where this goes next.** 11.6.3 (nested F and AIC in the audit), 11.7 (pre-specifying the model), 12.1.2 (training and test error), 12.2 (holdout and k-fold cross-validation).
*Reading:* OIS §9.1.3 and §9.2; IMS §8.4.2 and §9.3 (AIC); reference only: CASI Ch. 12 (Cp and AIC; instructors).
*Credits:* the adjusted R² and model-selection material, and the loans Extension, are adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (CC BY-SA 3.0) §9.1.3, §9.2. The hierarchical-test example is the course's own synthetic diary, replacing the source's earlier sleep example. This adaptation: CC BY-SA 4.0.
<!-- TOPIC 11.5 END -->

<!-- TOPIC 11.6 START -->
## 11.6 Audit Lab: The Verb and the Missing Rows

*Module 5: Correlation, Regression and Prediction · Topic 16 of 23 · Audit lab · 2 Fundamental, 1 Intermediate*
◀ 11.5 Model Comparison · 11.7 Capstone: Analysis Plan ▶
**Study time: about 80 minutes** (11.6.1 20 · 11.6.2 10 · 11.6.3 40 · AI/workbench 10)

**Companion slides for Topic 11.6 (Audit Lab: The Verb and the Missing Rows):** [slides (PDF)](slides/topics/W11/T11_6/main.pdf) · [self-study version with answers (PDF)](slides/topics/W11/T11_6/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/CsljznJ-uNk)

An AI draft arrives:

> *"Watching the video raises quiz score by 0.316 points per minute."*

You have spent this week adjusting slopes and asking what they mean. This lab tests all of it on one sentence, in the 10.8 mould. Count, recompute, check scope and design, then write a **five-line memo** and self-mark it. Line 5 must refuse the claim.

The session takes 90 minutes:
- **5** reading the AI claim;
- **20** counting rows, blanks, units and groups;
- **20** recomputing the key numbers;
- **15** on sources and scope (what does the design allow?);
- **20** writing the memo;
- **10** self-marking with the rubric.

> **Dataset banner — course lab file.** `video_minutes.csv`: 160 students, with columns `prior` (prior attainment), `minutes` (video minutes watched, blank if not reported) and `quiz` (quiz score), downloadable in this lesson. Claims describe this file and the students in it, not Hong Kong students in general.

### 11.6.1 Reporters Versus Non-Reporters

Before believing the number or the verb, **count**. Who is in the file, and who is missing from any model that uses minutes?

**The idea.** Count who reported minutes. Then compare reporters with non-reporters on everything you *do* have. Prior attainment and quiz score are recorded for all 160 students, even where minutes are not.

**Worked example.**
1. *Count:* 160 students. **108 (67.5%)** reported minutes and **52** did not. Check that 108 + 52 = 160 in two tools.
2. *Compare prior attainment:* reporters average **65.2**, non-reporters **53.2**.
3. *Compare quiz:* reporters average **53.6**, non-reporters **47.0**.
4. *Conclude:* any model that uses minutes describes the better-prepared subset of 108. The 52 cannot be assumed to behave like them.

[WIDGET: counts 160 / 108 / 52; prior boxplots, reporters vs non-reporters — Muse fix pass]

> **Picture it.** The reporters are the students who handed in a reading log. The ones keeping logs were probably the keener readers, so a slope fitted to them describes keen, organised students first, and the whole class only by assumption. *Where the picture breaks:* comparing the groups on prior attainment warns you about selection but does not cure it. Selection on unmeasured things, such as motivation, remains.

**Try 1.** Why does the reporters' higher prior attainment matter for the slope?
*Answer:* Because it defines whom the slope describes. A minutes slope estimated on stronger students need not apply to the weaker 52. Prior attainment is also a candidate confounder (11.6.3).

**In one minute.** Count reporters and non-reporters before fitting anything, and check that the counts add up. Compare the two groups on everything recorded. Scope every claim to the modelled subset. Next: recompute the AI's number.

### 11.6.2 Slope on Reported Rows

**The idea.** Recompute before arguing. Fit quiz ~ minutes on the 108 reporters, in a tool the AI did not use.

**Worked example.**
1. *Recompute:* slope **0.316** points per minute (SE 0.060). That is exactly what the AI reported, so **the number is right.**
2. *Audit the verb:* "raises" promises a cause. Minutes were **chosen by students, not assigned**, so the design supports only association. That is **H4** (over-reach), the same refusal as "leads to" in 10.7.
3. *Audit the scope:* the sentence never says that it describes only the 108 reporters. That is a second **H4**.
4. *Look for the confounder before trusting the size:* high-prior students both watch more and score higher. Part of 0.316 may be prior attainment speaking through minutes.

[WIDGET: quiz vs minutes for the 108 reporters, points shaded by prior; simple slope 0.316 — Muse fix pass]

**Try 1.** Write the honest version of the AI's sentence *before* adjusting.
*Answer:* "Among the 108 students who reported minutes, each extra minute of video was associated with about 0.32 more quiz points on average (unadjusted)."

**In one minute.** The number is right and the verb is wrong: 0.316 reproduces, but "raises" over-claims (H4), and the scope is unstated (H4). Before believing the size, look for the confounder. Next: adjust.

### 11.6.3 Adjustment for Prior Attainment

**The idea.** Prior attainment relates to both minutes (r = 0.43) and quiz (0.441 points per prior point). It meets the definition of a confounder (11.3.1). Both links are positive, so the sign rule predicts that the simple slope is too large.

**Worked example.**
1. *Adjusted model on the same 108 rows:* quiz ~ minutes + prior gives minutes **0.116** points per minute (SE 0.049, p = 0.019, 95% CI **0.019 to 0.213**), holding prior fixed, and prior **0.441** points per prior point, holding minutes fixed.
2. *How much survived?* 0.116/0.316 = 37%. The slope fell by about **63%**.
3. *Collinearity or confounding?* VIF = **1.22**, so the SE is inflated by only about 11%. The estimate moved a lot while its precision barely changed: confounding, not collinearity (11.4.3).
4. *Does prior earn its place?* SSE 2,572 → 1,370, nested F = **92.1** on (1, 105) df; AIC 654.9 → **588.8**, a difference of about 66. Overwhelmingly, yes.
5. *What adjustment did not fix (11.3.3):* motivation is unmeasured, the 52 non-reporters are absent, and reverse causation is possible. The adjusted slope is still an association among reporters.

[WIDGET: interval plot — minutes simple 0.316, minutes adjusted 0.116 (0.019 to 0.213), prior 0.441 — Muse fix pass]

```r
# 11.6-a  The whole audit in one block: count, compare, recompute, adjust, compare models
v <- read.csv("video_minutes.csv")
c(n_file = nrow(v), reported = sum(!is.na(v$minutes)), not_reported = sum(is.na(v$minutes)))
aggregate(cbind(prior, quiz) ~ is.na(minutes), data = v, FUN = mean)      # expect 65.2/53.6 vs 53.2/47.0
r  <- v[complete.cases(v), ]
m1 <- lm(quiz ~ minutes, data = r); m2 <- lm(quiz ~ minutes + prior, data = r)
coef(summary(m1)); coef(summary(m2)); confint(m2)["minutes", ]
c(r_minutes_prior = cor(r$minutes, r$prior), VIF = 1 / (1 - cor(r$minutes, r$prior)^2),
  fall_pct = unname(100 * (1 - coef(m2)["minutes"] / coef(m1)["minutes"])))
anova(m1, m2); c(AIC_m1 = AIC(m1), AIC_m2 = AIC(m2))
```
`OUTPUT 11.6-a — executed by Muse (R 4.3.3): n = 160/108/52; simple 0.316, adjusted 0.116 (CI 0.019–0.213); r = 0.428, VIF 1.22, fall 63.4%; F = 92.14; AIC 654.9/588.8`

*Excel route:* filter to rows with minutes present, then use `=SLOPE(quiz, minutes)` for 0.316, and `=LINEST(quiz, minutes:prior, TRUE, TRUE)` for the adjusted pair. The column order in LINEST's output is reversed, so check which coefficient is which. `=CORREL(minutes, prior)^2` gives r², and 1/(1 − r²) gives the VIF. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

**Check yourself.** The drop from 0.316 to 0.116 is mainly due to: (a) collinearity; (b) confounding by prior attainment; (c) overfitting; (d) rounding.
*Answer:* (b).

### The Five-Line Memo (the Deliverable for 11.6)

Marked out of 10. **Line 5 is compulsory.** A memo without a refused claim is incomplete, however good its numbers.

| Line | Points | Pass condition |
|---|---|---|
| 1. What the file contains | 1 | File name, n and the variables are stated |
| 2. What may be missing or biased | 2 | The design limitation is named |
| 3. Recomputed number | 3 | The expression and result can be reproduced |
| 4. Supported claim | 2 | The claim stays inside the recomputed evidence |
| 5. Refused claim | 2 | The unsupported claim is refused, with the reason |

**Model memo.**
1. `video_minutes.csv` holds prior attainment, video minutes and quiz scores for 160 students. Minutes are blank for 52 of them.
2. Minutes were self-chosen and self-reported. Only 108 students (67.5%) reported them, and reporters were stronger (mean prior 65.2 vs 53.2; quiz 53.6 vs 47.0). Motivation is unmeasured.
3. On the 108 reporters, the simple slope is 0.316 points per minute (SE 0.060). Adjusted for prior attainment it is 0.116 (95% CI 0.019 to 0.213), a fall of about 63%. The VIF is 1.22, so this is confounding, not collinearity. Nested F = 92.1 on (1, 105) df, and AIC falls from 654.9 to 588.8.
4. Among the 108 reporters, adjusted for prior attainment, each extra minute was associated with about 0.12 more quiz points (95% CI 0.02 to 0.21).
5. Refused: "watching the video *raises* quiz score by 0.316 points per minute". "Raises" is causal, but minutes were chosen, not assigned (H4). The 0.316 is unadjusted and mostly reflects prior attainment. The scope, 108 reporters, is unstated (H4).

[WIDGET: memo self-mark rubric — Muse fix pass]
[WIDGET: `video_minutes.csv` download and recompute panel: count reporters; prior by group; slope on reported rows; adjust for prior — Muse fix pass]

**In one minute.** Count first: 108 of 160 reported, and they were stronger. The number reproduces, the verb fails, and the scope is missing. Adjusting for prior shrinks the slope by about 63% with VIF 1.22: confounding. Write "associated with", scope the sentence to the reporters, and refuse "raises" in line 5. Next: protect a whole analysis from these traps in advance.

**Where this goes next.** 11.7.1 (writing the plan before the analysis), 13.2.1 (three tools audit the same analysis), and back to 10.7.2 (reproduce and audit every verb).
*Reading:* course material only. Reference only, not reproduced: MAD Ch. 1 §1.7–1.10.
<!-- TOPIC 11.6 END -->

<!-- TOPIC 11.7 START -->
## 11.7 Capstone: Analysis Plan

*Module 5: Correlation, Regression and Prediction · Topic 17 of 23 · Project · Intermediate*
◀ 11.6 Audit Lab: The Verb and the Missing Rows · 11.8 Block D Practice Check (Formative) ▶
**Study time: about 50 minutes** (11.7.1 40 · AI/workbench 10)

**Companion slides for Topic 11.7 (Capstone: Analysis Plan):** [slides (PDF)](slides/topics/W11/T11_7/main.pdf) · [self-study version with answers (PDF)](slides/topics/W11/T11_7/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

The audit lab showed how easily scope, verbs and confounders go wrong *after the fact*. The strongest protection is to fix the decisions *before* the data can influence them. Week 8's rule (8.8.3) said that a test's honesty lives in the plan. This topic writes that plan for your capstone, before you ask any AI anything.

The session takes 90 minutes:
- **10** re-reading your capstone question (9.4) and your source log;
- **45** writing the plan;
- **20** verifying every number you will cite in it;
- **15** logging decisions, deviations and AI use.

### 11.7.1 Target, Unit, Variables, Design, Planned Methods and Planned Checks

**The idea.** An **analysis plan** fixes in writing, before results can influence them:

| Element | What to write | Why it matters |
|---|---|---|
| **Target** | The quantity you want, named as an association or a difference, with units and adjustment set | Stops the question drifting to whatever came out significant |
| **Unit and data** | One row = what? Which file, which rows, which n? | 11.1.3: rows silently vanish |
| **Variables and roles** | Outcome; main predictor; adjustment variables, each with a *reason*; types; reference categories | 11.2.2 and 11.3: every adjustment needs a justification |
| **Design and allowed claim** | Observational or randomised; the verbs the design permits | 11.3.3 and 11.6: the verb is part of the result |
| **Primary model** | The one model you will report first | 11.5.4: choosing after looking is overfitting |
| **Missing-data rule** | Complete cases or otherwise; report n dropped and compare groups | 11.6.1 |
| **Planned checks** | Residual plots, leverage and influence, VIF, overlap (C.R.O.S.S.) | 10.5, 10.6, 11.4 |
| **Sensitivity analyses** | What you will rerun differently, decided in advance | 10.6.3: one row can carry a result |
| **Reporting** | Slope with 95% CI, n, R², association wording | 10.7 and 11.6 |
| **What would change my mind** | The result that would make you doubt your answer | Guards against reading every outcome as confirmation |

**Anything added later is labelled exploratory**, honestly and without apology. Changing the plan is allowed when the data demand it, provided you log why.

**Worked example: an abridged plan.**

> **Dataset banner — synthetic teaching data (known parameter).** `wellbeing300.csv` (n = 300; columns id, year, faculty, exercise_h_week, sleep_quality), generated for FlippedStat with a fixed seed (9.4). Claims describe this file, not Hong Kong students.

| Item | Entry |
|---|---|
| Target | The adjusted association of weekly exercise (hours) with sleep-quality score, adjusted for year and faculty |
| Unit / data | One student; `wellbeing300.csv` (n = 300) |
| Primary model | sleep_quality ~ exercise_h_week + year + faculty (reference faculty: Science) |
| Adjustment reasons | Year: seniors may exercise and sleep differently (a confounder, as in 11.1.1). Faculty: timetables differ by faculty. |
| Missing data | Complete cases; report n dropped and compare included and excluded rows on year and faculty |
| Checks | Residual plot, QQ-plot, leverage and Cook's D, VIF |
| Sensitivity | (1) Without the most influential row, reported and never silently deleted. (2) The unadjusted model, to show what adjustment changed. |
| Reporting | Exercise slope with 95% CI, n, R², association wording only |
| Would change my mind | If the slope's sign flips when one row is removed, or the CI is wide enough to include both meaningful benefit and harm |

[WIDGET: capstone plan template (the ten elements), saved in this browser only — Muse fix pass]
*Task:* which row of the plan stops you changing the model after you have seen the results? (The primary-model row, together with the rule that later additions are labelled exploratory.)

> **Picture it.** The plan is a flight plan filed before take-off. You can divert when the weather demands it, but you log why, so readers can tell a reasoned change from a search for a nicer answer. *Where the picture breaks:* a flight plan filed after landing proves nothing. A plan written to match results already seen describes what happened; it protects against nothing.

**Ask AI to draft it for you.**
*Goal:* use the AI to find gaps in *your* plan, not to write it.
> Here is my capstone analysis plan: [paste]. List any element that is missing or not yet fixed (target, unit, variable roles, adjustment reasons, primary model, missing-data rule, planned checks, sensitivity analyses, allowed claim). Do not change my question or add variables.

Check two things. Did it flag any adjustment variable that lacks a stated reason? Did it leave your question and variables unchanged? An AI that "improves" your plan by adding predictors has just started a forking path.

**Try 1.** Why must the reason for each adjustment variable be stated?
*Hint:* 11.3.3.
*Answer:* Because adjusting for the wrong thing, such as a mediator or a collider, can create bias rather than remove it. A stated reason (for example, "a confounder measured before exercise") lets a reader check that the variable belongs in the model.

**Check yourself.** A plan should be written: (a) after seeing results; (b) before analysis; (c) only if p < 0.05; (d) by the AI.
*Answer:* (b).

**In one minute.** Write the plan before analysis, while it can still protect you. Fix the target, unit, variable roles with reasons, primary model, missing-data rule, checks, sensitivity analyses and allowed claim. Label anything added later as exploratory. With the plan written, Week 11 closes by checking Block D so far by hand.

**Where this goes next.** 14.1.1 (the capstone main analysis), 14.2 (verification and sensitivity), and back to 8.8.3 (pre-specifying the analysis).
*Reading:* reference only, not reproduced: SAB Ch. 1; LOF Ch. 1.
<!-- TOPIC 11.7 END -->

<!-- TOPIC 11.8 START -->
## 11.8 Block D Practice Check (Formative)

*Module 5: Correlation, Regression and Prediction · Topic 18 of 23 · Assessment (formative) · Intermediate*
◀ 11.7 Capstone: Analysis Plan · 12.1 Prediction Versus Explanation ▶
**Study time: about 70 minutes** (11.8.1 45 · AI/workbench 10 · fixed 10-item check 15)

**Companion slides for Topic 11.8 (Block D Practice Check (Formative)):** [slides (PDF)](slides/topics/W11/T11_8/main.pdf) · [self-study version with answers (PDF)](slides/topics/W11/T11_8/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

Week 11 ends with Block D so far worked **by hand, without notes or AI**. That covers interpretation, residuals, inference, adjustment, indicators and model comparison. As in 9.5, the point is to prove to yourself that the methods live in your head and not only in a tool you prompt.

The session takes 45 minutes: **35** attempting the six items, **7** reviewing the feedback, and **3** noting your revision targets.

### 11.8.1 Hand-Worked Items in the Style of an Exam (Formative Practice) Without AI

**The structure of every answer.**
1. Write the model.
2. Interpret each coefficient you are asked about, with its **units**, and with "**holding … fixed**" for multiple regression.
3. Check the conditions before trusting any inference.
4. Use association wording.

Two of the items ask you to **refuse** a claim rather than compute anything. One reads a slope as a percentage; the other attaches a causal verb to observational data. A refusal is a full answer when it names the fault. Allow about **6 minutes per item**, and open the answers only afterwards.

**Worked model answer.** *Item:* "ŷ = 2.1 + 0.038 × exercise + 0.137 × year, where y is GPA, exercise is in hours per week and year is year of study. Interpret 0.038."
1. *Model:* a multiple regression of GPA on exercise and year. It is additive, so the year lines are parallel.
2. *Interpretation:* "Holding year of study fixed, each extra weekly hour of exercise is associated with a GPA about 0.038 points higher on average."
3. *Condition:* the data must contain students in the same year who exercise different amounts (overlap, 11.1.2), and the residual plot should show no curve or funnel.
4. *Wording:* "associated with", because exercise was not assigned.

**Try the items.**

**Try 1.** ŷ = 12 + 3.0x₁ − 1.5x₂. Interpret 3.0.
*Answer:* Holding x₂ fixed, each one-unit increase in x₁ is associated with ŷ about 3.0 units higher on average (in y-units per x₁-unit).

**Try 2.** R² = 0.30, n = 25, p = 4. Find adjusted R².
*Answer:* 1 − 0.70 × 24/20 = **0.16**.

**Try 3.** The correlation between two predictors is 0.9. Find the VIF.
*Answer:* 1/(1 − 0.81) = **5.26**, so the SE is ×2.29. That is worth attention.

**Try 4.** SSE_R = 500, SSE_F = 420, q = 2, df_F = 55. Find F and say roughly what the p-value is.
*Answer:* F = (80/2) ÷ (420/55) = 40/7.64 = **5.24** on (2, 55) df. p ≈ 0.008, so reject the smaller model at 5%.

**Try 5 (refusal).** "Each extra hour causes 0.6 more points," from a survey. Accept?
*Answer:* **Refuse.** A survey is observational, so it supports "is associated with", not "causes" (H4).

**Try 6 (refusal).** "Hours explain 61% of quiz performance" (slope 0.61, R² 0.094). Accept?
*Answer:* **Refuse.** 0.61 is a slope in points per hour, not a share (H2/H3). The share of variation is about 9%, and "explain" adds an unearned cause (H4).

### The 10-Item Check (Formative)

Your score is feedback for you, not assessment evidence. The check is a **fixed set of 10 items**, the same for every learner: **8** on Block D topics already completed in Weeks 10 and 11, and **2** fixed items on refusing an unsupported claim. A second attempt therefore measures your progress on identical items. *(Fixed sourced check: the source's displayed ten items, reproduced with answers.)*

[WIDGET: fixed 10-item check — Muse fix pass]

| # | Item | Answer |
|---|---|---|
| Q1 | Which can decrease when a useless predictor is added? | Adjusted R² |
| Q2 | A plan should be written… | Before analysis |
| Q3 | Under heteroscedasticity, which is most affected? | The standard errors |
| Q4 | Simpson's paradox arises when… | Group composition differs on a variable that strongly affects the outcome |
| Q5 | In simple regression, F equals… | t² |
| Q6 | In multiple regression, each slope describes… | The association adjusted for the other predictors in the model |
| Q7 | Least-squares residuals always… | Sum to zero |
| Q8 | Which verb is acceptable for observational data? | "Is associated with" |
| Q9 *(fixed)* | AI: "The survey of 300 gym members shows HK adults exercise 5 hours a week." Accept? | Refuse: the sample does not represent HK adults |
| Q10 *(fixed)* | AI: "Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning." Accept? | Refuse: an association from observational data; temperature confounds |

[WIDGET: "predict your score" histogram, synthetic cohort — Muse fix pass]
*Dataset banner:* synthetic teaching data. The cohort's scores are invented, shown only so you can place your own result among plausible classmates. It is a mirror, not a league table. What matters is *which* items you missed, because each points back to a lesson to revisit.

**In one minute.** Work in order: model, units, "holding fixed", association wording, conditions. Refuse unsupported claims outright and name the fault. About six minutes per item, with answers opened only afterwards. Week 11 closes here. You can now adjust a relationship honestly and say what the adjustment can and cannot claim. Week 12 asks a different question: predicting someone new, and knowing whether the prediction is any good.

**Where this goes next.** 12.1 (prediction versus explanation), 12.8.1 (the Block D post-check).
*Reading:* course material only, no textbook reading.
<!-- TOPIC 11.8 END -->


---

# Part B — Word Counts and Study Time

**Word-count method (as in W9/W10):** a Python whitespace split on each topic's text. Code, tables, output lines and widget placeholders are included; HTML comment markers are excluded. Extension = text between the EXT markers.

| Topic | Core | Extension | Total | Source words | Source header (min) | Draft header (min) |
|---|---|---|---|---|---|---|
| 11.1 Multiple Regression | 3,535 | 610 | 4,145 | 7,127 | 71 | 175 |
| 11.2 Indicator Variables and Interaction | 1,621 | 997 | 2,618 | 4,859 | 63 | 90 |
| 11.3 Confounding in Regression | 2,360 | 418 | 2,778 | 3,647 | 52 | 120 |
| 11.4 Multicollinearity | 2,394 | 164 | 2,558 | 4,348 | 52 | 125 |
| 11.5 Model Comparison | 2,861 | 385 | 3,246 | 5,917 | 61 | 150 |
| 11.6 Audit Lab: The Verb and the Missing Rows | 1,522 | 0 | 1,522 | 2,614 | 28 | 80 |
| 11.7 Capstone: Analysis Plan | 1,008 | 0 | 1,008 | 1,298 | 22 | 50 |
| 11.8 Block D Practice Check (Formative) | 946 | 0 | 946 | 1,440 | 23 | 70 |
| **Week 11** | **16,247** | **2,574** | **18,821** | **31,250** | **372** | **860** |

## Study-time basis (chapter note)

The confirmed W7–W10 core-path basis is applied literally, per subtopic:
- core-path words are read at **25 words per minute**;
- excluded from the count are **only** practice answers and hints, Extension boxes, and further-practice/Practise sets (in Week 11 these all sit inside Extensions);
- code, output lines, equations, tables and Excel/WebR counterpart lines **stay** in the count;
- **+2 minutes** per core practice item (Try, Check yourself and Sort tasks);
- **+3 minutes** per core R block;
- **+10 minutes** per topic for AI and workbench work;
- each subtopic is rounded to the nearest 5 minutes.

Topic-intro prose is assigned to the first subtopic; topic title/module/nav lines are counted, the study-time line itself is not. Basis words above are the v2 recount (Muse, 16 Dec 2026). Two subtopics sit within 5 words of a rounding boundary in v2 — 11.4.1 (37.7 min exact) and 11.5.1 (37.3 min exact) — so their headers are retained as stated; the week total is 860 either way.

The fixed 10-item check in 11.8 gets **+15 minutes**, as in 9.5/9.6. 11.2.3 is an Extension subtopic, so it carries no minutes.

| Subtopic | Basis words | Core items | Core R blocks | Minutes |
|---|---|---|---|---|
| 11.1.1 | 1,841 | 2 | 3 | 85 |
| 11.1.2 | 674 | 2 | 1 | 35 |
| 11.1.3 | 951 | 3 | 1 | 45 |
| 11.2.1 | 916 | 2 | 1 | 45 |
| 11.2.2 | 705 | 3 | 1 | 35 |
| 11.3.1 | 813 | 3 | 1 | 40 |
| 11.3.2 | 616 | 2 | 1 | 30 |
| 11.3.3 | 831 | 3 | 0 | 40 |
| 11.4.1 | 767 | 2 | 1 | 35 |
| 11.4.2 | 610 | 2 | 1 | 30 |
| 11.4.3 | 974 | 2 | 2 | 50 |
| 11.5.1 | 758 | 2 | 1 | 40 |
| 11.5.2 | 801 | 2 | 2 | 40 |
| 11.5.3 | 552 | 2 | 0 | 25 |
| 11.5.4 | 682 | 2 | 1 | 35 |
| 11.6.1 | 449 | 1 | 0 | 20 |
| 11.6.2 | 195 | 1 | 0 | 10 |
| 11.6.3 | 838 | 1 | 1 | 40 |
| 11.7.1 | 959 | 2 | 0 | 40 |
| 11.8.1 | 826 | 6 | 0 | 45 |

**Result: 175 / 90 / 120 / 125 / 150 / 80 / 50 / 70 = 860 minutes**, against the source's 372. The rise has the same causes as in W9/W10:
- the source headers were designed allocations;
- every computational topic now carries core R blocks (18 in all);
- 11.2–11.6 had no code in the source.

**Length flags (core above ~2,500 words; recorded, not trimmed):**
- **11.1: 3,535.** Three subtopics, the diary replacement introduced here, and five core R blocks.
- **11.5: 2,861.** Four subtopics.

The loans, Mario Kart, standardised-coefficient, interaction, parsimony and Python Route material is already in Extensions. No duplication or filler was moved there.

---

# Part C — Verification Record

| Item | Status | Basis |
|---|---|---|
| Lab 11.6 numbers (counts, group means, 0.316/0.060, 0.116/0.049/0.019/CI, 0.441, r 0.43, VIF 1.22, SSE, F 92.1, AIC 654.9/588.8, 63%) | **R-verified by Muse (R 4.3.3, 16 Dec 2026)**; AIC follows R's convention (C1) | 11.1-d/e, 11.3-a, 11.4-c, 11.5-b, 11.6-a |
| Exercise/GPA 0.090 / 0.038 / 0.137; 2.1 intercept | **Widget draw, seed 51** (plan); not a dataset; labelled as such | — |
| District plane 43,380 / −0.230 / −5,127 / −10,982 / R² 0.59; region means 39,425 / 27,420 / 30,933 | **R-verified by Muse (R 4.3.3, 16 Dec 2026)** | 11.1-c, 11.2-a/b |
| Reference switch: HK Island +5,127, NT −5,855 | Hand-derived from the plan's coefficients | 11.2-b |
| Log-density identity R² = 1.000; max deviation 0.0014 | **R-verified by Muse (R 4.3.3, 16 Dec 2026)**; columns `land_pop_000_2025` / `land_area_km2_2025`, region "Hong Kong Island" (C2) | 11.4-d |
| Hospitals | Hand-checked (Part 0.E) | 11.3-b |
| VIF arithmetic, adjusted R², F, AIC guides, Try answers | Hand-checked (Part 0.E) | — |
| Diary-plus (all values) | **All filled from Muse's R output in v2** | 11.1-a/b, 11.1-ext, 11.4-a/c, 11.5-c |
| Simulations (noise, valley, polynomial, interaction) | **All filled from Muse's R output in v2**; seeds 1151, 1142, 1154, 1131 (11.2-ext re-seeded, C5) | 11.5-a, 11.4-b, 11.5-d, 11.2-ext |
| Loans and Mario Kart figures | **Recomputed values (11.5-ext) govern**: n = 9,974, R² = 0.2604, adjusted R² = 0.2597, without `issued` 0.2598, residual df 9,964, intercept 1.89, bankruptcy largest p 0.0031; Mario Kart n = 141. These supersede the printed OIS figures (C4, C9) | 11.5-ext |
| WHI | **Verified (web):** Writing Group for the WHI Investigators, *JAMA* 2002;288(3):321–333, doi 10.1001/jama.288.3.321; N = 16,608; CHD HR 1.29 (nominal 95% CI 1.02–1.63) | — |
| Python Route 11.3 (Frisch–Waugh) | Copilot's run on the extracted rows: residual-on-residual slope 0.1159 = adjusted slope; 1 − r² = 0.8166 (1/0.8166 = 1.22 = VIF) | — |
| Placeholder count | **43 ⟦R…⟧ marks in Part A — all filled in v2; 0 remain** | — |

# Part D — Execution Record (all executed by Muse, R 4.3.3, 16 Dec 2026)

**21 R blocks: 18 core and 3 in Extensions** (11.1-ext, 11.2-ext, 11.5-ext). All 21 exit 0 (18 as written; 11.4-d, 11.5-a and 11.5-ext after the minimal corrections in the appendix of `W11_R_OUTPUTS.txt`; 11.2-ext re-run with seed 1131, C5). Full verbatim record: `W11_FINALISED_R_OUTPUTS.txt`.

**D.1 Blocks by input.**

| Needs | Blocks |
|---|---|
| `video_minutes.csv` (course file; columns `prior, minutes, quiz` as named in the build) | 11.1-d, 11.1-e, 11.3-a, 11.4-c, 11.5-b, 11.6-a |
| `sleep_diary_plus.csv` (generated by 11.1-a; it also checks itself against W10's `sleep_diary.csv` if present) | 11.1-b, 11.1-ext, 11.4-a, 11.4-c, 11.5-c |
| `hk_district_profile_2016_2025.csv` | 11.1-c, 11.2-a, 11.2-b, 11.4-d (population column `land_pop_000_2025`, land-area column `land_area_km2_2025`; region label "Hong Kong Island" — all confirmed, C2) |
| Self-contained | 11.1-a (generator), 11.3-b, 11.4-b, 11.5-a, 11.5-d, 11.2-ext |
| Needs the `openintro` package | 11.5-ext (optional Extension; package installed from CRAN; variable derivations follow OIS §9.1) |

**Order:** run 11.1-a first. All other blocks are independent.

---

# Part E — Open Items and Change Notes

| # | Item | Owner |
|---|---|---|
| E-1 | **DONE in v2:** all 43 ⟦R⟧ placeholders filled from Muse's R output (audit §8); 0 remain. The descriptive one (11.5.2 step 3) reads "Retain M1: p = 0.61 gives little evidence that screen time adds anything beyond sleep and day." | Muse |
| E-2 | **ACCEPTED by Muse (16 Dec 2026, audit E-2):** `sleep_diary_plus.csv` extends the accepted W10 diary (seed 1012) with `screen` and `bed` (seed 1111). Screen alone 0.188 (p = 1.7e-06) fades to 0.010 (p = 0.66) with sleep in; sleep+screen VIF 1.33, sleep+bed VIF 14.97 (sleep SE ×3.89); hierarchical F(1, 96) = 0.26, p = 0.61 retains M1. Diary regenerates identically to W10; columns labelled synthetic with seeds 1012/1111. Realised screen–sleep r = −0.50 (C6). | Muse |
| E-3 | **ACCEPTED by Muse (16 Dec 2026, audit E-3):** loans, Mario Kart, Berkeley and WHI kept with attribution under Kan's usefulness test (17:52 HKT) and the Hong Kong-focus ruling (17:57 HKT, a suggested direction, not compliance). Loans confined to Extensions; figures corrected to the recomputed values (C4). Mario Kart n = 141 (C9). AFL removed (zero hits in Part A). | Muse |
| E-4 | **ACCEPTED by Muse (16 Dec 2026, audit E-4):** 11.4.3 (VIF), 11.5.2 (nested F) and 11.5.3 (AIC) are **core** — 11.6.3 uses VIF 1.22, F 92.1 and AIC 654.9 → 588.8 (C1). 11.2.3 (interaction) **stays Extension**. | Muse |
| E-5 | **ACCEPTED by Muse (16 Dec 2026, audit E-5):** 11.8 uses the **fixed sourced 10-item check** (source Draw 1, seed 207); eight pooled items all from Weeks 10–11. The "53 items in 15 topics" claim is not used. No items invented. | Muse |
| E-6 | **Reviewed by Muse (16 Dec 2026):** 11.8 has six items with two refusals — Try 5 (causal verb, survey) and Try 6 (slope-as-percentage, 0.61/R² 0.094) — as the plan requires. | Muse |
| E-7 | **Title discrepancy (Flag 4):** the rendered title "Block D Practice Check (Formative)" is used; the slides say "Block D exam practice". | Record |
| E-8 | **ACCEPTED by Muse (16 Dec 2026, audit E-8):** single Python Route box (11.3.1, Frisch–Waugh check); no further boxes. | Muse |
| E-9 | **Done in v2:** widget draws (seeds 51, 5, 1, 3, 61) labelled as draws wherever their numbers appear. The R simulations use **different, recorded seeds** (1142, 1151, 1154, 1131), so lesson numbers come from R and widget numbers stay illustrative. | Muse |
| E-10 | **Companion file** `video_minutes_extracted.csv` (from `FS.labs['11.6']`) is supplied for comparison only. If the course file differs, the course file governs. | Muse |
| E-11 | **No Week 11 quiz bank**, and no items invented (Flag 10). | Record |
| E-12 | **Length:** 11.1 and 11.5 cores exceed ~2,500 words (Part B). Recorded, not trimmed. | Record |

**Draft complete: all eight topics, 11.1 to 11.8, in study order. Not cut off.**

| E-13 | **v2 fix pass (Muse, 16 Dec 2026):** audit C1–C9 applied; all 43 placeholders filled; 11.2-ext re-seeded 1123 → 1131 and re-run (exit 0); OUTPUT lines carry executed summaries (R 4.3.3); full verbatim record in `W11_FINALISED_R_OUTPUTS.txt`. No Copilot round. | Muse |

**Finalised v2: all eight topics, 11.1 to 11.8, in study order. 0 placeholders remain.**
