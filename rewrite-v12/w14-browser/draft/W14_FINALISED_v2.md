# FlippedStat v12.x — Week 14 FINAL v2: Capstone Completion

**Prepared for:** Muse (Architect, task organiser and auditor). **Drafted by:** Copilot (Brain and content writer). **Date:** 16 December 2026 (HKT).
**Status:** FINAL v2. Not for publication. The live site (v11.33) stays frozen and untouched. Kan is Director; publishing and release decisions are his alone.
**Governing documents:**
- Muse's Week 14 instruction message (16 Dec 2026), which stands in for the chapter plan. `W14_CHAPTER_PLAN.txt` was resent after the draft (see 0.A).
- `W14_FROZEN_SOURCE_EXTRACT.txt` (79,052 bytes, SHA-256 1feb910f…607e).
- The whole frozen build, rejoined from two chunks (23,883,588 bytes, SHA-256 cc9072a1…0e18).
- `W13_FINALISED_v2.md` (105,680 bytes, SHA-256 cc81f73c…42f4), with `W13_R_OUTPUTS.txt` and `W13_DRAFT_AUDIT.md`: the authority for the capstone file's verified figures.

The source is raw material only. No source sentence is carried over.
**Study order = numbering order:** 13.7 → 14.1 → 14.2 → 14.3 → 14.4 → 14.5 → 14.6 → Module 8 post-check → E1.1.

---

## Part 0 — Pre-drafting checks

### 0.A Files and the missing chapter plan

Seven of the eight files you listed arrived, and all seven verified. `W14_CHAPTER_PLAN.txt` is not among the attachments. I drafted from your message, which restates the plan in detail (arc, thread, figures, handovers, flags), and from the extract. If the plan file holds anything your message does not, especially the text of Flags 8–10 and 12–13, which the message does not restate, please resend it and I will reconcile.

**Update (Muse, finalisation):** the chapter plan file (`W14_CHAPTER_PLAN.txt`) was resent after the draft, and Copilot confirmed it is processing it. The plan's Flags 8–10 and 12–13 are now in hand; the audit found no point where the draft contradicts the plan. No drafting change follows.

### 0.B The plan, confirmed back in my own words

- **Arc.** Finish the capstone honestly.
  - 14.1 runs the planned main analysis.
  - 14.2 verifies every number by a route that could disagree, then tests how fragile the conclusion is, one decision at a time.
  - 14.3 writes it up in two checkable pages, with a memo and an AI appendix.
  - 14.4 lets a peer test it with the rubric.
  - 14.5 says it aloud in five minutes.
  - 14.6 answers the reviewer, reflects with evidence, and closes the course with the exit survey.
- **Thread.** *"The check is the work: name the error, log the run, show the rows"*, Week 13's thread turned on the student's own finished analysis.
- **The capstone file.** One file, `wellbeing300.csv`, the five-column extract audited in 13.5 and explored in 13.7:
  - 300 rows, 254 complete for `sleep_quality ~ exercise_h_week + factor(year) + faculty`, 46 excluded;
  - exercise 0.138 points per weekly hour (95% CI 0.068 to 0.208), with R² 0.089 for the whole model only;
  - exercise maximum 21.0 hours;
  - the three out-of-range sleep values (F-7) stay, with a declared sensitivity row.

  The source's warning about the worked 14-column version is kept in one paragraph in 14.1. No worked-version-only figure is used.
- **Returning Week 11 figures.** 0.316 (n = 108) and 0.116 (95% CI 0.019 to 0.213) appear only as a reflection example (14.6.2), kept distinct from the capstone's 0.138.
- **Other figures, as given:**
  - verification-log rows (14.2.1);
  - nested F(1, 245) = 15.08, p = 0.0001, R² 0.033 → 0.089, adding 0.056 (14.2.2 Extension);
  - IMRaD ¼ + ½ + ¾ + ½ = 2 pages and 150 + 300 + 450 + 300 = 1,200 words (14.3);
  - rubric total = Σ weight × score ÷ 4, so 3 → 18.75 and 2 → 12.5 (14.4);
  - briefing of five minutes at ~130 wpm, with its finding sentence (14.5);
  - hours: core 115.82, electives 50.00, total 165.82, labelled estimates (14.6.3).
- **Handovers.** All honoured, as built on rather than re-taught:
  - 13.7 → 14.1 and 13.5 → 14.1;
  - 13.3.1 → 14.2.1 and 13.3.2 → 14.3.1 (the methods note);
  - 13.4.1 → 14.5.1;
  - 13.6.2 → 14.6.2 (the revision checklist);
  - 13.1 H-codes → 14.4;
  - 12.8 → 14.3 (the self-audit of the Results paragraph);
  - 12.5.4 / 12.7.2 → 14.3.1 (the fairness note);
  - 11.7.1 → 14.1 / 14.2; 10.6.3 → 14.2.2; 1.9.2 → 14.2.1; 1.5.3 → 14.6.2.
- **Excluded tool / non-Hong Kong.** The Week 14 source names no excluded tool and none is introduced. There is no non-Hong Kong case study. The Hong Kong spine is kept: commute modes (14.1), the Hong Kong university committee (14.5) and the CUHK teaching data. No Python Route box, and no quiz items.

### 0.C Python cross-check of the capstone file (R governs)

On the build's embedded `wellbeing300.csv` (8,003 bytes, SHA-256 0d6ec4d5…6601, byte-identical to the W13 audit file):

| Quantity | Given / W13-verified | Python | Status |
|---|---|---|---|
| n; exercise; CI; R² | 254; 0.138; 0.068–0.208; 0.089 | 254; 0.1380; 0.0680–0.2080; 0.0891 | MATCH |
| Nested: parameters; residual df; F; p | F(1, 245) = 15.08; 0.0001 | 9 parameters; df 245; F 15.079; p 0.000133 | MATCH (F-1 settled: 1 + 3 year + 4 faculty + exercise = 9) |
| R² without exercise; added | 0.033; 0.056 | 0.0330; 0.0561 | MATCH |
| Sensitivity: without sleep > 10; without 21.0 h; capped at 14.062 | 0.113 (0.041–0.185); 0.124; 0.136 (W13 E-2) | 0.1130 (0.0410–0.1849), n 251; 0.1240 (0.0509–0.1971), n 253; 0.1357 (0.0630–0.2085) | MATCH |
| Sensitivity: most influential student (max Cook's D) | — | **W139 (year 1, Arts, 11.7 h, sleep 1.792), D = 0.035**; without: 0.1495 (0.0798–0.2191), n 253 | Filled in v2 (R) |
| Sensitivity: unadjusted; log₂(1 + x) per doubling; blank faculty as category | — | 0.1453 (0.0758–0.2148); 0.4961 (0.2160–0.7763); 0.1245 (0.0569–0.1921), n 269 | Filled in v2 (R) |
| 21.0-h student: leverage; Cook's D; VIF for exercise | — | h 0.120 (3.4 × 0.035); D 0.025; VIF 1.01 | Filled in v2 (R) |

**Every sensitivity row is positive and every interval excludes 0** (Python). The largest move is the out-of-range sleep row (0.113). R governs all of these, and the lesson text now carries the R-verified values (filled in v2).

### 0.D Source inconsistencies (Flags 1–7, 11, 14–15, as given in your message)

| Item | Resolution |
|---|---|
| 14.2.2 sensitivity rows have no numbers | **R block 14.2-b writes every row** (eight rows: the primary, the source's four, and the three declared in 13.7). No number is invented; every row is filled in v2 (R). |
| Nested F(1, 245) parameter count | Verified: 9 parameters on 254 rows, so 245 df. Stated in the Extension text. |
| Nested block duplicated in the code inventory | **One block** (14.2-ext), executed once. |
| **Nested block's `na.omit(w)` (new)** | As written, the source's block reads the file with default settings, so blank faculty is a level and `na.omit(w)` keeps **269** rows. That gives a different model and F, not F(1, 245). Rewritten with `na.strings = c("NA", "")` and an explicit 254-row filter, the same fix as W13 C5. The pitfall is explained in the Extension. |
| Two wordings of the 0–4 scale (14.4) | **One set:** "missing or contradicted / present but unchecked / partly checked with one material gap / complete with a minor omission / complete, independently checked and correctly scoped". This set is tied to the marking rules. The second set is dropped. |
| 241 / 268 example numbers | Banner-labelled as a **fabricated example report** in 14.4 and 14.6.1; never near the capstone's 300 / 254. |
| 14.5 Try 1 (0.08, 0.02–0.14, 0.01); 14.2.2 Try 1 (0.08 / 0.03); 14.6.2 log (seed 2026, mean 43.92) | Each is labelled as practice numbers or as a separate practice exercise. |
| Duplicated "W14.3" tag on 14.5; no tag on 14.6 | No W14.x tags are reproduced in the rewrite (headers use topic numbers). |
| "Where the picture breaks: Where the picture breaks:" | Not reproduced. |
| Worked 14-column version vs the extract | The warning is kept once (14.1); one file's numbers are used throughout. |
| IMRaD fractions and word targets | Consistent at about 600 words a page; the arithmetic is stated in 14.3. |

### 0.E New findings for Muse

- **F-2 (most influential ≠ most active).** The source's 14.2.2 AI checklist says "253 without the most active student", beside a planned check "excluding the row with the largest Cook's distance". These are **different students**:
  - the largest Cook's D (Python) is W139, at 11.7 h with sleep 1.79, D = 0.035;
  - the 21.0-hour student has D = 0.025.

  Both rows give n = 253, so a careless table would merge them. The lesson keeps them as rows 1 and 2, explains why (10.6.2), and the checklist now says to name each row by what it removed. The text is filled in v2 (R). **Confirmed in R.**
- **F-3 (Excel RSQ cannot verify the model R²).** The source's verification-log row checks R² 0.089 with Excel `RSQ`. `RSQ(y, x)` returns the squared correlation of a **one-predictor** line, a different quantity, so it cannot verify a multiple-regression R². The row now uses `LINEST`'s statistics output, and the lesson names the trap as a Statistical-principles check. Block 14.2-a prints both quantities side by side.
- **F-4 (electives).** The extract describes E1–E4 but **not E5**; the hours chart lists E5 (8.83 h). E5 appears in the hours table with no description invented. E5 one-liner: none exists in the extract; none invented (E-7).
- **F-5 (session plans).** I kept every session-plan total (150 / 120 / 105 / 45 / 30 / 30). I relabelled the 14.4 and 14.6 steps to fit their tasks: the source's "attempt without notes or AI" wording belongs to quiz pages. The 14.6 split is now 10 / 15 / 5 across its three subtopics (the source had 20 / 5 / 5). Record or revert.
- **F-6 (citation).** Thabane et al. (2013), "A tutorial on sensitivity analyses in clinical trials: the what, why, when and how", *BMC Medical Research Methodology* 13: 92, **verified online** (PMC3720188; DOI 10.1186/1471-2288-13-92). Course-internal codes (BRU, GRÄ, SAB, LOD, COX, OIS, IMS, FS-M1, FS-M8, §7.3) are not external citations.

**Conventions.**
- Every R output line cites Muse's execution (R 4.3.3, 16 Dec 2026) and gives the verified values; the full verbatim record is `W14_R_OUTPUTS.txt`.
- Prose numbers are W13-verified, given in the plan message, hand-checked, or R-verified and filled in v2.
- Widgets are `[WIDGET … — Muse fix pass]`.
- The one Extension (14.2.2, the nested comparison) sits between EXT markers.

---

# Part A — Lesson text, in study order

<!-- TOPIC 14.1 START -->
## 14.1 Capstone: Main Analysis

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 13 of 18 · Project · Intermediate*
◀ 13.7 Capstone: Exploration · 14.2 Capstone: Verification and Sensitivity ▶
**Study time: about 95 minutes** (14.1.1 85 · AI/workbench 10)

**Companion slides for Topic 14.1 (Capstone: Main Analysis):** [slides (PDF)](slides/topics/W14/T14_1/main.pdf) · [self-study version with answers (PDF)](slides/topics/W14/T14_1/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

Week 13 prepared the ground: the file is audited (13.5), the analyst has been tested (13.6) and the first look is written down, surprises included (13.7). This week finishes the capstone and closes the core course. Its thread is the same as last week's, now turned on your own finished work: **the check is the work: name the error, log the run, show the rows.**

This topic does one thing: it runs the main analysis, the one you named in your plan (11.7) as the answer to your question. Run it exactly as planned, and do not improve it because of what the results look like.

The session takes 150 minutes: **15** re-reading your plan and log, **75** doing the analysis, **40** verifying every number you will report, and **20** logging decisions, deviations and AI use.

> **Dataset banner — synthetic teaching data (known parameter).** `wellbeing300.csv`, with its codebook: 300 students; columns `id`, `year` (1–4), `faculty`, `exercise_h_week` (hours of exercise last week) and `sleep_quality` (0–10, higher = better). Blanks mean "not answered". Generated for FlippedStat with a fixed seed, so the generating truth is known. Claims describe this file, not CUHK or Hong Kong students.

**One file, one set of numbers.** Every number this week comes from `wellbeing300.csv`, the five-column file audited in 13.5 and explored in 13.7. The slide decks use parallel synthetic practice files with the same structure and different numbers: treat them as extra practice with the same checks, not a second answer key. Earlier versions of these pages used a fuller fourteen-column version of the file, so figures you meet elsewhere may differ in detail. The rubric is one rubric everywhere, out of 100: question and plan 10, data integrity and protection 15, method 15, verification 25, interpretation 20, AI transparency 10, communication 5.

### 14.1.1 Inference or Modelling from at Least Two Blocks

**The idea.** The **main analysis** is the primary analysis you named in advance as the answer to your main question. Run it in four steps, in this order, logging each one.

1. **Recount the sample.** Rows in the file, rows complete for the model, and the reason each excluded row was dropped, variable by variable. The analysis sample is a stated decision, not whatever the software silently kept (11.1.3, 13.2).
2. **Fit the planned model exactly as specified.** Record the estimate with its **units**, its **95% confidence interval** and the **n actually used**.
3. **Check it.**
   - Residuals: is there a pattern the model missed (10.5)?
   - Leverage and influence: are unusual points steering the fit (10.6)?
   - The **variance inflation factor** (VIF) where predictors share information (11.4).
4. **Interpret with association wording.** Adjustment compares existing students with each other. It assigns nobody to exercise more, so the verbs stay associational (11.3.3).

**At least two blocks.** The capstone rubric asks for methods from at least two blocks of the course, and your log names them. For the worked capstone:
- **Block A** supplies the description in 13.7: medians, spreads, histograms and a scatterplot;
- **Block D** supplies the adjusted regression with its interval;
- **Block C** supplies the inferential reading of that interval.

The two-block rule is not a quota to be ticked. It makes sure the main result is seen twice, once described and once modelled, so the second view can contradict the first.

**Resist improvements suggested by the results.** If the fitted model tempts you to add a variable, drop a row or switch the outcome scale, the plan says no. A change made *because of* the result turns a planned analysis into a search (8.9.2). Real reasons do sometimes appear, such as a variable that turns out to be miscoded. When one does, log the deviation with its reason, and report the planned model as well.

**Worked example: the main analysis of the worked capstone.**
1. *Recount.* 300 students in the file. **254** are complete for `sleep_quality ~ exercise_h_week + factor(year) + faculty`, so **46** are excluded, each because at least one model variable is blank. The blanks are faculty **15**, exercise **16** and sleep **15**; the three counts add to exactly 46, so each excluded student is blank on exactly one model variable (year has no blanks). Complete and incomplete rows have similar mean year of study (2.43 against 2.46, from the 13.5 audit), so year alone does not suggest a selective drop.
2. *Fit.* The exercise coefficient is **0.138 sleep-quality points per weekly hour of exercise (95% CI 0.068 to 0.208)**, adjusted for year and faculty, on n = 254. Over five extra hours a week that is about 0.7 points, plausibly from about 0.3 to 1.0, on a 0–10 scale.
3. *R² belongs to the whole model.* R² = **0.089**: exercise, year and faculty together line up with about 9% of the variation in sleep quality. It is **never** "exercise explains 8.9%". How much belongs to exercise itself is a separate question, answered by the nested comparison in 14.2.2.
4. *Check.*
   - Residuals against fitted values: no clear pattern in the bulk — the cloud is centred on zero with roughly even spread, the lowess stays near zero across the fitted range except for small upturns at the sparsely populated ends, and the Q-Q points track the line closely.
   - The 21.0-hour student: leverage **0.120**, about **3.40** times the average leverage of 9/254 = 0.035, and Cook's distance **0.025**.
   - The largest Cook's distance in the file is **0.035**, belonging to **W139 (file row 139; year 1, Arts, 11.7 h/week, sleep 1.79)**.
   - VIF for exercise: **1.01**.
5. *Interpret.* "Among the 254 students with complete data, those who exercised more tended to report slightly better sleep quality, holding year and faculty fixed: about 0.14 points per weekly hour (95% CI 0.07 to 0.21). The design is observational, so this is an association, not an effect of exercise."

[WIDGET: scatter of sleep quality against weekly exercise for the 254 complete rows, with the adjusted line (slope 0.138, CI band 0.068–0.208); the 21.0-hour student marked; caption "points unadjusted, line adjusted" — Muse fix pass]
*Task:* the line carries the adjusted slope, while the points are unadjusted, so the cloud need not hug the line. Compare the line's rise over five hours with step 2, then find the 21-hour student, whose pull 14.2.2 will test.

```r
# 14.1-a  Recount, then fit the planned model exactly as specified
w <- read.csv("wellbeing300.csv", na.strings = c("NA", ""))          # blank cells are missing, numeric or text
model_cols <- c("sleep_quality", "exercise_h_week", "year", "faculty")
cc <- complete.cases(w[, model_cols])
c(rows_in_file = nrow(w), complete_for_model = sum(cc), excluded = sum(!cc))
colSums(is.na(w[, model_cols]))                                       # reasons, variable by variable
table(n_blank_model_vars = rowSums(is.na(w[!cc, model_cols])))        # overlap among the 46
m <- lm(sleep_quality ~ exercise_h_week + factor(year) + faculty, data = w)
c(n_used = nobs(m), estimate = unname(coef(m)["exercise_h_week"]))
confint(m)["exercise_h_week", ]; summary(m)$r.squared
```
`OUTPUT 14.1-a — executed by Muse (R 4.3.3): 300 rows, 254 complete, 46 excluded; blanks sleep 15, exercise 16, year 0, faculty 15; n = 254; exercise 0.138, 95% CI 0.068–0.208; R² 0.089`

```r
# 14.1-b  The planned checks: residuals, leverage and influence, VIF
w <- read.csv("wellbeing300.csv", na.strings = c("NA", ""))
m <- lm(sleep_quality ~ exercise_h_week + factor(year) + faculty, data = w)
d <- model.frame(m); h <- hatvalues(m); D <- cooks.distance(m)
par(mfrow = c(1, 2))
plot(fitted(m), resid(m), xlab = "fitted", ylab = "residual"); abline(h = 0, lty = 2)
lines(lowess(fitted(m), resid(m)), col = 2)
qqnorm(rstandard(m)); qqline(rstandard(m))
k21 <- which.max(d$exercise_h_week)
c(h_21h = unname(h[k21]), mean_h = mean(h), times_average = unname(h[k21] / mean(h)), D_21h = unname(D[k21]))
kD <- which.max(D); cbind(row = kD, d[kD, ], D = round(D[kD], 4))   # the most influential student
c(id_max_D = w$id[as.integer(rownames(d)[kD])])                      # the most influential student's id
aux <- lm(exercise_h_week ~ factor(year) + faculty, data = w[complete.cases(w[, c("sleep_quality", "exercise_h_week", "year", "faculty")]), ])  # VIF for exercise, by hand
c(VIF_exercise = 1 / (1 - summary(aux)$r.squared))
```
`OUTPUT 14.1-b — executed by Muse (R 4.3.3): 21-h student h 0.120 (3.40 × mean 0.035), D 0.025; max D 0.035, W139 (file row 139; year 1, Arts, 11.7 h, sleep 1.79); VIF 1.01`

*Excel counterpart:* `=COUNTIFS(C2:C301,"<>",D2:D301,"<>",E2:E301,"<>")` gives 254. Build 0/1 columns for years 2–4 and the four non-reference faculties, then use `=LINEST(sleep, [exercise and the seven indicator columns], TRUE, TRUE)` on the same 254 rows. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

> **Picture it.** The main analysis is the flight itself, after the preparation on the ground. You follow the filed plan, log every manoeuvre, and note any diversion with its reason, so the journey can be reconstructed afterwards. *Where the picture breaks:* a pilot may divert for weather, but not because another airport has a nicer view. Changing the model for a prettier result turns a planned analysis into a search, and the honest label for that is "exploratory".

**Where you meet it: two-block analyses in other capstones.**
- *Blocks A and C.* Describe Hong Kong commute times by mode (MTR, bus, minibus, walking) with medians and spreads first, then give a Welch interval for the difference between two modes.
- *Blocks B and D.* Simulate a rare-event risk many times to see how much counts vary by chance, then compare an observed count with what that risk predicts.
- *Blocks C and D.* Run a χ² test of association between two categorical variables first, then a regression that adjusts for a confounder that might explain the association away.

**Ask AI to draft it for you.**
*Goal:* the planned model drafted with AI as a coding companion in R, Python or Excel, checked line by line against your plan.
> [Paste prompt contract.] Here is my analysis plan: [paste]. Using only the attached file, write and execute code for EXACTLY this plan: print rows in the file and rows used (with reasons), the primary estimate with its 95% CI, and the planned diagnostic plots. Do not add analyses that are not in the plan. Use association language only.

Read the draft before running anything, and check three things.
- Are the variables, model and missing-value rule the same as your plan's, with nothing quietly added or dropped? Read how the file is loaded, too: a reader that treats a blank text cell as a category, rather than as missing, keeps rows your plan excludes (13.5).
- Does the code print n, with reasons, so that 254 reconciles with the 300 in the file?
- Are there no extra analyses beyond the plan, and no causal verbs (improves, boosts, leads to) on an observational association?

Then run the code yourself and compare its output with your own independent check, number by number (14.2.1).

**Try 1.** Your plan said "adjust for year"; the AI's code also added "sleep medication". What do you do?
*Hint:* what does the plan say about additions?
*Answer:* Remove it from the main analysis, which runs as planned. If there is a substantive reason to look at medication, add it later as a clearly labelled exploratory analysis and log why. Never let an addition the AI proposed become part of the primary result without a logged deviation.

**Check yourself.** The primary result should be reported as: (a) a p-value only; (b) a chart only; (c) "significant"; (d) an estimate with units and a 95% CI, plus n.
*Answer:* (d).

**In one minute.** Run the main analysis as planned, from at least two blocks, and log any diversion. Recount n first: rows in the file, complete cases, and the reason for every exclusion. Report the estimate with units, its 95% CI and n, then the checks, in association wording. R² belongs to the whole model. Next: prove that every number can be traced and independently checked.

**Where this goes next.** 14.2.1 (verification log), 14.2.2 (sensitivity checks), and back to 11.7.1 (the analysis plan), 13.5.1 (the data audit) and 13.7.1 (exploration).
*Reading:* OIS Ch. 9 (multiple regression); IMS (whole text). Reference only, not reproduced: course note FS-M8 (capstone).
<!-- TOPIC 14.1 END -->

<!-- TOPIC 14.2 START -->
## 14.2 Capstone: Verification and Sensitivity

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 14 of 18 · Project · 2 Intermediate*
◀ 14.1 Capstone: Main Analysis · 14.3 Capstone: Report ▶
**Study time: about 130 minutes** (14.2.1 55 · 14.2.2 65 · AI/workbench 10)

**Companion slides for Topic 14.2 (Capstone: Verification and Sensitivity):** [slides (PDF)](slides/topics/W14/T14_2/main.pdf) · [self-study version with answers (PDF)](slides/topics/W14/T14_2/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

You have a primary result. It now has to survive two kinds of scrutiny, and they are different.
- **Verification** asks whether every number is what you say it is: traceable to the rows and code that produced it, and checked by a route that could have disagreed.
- **Sensitivity** asks whether the conclusion depends on decisions you could reasonably have made differently.

A result can pass the first and fail the second.

The session takes 120 minutes: **10** re-reading your plan and log, **60** doing the checks, **30** verifying every number you will report, and **20** logging decisions, deviations and AI use.

> **Dataset banner — synthetic teaching data (known parameter).** `wellbeing300.csv`, as in 14.1: 300 students, 254 complete for the pre-specified model. Claims describe this file, not CUHK or Hong Kong students.

### 14.2.1 Verification Log

Every number in your report must be traceable and independently checked. That means every number, not most of them, and it includes the small ones nobody expects to be wrong.

**The idea.** A **verification log** has **one row per reported number**, with six columns:

| Column | What it records |
|---|---|
| **As reported** | The number exactly as it appears, with units |
| **Where** | The section, paragraph, table or caption |
| **How produced** | The script or file, and the line |
| **Independent check** | A route that could have disagreed: another tool, another formula, a hand count |
| **Result** | Match, or mismatch and what was done |
| **H-code** | The code, if an AI error was found (13.1.1) |

This is 13.3.1's provenance chain, drawn as a table: each row is one number's receipt.

Three rules make the log mean something.
1. **Apply C.R.O.S.S. in full to the numbers the conclusion leans on.** That is Count the rows, Recompute by another route, use an Other tool, test the Statistical principles, and check Sources and scope (1.9.2). For the headline estimate, all five steps, not one.
2. **Small numbers matter.** An n in a table that disagrees with the Methods section, or a percentage in the abstract copied from an earlier draft, shows that checking stopped where it became tedious. A reader who finds one stale number stops trusting the others.
3. **A check with no row did not happen.** The log is your evidence that verification actually took place rather than being intended or assumed, and the rubric's heaviest criterion (verification, 25 points) is marked from it.

**An independent check must be able to disagree.** Rerunning the same script, or asking a second AI tool to confirm the first, cannot catch a shared mistake (13.2). The check needs a different route: Excel against R, matrix algebra against `lm()`, a hand count against a filtered row count. It must also measure the **same quantity**. A check of the wrong number agrees by accident or disagrees for no reason.

**Worked example: three log rows for the worked capstone.**

| As reported | Where | How produced | Independent check | Result | H-code |
|---|---|---|---|---|---|
| 0.138 (0.068–0.208) | Results ¶2 | R, `model.R` (14.1-a) | Python `statsmodels` on the same 254 rows; Excel `LINEST` with the indicator columns | match | — |
| n = 254 | Methods | R audit script (13.5-a) | Excel `COUNTIFS` on the three model columns | match | — |
| R² 0.089 | Table 2 | R, `summary(m)$r.squared` | Excel `LINEST` statistics row (R² of the **whole** model) | match | — |

1. *The headline slope* is checked in two other programs on exactly the same rows. It does not depend on one program.
2. *The sample size* is checked by a count that never touches the model code.
3. *The R²* is checked with `LINEST`'s statistics output, which reports the R² of the model actually fitted. A tempting shortcut fails here. Excel's `RSQ(sleep, exercise)` returns the squared correlation of a **one-predictor** line, a different and smaller quantity (**0.063**), so it cannot verify 0.089. A "mismatch" from `RSQ` would be a wrong check, not a wrong number. Choosing a check that measures the same quantity is the Statistical-principles step of C.R.O.S.S.

```r
# 14.2-a  Three independent routes inside R for the three logged numbers
w <- read.csv("wellbeing300.csv", na.strings = c("NA", ""))
cols <- c("sleep_quality", "exercise_h_week", "year", "faculty")
d <- w[complete.cases(w[, cols]), cols]
c(n_by_count = nrow(d))                                                 # count, without the model
X <- model.matrix(~ exercise_h_week + factor(year) + faculty, data = d); y <- d$sleep_quality
b <- solve(crossprod(X), crossprod(X, y))                                # normal equations, not lm()
e <- y - X %*% b; s2 <- sum(e^2) / (nrow(X) - ncol(X))
se <- sqrt(diag(s2 * solve(crossprod(X))))["exercise_h_week"]
t_star <- qt(0.975, nrow(X) - ncol(X))
c(b_exercise = b["exercise_h_week", 1], lower = b["exercise_h_week", 1] - t_star * se,
  upper = b["exercise_h_week", 1] + t_star * se, df = nrow(X) - ncol(X))
c(R2_whole_model = 1 - sum(e^2) / sum((y - mean(y))^2),                  # what LINEST reports
  r2_one_predictor = cor(d$exercise_h_week, y)^2)                         # what RSQ reports: a different quantity
```
`OUTPUT 14.2-a — executed by Muse (R 4.3.3): n = 254; exercise 0.138, 95% CI 0.068–0.208, df 245; whole-model R² 0.089; one-predictor r² 0.063`

[WIDGET: verification-log table builder (as reported · where · how produced · independent check · result · H-code), with a counter "numbers logged · without an independent check · errors found and coded"; saved in this browser only — Muse fix pass]
*Task:* add one row for a number in your own draft, ideally from a table or a figure caption rather than the Results paragraph you have already read three times.

> **Picture it.** The verification log is a receipt for every number: where it came from, which rows and code produced it, and who checked it by a different route. *Where the picture breaks:* a number without a receipt does not go in the report, however plausible it looks. Plausibility is what fluent AI output supplies for free, and it is not evidence.

**Ask AI to draft it for you.**
*Goal:* AI lists every number in your draft, including those in tables and captions, and you verify each one. Listing is clerical; verifying is judgement.
> List every number in this draft report (including n, percentages, estimates, CIs, p-values, dates) with the sentence it appears in, as a table with an empty column 'how I verified it'. Do not verify anything yourself. Draft: [paste].

Check two things. Did it catch numbers inside tables, figure captions and the abstract, not only the main text? Is the "how verified" column left empty for your own checks, not pre-filled with invented reassurances?

**Try 1.** Which numbers deserve an independent recomputation, not just a second look?
*Hint:* which numbers does the conclusion lean on?
*Answer:* Every number the conclusion depends on: n, the headline estimate and its interval, R² if you quote it, and every number repeated in the abstract, memo and briefing. A number that appears in several places must match in all of them, so check each appearance, not just the first.

**Check yourself.** A verification-log row must record: (a) the AI tool only; (b) the number, a screenshot of the AI's answer and the time it was produced; (c) the number, how it was produced, and how it was independently checked; (d) the p-value only.
*Answer:* (c).

**In one minute.** One row per reported number, from the abstract to the captions. Each needs an independent check by a route that could disagree and that measures the same quantity. Run C.R.O.S.S. in full on the key numbers. Next: whether verified numbers survive different reasonable decisions.

### 14.2.2 One Sensitivity Check per Key Decision

Verification showed that the numbers match your decisions. It did not show that those decisions were the only reasonable ones. You used complete cases, kept the one student who reported 21 hours of exercise, and adjusted for year and faculty. Would the conclusion survive other reasonable choices?

**The idea.** A **sensitivity analysis** repeats the primary analysis with **exactly one decision changed**, so any movement can be blamed on that decision. Do **one check per key decision**, chosen in advance where possible, before you know which answers flatter the result.

Typical checks follow the decisions you actually made:
- without an influential point that might be levering the slope (10.6.3);
- unadjusted against adjusted;
- a transformation, where the scale is in question;
- a different missing-data rule, where complete cases may select particular students;
- without values the audit found impossible.

Three rules govern the reporting.
1. **Report every check you ran,** in one table at the same precision, not just the reassuring ones. Selective reporting is advertising, not evidence.
2. **Read each row against the primary,** on two questions: does the direction change, and does the interval move enough to change the practical reading?
3. **Big changes are reported prominently,** not buried, and the conclusion's wording is weakened to match.

**Show n on every row.** Some checks change the estimate; some change who is included. Without n you cannot tell which.

**Worked example: the sensitivity table for the worked capstone.** The first five checks were declared before the main model was fitted: rows 1 and 4 in the 11.7 plan, rows 2, 3 and 6 after exploration in 13.7. Rows 5 and 7 test the two remaining key decisions, the outcome-scale choice for a right-skewed predictor (13.7) and the missing-data rule. Every row comes from block 14.2-b.

| # | Check (one decision changed) | n | Estimate | 95% CI |
|---|---|---|---|---|
| 0 | **Primary, as planned** | 254 | **0.138** | **0.068 to 0.208** |
| 1 | Without the most influential student (largest Cook's distance) | 253 | 0.149 | 0.080 to 0.219 |
| 2 | Without the 21.0-hour student | 253 | 0.124 | 0.051 to 0.197 |
| 3 | Exercise capped at the upper fence (14.062 h) | 254 | 0.136 | 0.063 to 0.209 |
| 4 | Unadjusted (no year or faculty) | 254 | 0.145 | 0.076 to 0.215 |
| 5 | log₂(1 + exercise): points per **doubling**, a different scale | 254 | 0.496 | 0.216 to 0.776 |
| 6 | Without the three sleep values above the 0–10 scale | 251 | 0.113 | 0.041 to 0.185 |
| 7 | Blank faculty kept as its own category (269 rows instead of 254) | 269 | 0.124 | 0.057 to 0.192 |

1. *Rows 1 and 2 are different checks.* The student with the most extreme exercise is not necessarily the one with the most influence. Influence needs leverage *and* a residual against the trend (10.6.2). Block 14.1-b names the most influential student: **W139 (year 1, Arts, 11.7 h/week, sleep 1.79), Cook's D 0.035**. It is not the 21-hour student: the 21.0-hour student is **W195 (sleep 10.5), Cook's D 0.025**. Both rows have n = 253, so they look alike in a careless table. Name each row by what was removed. Rows 2 and 6 overlap in one student — W195, whose sleep value of 10.5 is one of the three out-of-range values — so they are not independent evidence.
2. *Direction:* Yes — all eight rows are positive, from 0.113 to 0.496 (row 5 is per doubling).
3. *Intervals:* Yes — every interval lies above 0 (the lowest lower bound is 0.041, row 6).
4. *The largest move:* row **6**, at **0.113 (0.041 to 0.185)**. Removing the three impossible sleep values matters because they sit in the 254 complete rows (13.5). The file, not the codebook, is wrong there, so the primary analysis stays on the file as supplied, and the row is reported beside it.
5. *Different questions, not averages.* Row 4 asks a different question (no adjustment), and row 5 uses a different scale (per doubling of exercise, not per hour). Read them for stability of direction, never average them with the others.
6. *The conclusion sentence, matched to the table:* "The direction and the exclusion of zero held across all seven checks; the size ranged from about 0.113 to 0.149 points per weekly hour, smallest when the three impossible sleep values were removed." (Row 5, per doubling, is not part of the per-hour range.)

```r
# 14.2-b  The sensitivity table: one decision changed per row (same outcome and units unless labelled)
w  <- read.csv("wellbeing300.csv", na.strings = c("NA", ""))
fm <- sleep_quality ~ exercise_h_week + factor(year) + faculty
cols <- c("sleep_quality", "exercise_h_week", "year", "faculty")
d  <- w[complete.cases(w[, cols]), ]
row_of <- function(label, m, term = "exercise_h_week")
  data.frame(check = label, n = nobs(m), estimate = round(coef(m)[term], 3),
             lower = round(confint(m)[term, 1], 3), upper = round(confint(m)[term, 2], 3), row.names = NULL)
m0 <- lm(fm, data = d)
kD <- which.max(cooks.distance(m0))
d$ex_cap <- pmin(d$exercise_h_week, 14.0625); d$lx <- log2(1 + d$exercise_h_week)
w7 <- w; w7$faculty[is.na(w7$faculty)] <- "Missing"
d7 <- w7[complete.cases(w7[, cols]), ]
tab <- rbind(
  row_of("0 primary", m0),
  row_of("1 without most influential (max Cook's D)", lm(fm, data = d[-kD, ])),
  row_of("2 without the 21.0 h student", lm(fm, data = d[d$exercise_h_week < 21, ])),
  row_of("3 exercise capped at 14.062 h", lm(sleep_quality ~ ex_cap + factor(year) + faculty, data = d), "ex_cap"),
  row_of("4 unadjusted", lm(sleep_quality ~ exercise_h_week, data = d)),
  row_of("5 log2(1 + exercise), per doubling", lm(sleep_quality ~ lx + factor(year) + faculty, data = d), "lx"),
  row_of("6 without sleep > 10", lm(fm, data = d[d$sleep_quality <= 10, ])),
  row_of("7 blank faculty as a category", lm(fm, data = d7)))
tab
d[kD, cols]; c(max_cooks_D = unname(cooks.distance(m0)[kD]))              # who row 1 removed
c(id_max_D = w$id[as.integer(rownames(d)[kD])])                              # the most influential student's id
```
`OUTPUT 14.2-b — executed by Muse (R 4.3.3): 8 rows — primary 254 / 0.138 (0.068–0.208); row 1 253 / 0.149 (0.080–0.219); row 2 253 / 0.124 (0.051–0.197); row 3 254 / 0.136 (0.063–0.209); row 4 254 / 0.145 (0.076–0.215); row 5 254 / 0.496 (0.216–0.776) per doubling; row 6 251 / 0.113 (0.041–0.185); row 7 269 / 0.124 (0.057–0.192); max D 0.035, W139`

[WIDGET: sensitivity forest plot from block 14.2-b: one row per check, estimate with 95% CI, dashed line at 0, rows 4–5 labelled "different question / different scale"; editable rows for the student's own checks — Muse fix pass]
*Task:* read each row against the primary. Does any row change the direction, or move the interval enough to change the practical conclusion?

> **Picture it.** Sensitivity analysis is shaking a table to see whether the vase stays upright. You shake to learn how much disturbance the arrangement takes, and a stable result survives reasonable shakes. *Where the picture breaks:* shaking until the vase falls, trying alternatives until the result changes, is not the point. Neither is shaking only where the table is sturdy. Choose the shakes in advance.

**Where you meet it.**
- *Clinical trials:* pre-specified sensitivity analyses for missing data are standard in trial reporting, because a conclusion that depends on one assumption about dropouts is partly a conclusion about that assumption.
- *This course:* the Week 9 three-arm trial was the fragile opposite. With all students p = 0.034, and without one extreme score p = 0.093 (9.1.2): one observation carried the claim across the threshold.

<!-- EXT START -->
> **Extension — Exercise's Own Contribution: a Nested Comparison**
>
> A reader asks how much of the 8.9% belongs to exercise itself. The whole-model R² cannot answer that, because it credits all the predictors jointly. Fit the nested model without exercise (the same model with one term removed) on the **same 254 students**, and compare (11.5.2).
>
> ```r
> # 14.2-ext  Nested comparison on the same 254 rows: does exercise add to year and faculty?
> w <- read.csv("wellbeing300.csv", na.strings = c("NA", ""))
> d <- w[complete.cases(w[, c("sleep_quality", "exercise_h_week", "year", "faculty")]), ]
> m0 <- lm(sleep_quality ~ factor(year) + faculty, data = d)
> m1 <- update(m0, . ~ . + exercise_h_week)
> anova(m0, m1)
> c(n = nobs(m1), parameters = length(coef(m1)), R2_without = summary(m0)$r.squared,
>   R2_with = summary(m1)$r.squared, added = summary(m1)$r.squared - summary(m0)$r.squared)
> ```
> `OUTPUT 14.2-ext — executed by Muse (R 4.3.3): F(1, 245) = 15.08, p = 0.0001; n = 254; 9 parameters; R² 0.033 → 0.089; added 0.056`
>
> **Reading it.**
> - **The degrees of freedom come from the parameter count.** The fuller model has nine parameters: the intercept, three year indicators (years 2–4 against year 1), four faculty indicators (against Arts) and exercise. So the residual df are 254 − 9 = **245**, and the comparison is F(1, 245).
> - **The result.** F = 15.08, p = 0.0001. R² rises from 0.033 to 0.089, so exercise adds **0.056, about 5.6 percentage points**, beyond year and faculty. That is a share of the whole model's 0.089, not all of it.
> - **The same test, twice.** With one added term, this F equals the square of the exercise coefficient's t statistic (11.5.2).
> - **Same rows, or it is not a comparison.** The block filters to the 254 complete rows before fitting either model, and it reads blank text cells as missing. A version that loads the file with the default settings and then calls `na.omit()` keeps blank faculty as an extra "category". It then fits both models on 269 rows with a different parameter count, and reports a different F.
>
> *Excel counterpart:* `LINEST` on both models on the same 254 rows; the two statistics-row R² values give 0.089 − 0.033 = 0.056. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`
<!-- EXT END -->

**Ask AI to draft it for you.**
*Goal:* the planned sensitivity checks drafted in R, Python or Excel, one decision changed at a time, with judging what they mean left to you.
> For my primary model [paste formula], write and execute code for these pre-planned sensitivity checks only: (1) excluding the row with the largest Cook's distance, (2) without adjustment variables, (3) [your check]. Print a table: check, n, estimate, 95% CI. Do not add other checks.

Check three things.
- Are only the planned checks there, each changing one decision, with none added because it looked interesting?
- Is n shown for each row, so changes in the estimate can be told apart from changes in who is included? Removing the most influential student and removing the most active student both give n = 253; are they named so that nobody confuses them?
- Is the outcome the same, in the same units, throughout, with rescaled rows such as the per-doubling log row labelled as a different scale?

**Try 1.** Primary 0.08 (0.02 to 0.14); without one student, 0.03 (−0.03 to 0.09). How do you write it? *(These are practice numbers, not the capstone's.)*
*Hint:* what changed, and how far?
*Answer:* "The association was positive in the primary analysis (0.08, 95% CI 0.02 to 0.14), but it depends substantially on one student: without that student, the estimate falls to 0.03 and the interval includes zero (−0.03 to 0.09). The evidence for an association is therefore fragile." Report both rows prominently, and weaken the conclusion's wording to match.

**Check yourself.** A sensitivity check changes: (a) many decisions all at the same time; (b) the research question; (c) the whole data file each time; (d) one key decision at a time.
*Answer:* (d).

**In one minute.** Change one key decision at a time, chosen in advance. Report every check, reassuring or not, in one table, with n on every row. Name rows by what they removed, because "most extreme" and "most influential" are different students. Say plainly if the conclusion moves, and weaken the wording if it does. Next: fit the verified, stress-tested result into two checkable pages.

**Where this goes next.** 14.3.1 (the two-page report), and back to 1.9.2 (C.R.O.S.S.), 10.6.3 (leave-one-out comparison), 11.5.2 (nested F test) and 13.3.1 (provenance).
*Reading:* Thabane, L. et al. (2013), "A tutorial on sensitivity analyses in clinical trials: the what, why, when and how", *BMC Medical Research Methodology* 13: 92. Course notes FS-M1 (C.R.O.S.S.) and FS-M8 (sensitivity analyses). Reference only, not reproduced: BRU Ch. 11 pp. 449–454 (verifying AI analyses); instructors only: GRÄ Ch. 17.
<!-- TOPIC 14.2 END -->

<!-- TOPIC 14.3 START -->
## 14.3 Capstone: Report

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 15 of 18 · Project · Intermediate*
◀ 14.2 Capstone: Verification and Sensitivity · 14.4 Peer Review ▶
**Study time: about 70 minutes** (14.3.1 60 · AI/workbench 10)

**Companion slides for Topic 14.3 (Capstone: Report):** [slides (PDF)](slides/topics/W14/T14_3/main.pdf) · [self-study version with answers (PDF)](slides/topics/W14/T14_3/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

The analysis is run, verified and stress-tested. Now make it legible to someone who was not in the room: a faculty colleague who will trust the conclusion only if the question, the data and the uncertainty are visible together, on two pages.

The session takes 105 minutes: **10** re-reading your plan and log, **55** writing, **25** verifying every number you will report, and **15** logging decisions, deviations and AI use.

> **Dataset banner — synthetic teaching data (known parameter).** `wellbeing300.csv`, as in 14.1 and 14.2. Claims describe this file, not CUHK or Hong Kong students.

### 14.3.1 Two-Page Report, Five-Line Memo and One-Page AI Appendix

**The idea.** The capstone report has three parts.

**1. A two-page report in IMRaD form,** the standard structure for a research report.

| Section | Length | Word target | Must contain |
|---|---|---|---|
| **Introduction** | ¼ page | about 150 | The question, why it matters, the population, the design |
| **Methods** | ½ page | about 300 | The data file and version, unit, variables, analysis n, model, planned checks, stated so that someone could repeat them |
| **Results** | ¾ page | about 450 | The estimate, 95% CI and n in words; one figure; the sensitivity findings |
| **Discussion** | ½ page | about 300 | What it means, its limits and scope, a next step |
| **Total** | **2 pages** | **about 1,200** | |

The page fractions and word targets describe the same budget at about 600 words a page: ¼ + ½ + ¾ + ½ = 2 pages, and 150 + 300 + 450 + 300 = 1,200 words.

**2. A five-line memo,** in the format of the audit labs (10.8, 11.6, 12.4, 12.7). The five lines are: what the file contains; what may be missing or biased; the recomputed number; the supported claim; and the claim you refuse.

**3. A one-page AI appendix:** the six-field AI-use statement of 13.3.2, followed by the verification log of 14.2.1.

Four rules hold the report together.
1. **Every number appears in the verification log first.** Writing selects from checked material; it never creates fresh, unchecked figures. If a sentence needs a number the log does not have, stop writing and go back to 14.2.
2. **Use association wording for observational data** ("was associated with", "went with"), and state the population, so nobody generalises beyond the sampling.
3. **One clear figure beats three busy ones.** Choose the figure that carries the main result with its uncertainty, and let the text do the explaining.
4. **Sensitivity has two homes.** The planned checks belong in **Methods**, and what they found belongs in **Results**. A conclusion that moved under a check is reported there plainly, not saved for the Discussion.

**Audit your own Results paragraph before anyone else does.** Run the C.R.O.S.S. audit you used on flawed AI outputs in 12.8 and 13.6 on your own paragraph. Count: does the n match the Methods? Recompute: is each number in the log? Other tool: checked by a second route? Statistical principles: is R² attached to the whole model? Sources and scope: is the population named, with no causal verb?

**Two notes the report must carry.**
- **The methods note** is your AI-use statement (13.3.2), summarised in one sentence in Methods ("Code was drafted with Copilot Chat and every number was recomputed independently; see the AI appendix"), with the full statement in the appendix.
- **The fairness note.** Week 12 showed that one overall figure can hide very different results by group (12.5.4, 12.7.2). Say which groups the data cover and how big the smallest is. For the worked capstone, every year × faculty cell holds at least 5 students (13.5). Then say what the analysis does **not** show: the exercise slope is one average association across years and faculties, not tested separately within any group. So no claim is made that it holds equally in each, and no group-level conclusion follows.

**Worked example: the Results paragraph, sentence by sentence.**
1. "Of 300 students in the file, 254 had complete data for the primary model and were included in the analysis." *(n first, with the 46 exclusions explained in Methods.)*
2. "Holding year and faculty fixed, each additional weekly hour of exercise was associated with sleep-quality scores about 0.14 points higher (95% CI 0.07 to 0.21; scale 0–10)." *(Estimate, units, interval, association wording.)*
3. "Year, faculty and exercise together accounted for about 9% of the variation in sleep quality (R² = 0.089)." *(R² attached to the whole model.)*
4. "The direction and the exclusion of zero held across all seven sensitivity checks. The estimate was smallest, 0.113 (95% CI 0.041 to 0.185), when three sleep values recorded above the 0–10 scale were removed (Table 2)."
5. "Figure 1 shows the adjusted line with its 95% band over the 254 students." *(One figure.)*

Every one of these numbers is a row in the verification log.

**Worked example: the five-line memo for the worked capstone.**
1. `wellbeing300.csv` holds year, faculty, weekly exercise and a 0–10 sleep-quality score for 300 students; 254 are complete for the planned model.
2. Synthetic, observational, self-reported data. 46 students are excluded for missing values, and three sleep values lie above the stated 0–10 scale.
3. Exercise slope 0.138 (95% CI 0.068 to 0.208), n = 254, adjusted for year and faculty; R² = 0.089 for the whole model.
4. Students who exercised more tended to report slightly better sleep quality, about 0.14 points per weekly hour, holding year and faculty fixed.
5. Refused: "exercise improves sleep". The design is observational, so it supports an association, not an effect (H4).

[WIDGET: IMRaD at a glance (section, length, word target, must contain); four drafting boxes with live word counts against 150 / 300 / 450 / 300; heuristic flags only, saved in this browser — Muse fix pass]
*Task:* which section of your draft is longest relative to its target, and is it longer because it carries evidence, or because it repeats another section?

> **Picture it.** A two-page report is a carry-on bag with a strict size limit. You can take only what you will actually use, packed in a known order so anyone can find it. *Where the picture breaks:* over-packing (every analysis you ran, every subgroup, every alternative model) hides the essentials. Readers who cannot find the main result assume there isn't one.

**Ask AI to draft it for you.**
*Goal:* AI as an editor, not an author. It flags causal verbs, missing units and unsupported claims; the sentences, numbers and judgement remain yours.
> Act as a strict editor. For this draft report [paste], list: sentences with causal verbs on observational data; numbers without units or n; claims not supported by a result in the report; sections over the suggested length (Intro 150, Methods 300, Results 450, Discussion 300 words). Do not rewrite the report.

Check three things.
- Does it quote the exact sentences it flags, so you can find each problem without hunting?
- Did it avoid rewriting your content into its own version, which would smuggle in unchecked claims and wording?
- Has it flagged anything that is actually fine, such as deliberate association wording or a logged number? Judge each flag yourself before changing a word.

**Try 1.** Write memo line 5 for an observational study that found a positive association.
*Hint:* name the claim, then the reason.
*Answer:* "Refused: '[X] causes [Y]' or '[X] improves [Y]'. The design is observational, so it supports an association only; unmeasured differences between students could explain it (H4)."

**Check yourself.** In IMRaD, sensitivity results belong in: (a) the Introduction and the Abstract only; (b) only the AI appendix; (c) Methods (the plan) and Results (the findings); (d) nowhere.
*Answer:* (c).

**In one minute.** IMRaD in two pages (¼ + ½ + ¾ + ½), about 1,200 words, plus the five-line memo and the AI appendix. Every number is already in the verification log. Use association wording, a stated population, one figure, and a fairness note on which groups the result does and does not cover. Next: a peer reader tests whether it persuades without over-claiming.

**Where this goes next.** 14.4.1 (peer review with the rubric), 14.5.1 (the briefing), and back to 12.7.2 (base rates and the fairness table), 13.3.2 (the AI-use statement) and 14.2.1 (the verification log).
*Reading:* reference only, not reproduced: SAB §1.3 (IMRaD); LOD Ch. 6; instructors only: COX Ch. 10.
<!-- TOPIC 14.3 END -->

<!-- TOPIC 14.4 START -->
## 14.4 Peer Review

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 16 of 18 · Assessment · Intermediate*
◀ 14.3 Capstone: Report · 14.5 Oral Briefing ▶
**Study time: about 70 minutes** (14.4.1 60 · AI/workbench 10)

**Companion slides for Topic 14.4 (Peer Review):** [slides (PDF)](slides/topics/W14/T14_4/main.pdf) · [self-study version with answers (PDF)](slides/topics/W14/T14_4/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/06KVQpF_20E)

For thirteen weeks you have audited AI output by asking where the evidence is and who checked the number. Now audit a classmate's report in the same spirit: fairly, specifically and kindly, because its author will use your comments to make it better. The six error codes of 13.1 become your review checks. H1 asks you to count, H3 to recompute, and H4 to check the verb and the scope.

The session takes 45 minutes: **30** reviewing without notes or AI, **10** going back over your comments against the rubric, and **5** choosing the single highest-priority fix.

### 14.4.1 Review One Report with the Capstone Rubric

**The idea.** A review has four outputs:
- a **score of 0–4 on every rubric criterion**, each backed by evidence **quoted from the report**;
- **at least three numbers checked yourself by recomputing them**;
- **one strength**, so the author knows what to keep;
- **the highest-priority fix**, so the author knows what to repair first.

Three habits make the review fair.
1. **Read twice.** Read once for the story, then again with the rubric, so a good story cannot hide an unchecked number.
2. **Weight your attention by the rubric.** Verification (25) and interpretation (20) carry the most weight, because unchecked numbers and unsupported claims matter most.
3. **Comment on the work, not the person, and quote the sentence you discuss,** so the author can find it and judge your point.

**The capstone rubric.** Seven criteria; the weights add to 100.

| Criterion | Weight | What earns the marks |
|---|---|---|
| Question and plan | 10 | The estimand, unit and primary model were fixed before AI use; later additions are labelled exploratory |
| Data integrity and protection | 15 | One ledger: rows in the file, analysis rows, the reason for each drop, missing-value codes, and whether the data are synthetic or real |
| Method | 15 | The method matches the design; conditions, reference categories and at least one pre-specified sensitivity analysis are stated |
| Verification | 25 | Every reported number has an independent check; agreement between AI tools is not verification |
| Interpretation | 20 | The claim matches the design. Causal wording, a slope read as a percentage, and a whole-model R² assigned to one predictor are errors |
| AI transparency | 10 | Tool and version, date, what the AI produced, what was checked and what was changed. Undisclosed AI use scores 0 |
| Communication | 5 | A non-specialist can recover the estimate, its range, n and one limitation |
| **Total** | **100** | |

**The 0–4 scale, the same for every criterion.** Its top is defined by independent checking and correct scope.

| Score | Meaning |
|---|---|
| 0 | Missing or contradicted |
| 1 | Present but unchecked |
| 2 | Partly checked, with one material gap |
| 3 | Complete, with a minor omission |
| 4 | Complete, independently checked and correctly scoped |

If your instructor supplies departmental descriptors, they take precedence.

**From scores to a total.** Multiply each score by its criterion's weight and divide by 4, so a score of 4 earns the full weight:

$$
\text{total}=\sum_{\text{criteria}}\frac{\text{weight}\times\text{score}}{4}\quad(\text{out of }100).
$$

- Verification scored 3 earns 3 × 25/4 = **18.75** of 25 points.
- Verification scored 2 earns **12.5** of 25: half the heaviest criterion lost to one material gap.
- Every criterion scored 2 gives a total of exactly **50**, which is why the rubric calculator below starts there.

```r
# 14.4-a  Rubric arithmetic: weights, scores and the weighted total
weight <- c(question_plan = 10, data_integrity = 15, method = 15, verification = 25,
            interpretation = 20, ai_transparency = 10, communication = 5)
total <- function(score) sum(weight * score / 4)
c(sum_of_weights = sum(weight), all_twos = total(rep(2, 7)),
  verification_3 = 25 * 3 / 4, verification_2 = 25 * 2 / 4)
```
`OUTPUT 14.4-a — executed by Muse (R 4.3.3): weights sum 100; all-twos 50; verification 3 → 18.75; verification 2 → 12.5`

**Worked example: feedback on an example report.**

> **Example banner — a fabricated example report, written for practice.** It is not the worked capstone. Its numbers (a Table 2 n of 241 against a Methods n of 268) belong to this example only.

1. *Strength:* "The sensitivity table is clear and honest, because every check is reported, including the one that moved the estimate."
2. *Priority fix (interpretation):* "Results ¶2 says exercise 'improves' sleep, but the design is observational; please change it to association wording."
3. *Number check (data integrity):* "Table 2 gives n = 241, but Methods gives 268. Which is right, and where do the other 27 go?"
4. *Verification score, with evidence:* "2: the slope and interval are checked in Excel, but n and R² have no independent check (one material gap)."
5. *The heaviest loss:* verification at 2 costs 12.5 of 25 points, the largest single loss on the sheet. That is why the useful feedback concentrates there.

[WIDGET: peer-review radar, one axis per criterion, scores 0–4 for the example report; caption "the radar shows scores, not weights: verification carries 25 of 100 but scored only 2" — Muse fix pass]
[WIDGET: rubric calculator, seven criteria with weights and a 0–4 score each; live weighted total, starting at 50.0 with all scores at 2 — Muse fix pass]

> **Picture it.** Peer review is a second pilot running the pre-flight checklist: not to criticise the captain, but to catch what one pair of eyes misses. You read what is on the page, not what was meant. *Where the picture breaks:* a checklist ticked without looking helps nobody. Evidence for every score turns ticking into reviewing.

**Sort the comments.** Useful feedback or unhelpful feedback? (a) "Results ¶2 uses 'causes'; the design is observational." (b) "Good job!" (c) "Table 2 n (241) differs from Methods (268): which is right?" (d) "The analysis is wrong."
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) useful: it quotes the place and names the problem; (b) unhelpful: no evidence, nothing to act on; (c) useful: specific, checkable, and it asks rather than accuses; (d) unhelpful: no location, no reason.

**Try 1.** Turn "the stats are confusing" into useful feedback.
*Hint:* where, what, and what would fix it?
*Answer:* For example: "In Results ¶2, the interval is given without units ('0.07 to 0.21'). Please add 'sleep-quality points per weekly hour', so a reader can tell what the range measures."

**Check yourself.** Every rubric score should be backed by: (a) the grade you expect the report to get; (b) the AI tool's overall opinion of it; (c) its length and word count; (d) specific evidence from the report.
*Answer:* (d).

**Produce it: rewrite one claim so the design supports it.** The example review's priority fix concerns the sentence "Exercise improves sleep." Rewrite it as one sentence an observational design can support, and add one line of evidence a reviewer could check. Then mark your own answer:
- Does it use associational wording ("is associated with", "tends to"), not "improves" or "causes"?
- Does it say whom the claim is about, without generalising beyond them?
- Does it name the design limit (observational, no random assignment)?
- Can a reviewer check the evidence line in the report: a table, a count or a log entry?

*One model answer:* "Among the 254 students with complete data, those who exercised more tended to report slightly better sleep quality, holding year and faculty fixed; the design is observational. (Evidence: Results ¶2 and verification-log row 1.)"

**In one minute.** Score every criterion with evidence quoted from the report. Recompute at least three numbers yourself. Give one strength and one priority fix. Verification and interpretation carry the most weight, so look hardest there. Next: compress your own report into a five-minute briefing.

**Where this goes next.** 14.6.1 (responding to review), and back to 13.1.1 (error codes H1 to H6) and 14.2.1 (the verification log).
*Reading:* course design specification §7.3 (capstone rubric weights). Course material only, no textbook reading.
<!-- TOPIC 14.4 END -->

<!-- TOPIC 14.5 START -->
## 14.5 Oral Briefing

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 17 of 18 · Project · Intermediate*
◀ 14.4 Peer Review · 14.6 Revision, Reflection and Exit Survey ▶
**Study time: about 50 minutes** (14.5.1 40 · AI/workbench 10)

**Companion slides for Topic 14.5 (Oral Briefing):** [slides (PDF)](slides/topics/W14/T14_5/main.pdf) · [self-study version with answers (PDF)](slides/topics/W14/T14_5/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/A5MgtMhxDOY)

Your report has been reviewed. Now explain it aloud. A department head has five minutes and no statistics training, yet must decide whether to act. What do they need to hear? The smallest honest version of what you found, and how far it can be trusted.

The session takes 30 minutes: **5** re-reading your report and log, **15** drafting and timing the briefing, **5** checking every number you will say against the log, and **5** logging decisions and AI use.

### 14.5.1 Five-Minute Recorded Briefing for a Non-Specialist

**The idea.** Build five minutes around **one message**, in six parts. Trust is established before action is requested.

| Part | Time | What it does |
|---|---|---|
| 1. Question | 0:00–0:45 | What you asked, and why the listener should care |
| 2. Data and design | 0:45–1:30 | Who, how many, and what kind of study |
| 3. Finding, with one chart | 1:30–3:00 | The estimate and its range, in plain words |
| 4. Uncertainty | 3:00–4:00 (shared with part 5) | How far the range lets you trust the finding |
| 5. Limitation | | The main limit, in one sentence, volunteered |
| 6. Recommendation | 4:00–5:00 | What you would do, and what would change your mind |

At about **130 words a minute**, five minutes is roughly 650 spoken words: the length of one Results section and one Discussion, not the whole report.

Three rules keep the briefing honest.
1. **One chart, one number with its range.** Leave every other result in the written report, for readers at their own pace.
2. **Name the main limitation unasked.** Volunteered limits build trust; discovered ones destroy it.
3. **End with what you recommend and what would change your mind.** That shows the conclusion is held by the data, not by pride.

The finding sentence is 13.4.1's lesson spoken aloud: estimate and range in plain words, set against what the listener cares about.

**Worked example: the briefing's core, for the worked capstone.**
1. *The message, said first and repeated last:* "Students who exercised more tended to sleep slightly better."
2. *The number, as a comparison listeners can picture:* "about one point better on a ten-point sleep scale for every seven extra hours of exercise a week; plausibly anywhere from half a point to one and a half." *(7 × 0.138 ≈ 1.0, and 7 × 0.068 to 7 × 0.208 ≈ 0.5 to 1.5.)*
3. *Uncertainty:* "The range stays above zero, so the direction is clear, but the size is modest and not pinned down."
4. *Limitation:* "This was a survey, not an experiment. Students who exercise more may differ in other ways, so it does not show that exercise causes better sleep."
5. *Recommendation:* "Worth including in wellbeing advice as an association to follow up, not as a promise. A trial in which some students were helped to exercise more would tell us whether it actually works."

Time yourself saying parts 1 to 3. If they take more than about 90 seconds, the finding sentence is carrying two findings; cut one.

[WIDGET: five-minute timeline in six parts; five drafting boxes with spoken-time estimates at ~130 words per minute against 45 / 45 / 90 / 60 / 60 seconds; total of 5 min — Muse fix pass]

> **Picture it.** A five-minute briefing is a lift pitch with one chart. Afterwards, the listener should be able to repeat your message to someone else, perhaps in a Hong Kong university committee you never attend. *Where the picture breaks:* cramming every result in is like playing every song on the album in five minutes. Nobody remembers any of them, and completeness becomes a way of hiding.

**Where you meet it.** Briefings for managers in many organisations lead with the answer and then give the evidence, reversing the report's order while attention is freshest.

**Ask AI to draft it for you.**
*Goal:* AI tightens your spoken script for time; you keep every number and every limit.
> Here is my five-minute briefing script [paste] and the verified numbers it may use [paste from the verification log]. Shorten it to about 650 words at 130 words per minute, keeping the six parts in order. Do not add numbers, change any number, remove the limitation, or use causal verbs.

Check three things. Is every number in the shortened script in your verification log, unchanged or sensibly rounded? Has the limitation survived the cut? Has any "tended to" become "makes" or "improves"?

**Try 1.** Translate "b = 0.08, 95% CI 0.02 to 0.14, p = 0.01" for a non-specialist. *(Practice numbers, not the capstone's.)*
*Hint:* a comparison they can picture, with the range.
*Answer:* For an outcome in points: "On average it went up by about a tenth of a point for each extra unit, plausibly by anywhere from a little to about a seventh of a point. That is small but clearly above zero." Drop "p = 0.01": the range already says the result is not zero.

**Check yourself.** How many main messages should a five-minute briefing carry? (a) three; (b) every result; (c) none; (d) one.
*Answer:* (d).

**In one minute.** One message, served by one chart, one number with its range, and one recommendation. Put the estimate and range in words, as a comparison listeners can picture. Volunteer the main limitation, and say what would change your mind. Next: answer your reviewer, reflect, and close the course.

**Where this goes next.** 14.6.1 (responding to review), and back to 13.4.1 (intervals and ranges in plain language).
*Reading:* reference only, not reproduced: LOD Ch. 1; instructors only: COX Ch. 10.
<!-- TOPIC 14.5 END -->

<!-- TOPIC 14.6 START -->
## 14.6 Revision, Reflection and Exit Survey

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 18 of 18 · Assessment · 1 Fundamental, 2 Intermediate*
◀ 14.5 Oral Briefing · Module 8 Post-Check ▶
**Study time: about 100 minutes** (14.6.1 25 · 14.6.2 30 · 14.6.3 35 · AI/workbench 10)

**Companion slides for Topic 14.6 (Revision, Reflection and Exit Survey):** [slides (PDF)](slides/topics/W14/T14_6/main.pdf) · [self-study version with answers (PDF)](slides/topics/W14/T14_6/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/oX_h9K6fWBg)

Three short tasks close the core course. First, answer your reviewer. Second, write down what you can now do that you could not do before, with the evidence. Third, tell the course designers what the course did to your time and confidence.

The session takes 30 minutes: **10** on the response to review, **15** on the reflection, and **5** on the exit survey.

### 14.6.1 Respond to Review

Your reviewer flagged four things: some right, some debatable. You need not accept every comment, but you must answer every one, or the reader cannot tell disagreement from oversight.

**The idea.** A **response to review** answers each comment in one of two ways:
- **"Changed: what, and where"**, naming every location;
- **"Not changed: reason"**, a brief, evidenced reason.

Nothing ends in silence. Three rules follow.
1. **Correctness before style.** Fix numbers, verbs and scope first; length and layout afterwards.
2. **Re-verify any number you changed, by the same independent route,** and update the verification log and AI appendix so they describe the report as it now stands.
3. **Polite disagreement with evidence is fine.** Refusing a causal claim your design cannot support is stronger than complying with it.

Keep the response with the final report, as its record of what was accepted, what was declined, and why.

**Worked example: a response table for the example report of 14.4.**

> **Example banner — the fabricated example report from 14.4,** written for practice. Its numbers are not the capstone's.

| Comment | Decision | Where | Re-verified |
|---|---|---|---|
| Causal verb ("improves") | Changed | Results ¶2 and Discussion | — |
| n mismatch, Table 2 (241) vs Methods (268) | Changed | Table 2 | ✔ log row 9 |
| Add a chart of the group sizes | Not changed: page limit, and Table 1 already shows them | — | — |
| Shorten the Discussion | Changed | Discussion | — |

1. *The causal verb* is changed in **both** places it occurs. Naming both locations shows that none survives.
2. *The n mismatch* is a correctness fix, so it is re-verified and logged, and the log row is cited.
3. *The chart request* is declined with a reason a reader can check: Table 1.
4. *The Discussion* is shortened: a style fix, done last.

[WIDGET: response-to-review table (comment · decision · where · re-verified); "sort the four comments before looking" — Muse fix pass]

> **Picture it.** A response to review is the repair log for a car. Every reported fault gets either a fix or a reason it is not a fault, and the log stays with the car. *Where the picture breaks:* ignoring a reported fault is how the next driver crashes, and how wrong numbers survive.

**Check yourself.** A reviewer comment you disagree with should be: (a) ignored, since you disagree; (b) deleted from the response file; (c) forwarded to the AI to answer; (d) answered with a brief reason.
*Answer:* (d).

**In one minute.** Answer every comment with a located change or a stated reason. Fix correctness first: numbers, verbs, scope. Re-verify every changed number and update the log. Now turn the same honesty on yourself.

### 14.6.2 Written Reflection

The report is answered for. The last piece of writing is about you, and its best sentence names the error you caught: the particular fluent, confident, wrong output that you personally stopped and corrected.

**The idea.** Write a reflection of **about 300 words**, built from evidence in your own log, in three parts:
1. **One habit you now have,** with a dated log entry that shows it;
2. **The most important AI error you caught,** with its lab, its H-code and how you caught it;
3. **One thing you would still do differently.**

At that length every claim should point to a log entry, not to a general feeling of improvement.

Three rules keep it honest.
- **Specific beats general.** "Be careful" could have been written before the course. "In 13.2 three tools reported mean satisfaction 4.10 on 228 rows; my own count gave 289 rows and 3.97 (H1)" could not.
- **Include one mistake of your own.** The checking, and the responsibility, were always yours.
- **Link back to the course's first warning,** that fluent output is not evidence (1.5.3). By now it should describe your practice, not just a rule you were told.

**Your revision checklist: the 13.6 answer key, turned on your own report.** Before you submit, run your final report through the eight statements you coded in 13.6.2. The six checks below cover the six reject-type statements; the two Accept statements — "Each extra hour is associated with 0.61 more points (n = 120)" and "Scores were about 5 marks higher (95% CI 1 to 9), randomised trial" — need no fix:
- Are blanks counted as values anywhere? (H1)
- Is any probability read backwards? (H2)
- Is a slope reported as a percentage? (H2/H3)
- Is a causal verb attached to observational data? (H4)
- Is a figure cited without an opened source? (H5)
- Does any label describe people instead of a measure? (H6)

Each "yes" is a fix before submission. Log it, and it is evidence for your reflection.

**Worked example: a reflection skeleton.**
1. *Habit:* "I count rows before I read any result, because a summary of the wrong rows describes the wrong students." *(Evidence: log, 13.2, the 228-versus-289 entry.)*
2. *Catch:* "In the 12.4 audit the AI called the dropout model '98% accurate, so it works'. I recomputed the majority baseline, also 98%, and coded the claim H4."
3. *Still learning:* "In 14.1 I almost accepted a file reader that kept blank faculty cells as a category. I now check how missing text values are read before I trust any n."
4. *Link:* "Fluent output was never evidence; the row count was."

[WIDGET: reproducibility-log strip, one row per step (prompt sent · code run with seed · output · independent check · verdict), using an illustrative log from a separate practice exercise (seed 2026; mean 43.92, matched in Excel) — Muse fix pass]
*Task:* find the log row that best supports your "catch" paragraph, and quote it. If none does, change the story, not the record. *(The strip's numbers belong to its own practice exercise, not to the capstone.)*

**The AI appendix, in three parts.** The appendix that goes with your report (14.3.1) records, for each AI-produced number:
1. **The prompt:** the prompt you sent, the tool and version, and the date. This is what makes the number reproducible rather than merely reported.
2. **The model, named before the AI ran:** outcome, predictors, unit, missing-data rule, and what the design supports. This separates the plan from an after-the-fact story.
3. **The independent cross-check:** the R call you ran yourself and its output line, the independent Excel result, and what you changed. That is two routes, not merely one number.

Agreement between two AI tools is not the check (13.2). The check is the O in C.R.O.S.S.: another tool, in your own hands. Record both numbers, the AI's and yours. Undisclosed AI use scores 0 on the transparency criterion.

> **Picture it.** A reflection is looking back along the path you have walked and marking where you nearly fell, for your future self under deadline. *Where the picture breaks:* a vague reflection ("I learned a lot") is a map with no landmarks. Nobody, including you, can check it.

**Try 1.** Make this specific: "I learned to check AI."
*Hint:* which lab, which code, which check?
*Answer:* For example: "In the 11.6 audit the AI wrote that video 'raises' quiz scores by 0.316 points per minute. I refused 'raises' as H4, because minutes were chosen, not assigned, and reported the adjusted 0.116 among the 108 reporters instead (log, 11.6, row 3)."

**In one minute.** Write about 300 words from your own log, quoted: one habit, one catch, one thing still to learn. Make it specific enough that only you could have written it. Run the 13.6 checklist over your report before submitting. Finally, tell the designers what the course did to your time and confidence.

### 14.6.3 Programme Exit Survey

This is the last core subtopic, so first look at the whole road.
- You began with statistical questions and an AI workbench, warned that fluent output is not evidence.
- You asked where data come from, described one variable, then compared, related and displayed several.
- You built probability, random variables and simulation, so that a sample could speak about a population.
- Estimation and testing gave that speech its uncertainty and its discipline, and inference in practice turned it into a capstone question.
- Simple and then multiple regression taught adjusted association without mistaking it for cause.
- Prediction, validation and fairness asked how models travel and whom they might fail.
- Responsible practice gathered the error codes, the checking and the disclosure.
- This week you planned, verified, reported, reviewed, briefed, responded and reflected.

Your answers now shape the next version for a Week 1 student.

**The idea.** The **exit survey** asks about three things:
- your **workload** against the expected hours;
- the **usefulness** of each block and lab;
- your **confidence** in using AI *with* verification.

Answer with your records in mind. Your responses become data that decide what the next version keeps and what it repairs.

Three points about answering.
1. **It is anonymous and used only to improve the course,** so accuracy matters more than politeness.
2. **Specific comments help most.** Not "the middle weeks were hard", but "the age-adjustment chart made standardisation click, because it gave the two districts the same age structure."
3. **Report your hours as honestly as your analysis rows.** The course's hours are planning estimates; your answers are the measurement that tests them.

**Worked example: the hours the course expected.** The course register estimates study time from lesson length and practice items. These are **estimates, not measured learner hours**.

| Part | Estimated hours |
|---|---|
| Block A | 43.29 |
| Block B | 18.65 |
| Block C | 26.33 |
| Block D | 20.65 |
| Block E | 6.90 |
| **Core total** | **115.82** |
| E1 | 11.55 |
| E2 | 9.77 |
| E3 | 10.45 |
| E4 | 9.40 |
| E5 | 8.83 |
| **Electives total** | **50.00** |
| **Course total** | **165.82** |

1. *Check the arithmetic:* Blocks A–E sum to 115.82 and E1–E5 to 50.00, giving 165.82 in all (block 14.6-a).
2. *Compare with your own time,* block by block, and report where they disagree most. A gap is information for the designers, not a confession.

```r
# 14.6-a  The hours ledger adds up (course-register estimates, not measured hours)
core <- c(A = 43.29, B = 18.65, C = 26.33, D = 20.65, E = 6.90)
electives <- c(E1 = 11.55, E2 = 9.77, E3 = 10.45, E4 = 9.40, E5 = 8.83)
c(core = sum(core), electives = sum(electives), total = sum(core) + sum(electives))
```
`OUTPUT 14.6-a — executed by Muse (R 4.3.3): core 115.82; electives 50.00; total 165.82`

[WIDGET: bar chart "where the estimated 165.82 hours go", Blocks A–E and E1–E5, labelled "course-register estimates, not measured learner hours" — Muse fix pass]

**The electives extend the core.** E1 to E4 are described below; E5 appears only in the hours table above, with no description in the extract. Among them:
- **E1:** stronger design and robust comparisons;
- **E2:** categorical outcomes and logistic regression;
- **E3:** predictive modelling, building on validation and fairness;
- **E4:** multivariate scales, dimensions and clusters.

Each is a next step, not a missing piece. Continue when a question you care about needs those tools, not from a feeling that the core left you unfinished.

[WIDGET: go-deeper shelf, whole-course revision: formula and theorem sheet; mixed quiz — optional, not counted in core hours — Muse fix pass]
*Credits for the revision shelf:* adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (Diez, Çetinkaya-Rundel & Barr; CC BY-SA 3.0). This adaptation: CC BY-SA 4.0.

**In one minute.** The survey is anonymous and used to improve the course, so be accurate rather than polite. Be specific, with reasons, as in peer review. The hours above are estimates, and your answers test them. You leave able to question data, verify AI output by another route, and report uncertainty and limits. Keep the log, keep counting rows first, and fluent output will never again pass for evidence.

**Where this goes next.** The Module 8 post-check, then E1.1 (the elective pre-check), and back to 1.1.2 (the spine, electives and awards).
*Reading:* course material only, no textbook reading.
<!-- TOPIC 14.6 END -->


---

# Part B — Word Counts and Study Time

**Word-count method (as in W9–W13):** a Python whitespace split on each topic's text. Code, tables, output lines and widget placeholders are included; HTML comment markers are excluded. Extension = text between the EXT markers.

| Topic | Core | Extension | Total | Source words | Source header (min) | Draft header (min) |
|---|---|---|---|---|---|---|
| 14.1 Capstone: Main Analysis | 1,933 | 0 | 1,933 | 1,727 | 24 | 95 |
| 14.2 Capstone: Verification and Sensitivity | 2,854 | 379 | 3,233 | 2,926 | 47 | 130 |
| 14.3 Capstone: Report | 1,456 | 0 | 1,456 | 1,617 | 24 | 70 |
| 14.4 Peer Review | 1,376 | 0 | 1,376 | 1,922 | 14 | 70 |
| 14.5 Oral Briefing | 981 | 0 | 981 | 1,394 | 14 | 50 |
| 14.6 Revision, Reflection and Exit Survey | 2,100 | 0 | 2,100 | 2,898 | 29 | 100 |
| **Week 14** | **10,700** | **379** | **11,079** | **12,484** | **152** | **515** |

## Study-time basis (chapter note)

The confirmed W7–W13 core-path basis is applied per subtopic:
- core-path words are read at **25 words per minute**;
- excluded from the count are **only** practice answers and hints (including the 14.4 model answer), and the Extension box;
- code, output lines, equations, tables and counterpart lines **stay** in the count;
- **+2 minutes** per core practice item (Try, Check yourself, Sort, and the 14.4 "Produce it" task);
- **+3 minutes** per core R block (14.2-ext is Extension and not counted);
- **+10 minutes** per topic for AI and workbench work;
- each subtopic is rounded to the nearest 5 minutes.

Conventions, as in W11–W13:
- Topic-intro prose (session plan, dataset banner, file note) is assigned to the first subtopic.
- Non-numbered sections after the last subtopic (the 14.4 "Produce it" task) are counted in the last subtopic.

| Subtopic | Basis words | Core items | Core R blocks | Exact minutes | Rounded |
|---|---|---|---|---|---|
| 14.1.1 | 1,873 | 2 | 2 | 84.92 | 85 |
| 14.2.1 | 1,244 | 2 | 1 | 56.76 | 55 |
| 14.2.2 | 1,485 | 2 | 1 | 66.4 | 65 |
| 14.3.1 | 1,420 | 2 | 0 | 60.8 | 60 |
| 14.4.1 | 1,263 | 4 | 1 | 61.52 | 60 |
| 14.5.1 | 915 | 2 | 0 | 40.6 | 40 |
| 14.6.1 | 573 | 1 | 0 | 24.92 | 25 |
| 14.6.2 | 731 | 1 | 0 | 31.24 | 30 |
| 14.6.3 | 742 | 0 | 1 | 32.68 | 35 |

**Result: 95 / 130 / 70 / 70 / 50 / 100 = 515 minutes**, against the source's 152.

**Session plans against headers (recorded, as asked).**

| Topic | Session plan (min) | Draft header (min) | Source header (min) |
|---|---|---|---|
| 14.1 | 150 | 95 | 24 |
| 14.2 | 120 | 130 | 47 |
| 14.3 | 105 | 70 | 24 |
| 14.4 | 45 | 70 | 14 |
| 14.5 | 30 | 50 | 14 |
| 14.6 | 30 | 100 | 29 |

- In **14.1–14.3** the session plans exceed the headers. The plans include doing the student's own capstone work (75 / 60 / 55 minutes of "do the task"), which the core-path basis does not count.
- In **14.4–14.6** the headers now exceed the session plans. The rewritten core reading (the rubric tables, the worked feedback and the hours table) is longer than the source's, and the basis counts it at 25 words per minute.
- The two measures answer different questions, as in W12/W13. Neither has been adjusted to meet the other.

**Rounding-boundary cases (within 1 minute of a .5 boundary):** **14.6.3 at 32.68 rounds to 35**, 0.18 from the 32.5 boundary; 14.2.1 at 56.76 rounds to 55, 0.74 from the 57.5 boundary; 14.4.1 at 61.52 rounds to 60, 0.98 from the 62.5 boundary. All headers are retained at per-subtopic rounding (W9 F3 precedent).

**Length flag (core above ~2,500 words; recorded, not trimmed):** **14.2: 2,854.** Two subtopics, three core R blocks, the eight-row sensitivity table and the verification-log table. The nested comparison is already the topic's only Extension, and no core text was moved into it.

---

# Part C — Verification Record

| Item | Status | Basis |
|---|---|---|
| 300 / 254 / 46; 0.138 (0.068–0.208); R² 0.089 | **W13 R-verified** (13.5-b); recomputed again here | 14.1-a, 14.2-a |
| Blank counts by variable; mean year 2.43 vs 2.46 | W13 R-verified (13.5-a); counts filled in v2 (faculty 15, exercise 16, sleep 15) | 14.1-a |
| Residuals, leverage, Cook's D, VIF | **Filled in v2** (R: h 0.120, D 0.025 for the 21-h student; max D 0.035 W139; VIF 1.01) | 14.1-b |
| Sensitivity table (8 rows) | **Filled in v2** (R values in 14.2-b output; Python values in 0.C) | 14.2-b |
| Nested F(1, 245) = 15.08, p 0.0001; R² 0.033 → 0.089 | Plan values; **Python MATCH**; block rewritten (na.strings, 254-row filter) | 14.2-ext |
| Unadjusted r² on 254 rows (the RSQ trap) | **Filled in v2** (0.063) | 14.2-a |
| Rubric arithmetic (100; 50; 18.75; 12.5) | Hand-checked | 14.4-a |
| IMRaD fractions and word targets | Hand-checked (¼ + ½ + ¾ + ½ = 2; 150 + 300 + 450 + 300 = 1,200) | — |
| Briefing arithmetic (650 words; 7 × 0.138 ≈ 1.0; 0.5–1.5) | Hand-checked | — |
| Hours ledger (115.82 + 50.00 = 165.82) | Hand-checked; source register values, labelled estimates | 14.6-a |
| W9 trial (0.034 → 0.093); W11 (0.316, 0.116); W13 (228 / 289 / 3.97 / 4.10) | Finalised figures, reused as examples only | — |
| Thabane et al. (2013) | **Verified online** | — |
| Placeholder count | **40 ⟦R…⟧ marks in Part A** (script count) — **all filled in v2; 0 remain** | — |

# Part D — Execution Record (all executed by Muse, R 4.3.3, 16 Dec 2026)

**7 R blocks: 6 core** (14.1-a, 14.1-b, 14.2-a, 14.2-b, 14.4-a, 14.6-a) **and 1 Extension** (14.2-ext).

| Needs | Blocks |
|---|---|
| `wellbeing300.csv` (course file; read with `na.strings = c("NA", "")`, the W13 C5 fix) | 14.1-a, 14.1-b, 14.2-a, 14.2-b, 14.2-ext |
| Self-contained | 14.4-a, 14.6-a |

All blocks are independent. 14.1-b draws two plots. 14.2-b prints the most influential row, which settles F-2.

**Fence basis (14.2-b row 3, audit C6):** the 14.0625 cap is the W13 13.7 fence computed on all 284 non-missing exercise values (Q1 2, Q3 6.825, IQR 4.825; 5 values above: 14.5 × 4 and 21.0). The 254-row complete-case fence would be 14.4625 (Q1 2.025, Q3 7), but no exercise value falls between 14.0625 and 14.4625, so row 3 is identical either way.

**14.1-b code corrected in v2** (audit C1, R-pass finding): the auxiliary VIF model used `data = d` where `d` is `model.frame(m)`, whose column is named `factor(year)` — there is no column called `year`, so `factor(year)` errors ("object 'year' not found"). The auxiliary model is now fitted on the complete-case rows of `w` (raw `year`/`faculty` columns); re-run exit 0, VIF = 1.014 (full verbatim record in `W14_R_OUTPUTS.txt`). **14.1-b and 14.2-b also print the id in v2** (audit C7): the most influential student is W139.

---

# Part E — Open Items and Change Notes

| # | Item | Owner |
|---|---|---|
| E-1 | **DONE in v2:** all 40 ⟦R⟧ placeholders filled from Muse's R output (audit §8); 0 remain. Several were descriptive and follow the printed table: the 14.1.1 residual-plot reading; the 14.2.2 steps 1–4 and 6 wording; and the 14.3.1 Results sentence 4. | Muse |
| E-2 | **DONE in v2:** chapter plan file was resent after the draft; Copilot confirmed it is processing it (0.A). No drafting change follows. | Muse |
| E-3 | **DONE in v2 — F-2 confirmed in R:** "most influential" (W139, D 0.035) and "most active" (W195, D 0.025) are different students; rows 1 and 2 kept separate. | Muse |
| E-4 | **DONE in v2 — F-3 accepted:** the Excel RSQ check replaced by LINEST's whole-model R²; the trap is taught in 14.2.1; block 14.2-a prints both (0.089 whole-model, 0.063 one-predictor). | Muse |
| E-5 | **DONE in v2 — nested accepted:** block rewritten (na.strings fix and 254-row filter; one block, executed once); F(1, 245) = 15.08, p = 0.0001, R² 0.033 → 0.089, added 0.056; 9 parameters verified. | Muse |
| E-6 | **DONE in v2 — rubric accepted:** one 0–4 set kept (0.D); arithmetic R-verified (100; 50; 18.75; 12.5). | Record |
| E-7 | **DONE in v2 — F-4/E5 accepted:** no E5 description invented; E5 appears only in the hours table; "E1 to E5 follow" reworded (C4). | Muse |
| E-8 | **DONE in v2 — F-5 accepted:** session-plan step labels and the 14.6 split (10/15/5) changed; totals kept (150/120/105/45/30/30). | Muse |
| E-9 | **DONE in v2 — sensitivity accepted:** eight rows in total. Rows 1 and 4 are from the 11.7 plan, rows 2, 3 and 6 were declared in 13.7, and rows 5 and 7 test the scale and missing-data decisions (the source's log and missing-category rows). Row 7 is labelled as a different missing-data rule (269 rows), not a recommended method. Rows 2 and 6 overlap in one student (W195); noted in 14.2.2 step 1 (C8). | Muse |
| E-10 | **DONE in v2 — tiers accepted:** all subtopics at source tier (14.6.3 Fundamental; the rest Intermediate). The only Extension is 14.2.2's nested comparison. | Record |
| E-11 | **DONE in v2 — no quiz accepted:** no Python Route, no quiz items, no excluded-tool material in the source or the draft; 14.6.3 is the exit survey. | Record |
| E-12 | **DONE in v2 — length accepted:** 14.2 core 2,854 over ~2,500 (Part B). Recorded, not trimmed. | Record |
| E-13 | **DONE in v2 — handovers accepted:** all honoured (audit §5); 12.8 honoured via 14.3 (no 12.8 mention in 14.1 — substance satisfied, recorded as a note). Navigation: 14.6 ▶ Module 8 post-check, then E1.1; no footer jumps. | Record |

**Draft complete: all six topics, 14.1 to 14.6, in study order. Not cut off.**
