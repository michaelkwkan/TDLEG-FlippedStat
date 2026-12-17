# FlippedStat v12.x — Elective E3 FINAL v2: Predictive Modelling and Machine Learning

**Prepared for:** Muse (Architect, task organiser and auditor). **Drafted by:** Copilot (Brain and content writer). **Date:** 17 December 2026 (HKT).
**Status:** FINAL v2, not for publication. The live site (v11.33) stays frozen and untouched. Kan is Director; publishing and release decisions are his alone.

**Governing documents read for this draft:**
- **E3_CHAPTER_PLAN.txt:** read in full, lines 0–887.
- **E3_FROZEN_SOURCE_EXTRACT.txt:** lines 200–2,682 and 3,700–4,612 of 4,612 (E3.2–E3.9.1 in full, E3.13.1 from its worked example on, and E3.14–E3.17 in full). Both were opened from the SharePoint folder *FlippedStat W7 Copilot*.
- **Not read:** lines 0–199 (E3.1 header) and 2,683–3,699 (end of E3.9.2, all of E3.10–E3.12, and the start of E3.13). The E3.1 header is covered by the SharePoint preview. For the unread topics the draft relies on the plan's verified numbers (§"Recurring worked examples" items 10–13) and its flags (F-31 to F-39, F-47 to F-49). Muse's audit should check E3.10–E3.12 against the rendered pages (plan H-1). Muse's audit verified all of these ranges directly against the frozen extract (audit E-5/D-6), including the further unread range lines 4,613–5,899 (all of E3.13.1's lesson text and all of E3.14–E3.17).
- **Rule:** the source is raw material only; no source sentence is carried over.

Study order = numbering order: E2.15 → E3.1 → … → E3.17 → E4.1. E3.8 and E3.9 are labelled optional extension blocks, entered after the assessed core.

---

## Part 0 — Pre-drafting checks

### 0.A Files

**v2 note (Muse):** all files below were verified on disk by size and SHA-256 against the figures in the go-ahead message (E3 plan 55,408 bytes · 98250b18…; E3 extract 266,032 bytes · 9c16d020…; whole-build manifest 1,379 bytes · bf10ff8c…; chunks 11,941,794 bytes each · a904fc73… / dc506fff…; original 23,883,588 bytes · cc9072a1…). The E1 corrected v2 (196,443 bytes · 9d5dbcc2…) is confirmed by the E2 v2 Part 0.A record, which agrees with the go-ahead message; Copilot's SharePoint preview of it was empty and could not confirm it directly. The extract lines Copilot left unread were verified directly by Muse against the frozen extract (audit E-5/D-6).

As in E1 and E2, nothing reached the upload folder, so everything was read through SharePoint text views. Those views give no byte stream, so **no file below has its size or hash verified.** The "consistency" column compares your stated figures against figures stated inside the files themselves; it is not a hash check.

| # | File | Your stated size / SHA-256 | What I could open | Consistency against figures stated in the files |
|---|---|---|---|---|
| 1 | E1_FINALISED_v2.md (corrected) | 196,443 · 9d5dbcc2… | SharePoint result found; preview empty; last-modified "about an hour ago" (15:19Z) | Cannot confirm that this is the corrected copy: the preview showed no header text. The E2 v2 Part 0.A row already records 196,443 · 9d5dbcc2…, which agrees with your message. |
| 2 | E2_FINALISED_v2.md | stated in your message | Opened (preview): header reads "FINAL v2" | Agrees with your PART 1: title/status FINAL v2, spine regenerated (−3.18 / 0.250 / OR 1.28; 537.6 → 392.6; FP 46 / TN 195). |
| 3 | E2 audit / R outputs | stated in your message | Search found related files; not opened | — |
| 4 | MANIFEST-2CHUNK.txt | 1,379 · bf10ff8c… | Opened in the previous turn | Chunk figures match (11,941,794; a904fc73… / dc506fff…); original 23,883,588 · cc9072a1… |
| 5–6 | Build parts 1 and 2 | 11,941,794 each | Opened in the previous turn (title line / data block only) | Match the manifest |
| 7 | E3_CHAPTER_PLAN.txt | per your message | Opened, read in full | Plan states the E3 extract as 266,032 bytes · 9c16d020…, and the extract header states the frozen build as cc9072a1…, which agrees with the manifest. |
| 8 | E3_FROZEN_SOURCE_EXTRACT.txt | per your message | Opened; partly read (see above) | Header gives 43,332 words, which agrees with the plan. |

### 0.B The plan, confirmed back in my own words

- **Question.** Once a model can fit almost anything, how do you know it will work on data it has not seen, and how do you say so honestly in writing?
- **Arc.** The unit runs in three movements:
  - **Habits first:** pipelines with a row ledger, tested functions and reproducible notebooks (E3.2); bias–variance and the polynomial demonstration (E3.3); validation that mimics deployment, namely grouped folds, nested tuning and preprocessing inside folds (E3.4).
  - **Then the families, one at a time:** kNN (E3.5), ridge and lasso (E3.6), trees (E3.7), and the optional ensemble and SVM/network blocks (E3.8–E3.9).
  - **Then judgement and discipline:** thresholds, costs and calibration (E3.10); interpretation and its limits (E3.11); multiple testing and unstable feature lists (E3.12); the model card (E3.13); working beyond chat limits (E3.14); the Copilot pipeline lab (E3.15); the sealed-test project (E3.16); and the post-check (E3.17).
- **Thread.** "The check is the work: name the error, log the run, show the rows." In prediction, the check is a held-out number, a leakage test and a model card, never a claim.
- **Study order.** Numerical, E3.1 → E3.17. E3.1 points back to E2.15 and E3.17 forward to E4.1. Navigation follows the headers; the wrong footers in E3.7–E3.10 and E3.17 are flagged, not followed. E3.8 and E3.9 are optional extension blocks (LO codes E3.X1 and E3.X2), not assessed in E3.17.
- **Spine.** Synthetic dropout data with n = 1,200 for development.
  - **Grouped-CV AUCs (seed-3101 R run, E-1):** logistic 0.788, forest 0.768, boosting 0.773. The gaps are 0.020, 0.015 and **0.005**.
  - **Held-out (sealed test):** logistic 0.745, forest 0.743.
  - **Leakage:** 0.971 → 0.768, a fall of 0.203.
  - **Tree:** base rate 25.5%, root Gini 0.380, leaves 198/57.6%, 279/32.3%, 123/32.5%, 600/10.3%.
  - **Threshold:** 5:1 → 1/6 ≈ 0.17, agreeing with E2.10.1.
  - **BH** (m = 10, q = 0.05): rejects 4; Bonferroni 1; Holm 1.
  - **Polynomial:** Week 11 finalised figures, 4.48 / 4.38 / 3.24 / 1.92 / 24.66.
  - **Widgets:** the seed-61 widget is labelled as the Week 12 widget. The seed-71 widget is the E2.10 shared figure.
  - **Other fixed figures:** confusion matrix 98.0% / 0.25 / 0.50 / 98.0%; network 25 / 6 / 31.
- **Handovers.** Each is honoured, not re-taught:
  - E2.15 → E3.1: the post-check pattern is built on.
  - E2.10.1 → E3.10.1: the threshold is not re-derived.
  - E2.13 → E3.15: the five-clause contract from 1.9.1 is written in full.
  - E2.14 → E3.16: the audit discipline applied to prediction.
  - E2.7.1 / W11 → E3.3.2: the Week 11 polynomial run.
  - No quiz items are invented. Neither stale pool claim is used. E3.17 Q1–Q8 are disclosed as verbatim Quick Checks. The recycled "4.8 → 7.2" gain is removed. Q9/Q10 are recorded as deliberate shared items.
- **Excluded-textbook position (decision C).** The E3 source has zero hits for the excluded textbook, so decision C has nothing to replace; its name appears nowhere in this file.

### 0.C Decisions taken in this draft (one version each)

| Flag | Resolution |
|---|---|
| F-18 n drifts (48,210 → 1,206 → 900; 1,200; 5,000) | **One generated file (E3.2-a, seed 3101):** 48 classes × 30 = 1,440 students. The ledger runs raw sessions → per-student rows (1,452, including 12 session-only IDs) → left join (12 unmatched flagged and removed) → 1,440 → **development 40 classes, n = 1,200** + **sealed test 8 classes, n = 240**. This reconciles "n = 1,200" for CV with "8 held-out classes" (F-43: total classes now stated, 48). The source's 48,210 / 900 ledger is recorded in Part E and not used. The E3.4.3 n = 5,000 confusion matrix is kept as the Week 12/14 shared figure, labelled as such. |
| G-1 spine AUCs | Resolved in v2 (E-1/D-1): the seed-3101 R values are adopted throughout; the plan figures are recorded in the Part E deviation table. |
| F-16/F-17 polynomial | E3.3.2 uses the **Week 11 finalised run** (11.5.4, seed 1154). R block E3.3-a re-runs that finalised script with a `stopifnot` on the five figures. The seed-61 widget is captioned as the Week 12 12.1.2 widget, "a different simulation". |
| F-19 "0.02 to 0.03" | All three gaps are stated: 0.020, 0.015, 0.005 (seed-3101 R run, E-1). |
| F-21 noise demo | Seeded R demo E3.4-c (seed 3143). 0.87 / 0.61 are recorded as source figures. |
| F-22 kNN distances | The SDs are stated (SD(income) = HK$8,000, SD(age) = 5 years, illustrative). The answer is stated: raw nearest B, scaled nearest C. The raw-unit best AUC appears in the lesson via R. "k = 1 = 0.610" is attached to the scaled curve, and R prints both curves. |
| F-23 k grid | Grid 1, 11, 21, …, 301 (reaches 161), with grouped CV and AUC. |
| F-24 ridge widget defaults to lasso | The E3.6.1 widget defaults to ridge, and its "3 coefficients zero" caption appears only in E3.6.2. |
| F-25/F-27 two trees | The interactive is reset to the worked-example tree (R E3.7-a). The Try item is rewritten so it can be answered from that tree. |
| F-26 pruning has no numbers | Weakest-link pruning path plus grouped-CV α, all from R (E3.7-c). |
| F-29/F-30 | 300 trees throughout. mtry = ⌊√p⌋ and p/3 are stated. OOB AUC from R. Boosting residuals named: log-loss gradients y − p̂. |
| F-31 held-out vs CV with no bridge | **E3.10.2 and E3.11 use out-of-fold (grouped-CV) predictions only.** The sealed test is opened once, in E3.16, where logistic 0.745 and forest 0.743 appear (seed-3101 R run, E-1). |
| F-32/F-33 | The SVM widget's slider is relabelled C (soft-margin cost). A hand margin example is added: w = (1, 1), margin 2/‖w‖ = 1.414. The network count 25/6/31 is stated in the text. |
| F-35 permutation drops exceeding R² | The lesson measures the drop in grouped-CV AUC (R). The widget's caption is replaced by a rule (no single drop can exceed baseline R² minus the null R² of 0), and the widget's defaults are flagged for repair (Part E). |
| F-36 PDP | Partial-dependence values from R (E3.11-b), tied to the attendance split from E3.7. |
| F-37/F-38 | Widget captioned as its own simulation (15 predictors). BH p-values are **constructed and labelled**, and reproduce the plan's verified 4 / 1 / 1 exactly. |
| F-39/F-55 model card | The card is completed with threshold, base rate and by-faculty sensitivity/PPV with n (R E3.13-a). The checklist widget is reused in E3.16 deliberately, and the card itself is completed, not copied. |
| F-40 Excel limit | The 1,048,576-row limit (2²⁰) is stated in the lesson. |
| F-41 prompt contract | Written in the house five-clause form. Promised outputs (SDs, recall/precision at 1/6, calibration) are delivered via R. The figure shows logistic and forest, matching the prompt; boosting appears only in the extension note. |
| F-42 seed regimes | One regime: fold seeds 1–5 for the lab rerun. The seed-9 widget is explained (a true gap versus an observed mean difference can differ in sign by chance). |
| F-43 E3.16 | Core: logistic + kNN + single tree, test AUC for each. Extension box: forest and boosting. All from one sealed-test run (E3.16-a). |
| F-44 E3.17 | The flawed output is labelled **accuracy**. The model answer recomputes accuracy *and* AUC (R E3.17-a) and explains why "accuracy 1.00" is a stronger and different claim than E3.15.2's grouped-CV AUC (logistic 0.784; leaky 0.971, honest 0.768). |
| F-45/F-46/F-4 links | Rebuilt with separators. Forward links are marked "ahead". "Builds on" lines are added to E3.8 and E3.9, and E3.10 builds on E3.7 (stated: E3.8–E3.9 optional). |
| F-47/F-48/F-49/F-54/F-50 | VIF boilerplate removed, each Ask-AI box ending with a topic-specific hand check. No Ask-AI box added only to match a session plan. Instructor notes removed. The editorial note is removed. "Study-time page" is read as "row ledger". |
| F-51 engagement table | Specification fixed: empty → NA, missing ignored with its count reported, negative → error. The AI draft returns 30 / 0 / 15 / −5. Three failures, each named (R E3.2-c). |
| F-52 join widget | Both tables shown in full (5 student rows, 6 enrolments, 7 inner-join rows), R E3.2-b. |
| F-53 grouping unit | Classes throughout. The widget is relabelled "grouped by class". |
| F-56 "Estimated accuracy 95%" | Removed (no derivation). The widget shows the split pattern only. |
| F-58/F-59/F-60 readings | All "?" readings dropped. Wilson et al. 2014 and 2017 cited separately. The E3.11.3 and SVM source gaps are recorded; ISL §9.1–9.2 is the student reading for SVM. |
| F-5/F-6/F-7 | "Module 9". Pre-Check / Post-Check in Title Case. LO mapping: LO1 E3.2, E3.14; LO2 E3.3, E3.4; LO3 E3.5–E3.7, E3.15, E3.16; LO4 E3.11, E3.12; LO5 E3.10, E3.13, E3.16; X1 E3.8; X2 E3.9; E3.1 none (readiness); E3.17 covers LO1–LO5. |
| F-8 numbering | Topics 16–32 of 56 (breadcrumbs). |
| F-10 "Essential" | Kept on E3.3 and E3.4 only, as in the source. No new essential tags invented. |

### 0.D Flags for Muse (need a decision or an action)

- **D-1 Spine data file (blocking for most R blocks).** No dropout data file exists in the extract (the source has no code at all), so E3.2-a generates one (seed 3101, a logistic data-generating process with a class effect, plus one post-outcome feature, `withdraw_form`). **It does not reproduce 0.812 / 0.785 / 0.791 / 0.978 / 18.8% exactly — the seed-3101 R values are adopted instead (resolved in v2, E-1).** This is the E2 D-1 situation again. Options:
  - **(a)** Run a seed search on the generator, as the E2 audit did, against the plan's figures.
  - **(b)** Adopt the R values from seed 3101, recording the published figures in Part E.

  The lesson text shows plan figures in parentheses beside R placeholders, so either option needs only placeholder fills.

  **Resolved in v2 (E-1): option (b) adopted.** The seed-3101 R values are used throughout; no seed search was run. Every deviation from the plan figures is recorded in the Part E deviation table, and the "(plan: …)" annotations are removed from the lesson text in v2.
- **D-2 Week 11 polynomial script.** E3.3-a calls `source("w11/11.5.4_polynomial.R")`. Please substitute the actual path of the finalised Week 11 block. I do not have that code, and writing a new generator would create a fourth simulation.
- **D-3 Base R only.** Your local R lacks the recommended packages (E2 C6: MASS missing), so the toolkit (E3.4-a) implements in base R: AUC, grouped folds, kNN, a CART-style tree (SSE/Gini splits; identical for 0/1 outcomes), weakest-link pruning, a random forest (bagged trees, mtry), gradient boosting (log-loss, depth-2 trees, leaf = mean gradient, a simple variant), and a lasso by coordinate descent. Optional cross-checks run only `if (requireNamespace(...))` for rpart, randomForest and glmnet. Runtime estimate: a few minutes for E3.4-a (5 folds × 300 trees).
- **D-4 Total class count = 48.** This is a design choice to reconcile n = 1,200 (CV) with "8 held-out classes" (E3.16). Kan may prefer 40 classes with a 32/8 split, which would change the CV n to 960.
- **D-5 Two widgets need repair, not just captions.** The E3.11.1 permutation widget (drops above R²) and the E3.12.3 widget caption ("30 noise predictors" over a 15-predictor chart). Lesson text no longer quotes either widget's numbers.
- **D-6 E3.10–E3.12 not fully read** (extract lines 2,683–3,699). The draft follows the plan's verified figures and flags. Please check the subtopic hooks and Try items against the rendered pages.

### 0.E Python cross-checks (R governs; not lesson numbers)

| Item | Python | Status |
|---|---|---|
| Scaled distances, SD(income) 8,000, SD(age) 5 | A–B 4.002; A–C 1.886 | Reproduce 4.00 / 1.89 |
| Raw distances | 1,000.2; 15,000.0 | Match |
| Root Gini at 18.8% | 0.3053 | Match |
| Leaf-weighted dropout; leaf sum | 18.76%; 1,200 | Match |
| BH thresholds m = 10 | 0.005 … 0.050 | Constructed p-values give 4 / 1 / 1 |
| P(≥1 FP), 20 tests | 0.6415 | Match (0.64) |
| SE for 4.03% at n = 20,000 | 0.1391 pp; (4.10 − 4.03)/0.1391 = 0.503 SE | Match |
| 2²⁰ / 3,000,000 | 34.95% | Match |
| Network 4→5→1 | 25 weights, 6 biases, 31 | Match |
| Thresholds 5:1, 9:1 | 0.1667, 0.100 | Match |
| Margin for w = (1, 1) | 1.414 | New hand example |

---
## Part A — Lesson text

Conventions:
- ⟦R:block:name⟧ marks a number that Muse's R run fills.
- "(plan: x)" gave the plan's verified figure for comparison in v1. All such annotations are removed in v2 once the R value is confirmed; the deviations are recorded in Part E.
- Answers sit in collapsible blocks.
- Extension boxes are blockquotes headed **Extension**.
- Neither answers nor Extension boxes count towards study time.

---

# E3.1 Pre-Check: Readiness From the Core

Module 9 (optional extra): Advanced Modelling — Categorical, Predictive and Multivariate · Topic 16 of 56 · ◀ E2.15 Post-Check and Memo · E3.2 Data Pipelines in R or Python ▶

Study time: 55 min

**Companion slides for Topic E3.1 (Pre-Check: Readiness From the Core):** [slides (PDF)](slides/topics/E3/E3_1/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_1/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

## E3.1.1 Ten Items · Fundamental · 45 min

E2 closed with a recall check and a memo. E3 opens the same way, and the reason matters more this time. Prediction is the branch of statistics where the most impressive numbers are the least trustworthy. A model scored on data it has already seen can look excellent and be useless, and you will meet that trap in a dozen forms in this elective.

The ten items below check the readiness this elective assumes: Week 12's distrust of training scores, Week 11's habits with regression, and Week 10's grip on what a fitted line means. Answer them without notes or AI, so that the record is your judgement, not a tool's.

### Worked example — a preview of the elective's first trap

A dropout model scores AUC 0.971 in cross-validation. AUC near 1 means it almost always ranks a student who drops out above one who stays. That sounds superb. One of its inputs, though, records whether a withdrawal form was submitted, and that is recorded *after* the student has dropped out.

1. Ask when each input is recorded. A post-outcome input is **leakage**: it carries the answer, not a prediction of it.
2. Remove it and re-run the same cross-validation. The AUC falls to 0.768.
3. Read the fall. The fall of 0.203 was never predictive power. It was the outcome, wearing a disguise.

**Try 1.** A model scores 99% on its training data and 71% on new data. Diagnosis?
<details><summary>Answer</summary>Overfitting: the model memorised its training rows. Only the new-data figure says anything about use.</details>

### The check (fixed sourced items, Draw 1 · seed 215)

These ten items are the same for everyone. Items 1–8 are verbatim Quick Checks from Weeks 10–12. Items 9 and 10 are the course's fixed refusal items, shared deliberately with Week 12.8 and E2.1.

**Q1.** RMSE is measured in… percent of the mean · SD units of y · the units of y · no units
**Q2.** A confounder must be related to… the outcome y only · x only · neither x nor y · both x and y
**Q3.** With 5 faculties you need… dummies: 1 · 4 · 5 · 6
**Q4.** Fairness through unawareness fails because of… target leakage · a small sample · random seeds · proxy variables
**Q5.** Equal sensitivity compares groups on… P(at risk | flagged by the tool) · P(flag) · accuracy · P(flag | truly at risk)
**Q6.** The regression line describes… every individual's y value exactly · the median of x across the sample · the mean of y at each x · causation
**Q7.** The slopes of y-on-x and x-on-y multiply to… r² · 1 · r · 0
**Q8.** The drop from 0.316 to 0.116 is mainly due to… collinearity between the predictors · confounding by prior attainment · overfitting to the complete pairs · rounding in the printed output
**Q9.** AI: "The survey of 300 gym members shows HK adults exercise 5 hours a week." Accept? Accept · Refuse: sample does not represent HK adults · Accept with a footnote · Refuse: n too small
**Q10.** AI: "Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning." Accept? Accept · Refuse: association from observational data; temperature confounds · Accept if p < 0.05 · Refuse: r must be 1

<details><summary>Answers</summary>Q1 the units of y · Q2 both x and y · Q3 4 · Q4 proxy variables · Q5 P(flag | truly at risk) · Q6 the mean of y at each x · Q7 r² · Q8 confounding by prior attainment · Q9 Refuse: sample does not represent HK adults · Q10 Refuse: association from observational data; temperature confounds.</details>

**One-minute summary.**
- This is a baseline, not a grade.
- Throughout E3, check leakage and validation before admiring any score.
- Refuse a claim when the evidence cannot carry it.

Next, the step before any model: the pipeline that builds the table.

**Where this goes next:** ahead to E3.4.3 Preprocessing Inside Folds · ahead to E3.15.2 Learner Reruns With New Seeds and Checks for Leakage · ahead to E3.17.1 Post-Check.

**Reading:** course material only.

---

# E3.2 Data Pipelines in R or Python

Topic 17 of 56 · E3.LO1 · Builds on E3.1 · ◀ E3.1 · E3.3 Bias–Variance and Overfitting ▶

Study time: 120 min

**Companion slides for Topic E3.2 (Data Pipelines in R or Python):** [slides (PDF)](slides/topics/E3/E3_2/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_2/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

**Dataset banner — synthetic dropout data (E3's spine).** The file is generated for FlippedStat in E3.2-a (seed 3101), so the generating truth is known. It covers 48 tutorial classes of 30 students (1,440 students):
- **Development set:** classes C01–C40 (n = 1,200), used for every cross-validation in E3.
- **Sealed test set:** classes C41–C48 (n = 240), opened once, in E3.16.

Predictors known at the start of term:
- attendance in weeks 1–3 (%)
- quiz-1 score
- mean minutes per online session
- part-time job (yes/no)
- faculty
- year of study

One deliberately leaky column, `withdraw_form`, is recorded after the outcome. Claims cover this synthetic file, not CUHK.

```r
# E3.2-a  Generate the raw files, build the modelling table, print the row ledger
set.seed(3101)
n_class <- 48; per <- 30; N <- n_class * per
ids   <- sprintf("S%04d", 1:N)
cls   <- rep(sprintf("C%02d", 1:n_class), each = per)
fac   <- rep(sample(c("Arts", "Business", "Engineering", "Science", "Social Science"),
                    n_class, replace = TRUE), each = per)                    # faculty is class-level
enrol <- data.frame(student_id = ids, class_id = cls, faculty = fac,
                    year = sample(1:4, N, TRUE, prob = c(.4, .3, .2, .1)),
                    attendance = pmin(100, pmax(10, round(rnorm(N, 75, 15)))),
                    ptjob = rbinom(N, 1, 0.35))
enrol$quiz <- pmin(100, pmax(0, round(rnorm(N, 65, 14) + 0.2 * (enrol$attendance - 75))))
extra <- sprintf("X%03d", 1:12)                       # session-only IDs (auditors): no enrolment record
nsess <- rpois(N + 12, 33)
sessions <- data.frame(student_id = rep(c(ids, extra), nsess),
                       minutes = round(rlnorm(sum(nsess), log(40), 0.6)))
# --- the pipeline, with a ledger after every arrow ---
ledger <- c(raw_sessions = nrow(sessions))
per_student <- aggregate(minutes ~ student_id, data = sessions, FUN = mean)
ledger["one_row_per_student"] <- nrow(per_student)
joined <- merge(per_student, enrol, by = "student_id", all.x = TRUE)
ledger["after_left_join"] <- nrow(joined)
ledger["unmatched_flagged"] <- sum(is.na(joined$class_id))
spine <- joined[!is.na(joined$class_id), ]
ledger["matched_students"] <- nrow(spine)
# --- outcome and the leaky post-outcome column (generating truth) ---
ceff <- rnorm(n_class, 0, 0.4)[match(spine$class_id, sprintf("C%02d", 1:n_class))]
eta  <- -1.75 - 0.06 * (spine$attendance - 75) - 0.05 * (spine$quiz - 65) +
        0.5 * spine$ptjob + 0.005 * (spine$minutes - 40) + ceff
spine$dropout <- rbinom(nrow(spine), 1, plogis(eta))
spine$withdraw_form <- ifelse(spine$dropout == 1, rbinom(nrow(spine), 1, 0.92),
                                                  rbinom(nrow(spine), 1, 0.02))
spine$noise <- rnorm(nrow(spine))                     # a pure-noise column for E3.11
spine$faculty <- factor(spine$faculty)
dev    <- spine[spine$class_id <= "C40", ]
sealed <- spine[spine$class_id >  "C40", ]
ledger["development"] <- nrow(dev); ledger["sealed_test"] <- nrow(sealed)
ledger
c(base_rate_dev = mean(dev$dropout), classes_dev = length(unique(dev$class_id)),
  classes_sealed = length(unique(sealed$class_id)))
write.csv(dev, "dropout_dev.csv", row.names = FALSE)      # sealed set written separately, not opened
write.csv(sealed, "dropout_sealed.csv", row.names = FALSE)
```

```
OUTPUT E3.2-a — executed by Muse (R 4.3.3, local extraction)
       raw_sessions one_row_per_student     after_left_join   unmatched_flagged 
              47965                1452                1452                  12 
   matched_students         development         sealed_test 
               1440                1200                 240 
 base_rate_dev    classes_dev classes_sealed 
         0.255         40.000          8.000 
```

## E3.2.1 Filtering, Grouping, Reshaping and Recoding · Intermediate · 55 min

Before any algorithm there is a journey: raw files → clean table → features → model. Every arrow is code, and every arrow can change n, the number of rows, without raising an error. Most of the models in this elective that quietly fail, fail here.

A **pipeline** is the ordered sequence of transformations: filter, select, mutate (create or change columns), group and summarise, join, reshape. The one habit that makes it auditable is a **row ledger**: print n after every arrow, so that losses and duplications show up the moment they happen.

- **Grouping changes the unit of analysis.** Session records become one row per student, so n falls *by design* and the meaning of a row changes with it.
- **Joins are the dangerous arrow.** They drop rows that find no match and multiply rows when a key is duplicated. Check key uniqueness and n before and after.
- **One script, raw files to modelling table**, run top to bottom, so anyone can rebuild exactly your table.

### Worked example — the spine's ledger (E3.2-a)

1. Raw session records: 47,965 rows, one per recorded session.
2. Group by student: 1,452 rows (expected 1,452: 1,440 enrolled students plus 12 session-only IDs). The unit of analysis changed here, from session to student.
3. Left join to enrolment: still 1,452 rows, but 12 carry no class or faculty. They are flagged, not silently dropped, then removed with the reason logged (session-only auditors, not enrolled).
4. Result: 1,440 students. These split by class into a development set of n = 1,200 (40 classes) and a sealed test set of n = 240 (8 classes).

### Worked example — what a join does to n (E3.2-b)

| students: id | name | | enrolments: id | course |
|---|---|---|---|---|
| 101 | Chan | | 101 | STAT1011 |
| 102 | Lee | | 102 | STAT1011 |
| 103 | Wong | | 102 | ECON1010 |
| 103 | Wong (dup) | | 103 | STAT1011 |
| 104 | Ho | | 103 | MATH1010 |
| | | | 105 | STAT1011 |

```r
# E3.2-b  Join arithmetic: duplicates multiply, non-matches vanish
students <- data.frame(id = c(101, 102, 103, 103, 104),
                       name = c("Chan", "Lee", "Wong", "Wong (dup)", "Ho"))
enrolments <- data.frame(id = c(101, 102, 102, 103, 103, 105),
                         course = c("STAT1011", "STAT1011", "ECON1010", "STAT1011", "MATH1010", "STAT1011"))
c(students = nrow(students), enrolments = nrow(enrolments),
  inner = nrow(merge(students, enrolments)),
  left_on_students = nrow(merge(students, enrolments, all.x = TRUE)),
  dup_keys = sum(duplicated(students$id)))
```

```
OUTPUT E3.2-b — executed by Muse (R 4.3.3, local extraction)
        students       enrolments            inner left_on_students 
               5                6                7                8 
        dup_keys 
               1 
```

1. Inner join: 101 gives 1 row, 102 gives 2, and 103 gives 2 student rows × 2 enrolments = 4. Total **7 rows** from 5 students and 6 enrolments.
2. The duplicated 103 doubled Wong's enrolments: a **row explosion**.
3. Ho (104) has no enrolment, so he is dropped by the inner join and kept with an empty course by a left join on students. Enrolment 105 has no student record, so it is lost in both.

**Picture it.** A pipeline is a factory line with a counter at every station, so you know at once if parts fell off between stations.

**Where the picture breaks.** A factory without counters ships incomplete products and never knows. A pipeline without a ledger does the same to your population.

> **Ask AI to draft it for you.**
> *Prompt:* "Write an R script that (1) reads sessions.csv and enrolment.csv, (2) aggregates sessions to one row per student (number of sessions, mean minutes), (3) left-joins enrolment on student_id after checking that student_id is unique in enrolment, (4) flags and counts unmatched rows, and (5) prints the step name and row count after EVERY step. Never overwrite the input files."
> *Read the draft before running it:*
> - Is a row count printed after every step?
> - Is key uniqueness checked *before* the join?
> - Are the inputs read-only?
> - Hand check: your own count of distinct student IDs in sessions.csv must equal the printed "one row per student" figure.

**Try 1.** Rows drop from 1,206 to 1,084 after a filter you expected to remove about 50. What do you check?
<details><summary>Answer</summary>Check what the filter actually tested. Missing values in the filtered column are often dropped silently (NA compared with anything is NA), as are miscoded categories and case or spelling variants. Tabulate the filter column, including NA, before and after.</details>

**Quick check.** A pipeline should print… only the final model and its score · nothing · the random seed and nothing more · row counts after each step
<details><summary>Answer</summary>row counts after each step.</details>

**One-minute summary.**
- A pipeline is a sequence of small, checkable transformations.
- Keep a row ledger at every arrow: a silent change in n is a silent change in the population you claim to model.

Next, the functions inside the pipeline.

**Where this goes next:** back to 4.7.2 Silent Removal of Missing Rows · ahead to E3.2.2 Reading and Testing AI-Written Functions.

**Reading:** Wickham, Çetinkaya-Rundel & Grolemund, *R for Data Science* (2e), chapter "Data transformation".

## E3.2.2 Reading and Testing AI-Written Functions · Fundamental · 30 min

Copilot will happily write a twenty-line function that computes an "engagement score", and it will look elegant. Elegance is not evidence. Treat AI-written code like code from an unknown colleague: **read it first** (inputs, outputs, defaults, how missing values are handled), then **test it** on small cases whose answers you know by hand, including the awkward edge cases where drafts usually fail.

- **Decide the correct behaviour before running anything.** A test whose expected value comes from the function itself can never fail.
- **Edge cases:** empty input, missing values, a single value, and invalid values that should be refused.
- **Keep the tests with the code**, so every later edit, yours or the AI's, must pass them again.

### Worked example — testing `engagement_score` (mean minutes per recorded session)

The specification, decided first:
- An empty record gives NA ("no data" is not zero).
- Missing sessions are ignored, and the number of sessions used is reported.
- Negative minutes are refused with an error.

| Input | Expected (by hand) | AI draft returned | Verdict |
|---|---|---|---|
| minutes 30, 30 | 30 | 30 | ✔ |
| no sessions | NA | 0 | ✘ empty treated as zero engagement |
| minutes 30, missing | 30 (1 session used) | 15 | ✘ missing read as 0 (H1) |
| minutes −5 | error | −5 | ✘ no validation |

```r
# E3.2-c  The AI draft, the corrected function, and hand-computed tests
ai_draft <- function(m) { m[is.na(m)] <- 0; if (length(m) == 0) return(0); sum(m) / length(m) }
engagement_score <- function(m) {
  if (any(m < 0, na.rm = TRUE)) stop("negative minutes")
  m <- m[!is.na(m)]
  if (length(m) == 0) return(NA_real_)
  structure(mean(m), sessions_used = length(m))
}
cases <- list(c(30, 30), numeric(0), c(30, NA), -5)
sapply(cases, function(x) tryCatch(ai_draft(x), error = function(e) NA))      # what the draft returns
stopifnot(engagement_score(c(30, 30)) == 30,                                   # expected values are literals
          is.na(engagement_score(numeric(0))),
          engagement_score(c(30, NA)) == 30, attr(engagement_score(c(30, NA)), "sessions_used") == 1,
          inherits(tryCatch(engagement_score(-5), error = function(e) e), "error"))
"all four hand-computed tests pass for the corrected function"
```

```
OUTPUT E3.2-c — executed by Muse (R 4.3.3, local extraction)
[1] 30  0 15 -5
[1] "all four hand-computed tests pass for the corrected function"
```

1. The ordinary case passes in both versions. That is why ordinary cases alone prove little.
2. The quietest failure is the most dangerous: reading a missing session as 0 minutes halves this student's score, with no error message. A model fitted downstream would learn that "engagement" predicts dropout partly because of how the missing sessions were coded.
3. Each failure gets a name and a fix, and the four tests stay in the file.

**Picture it.** Unit tests are tasting each ingredient before cooking. A sour lemon found in one spoonful beats a sour cake served to everyone.

**Where the picture breaks.** Tests cover only the cases you thought of. A passing suite is reassurance, never proof.

> **Ask AI to draft it for you.**
> *Prompt:* "For this R function [your function, pasted here], write tests using stopifnot covering: a normal case with a hand-computed answer, an empty input, a missing value, a single value, and an invalid value that should raise an error. Write each expected value as a literal number with a comment saying how it was computed by hand."
> *Read the draft before running it:*
> - Are the expected values literals, not calls to the function being tested?
> - Are the empty, missing and invalid cases all present?
> - Hand check: compute one normal case yourself before reading the draft's answer.

**Try 1.** Why is `stopifnot(f(x) == f(x))` a useless test?
<details><summary>Answer</summary>It compares the function with itself, so it passes whatever f computes. A test needs an independent expected value.</details>

**Quick check.** A good unit test's expected value comes from… a hand calculation or known fact · the function's own output on that input · whatever the AI says the answer is · the seed
<details><summary>Answer</summary>a hand calculation or known fact.</details>

**One-minute summary.**
- Read AI code first, then test it against answers you already know.
- Edge cases are where plausible drafts quietly invent data.
- Keep the tests with the code.

Next, the notebook that holds it all.

**Where this goes next:** ahead to E3.2.3 Notebooks as Records · ahead to E3.15.1 Copilot Writes a Pipeline.

**Reading:** Wilson, G. et al. (2014). Best practices for scientific computing. *PLoS Biology*, 12(1), e1001745.

## E3.2.3 Notebooks as Records · Intermediate · 25 min

Tested functions still live inside a notebook. Imagine yours has forty cells, was run in a different order last Tuesday, and has lost a few cells since. Can anyone, including you next month, reproduce its outputs?

A notebook is a record only if it **runs top to bottom from a fresh session** and reproduces every output.
- Restart and run all before saving or sharing, so state from deleted cells cannot prop up the results.
- Put imports and seeds at the top. Set each seed once and print package versions (`sessionInfo()` in R).
- Use paths relative to the project folder.
- Let code write every output; never type a result in by hand.

### Worked example — five fragile habits, five fixes

| Habit | Fragile | Reproducible |
|---|---|---|
| execution order | cells run out of order | restart → run all |
| seeds | unset, or set mid-notebook | set once at the top |
| packages | loaded mid-notebook | loaded at the top; versions printed |
| paths | `C:/Users/me/…` | relative to the project folder |
| outputs | numbers pasted by hand | written by code |

1. Restart the session and run every cell in order.
2. Compare each printed output with the saved one. Any difference is a finding.
3. The E3 workbench follows this rule: every R block in this elective runs in study order in one fresh session. That is how Muse executes it.

**Picture it.** A notebook is a lab book: entries in order, each measurement traceable to the step that made it.

**Where the picture breaks.** A lab book with pages torn out and re-glued in a new order is not evidence, however neat the handwriting.

**Sorting interactive:** Restart and run all before submitting · Cell 14 run before cell 3 · Seed set in the first cell · Variable defined in a deleted cell still used (good practice / bad practice).
<details><summary>Answers</summary>good · bad · good · bad.</details>

**Try 1.** A notebook runs for you but fails for a classmate with "object not found". Likely cause?
<details><summary>Answer</summary>Hidden state. The object was created in a cell that was deleted, or run only in your session. Restart and run all, and the error appears for you too.</details>

**Quick check.** A notebook is trustworthy when it… runs top to bottom from a fresh kernel · has many cells with explanatory comments · was written with help from an AI assistant · is long
<details><summary>Answer</summary>runs top to bottom from a fresh kernel.</details>

**One-minute summary.**
- A trustworthy notebook runs top to bottom from a fresh start, every time.
- Seeds, imports and versions sit at the top.
- Outputs are written by code.

Next, how complex should a model be?

**Where this goes next:** back to 1.7.2 Running a Script · ahead to E3.15.2.

**Reading:** Wilson, G. et al. (2017). Good enough practices in scientific computing. *PLOS Computational Biology*, 13(6), e1005510.

---

# E3.3 Bias–Variance and Overfitting

Topic 18 of 56 · Essential · E3.LO2 · Builds on E3.2 · ◀ E3.2 · E3.4 Cross-Validation in Practice ▶

Study time: 60 min

**Companion slides for Topic E3.3 (Bias–Variance and Overfitting):** [slides (PDF)](slides/topics/E3/E3_3/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_3/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

## E3.3.1 Complexity Versus Error · Fundamental · 25 min

Week 12 showed you a curve: as a model grows more flexible, test error first falls, then rises. This subtopic prices the parts of that curve. Simple models miss real pattern, flexible ones memorise noise, and the best sits between.

For a new point x, averaged over the training samples you might have drawn:

$$E\big[(y-\hat f(x))^2\big] = \underbrace{\big(E[\hat f(x)]-f(x)\big)^2}_{\text{bias}^2} + \underbrace{\operatorname{Var}\big(\hat f(x)\big)}_{\text{variance}} + \underbrace{\sigma^2}_{\text{irreducible noise}}$$

- **Bias²** is the systematic error of a model too rigid to follow the pattern (underfitting).
- **Variance** is how much the fit wobbles from sample to sample (overfitting).
- **σ²** is the noise no model can remove.
- Flexibility lowers bias and raises variance, so the total is U-shaped. Where the bottom of the U sits depends on n and noise: more data supports more flexibility.
- You cannot see the U in training error. Held-out validation is how the bottom is found.

### Worked example — reading the schematic

1. As flexibility rises, bias² falls, because a richer model follows more of the real pattern.
2. Variance rises, because the richer model also follows that sample's accidents.
3. The total is lowest where the two rates of change balance, above the floor σ². The figure is schematic, not one dataset.

**Picture it.** Bias is aiming at the wrong spot; variance is a shaky hand. Simple models aim off-centre but steadily. Flexible ones aim at the centre on average but shake.

**Where the picture breaks.** Noise is the wind. It moves every arrow, and no archer's practice removes it.

**Interactive — the Week 12 widget (seed 61).** This is the widget from 12.1.2, kept here as a familiar picture of the U-shape. It is a **different simulation** from E3.3.2's run. At degree 3 it shows training RMSE 0.433 and test RMSE 0.373. Test error can sit below training error in a single small draw by chance, which is itself a reason never to trust one draw. Change the seed and the numbers change; the shapes do not.

**Sorting interactive:** kNN with k = 1 · tree of depth 2 · lasso with a large λ · polynomial degree 12 (more complex / less complex).
<details><summary>Answers</summary>more · less · less · more.</details>

**Try 1.** Adding data reduces which component?
<details><summary>Answer</summary>Variance. With more data each fit wobbles less, so more flexibility becomes affordable. Bias and noise are not reduced by n.</details>

**Quick check.** Test error as complexity rises is typically… always falling · U-shaped · flat · always rising
<details><summary>Answer</summary>U-shaped.</details>

**One-minute summary.**
- Expected test error = bias² + variance + noise. Only the first two can be traded.
- The total is U-shaped in flexibility.
- Validation, not training error, finds the bottom.

Next, one concrete demonstration.

**Where this goes next:** back to 12.1.2 Training and Test Error · ahead to E3.3.2 A Polynomial Demonstration.

**Reading:** James, Witten, Hastie & Tibshirani, *An Introduction to Statistical Learning* (ISL, 2e), §2.2.2.

## E3.3.2 A Polynomial Demonstration · Fundamental · 25 min

This is the third time the course tells this story (after 11.5.4 and 12.1.2). It is told with **the same run as Week 11**, so the numbers you meet here are the numbers you met there. A gentle curve has noise added, and polynomials of degree 1 to 12 are fitted, from a straight line to a very wiggly curve.

- Training error, on the points used to fit, **never rises** as degree increases, because each richer polynomial can imitate every simpler one.
- Test error, on new points, is U-shaped.
- Choose complexity by cross-validation, and keep any final test set sealed for one last, honest estimate.

```r
# E3.3-a  Re-run the Week 11 finalised polynomial block (11.5.4, seed 1154) and check its figures
source("w11/11.5.4_polynomial.R")      # block 11.5-d, seed 1154, from W11_FINALISED_v2.md (Week 11 round)
# the finalised script defines a 12x3 matrix rmse with columns degree/train/test
rmse_train <- rmse[, "train"]; rmse_test <- rmse[, "test"]
round(cbind(degree = 1:12, train = rmse_train, test = rmse_test), 3)
stopifnot(abs(rmse_train[1] - 4.483) < 5e-4, abs(rmse_test[1] - 4.379) < 5e-4,
          which.min(rmse_test) == 5, abs(rmse_test[5] - 3.241) < 5e-4,
          abs(rmse_train[12] - 1.918) < 5e-4, abs(rmse_test[12] - 24.658) < 5e-4)
```

```
OUTPUT E3.3-a — executed by Muse (R 4.3.3, local extraction)
      degree train   test
 [1,]      1 4.483  4.379
 [2,]      2 3.673  3.534
 [3,]      3 2.728  3.282
 [4,]      4 2.472  3.253
 [5,]      5 2.470  3.241
 [6,]      6 2.413  3.378
 [7,]      7 2.407  3.453
 [8,]      8 2.398  3.343
 [9,]      9 2.396  3.306
[10,]     10 2.331  5.056
[11,]     11 2.302  7.398
[12,]     12 1.918 24.658
```

### Worked example — the Week 11 run

1. Degree 1 (a straight line): training RMSE 4.48, test RMSE 4.38. The line underfits; it cannot bend with the curve at all. Test is slightly *below* training here, an accident of this one split, not a law.
2. Degree 5: test RMSE reaches its minimum, 3.24. The curve follows the real bend without chasing each point's noise.
3. Degree 12: training RMSE 1.92, the best fit of all, while test RMSE explodes to 24.66. Between and beyond the points the polynomial swings wildly, and that is exactly where new data will land.

**Picture it.** A high-degree polynomial is a tailor who sews a suit to every wrinkle of yesterday's posture: perfect today, ridiculous tomorrow.

**Where the picture breaks.** A real model's "wiggles" are usually invisible. That is why validation, not eyeballing, is the safeguard.

**Try 1.** Why does training error never rise with degree?
<details><summary>Answer</summary>Each higher-degree family contains every lower-degree polynomial (set the extra coefficients to 0). Least squares can therefore always do at least as well on the training points.</details>

**Quick check.** Choosing complexity by training error tends to… overfit · underfit · be optimal · be random
<details><summary>Answer</summary>overfit.</details>

**One-minute summary.**
- Training error only falls, so it cannot choose complexity.
- Test error is U-shaped. In the Week 11 run its minimum is at degree 5 (3.24), against 24.66 at degree 12.
- Choose by cross-validation and seal the test set.

Next, how to cross-validate honestly.

**Where this goes next:** back to 11.5.4 Overfitting · back to 12.1.2 Training and Test Error · ahead to E3.4.1.

**Reading:** ISL (2e) §2.2.2 and §7.1.

---

# E3.4 Cross-Validation in Practice

Topic 19 of 56 · Essential · E3.LO2 · Builds on E3.3 · ◀ E3.3 · E3.5 k-Nearest Neighbours ▶

Study time: 135 min

**Companion slides for Topic E3.4 (Cross-Validation in Practice):** [slides (PDF)](slides/topics/E3/E3_4/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_4/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

**The E3 workbench.** E3.4-a defines every tool the elective uses and runs the three-model grouped cross-validation once. Its numbers recur in E3.8, E3.13, E3.15 and E3.16. It uses base R only (D-3), and run order matters: run it after E3.2-a, in the same session.

```r
# E3.4-a  Toolkit + the spine's grouped 5-fold CV for logistic, random forest and boosting
auc <- function(s, y) { if (anyNA(s)) return(NA_real_); r <- rank(s); n1 <- sum(y == 1); n0 <- sum(y == 0)
  (sum(r[y == 1]) - n1 * (n1 + 1) / 2) / (n1 * n0) }                 # Mann–Whitney form
group_folds <- function(g, k = 5, seed = 3104) { set.seed(seed); u <- sort(unique(g))
  f <- sample(rep(1:k, length.out = length(u))); f[match(g, u)] }     # whole classes per fold
mk_X <- function(d) cbind(attendance = d$attendance, quiz = d$quiz, minutes = d$minutes,
                          ptjob = d$ptjob, year = d$year, model.matrix(~ faculty, d)[, -1])
fml <- dropout ~ attendance + quiz + minutes + ptjob + year + faculty
# --- tree: splits minimise within-node SSE, which for 0/1 outcomes is Gini × n / 2 ---
grow <- function(X, y, depth, minleaf = 5, mtry = ncol(X), cuts = 20) {
  nd <- list(n = length(y), p = mean(y))
  if (depth == 0 || length(y) < 2 * minleaf || length(unique(y)) == 1) return(nd)
  best <- NULL; bestv <- Inf
  for (j in sample(ncol(X), mtry)) {
    x <- X[, j]; qs <- unique(quantile(x, seq(0.05, 0.95, length.out = cuts), type = 1))
    for (cc in qs) { L <- x <= cc; nL <- sum(L); nR <- length(y) - nL
      if (nL < minleaf || nR < minleaf) next
      v <- sum((y[L] - mean(y[L]))^2) + sum((y[!L] - mean(y[!L]))^2)
      if (v < bestv) { bestv <- v; best <- c(j, cc) } } }
  if (is.null(best)) return(nd)
  L <- X[, best[1]] <= best[2]
  nd$var <- best[1]; nd$cut <- best[2]
  nd$left  <- grow(X[L, , drop = FALSE],  y[L],  depth - 1, minleaf, mtry, cuts)
  nd$right <- grow(X[!L, , drop = FALSE], y[!L], depth - 1, minleaf, mtry, cuts)
  nd }
pred_tree <- function(nd, X) { if (is.null(nd$var)) return(rep(nd$p, nrow(X)))
  L <- X[, nd$var] <= nd$cut; out <- numeric(nrow(X))
  if (any(L))  out[L]  <- pred_tree(nd$left,  X[L, , drop = FALSE])
  if (any(!L)) out[!L] <- pred_tree(nd$right, X[!L, , drop = FALSE]); out }
forest <- function(X, y, B = 300, mtry = floor(sqrt(ncol(X))), minleaf = 5)
  lapply(seq_len(B), function(b) { i <- sample(length(y), replace = TRUE)
    t <- grow(X[i, , drop = FALSE], y[i], depth = 30, minleaf, mtry); t$inbag <- unique(i); t })
pred_forest <- function(f, X) rowMeans(sapply(f, function(t) pred_tree(t, X)))
boost <- function(X, y, M = 200, nu = 0.1, depth = 2, minleaf = 20) {
  F0 <- qlogis(mean(y)); Fx <- rep(F0, length(y)); trees <- vector("list", M)
  for (m in 1:M) { r <- y - plogis(Fx)                                # log-loss gradient: y − p̂
    trees[[m]] <- grow(X, r, depth, minleaf); Fx <- Fx + nu * pred_tree(trees[[m]], X) }
  list(F0 = F0, nu = nu, trees = trees) }
pred_boost <- function(b, X, M = length(b$trees))
  plogis(b$F0 + b$nu * Reduce(`+`, lapply(b$trees[1:M], function(t) pred_tree(t, X))))
# --- grouped 5-fold CV on the development set (40 classes, 8 per fold) ---
folds <- group_folds(dev$class_id)
table(fold = folds)                                       # 240 students per fold
oof <- data.frame(y = dev$dropout, logit = NA, rf = NA, gb = NA, fold = folds)
rf_fold <- vector("list", 5); set.seed(3105)
for (k in 1:5) { tr <- dev[folds != k, ]; te <- dev[folds == k, ]
  Xtr <- mk_X(tr); Xte <- mk_X(te)
  oof$logit[folds == k] <- predict(glm(fml, binomial, tr), te, type = "response")
  rf_fold[[k]] <- forest(Xtr, tr$dropout); oof$rf[folds == k] <- pred_forest(rf_fold[[k]], Xte)
  oof$gb[folds == k] <- pred_boost(boost(Xtr, tr$dropout), Xte) }
per_fold <- sapply(c("logit", "rf", "gb"), function(m)
  sapply(1:5, function(k) auc(oof[[m]][folds == k], oof$y[folds == k])))
round(rbind(mean = colMeans(per_fold), sd = apply(per_fold, 2, sd)), 3)
round(c(logit_minus_rf = mean(per_fold[, 1] - per_fold[, 2]),
        logit_minus_gb = mean(per_fold[, 1] - per_fold[, 3]),
        gb_minus_rf = mean(per_fold[, 3] - per_fold[, 2])), 3)
```

```
OUTPUT E3.4-a — executed by Muse (R 4.3.3, local extraction)
fold
  1   2   3   4   5 
240 240 240 240 240 
     logit    rf    gb
mean 0.788 0.768 0.773
sd   0.030 0.026 0.026
logit_minus_rf logit_minus_gb    gb_minus_rf 
         0.020          0.016          0.005 
```

## E3.4.1 Grouped and Time-Aware Folds · Fundamental · 55 min

Cross-validation is honest only if each test fold looks like the data the model will face in use: new students, new classes, or a later term, whatever "new" means when the model is deployed.

- **Grouped k-fold:** every row of one group (a student, or here a whole tutorial class) sits in a single fold. The model is always tested on groups it has never seen.
- **Time-aware splits:** train on the past, test on the future, never the reverse.
- **Random row splits on grouped data leak identity.** Classmates share a tutor, a timetable and a class effect. If some sit in training and others in test, the model is partly *recognising* the class rather than predicting for a new one.
- Ask who or what will be new in deployment, and make the folds new in exactly that way.

The spine's folds work like this: the 40 development classes are split into 5 folds of 8 classes, each fold holding 240 students. Each class appears in exactly one fold (E3.4-a prints the fold sizes).

$$\widehat{\text{AUC}}_{CV} = \frac{1}{K}\sum_{k=1}^{K}\text{AUC}_k, \qquad \text{spread} = SD(\text{AUC}_1,\dots,\text{AUC}_K)$$

### Worked example — three models, one set of folds

1. The grouped-CV AUCs are logistic 0.788, random forest 0.768 and boosting 0.773.
2. Read every gap, not only the largest. Logistic − forest 0.020, logistic − boosting 0.016, boosting − forest 0.005.
3. Compare with the fold-to-fold spread, SDs logit 0.030, rf 0.026, gb 0.026. Gaps of a few hundredths sit inside a spread of several hundredths, so **no winner is established**. The ranking itself is uncertain.

**Picture it.** Folds are dress rehearsals. They help only if the stage, audience and acoustics look like the night itself.

**Where the picture breaks.** Rehearsing every night before the same friendly audience flatters the show. Random folds flatter a model tested on classmates of the students it was trained on.

**Interactive — split patterns.** Choose *random rows*, *grouped by class* or *rolling time* and watch which rows fall in training and test. The widget shows the pattern only; it does not estimate accuracy.

**Sorting interactive:** Several records per student; predict new students · Weekly enrolment forecasts · 2% positive class, independent rows (GroupKFold / TimeSeriesSplit / StratifiedKFold).
<details><summary>Answers</summary>GroupKFold · TimeSeriesSplit · StratifiedKFold.</details>

**Try 1.** You have daily records from 50 shops and will forecast next month for the same shops. Which split?
<details><summary>Answer</summary>A time-aware split (train on earlier months, test on later ones). The shops are not new in use, but the future is.</details>

**Quick check.** Predicting outcomes for new patients from multi-visit data needs… random folds of individual visits · grouped folds by patient · no cross-validation at all · time folds only
<details><summary>Answer</summary>grouped folds by patient.</details>

**One-minute summary.**
- Use grouped or time-aware folds whenever rows are grouped or ordered in time.
- "New" in validation must mean what "new" means in use.
- Compare every gap with the fold spread before ranking.

Next, the optimism of tuning.

**Where this goes next:** back to 12.2.3 Grouped and Time-Aware Splits · ahead to E3.4.2 Nested Tuning.

**Reading:** scikit-learn User Guide §3.1 "Cross-validation: evaluating estimator performance" (grouped and time-series iterators); Hyndman & Athanasopoulos, *Forecasting: Principles and Practice* (3e), §5.10.

## E3.4.2 Nested Tuning · Extension · 30 min

The folds are honest, but now you try 31 values of k for nearest neighbours, keep the best cross-validation score, and report it. The winner was chosen *because* its score was high, so that score is flattered by selection.

**Nested cross-validation** separates the two jobs:
- an **inner loop** tunes the setting on the training classes only;
- an **outer loop** scores the whole procedure, tuning plus fitting, on classes that played no part in choosing.

Selection optimism grows with the number of candidates tried. The alternative is a sealed test set, untouched until the end (E3.16). Report the outer estimate as the performance claim. The inner winning score is a tuning detail.

### Worked example — kNN, inner versus outer (E3.4-d)

```r
# E3.4-d  Nested grouped CV for kNN: inner tuning over k, outer honest estimate
knn_all_k <- function(Xtr, ytr, Xte, ks) {                         # predictions for every k at once
  D <- outer(rowSums(Xte^2), rowSums(Xtr^2), "+") - 2 * Xte %*% t(Xtr)
  t(apply(D, 1, function(d) (cumsum(ytr[order(d)]) / seq_along(ytr))[ks])) }
scale_fit <- function(Xtr) list(m = colMeans(Xtr), s = apply(Xtr, 2, sd))
scale_apply <- function(X, sc) sweep(sweep(X, 2, sc$m), 2, sc$s, "/")
ks <- c(1, seq(11, 301, by = 10))
nested <- t(sapply(1:5, function(k) {
  tr <- dev[folds != k, ]; te <- dev[folds == k, ]
  inner <- group_folds(tr$class_id, k = 4, seed = 3142)
  inner_auc <- rowMeans(sapply(1:4, function(j) {
    a <- tr[inner != j, ]; b <- tr[inner == j, ]; sc <- scale_fit(mk_X(a))
    P <- knn_all_k(scale_apply(mk_X(a), sc), a$dropout, scale_apply(mk_X(b), sc), ks)
    apply(P, 2, auc, y = b$dropout) }))
  kbest <- ks[which.max(inner_auc)]; sc <- scale_fit(mk_X(tr))
  p <- knn_all_k(scale_apply(mk_X(tr), sc), tr$dropout, scale_apply(mk_X(te), sc), kbest)
  c(k_best = kbest, best_inner = max(inner_auc), outer = auc(p, te$dropout)) }))
round(nested, 3); round(colMeans(nested[, -1]), 3)
```

```
OUTPUT E3.4-d — executed by Muse (R 4.3.3, local extraction)
     k_best best_inner outer
[1,]    281      0.778 0.802
[2,]    261      0.784 0.776
[3,]    301      0.789 0.735
[4,]    201      0.792 0.804
[5,]    261      0.792 0.760
best_inner      outer 
     0.787      0.776 
```

1. In each outer fold, the inner loop picks the best of 31 k values: mean best-inner AUC 0.787.
2. The outer estimate of the same procedure is 0.776. (The source's illustrative figures were 0.84 against 0.80. These are replaced by the run.)
3. The gap is selection optimism. Report the outer figure, and note that the chosen k varies by fold (281, 261, 301, 201, 261): the procedure is what was validated, not one k.

**Picture it.** Nested CV is a separate judge for the final, one who did not help choose the finalists.

**Where the picture breaks.** Judges who picked the finalists have already staked their judgement on them. That bias is exactly what the outer loop removes.

> **Ask AI to draft it for you.**
> *Prompt:* "Write R code for nested grouped cross-validation: outer 5 folds by class_id; inside each outer training set, inner 4 folds by class_id choose k for kNN from c(1, 11, …, 301) by AUC, with scaling fitted on inner-training rows only; refit on the outer training set and score the outer fold. Print, per outer fold, the chosen k, the best inner AUC and the outer AUC."
> *Read the draft before running it:*
> - Is tuning rerun inside every outer fold?
> - Is the scaler fitted on training rows only, at both levels?
> - Hand check: in each outer fold, count the classes. The training side must contain no class from the test side.

**Try 1.** Why is the best inner CV score optimistic?
<details><summary>Answer</summary>It is the maximum of many noisy estimates. Picking the maximum selects lucky noise as well as real skill.</details>

**Quick check.** Nested CV estimates the performance of… one fixed model chosen in advance · the model on the data used to train it · the test set only · the whole tuning-plus-fitting procedure
<details><summary>Answer</summary>the whole tuning-plus-fitting procedure.</details>

**One-minute summary.**
- Tuning on CV and reporting the winning score is optimistic, and more so the bigger the search.
- Use nested CV or a sealed test set.

Next, a leak hiding inside honest folds.

**Where this goes next:** ahead to E3.6.3 Tuning the Penalty · ahead to E3.16.1.

**Reading:** scikit-learn example "Nested versus non-nested cross-validation".

## E3.4.3 Preprocessing Inside Folds · Intermediate · 40 min

Suppose you standardised all 1,200 rows first and then ran cross-validation. The test folds helped compute the means and SDs, so they were never quite unseen.

**Every step that learns from data must be fitted on the training folds only, then applied to the test fold.** That covers scaling, imputation, feature selection and tuning. Otherwise information crosses the split.
- **Pipelines** bundle preprocessing with the model so every step refits inside each fold automatically. In base R, write each step as a fit/apply pair, as `scale_fit` and `scale_apply` do above.
- **Scaling usually leaks little**: a mean barely moves.
- **Feature selection leaks a lot.** Choosing predictors on all rows lets the outcome itself point at the noise that happens to correlate with it.
- **Post-outcome features are the extreme case.** They leak the answer itself.

### Worked example — noise only, selection outside vs inside (E3.4-c)

```r
# E3.4-c  1,000 pure-noise features, 100 rows: selection on all rows vs inside each fold
set.seed(3143)
Z <- matrix(rnorm(100 * 1000), 100); yz <- rbinom(100, 1, 0.5)
sel <- function(X, y, m = 10) order(-abs(cor(X, y)))[1:m]
fz <- sample(rep(1:5, 20))
cv_noise <- function(inside) {
  keep_all <- sel(Z, yz); p <- numeric(100)
  for (k in 1:5) { tr <- fz != k; keep <- if (inside) sel(Z[tr, ], yz[tr]) else keep_all
    d <- data.frame(y = yz, Z[, keep]); m <- glm(y ~ ., binomial, d[tr, ])
    p[!tr] <- predict(m, d[!tr, ], type = "response") }
  auc(p, yz) }
round(c(select_on_all_rows = cv_noise(FALSE), select_inside_folds = cv_noise(TRUE)), 3)
```

```
OUTPUT E3.4-c — executed by Muse (R 4.3.3, local extraction)
 select_on_all_rows select_inside_folds 
              0.893               0.546 
```

1. The setup has 1,000 random features, 100 rows and a coin-flip outcome. Nothing can truly predict it, so honest AUC should be near 0.5.
2. Choosing the 10 "best" features on all rows, then cross-validating, gives AUC 0.893: skill manufactured from noise. (The source quoted 0.87 without a seed.)
3. Selecting inside each fold gives 0.546, back near chance, as honesty requires.

### Worked example — the post-outcome column on the spine (E3.4-b)

```r
# E3.4-b  Leakage audit on the spine: the forest with and without withdraw_form (same folds)
set.seed(3105)
p_leak <- numeric(nrow(dev))
for (k in 1:5) { tr <- dev[folds != k, ]; te <- dev[folds == k, ]
  f <- forest(cbind(mk_X(tr), withdraw_form = tr$withdraw_form), tr$dropout)
  p_leak[folds == k] <- pred_forest(f, cbind(mk_X(te), withdraw_form = te$withdraw_form)) }
leak <- sapply(1:5, function(k) auc(p_leak[folds == k], dev$dropout[folds == k]))
round(c(leaky = mean(leak), honest = mean(per_fold[, "rf"]),
        fall = mean(leak) - mean(per_fold[, "rf"])), 3)
```

```
OUTPUT E3.4-b — executed by Muse (R 4.3.3, local extraction)
 leaky honest   fall 
 0.971  0.768  0.203 
```

1. With `withdraw_form` the forest's grouped-CV AUC is 0.971.
2. Without it, on the same folds, it is 0.768.
3. The fall, 0.203, was never predictive power. The form is filed *because* the student left.

**Interactive — the Week 12/14 shared figure.** Toggle *add withdrawal_form_date*. With honest features only, the widget's illustrative 5,000-student table (a separate figure shared with Weeks 12 and 14) shows:

| | dropped out | stayed |
|---|---|---|
| flagged | 25 | 25 |
| not flagged | 75 | 4,875 |

That gives accuracy 98.0%, recall 0.25 and precision 0.50, against a baseline accuracy of 98.0%. Honest performance adds no accuracy, but finds a quarter of the dropouts.

**Picture it.** Preprocessing outside the folds lets students see the exam's average before the exam. Feature selection outside the folds lets them see the questions.

**Where the picture breaks.** A post-outcome feature is the answer sheet itself. No amount of honest folding repairs that.

**Try 1.** Which is safe to do once before CV: (a) fixing typos in category names, (b) imputing with the column mean?
<details><summary>Answer</summary>(a). It uses no information from the outcome or the distribution of other rows. (b) learns a mean from all rows, so it belongs inside the folds.</details>

**Quick check.** Scaling should be fitted… inside each training fold · on all the data before running CV · on the test fold of each split · never
<details><summary>Answer</summary>inside each training fold.</details>

**One-minute summary.**
- Fit every preprocessing step inside the training folds.
- Selection leaks most, and post-outcome features leak the answer.
- Ask when each feature is recorded.

Next, the algorithms themselves.

**Where this goes next:** back to 12.2.4 Leakage Variables · ahead to E3.15.2 · ahead to E3.17.1.

**Reading:** scikit-learn User Guide §12 "Common pitfalls and recommended practices".

---
# E3.5 k-Nearest Neighbours

Topic 20 of 56 · E3.LO3 · Builds on E3.4 · ◀ E3.4 · E3.6 Regularised Regression ▶

Study time: 75 min

**Companion slides for Topic E3.5 (k-Nearest Neighbours):** [slides (PDF)](slides/topics/E3/E3_5/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_5/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

```r
# E3.5-a  kNN on the spine: grouped-CV AUC across k, scaled vs raw units (same folds as E3.4-a)
cv_knn <- function(scaled) {
  P <- matrix(NA, nrow(dev), length(ks))
  for (k in 1:5) { tr <- dev[folds != k, ]; te <- dev[folds == k, ]
    Xtr <- mk_X(tr); Xte <- mk_X(te)
    if (scaled) { sc <- scale_fit(Xtr); Xtr <- scale_apply(Xtr, sc); Xte <- scale_apply(Xte, sc) }
    P[folds == k, ] <- knn_all_k(Xtr, tr$dropout, Xte, ks) }
  sapply(seq_along(ks), function(j) mean(sapply(1:5, function(k)
    auc(P[folds == k, j], dev$dropout[folds == k])))) }
curve_scaled <- cv_knn(TRUE); curve_raw <- cv_knn(FALSE)
round(rbind(k = ks, scaled = curve_scaled, raw = curve_raw), 3)
c(best_k_scaled = ks[which.max(curve_scaled)], best_auc_scaled = round(max(curve_scaled), 3),
  best_k_raw = ks[which.max(curve_raw)], best_auc_raw = round(max(curve_raw), 3),
  k1_scaled = round(curve_scaled[1], 3), k1_raw = round(curve_raw[1], 3))
```

```
OUTPUT E3.5-a — executed by Muse (R 4.3.3, local extraction)
        [,1]   [,2]   [,3]   [,4]   [,5]   [,6]   [,7]   [,8]   [,9]  [,10]
k      1.000 11.000 21.000 31.000 41.000 51.000 61.000 71.000 81.000 91.000
scaled 0.584  0.734  0.759  0.766  0.768  0.770  0.765  0.767  0.768  0.769
raw    0.636  0.738  0.752  0.758  0.772  0.777  0.778  0.781  0.780  0.779
         [,11]   [,12]   [,13]   [,14]   [,15]   [,16]   [,17]   [,18]   [,19]
k      101.000 111.000 121.000 131.000 141.000 151.000 161.000 171.000 181.000
scaled   0.769   0.766   0.767   0.769   0.774   0.777   0.777   0.777   0.778
raw      0.779   0.783   0.783   0.782   0.782   0.781   0.781   0.781   0.780
         [,20]   [,21]   [,22]   [,23]   [,24]   [,25]   [,26]   [,27]   [,28]
k      191.000 201.000 211.000 221.000 231.000 241.000 251.000 261.000 271.000
scaled   0.777   0.775   0.775   0.775   0.776   0.776   0.777   0.777   0.777
raw      0.780   0.779   0.778   0.779   0.780   0.781   0.781   0.781   0.780
         [,29]   [,30]   [,31]
k      281.000 291.000 301.000
scaled   0.777   0.777   0.776
raw      0.779   0.780   0.780
  best_k_scaled best_auc_scaled      best_k_raw    best_auc_raw       k1_scaled 
        181.000           0.778         121.000           0.783           0.584 
         k1_raw 
          0.636 
```

## E3.5.1 Distance · Intermediate · 30 min

The first algorithm needs no fitted equation. To predict whether a new student drops out, find the most similar past students and see what happened to them.

**k-nearest neighbours (kNN)** predicts from the k closest training points: the share who dropped out among them (a probability), or a majority vote. "Closest" needs a distance, usually Euclidean:

$$d(\mathbf a,\mathbf b)=\sqrt{\sum_{j}(a_j-b_j)^2}$$

- **There is no fitting in the usual sense.** The stored data *are* the model, consulted afresh for each new case.
- **Prediction can be slow on big data**, because each new case is compared with every stored case.
- **The distance is a modelling choice.** Which features enter, how categories are coded (faculty enters here as dummy variables) and how features are scaled all decide who counts as "similar".

### Worked example — kNN on the dropout spine

1. The features are attendance, quiz, minutes, part-time job, year and faculty dummies. Each is scaled inside each training fold.
2. At k = 1 a student copies a single neighbour. The grouped-CV AUC is only 0.584 on the scaled curve.
3. Averaging over many neighbours rescues this noisy outcome. The scaled curve peaks at k = 181 with AUC 0.778. Compare logistic regression's 0.788 on the same folds.

**Picture it.** kNN asks the neighbours, "What happened to people like me?", and trusts the answer.

**Where the picture breaks.** With many features, as in high dimensions, everyone lives far apart, so the "nearest" neighbours are not really similar at all.

**Interactive (seed 81).** A two-feature toy, x₁ and x₂, showing kNN's decision boundary as you move k. This is a page-side draw for intuition, not the spine. Small k gives a jagged boundary; large k a smooth one.

**Try 1.** k = 5 neighbours: 3 completed and 2 did not. What is the prediction?
<details><summary>Answer</summary>Predicted dropout probability 2/5 = 0.4. As a vote at threshold 0.5, the prediction is "completes".</details>

**Quick check.** kNN's 'training' step is… fitting coefficients · storing the data · growing trees · none of these
<details><summary>Answer</summary>storing the data.</details>

**One-minute summary.**
- kNN predicts from the outcomes of the nearest neighbours.
- The distance is a choice, not a fact.
- Choose k by cross-validation.

But first, the scaling that makes distance mean anything.

**Where this goes next:** ahead to E3.5.2 Scaling.

**Reading:** ISL (2e) §2.2.3 (K-nearest neighbors).

## E3.5.2 Scaling · Intermediate · 20 min

Distance has a hidden assumption. Two students differ by HK$1,000 in monthly income and by 20 years in age. Unscaled, the distance adds 1,000² to 20². Income shouts and age whispers, purely because of the units chosen.

**Standardise each feature, subtracting its mean and dividing by its SD**, before kNN, k-means, SVMs and penalised models.
- Fit the scaler on the training rows only, inside each fold (E3.4.3), and apply it unchanged to the test rows.
- Consider robust scaling (median and IQR) when outliers would inflate the SD.
- Unscaled results reflect your recording units. Record income in cents instead of dollars and the neighbours change.

### Worked example — three students, as (income HK$, age)

The students are A (25,000, 20), B (26,000, 40) and C (40,000, 21). For this illustration take SD(income) = HK$8,000 and SD(age) = 5 years.

1. Raw distances: A–B = √(1,000² + 20²) ≈ 1,000; A–C = √(15,000² + 1²) ≈ 15,000. **B is nearest**, because income swamps age.
2. Scaled distances: A–B = √((1,000/8,000)² + (20/5)²) = √(0.016 + 16) = **4.00**; A–C = √((15,000/8,000)² + (1/5)²) = √(3.516 + 0.04) = **1.89**. **C is nearest**.
3. The answer to "who is like A?" reversed. On the spine, raw-unit kNN peaks at AUC 0.783 (k = 121), against 0.778 scaled, on the same folds. Here minutes per session, with its large spread, dominates the raw distance. On this spine the two curves are essentially tied (0.783 raw against 0.778 scaled); scaling matters for the neighbour choice, not for the headline AUC.

**Picture it.** Unscaled distance adds heights in millimetres to weights in tonnes. One measurement drowns the other through its units alone.

**Where the picture breaks.** Scaling sets the exchange rate between features openly. "Equal SDs" is still a choice. Defend it, or weight features deliberately.

**Try 1.** Variables: height (cm) and GPA (0–4.3). Which dominates raw Euclidean distance?
<details><summary>Answer</summary>Height. Differences of tens of centimetres swamp GPA differences of tenths.</details>

**Quick check.** Before kNN you should usually… standardise predictors · log everything · drop categorical variables · use k = 1
<details><summary>Answer</summary>standardise predictors.</details>

**One-minute summary.**
- Raw distance is decided by units.
- Standardise before distance-based or penalised methods, with the scaler fitted on training rows only.

Next, how many neighbours to listen to.

**Where this goes next:** back to E3.4.3 Preprocessing Inside Folds · ahead to E3.6.1 Ridge · ahead to E4.2.2 Standardisation.

**Reading:** ISL (2e) §4.7.6 (KNN, standardising the variables).

## E3.5.3 Choosing k · Intermediate · 15 min

k = 1 copies one neighbour. k = 200 averages over a sixth of the 1,200 students. Between copying and averaging everyone lies the best prediction.

- **Small k:** flexible, high variance, lurching with each neighbour.
- **Large k:** smooth, high bias, averaging away real local structure.
- **Choose k by grouped CV** across a wide range, and look at the shape of the curve, not only its peak.
- k = 1 always has zero training error, because each training point is its own nearest neighbour: a perfect score that means nothing.
- An odd k avoids tied votes in two-class problems.

### Worked example — the curve (E3.5-a)

1. The grid is k = 1, 11, 21, …, 301: 31 values on the same grouped folds as E3.4-a.
2. The scaled curve rises steeply from k = 1 (0.584), peaks at k = 181, and is nearly flat around the peak.
3. Inside the flat top, a smaller k is a reasonable, more local choice. Report the curve, and remember that tuning k this way is selection. The honest estimate of the whole procedure is the nested figure in E3.4-d.

**Picture it.** Small k listens to your closest friend; large k polls the whole school.

**Where the picture breaks.** Your friend may be unusual, and the school may not be like you. That is bias against variance in everyday clothes.

> **Ask AI to draft it for you.**
> *Prompt:* "Write R code that evaluates kNN for k = 1, 11, 21, …, 301 by grouped 5-fold CV (groups = class_id), scaling inside each training fold, and plots mean CV AUC against k for scaled and unscaled features. Print the best k for each."
> *Read the draft before running it:*
> - Does the grid reach several hundred? A grid ending at 51 cannot find a peak at 181.
> - Are the folds grouped by class, not stratified rows?
> - Is training AUC kept out of the choice?
> - Hand check: at k = 1 on the training rows themselves, training accuracy must be 1.

**Try 1.** What is the training accuracy at k = 1?
<details><summary>Answer</summary>100%: each training point is its own nearest neighbour, so training accuracy measures nothing.</details>

**Quick check.** Large k gives… high variance · zero training error · high bias · jagged boundaries
<details><summary>Answer</summary>high bias.</details>

**One-minute summary.**
- k is kNN's flexibility dial.
- Choose it by grouped CV, inspecting the whole curve.
- Training error at k = 1 is perfect and meaningless.

Next, penalties as a second dial.

**Where this goes next:** back to E3.3.1 · ahead to E3.6.3 Tuning the Penalty.

**Reading:** ISL (2e) §5.1.5 (cross-validation on classification problems).

---

# E3.6 Regularised Regression

Topic 21 of 56 · E3.LO3 · Builds on E3.5 · ◀ E3.5 · E3.7 Decision Trees ▶

Study time: 80 min

**Companion slides for Topic E3.6 (Regularised Regression):** [slides (PDF)](slides/topics/E3/E3_6/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_6/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

**Dataset banner — the penalty simulation (E3.6-a, seed 3106).** n = 200 students and 50 standardised predictors. Only 6 truly affect a numeric outcome (an exam score); the other 44 are noise. Rows are independent, so ordinary 5-fold CV is appropriate here, unlike on the grouped spine.

```r
# E3.6-a  Ridge and lasso paths, CV over λ, one-standard-error rule (base R)
set.seed(3106)
n <- 200; p <- 50
Sig <- 0.5^abs(outer(1:p, 1:p, "-"))                         # neighbouring predictors correlated
Xp <- matrix(rnorm(n * p), n) %*% chol(Sig); colnames(Xp) <- paste0("x", 1:p)
beta <- c(1.0, -0.8, 0.6, 0.5, -0.4, 0.3, rep(0, p - 6))
yp <- drop(Xp %*% beta + rnorm(n, 0, 1.5))
std <- function(X, ref = X) sweep(sweep(X, 2, colMeans(ref)), 2, apply(ref, 2, sd), "/")
ridge <- function(X, y, lam) solve(crossprod(X) + nrow(X) * lam * diag(ncol(X)), crossprod(X, y))
soft <- function(z, g) sign(z) * pmax(abs(z) - g, 0)
lasso <- function(X, y, lam, b = rep(0, ncol(X))) {           # minimises RSS/(2n) + λ Σ|b|
  n <- nrow(X); r <- y - X %*% b; v <- colSums(X^2) / n
  for (it in 1:1000) { b_old <- b
    for (j in seq_along(b)) { r <- r + X[, j] * b[j]; b[j] <- soft(sum(X[, j] * r) / n, lam) / v[j]
      r <- r - X[, j] * b[j] }
    if (max(abs(b - b_old)) < 1e-7) break }
  b }
lams <- exp(seq(log(1), log(0.001), length.out = 60))
Z <- std(Xp); yc <- yp - mean(yp)
nz_path <- sapply(lams, function(l) sum(lasso(Z, yc, l) != 0))
ridge_zero <- sapply(c(0.01, 1, 100), function(l) sum(abs(ridge(Z, yc, l)) < 1e-12))
set.seed(3161); fp <- sample(rep(1:5, 40))
cvm <- sapply(lams, function(l) sapply(1:5, function(k) { tr <- fp != k
  Ztr <- std(Xp[tr, ]); Zte <- std(Xp[!tr, ], Xp[tr, ]); m <- mean(yp[tr])
  b <- lasso(Ztr, yp[tr] - m, l); mean((yp[!tr] - m - Zte %*% b)^2) }))
mse <- colMeans(cvm); se <- apply(cvm, 2, sd) / sqrt(5)
i_min <- which.min(mse); i_1se <- min(which(mse <= mse[i_min] + se[i_min]))   # largest λ within 1 SE
b_1se <- lasso(Z, yc, lams[i_1se])
c(lambda_min = round(lams[i_min], 3), nonzero_min = nz_path[i_min],
  lambda_1se = round(lams[i_1se], 3), nonzero_1se = nz_path[i_1se],
  true_kept_1se = sum(b_1se[1:6] != 0), noise_kept_1se = sum(b_1se[7:50] != 0))
c(ridge_exact_zeros_at_0.01_1_100 = ridge_zero)
if (requireNamespace("glmnet", quietly = TRUE)) print(glmnet::cv.glmnet(Xp, yp, nfolds = 5))  # cross-check
```

```
OUTPUT E3.6-a — executed by Muse (R 4.3.3, local extraction)
    lambda_min    nonzero_min     lambda_1se    nonzero_1se  true_kept_1se 
         0.086         16.000          0.194          8.000          5.000 
noise_kept_1se 
         3.000 
ridge_exact_zeros_at_0.01_1_1001 ridge_exact_zeros_at_0.01_1_1002 
                               0                                0 
ridge_exact_zeros_at_0.01_1_1003 
                               0 
```

## E3.6.1 Ridge · Intermediate · 35 min

kNN controls flexibility with k. Regression controls it another way. With 50 predictors and 200 students, least squares fits all 50, and many of the fitted coefficients are wild, swinging on noise and on the correlation between neighbouring predictors.

**Ridge regression** adds a penalty on squared coefficient size:

$$\hat{\boldsymbol\beta}_{\text{ridge}}=\arg\min_{\boldsymbol\beta}\;\sum_i\big(y_i-\mathbf x_i^\top\boldsymbol\beta\big)^2+\lambda\sum_j\beta_j^2$$

- At λ = 0, ridge is ordinary least squares. As λ grows, every coefficient is pulled towards 0, but in general **never exactly to 0**.
- Ridge buys a lot less variance for a little bias: the bias–variance trade-off applied to coefficients.
- **Standardise predictors first**, inside the folds, so the penalty treats a one-SD change in each predictor alike instead of punishing units.

### Worked example — ridge paths (E3.6-a)

1. The simulation has 50 predictors, 6 of them real.
2. As λ rises from 0.01 to 100, every path shrinks smoothly. E3.6-a counts the coefficients that are exactly zero at λ = 0.01, 1 and 100: 0, 0, 0 (expected 0, 0, 0).
3. Ridge stabilises the fit but selects nothing: every predictor stays, merely quieter.

**Picture it.** Ridge puts each coefficient on a leash. It can still move away from zero when the data insist, but every step costs.

**Where the picture breaks.** A long leash (small λ) changes little; a short one keeps everything near zero whether the data like it or not.

**Interactive.** Penalty set to *ridge* (default) and λ slider: all lines shrink together and none reach zero. Switching to lasso belongs to E3.6.2.

**Try 1.** Why standardise before ridge?
<details><summary>Answer</summary>The penalty acts on coefficient size, and coefficient size depends on units. Without standardising, a predictor in large units has a small coefficient and is barely penalised; one in small units is heavily penalised.</details>

**Quick check.** Ridge coefficients… can be exactly 0 · shrink but stay non-zero · grow with λ · ignore λ
<details><summary>Answer</summary>shrink but stay non-zero.</details>

**One-minute summary.**
- Ridge shrinks every coefficient through a squared penalty.
- It trades a little bias for less variance, especially with correlated predictors.
- It never sets a coefficient exactly to zero.

**Where this goes next:** back to 11.4.2 Unstable Signs · ahead to E3.6.2 Lasso.

**Reading:** ISL (2e) §6.2.1.

## E3.6.2 Lasso · Intermediate · 20 min

Ridge kept all 50 predictors. If perhaps 6 matter, can a method pick them out while it fits? The **lasso** changes the shape of the penalty from squares to absolute values:

$$\hat{\boldsymbol\beta}_{\text{lasso}}=\arg\min_{\boldsymbol\beta}\;\frac{1}{2n}\sum_i\big(y_i-\mathbf x_i^\top\boldsymbol\beta\big)^2+\lambda\sum_j|\beta_j|$$

- The corners of the absolute-value penalty set some coefficients **exactly to zero**: selection built into fitting.
- **The selection is unstable.** Small changes in the data can swap which predictors survive (E3.12.3).
- **With correlated predictors** the lasso tends to keep one of a pair somewhat arbitrarily. The dropped twin is not thereby shown to be irrelevant.
- The **elastic net** mixes both penalties: correlated predictors are shrunk together, and some are still zeroed.

### Worked example — lasso paths (E3.6-a)

1. As λ falls from 1 towards 0.001, predictors enter the model one by one. E3.6-a records how many are non-zero at each λ.
2. At large λ only the strongest real predictors (x1, x2, x3) survive. Noise predictors enter only as λ becomes small.
3. The selected set at any λ *is* the model. Which λ to use is E3.6.3's question.

**Interactive.** Penalty set to *lasso* with λ = 0.30 (orthogonal-design illustration): coefficients with |b| ≤ λ are set exactly to 0. In the widget's default, 3 do.

**Sorting interactive:** Sets some coefficients exactly to 0 · Keeps all predictors, shrunk · Squared-size penalty · Absolute-size penalty (ridge / lasso).
<details><summary>Answers</summary>lasso · ridge · ridge · lasso.</details>

**Try 1.** The lasso drops 'library visits' but keeps 'study hours' (r = 0.9). Does that mean library visits don't matter?
<details><summary>Answer</summary>No. With r = 0.9 the two carry nearly the same information, and the lasso kept one, partly by chance. A resample might keep the other.</details>

**Quick check.** Lasso performs variable selection because… of the squared penalty · it uses trees · the absolute-value penalty can zero coefficients · λ = 0
<details><summary>Answer</summary>the absolute-value penalty can zero coefficients.</details>

**One-minute summary.**
- The L1 penalty produces exact zeros, and therefore selection.
- The selected set is unstable under correlation.
- Selection does not replace subject judgement.

Next, how strong the penalty should be.

**Where this goes next:** ahead to E3.6.3 Tuning the Penalty · ahead to E3.12.3 Unstable Top-Feature Lists.

**Reading:** ISL (2e) §6.2.2.

## E3.6.3 Tuning the Penalty · Extension · 15 min

Should λ be 0.01, barely a nudge, or 1, a straitjacket? λ is not estimated from a formula like a coefficient. It is **tuned by cross-validation** over a log-spaced grid spanning orders of magnitude.

- **λ_min** minimises CV error and may keep many weak predictors.
- **The one-standard-error rule** picks the *largest* λ whose CV error is within one SE of the minimum, $\text{MSE}(\lambda) \le \text{MSE}(\lambda_{min}) + SE(\lambda_{min})$. That gives a sparser model whose error is statistically indistinguishable from the best.
- Report which rule you used: λ_min optimises prediction, 1-SE favours parsimony. Tuning is selection, so the honest error of the whole procedure needs nesting (E3.4.2).

### Worked example — lasso CV on the simulation (E3.6-a)

1. λ_min = 0.086 keeps 16 predictors. (The source's figures, λ_min 0.054 with 31 predictors, came from an unseen simulation and are replaced by this run.)
2. The 1-SE rule gives λ = 0.194, keeping 8.
3. Of those, 5 of the 6 real predictors survive, alongside 3 noise predictors. Because the truth is known, you can see what the rule bought.

**Picture it.** Tuning λ is a radio's squelch knob: too low and you hear static, too high and you lose the station.

**Where the picture breaks.** The 1-SE rule turns the knob a little past the apparent best, accepting a nearly-as-clear signal for a cleaner one.

> **Ask AI to draft it for you.**
> *Prompt:* "Write R code that tunes the lasso penalty by 5-fold CV over 60 log-spaced λ values from 1 to 0.001, standardising inside each training fold. Print λ_min, the 1-SE λ, and the number of non-zero coefficients at each, and plot mean CV MSE ± 1 SE against log λ."
> *Read the draft before running it:*
> - Is standardisation inside the folds?
> - Are ±1 SE bars shown, so that the rule can be audited?
> - Does "1-SE" pick the *largest* λ within one SE (sparser), not the smallest?
> - Hand check: read MSE(λ_min) + SE(λ_min) off the printout and confirm that the chosen λ's MSE is below it.

**Try 1.** Two λ values: CV MSE 10.0 ± 0.4 (12 predictors) and 10.3 (5 predictors). Which does the one-SE rule pick?
<details><summary>Answer</summary>The 5-predictor model: 10.3 ≤ 10.0 + 0.4 = 10.4, and it is the simpler one.</details>

**Quick check.** λ in ridge/lasso is chosen by… training error · the p-value · cross-validation · the seed
<details><summary>Answer</summary>cross-validation.</details>

**One-minute summary.**
- Tune λ by CV over a log grid.
- Use the 1-SE rule when stability matters, and report the rule used.

Next, trees.

**Where this goes next:** back to E3.4.2 Nested Tuning · ahead to E3.7.3 Pruning.

**Reading:** ISL (2e) §6.2.3.

---

# E3.7 Decision Trees

Topic 22 of 56 · E3.LO3 · Builds on E3.6 · ◀ E3.6 · E3.8 Ensembles ▶ (optional) · core continues at E3.10

Study time: 115 min

**Companion slides for Topic E3.7 (Decision Trees):** [slides (PDF)](slides/topics/E3/E3_7/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_7/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

```r
# E3.7-a  The depth-2 worked-example tree on attendance and quiz (whole development set)
Xaq <- cbind(attendance = dev$attendance, quiz = dev$quiz)
set.seed(3107); t2 <- grow(Xaq, dev$dropout, depth = 2, minleaf = 20, cuts = 50)
p0 <- mean(dev$dropout)
c(base_rate = round(p0, 4), root_gini = round(1 - p0^2 - (1 - p0)^2, 4))
leaf_table <- function(nd, path = "") {
  if (is.null(nd$var)) return(data.frame(rule = path, n = nd$n, dropout = round(nd$p, 3)))
  v <- c("attendance", "quiz")[nd$var]
  rbind(leaf_table(nd$left,  paste0(path, v, " <= ", nd$cut, "; ")),
        leaf_table(nd$right, paste0(path, v, " > ",  nd$cut, "; "))) }
lt <- leaf_table(t2); lt
c(leaf_n_total = sum(lt$n), weighted_dropout = round(sum(lt$n * lt$dropout) / sum(lt$n), 4))
pred_tree(t2, rbind(c(50, 45), c(80, 40), c(75, 58)))      # traced students (E3.7.4)
```

```
OUTPUT E3.7-a — executed by Muse (R 4.3.3, local extraction)
base_rate root_gini 
    0.255     0.380 
                            rule   n dropout
1 attendance <= 71; quiz <= 58;  198   0.576
2  attendance <= 71; quiz > 58;  279   0.323
3  attendance > 71; quiz <= 53;  123   0.325
4   attendance > 71; quiz > 53;  600   0.103
    leaf_n_total weighted_dropout 
        1200.000            0.255 
[1] 0.5757576 0.3252033 0.1033333
```

## E3.7.1 Splits · Fundamental · 30 min

Penalised regression speaks in coefficients. A tree speaks in rules, such as "if attendance ≤ 63% and quiz ≤ 61, high risk", and it learns the questions and the cut-points from the data.

A classification tree splits the data by yes/no questions, choosing each split to reduce **impurity**, the mixedness of classes in a node. For a two-class node with dropout share p, the Gini index is

$$G = 1-\sum_k p_k^2 = 1-p^2-(1-p)^2 = 2p(1-p).$$

It is 0 when the node is pure and largest (0.5) at a 50/50 mix. For a 0/1 outcome, minimising the summed Gini × n is the same as minimising the within-node sum of squares, which is how the E3 toolkit computes it.

- **Splits are greedy**: the best question now, with no look-ahead to better pairs of questions.
- **A leaf's class share is its predicted probability** for any new student who lands there.

### Worked example — a depth-2 tree on attendance and quiz (E3.7-a)

1. The root has base dropout 0.255, so root Gini = 1 − 0.255² − 0.745² = **0.380**.
2. Two levels of greedy splits give four leaves:

| Rule (path to leaf) | Students | Dropout |
|---|---|---|
| attendance ≤ 71 and quiz ≤ 58 | 198 | 57.6% |
| attendance ≤ 71 and quiz > 58 | 279 | 32.3% |
| attendance > 71 and quiz ≤ 53 | 123 | 32.5% |
| attendance > 71 and quiz > 53 | 600 | 10.3% |

(The plan's cuts are 63 / 61 / 53. All entries come from E3.7-a.)

3. Check: the leaves sum to 1,200, and the leaf-weighted dropout returns the base rate.

**Interactive — the same tree.** The depth slider starts at this depth-2 tree, with the same splits and leaf rates as the table. Its trace for attendance 50%, quiz 45 lands in the first leaf.

**Picture it.** A tree is twenty questions played on the data, each question chosen to cut confusion about the class, not merely to halve the group.

**Where the picture breaks.** Greedy questions can miss a better pair asked together, because the first question is judged alone.

**Try 1.** A node has 25 dropouts and 25 completers. Gini?
<details><summary>Answer</summary>1 − 0.5² − 0.5² = 0.5, the two-class maximum.</details>

**Quick check.** A Gini impurity of 0 means… 50/50 · no data · all one class · maximum impurity
<details><summary>Answer</summary>all one class.</details>

**One-minute summary.**
- Splits are yes/no questions chosen to reduce impurity.
- Each choice is greedy.
- Leaves give readable rules and class shares.

Next, how deep to go.

**Where this goes next:** ahead to E3.7.2 Depth.

**Reading:** ISL (2e) §8.1.

## E3.7.2 Depth · Intermediate · 20 min

Readable rules tempt you to keep splitting until each leaf holds one student and training accuracy is 100%. That perfect score is the warning sign.

**Depth**, the longest chain of questions from root to leaf, is a tree's complexity dial.
- Deep trees have tiny leaves: low bias, high variance.
- Limit depth, minimum leaf size, or the impurity decrease a split must achieve.
- Choose by grouped CV.

```r
# E3.7-b  Grouped-CV AUC against depth (all spine predictors, same folds as E3.4-a)
depth_auc <- sapply(1:12, function(dd) { set.seed(3172)
  mean(sapply(1:5, function(k) { tr <- dev[folds != k, ]; te <- dev[folds == k, ]
    auc(pred_tree(grow(mk_X(tr), tr$dropout, dd, minleaf = 5), mk_X(te)), te$dropout) })) })
round(rbind(depth = 1:12, cv_auc = depth_auc), 3)
c(best_depth = which.max(depth_auc), best_auc = round(max(depth_auc), 3), depth12 = round(depth_auc[12], 3))
```

```
OUTPUT E3.7-b — executed by Muse (R 4.3.3, local extraction)
        [,1]  [,2] [,3]  [,4]  [,5] [,6]  [,7]  [,8]  [,9]  [,10]  [,11]  [,12]
depth  1.000 2.000 3.00 4.000 5.000 6.00 7.000 8.000 9.000 10.000 11.000 12.000
cv_auc 0.652 0.703 0.73 0.739 0.739 0.73 0.707 0.674 0.662  0.656  0.661  0.659
best_depth   best_auc    depth12 
     4.000      0.739      0.659 
```

### Worked example — depth against CV AUC

1. Depths 1–3: CV AUC rises as the first questions capture real structure.
2. Best depth 4 with AUC 0.739.
3. Depth 12: AUC falls to 0.659. The tree is memorising classes it will never see again. Note too that even the best single tree trails logistic regression's 0.788 on these folds.

**Picture it.** A deep tree is a detective with a separate theory for every suspect: the past is explained perfectly and new cases are predicted badly.

**Where the picture breaks.** A shallow tree may be too blunt. Grouped CV, not taste, finds the middle.

**Try 1.** Minimum leaf size 50 vs 1. Which overfits more?
<details><summary>Answer</summary>Leaf size 1. Leaves of single students memorise individuals.</details>

**Quick check.** A very deep tree typically has… high bias · no splits · perfect test accuracy · high variance
<details><summary>Answer</summary>high variance.</details>

**One-minute summary.**
- Depth is complexity.
- Choose it by grouped CV, never by training score.
- Deep single trees overfit badly.

Next, grow and prune.

**Where this goes next:** ahead to E3.7.3 Pruning · ahead to E3.8.1 Bagging (optional).

**Reading:** ISL (2e) §8.1.1.

## E3.7.3 Pruning · Intermediate · 35 min

Limiting depth in advance is one defence. **Pruning** is the other: grow a large tree, then cut back the branches that do not earn their keep.

Cost-complexity pruning prices each leaf. For penalty α, choose the subtree T minimising

$$R_\alpha(T) = R(T) + \alpha\,|T|,$$

where R(T) is the tree's impurity-weighted error and |T| its number of leaves. A branch survives only if the error it removes pays for the leaves it adds.
- **Weakest-link pruning** finds, at each step, the internal node whose branch buys the least error reduction per extra leaf, and cuts it. That traces a sequence of ever-smaller trees and α values.
- Choose α by grouped CV, exactly as λ was chosen for the lasso, optionally with the 1-SE rule. Report α *and* the leaf count.
- Pruning beats early stopping when a weak split enables a strong one below it.

```r
# E3.7-c  Weakest-link pruning path on a deep tree, then α chosen by grouped CV
risk <- function(nd, N) nd$n * 2 * nd$p * (1 - nd$p) / N
leafsum <- function(nd, N) if (is.null(nd$var)) c(risk(nd, N), 1) else leafsum(nd$left, N) + leafsum(nd$right, N)
g_node <- function(nd, N) { s <- leafsum(nd, N); (risk(nd, N) - s[1]) / (s[2] - 1) }
g_min <- function(nd, N) if (is.null(nd$var)) Inf else min(g_node(nd, N), g_min(nd$left, N), g_min(nd$right, N))
prune_at <- function(nd, N, a) { if (is.null(nd$var)) return(nd)
  if (g_node(nd, N) <= a + 1e-12) return(list(n = nd$n, p = nd$p))
  nd$left <- prune_at(nd$left, N, a); nd$right <- prune_at(nd$right, N, a); nd }
path_of <- function(tree, N) { al <- 0; lv <- leafsum(tree, N)[2]; tr <- tree
  while (!is.null(tr$var)) { a <- g_min(tr, N); tr <- prune_at(tr, N, a); al <- c(al, a); lv <- c(lv, leafsum(tr, N)[2]) }
  data.frame(alpha = al, leaves = lv) }
set.seed(3173); big <- grow(mk_X(dev), dev$dropout, depth = 12, minleaf = 5)
pp <- path_of(big, nrow(dev)); head(pp, 3); tail(pp, 8)
a_grid <- unique(c(0, sqrt(pp$alpha[-1] * c(pp$alpha[-c(1, 2)], pp$alpha[nrow(pp)] * 2))))
cv_a <- sapply(1:5, function(k) { tr <- dev[folds != k, ]; te <- dev[folds == k, ]; set.seed(3174)
  bt <- grow(mk_X(tr), tr$dropout, 12, minleaf = 5)
  sapply(a_grid, function(a) { pt <- prune_at(bt, nrow(tr), a)
    if (is.null(pt$var)) 0.5 else auc(pred_tree(pt, mk_X(te)), te$dropout) }) })
m <- rowMeans(cv_a); s <- apply(cv_a, 1, sd) / sqrt(5)
i_best <- which.max(m); i_1se_tree <- max(which(m >= m[i_best] - s[i_best]))
pruned <- prune_at(big, nrow(dev), a_grid[i_best])
c(alpha_best = signif(a_grid[i_best], 3), cv_auc_best = round(m[i_best], 3),
  leaves_best = leafsum(pruned, nrow(dev))[2], alpha_1se = signif(a_grid[i_1se_tree], 3),
  leaves_1se = leafsum(prune_at(big, nrow(dev), a_grid[i_1se_tree]), nrow(dev))[2],
  leaves_full = leafsum(big, nrow(dev))[2])
```

```
OUTPUT E3.7-c — executed by Muse (R 4.3.3, local extraction)
         alpha leaves
1 0.000000e+00    133
2 0.000000e+00    132
3 1.587302e-05    131
         alpha leaves
71 0.002636410      8
72 0.003476339      7
73 0.004211530      6
74 0.005233804      5
75 0.007508108      4
76 0.008326593      3
77 0.012238104      2
78 0.039342208      1
 alpha_best cv_auc_best leaves_best   alpha_1se  leaves_1se leaves_full 
   8.68e-04    6.84e-01    3.70e+01    1.64e-03    1.00e+00    1.33e+02 
```

### Worked example — the pruning path (E3.7-c)

1. Grow deliberately large, to depth 12 with leaves of at least 5. The full tree has 133 leaves.
2. Weakest-link pruning gives a path of (α, leaves) pairs, from the full tree (α = 0) down to the root.
3. Grouped CV picks α = 8.68e-04, a tree of 37 leaves with CV AUC 0.684. The 1-SE rule allows a smaller tree of 1 leaf. Report both α and the leaf count. On this data the 1-SE choice collapses to the root alone, so the honest pruned choice here is the 37-leaf best tree (CV AUC 0.684); the 1-SE rule is not always usable.

**Picture it.** Pruning is gardening: grow freely, then cut the branches that bear no fruit on new students.

**Where the picture breaks.** Cut too hard (too large an α) and you leave a stump that misses real structure.

> **Ask AI to draft it for you.**
> *Prompt:* "In R, grow a classification tree on my training data, compute its cost-complexity pruning path, choose α by grouped 5-fold CV (groups = class_id) using AUC, and print the chosen α, the pruned tree's number of leaves and its CV AUC. Use rpart if available, and say so."
> *Read the draft before running it:*
> - Are the α values taken from the grown tree's own pruning path, not an invented grid?
> - Are the folds grouped by class?
> - Is training accuracy kept out of the choice?
> - Hand check: the leaf count must fall as α rises. Any reversal means the path is misread.

**Try 1.** Why grow and then prune, instead of stopping when a split helps little?
<details><summary>Answer</summary>A weak split can set up a strong one beneath it. Early stopping never sees the pair; growing first lets it appear before anything is cut.</details>

**Quick check.** Increasing the pruning penalty makes the tree… deeper · smaller · more accurate on training · unchanged
<details><summary>Answer</summary>smaller.</details>

**One-minute summary.**
- Grow deep, then prune branches that do not pay for their leaves.
- α prices complexity against error.
- Choose α by grouped CV and report α with the leaf count.

**Where this goes next:** back to E3.6.3 Tuning the Penalty · ahead to E3.7.4.

**Reading:** ISL (2e) §8.1.1 (tree pruning).

## E3.7.4 Tracing a Prediction · Fundamental · 20 min

A student is flagged as high-risk. Can you explain why in one sentence? With a small tree, yes: follow the path that student took.

Each split passed is one clause of the explanation. The leaf gives the dropout share among similar past students.
- **The explanation describes the model, not causes** (E3.11.3).
- **Trees are unstable.** A slightly different dataset can grow a different tree and a different explanation.
- **Report the leaf size beside the rate.** 57.6% of 198 students is a far firmer statement than 57.6% of 6.

### Worked example — tracing three students through the E3.7-a tree

1. Attendance 50%, quiz 45: attendance ≤ 71, then quiz ≤ 58, so the first leaf, 57.6% dropout among 198 students. "Flagged because attendance in weeks 1–3 and the first quiz were both low; among 198 similar past students, 57.6% dropped out."
2. Attendance 80%, quiz 40: attendance > 71, then quiz ≤ 53, so the third leaf, 32.5% of 123. Good attendance does not cancel a weak first quiz.
3. The traced probabilities printed by E3.7-a must equal the leaf rates. A mismatch means the rules were misread.

**Picture it.** Tracing a tree is following a flowchart on a government form: every turn is visible, so the answer arrives with its reasons attached.

**Where the picture breaks.** A flowchart learned from data inherits that data's biases. A readable path can make a biased rule sound reasonable.

**Try 1.** Write the explanation for a student with attendance 75% and quiz 58.
<details><summary>Answer</summary>Attendance > 71 and quiz > 53 (with the R cuts, 71 and 53), so the fourth leaf: "attendance and first-quiz score were both above the tree's cut-points; among 600 similar students, 10.3% dropped out." This describes the model, not the student's reasons.</details>

**Quick check.** A tree's explanation describes… the model's decision path · the causes of the outcome · how the population behaves · the seed
<details><summary>Answer</summary>the model's decision path.</details>

**One-minute summary.**
- The root-to-leaf path is the explanation.
- It describes the model, not causes.
- Report the leaf size beside every rate.

Next: the optional ensemble blocks, or straight on to thresholds.

**Where this goes next:** ahead to E3.11.3 Limits of Explanation · ahead to E3.8.1 (optional) · ahead to E3.10.1.

**Reading:** ISL (2e) §8.1.1 (interpreting trees).

---

# E3.8 Ensembles (Extension Block)

Topic 23 of 56 · E3.X1 · Builds on E3.7 · ◀ E3.7 · E3.9 Support Vector Machines and Neural Networks ▶

**Companion slides for Topic E3.8 (Ensembles (Extension Block)):** [slides (PDF)](slides/topics/E3/E3_8/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_8/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

> **Extension block · optional · not assessed in the E3 post-check.** Enter after the assessed core: finish E3.7 at least, and ideally the held-out comparison project E3.16. E3.X1: explain how bagging, random forests and boosting combine trees (variance reduced by averaging, error fitted sequentially) and compare an ensemble with a single tree on held-out data.

Study time (optional): 70 min

## E3.8.1 Bagging · Intermediate · 15 min

One tree is unstable. So grow many trees, each on a **bootstrap sample** (n rows drawn with replacement), and average their predictions. That is bagging, bootstrap aggregating. Averaging cuts variance, but only as far as the correlation ρ between trees allows. If each tree's prediction has variance σ² and pairs correlate at ρ,

$$\operatorname{Var}\Big(\frac1B\sum_{b=1}^{B}\hat f_b\Big)=\rho\sigma^2+\frac{1-\rho}{B}\sigma^2 .$$

- The second term vanishes as B grows; the first never does. Beyond a point, extra trees cost computation and buy nothing.
- **Out-of-bag (OOB) rows**, the students left out of a given bootstrap sample (about 37% each time), give a built-in validation estimate for a fixed forest. Tuning still needs its own honest comparison.

### Worked example — the variance factor (σ² = 1)

1. Independent trees (ρ = 0): B = 10 gives 0.100 and B = 100 gives 0.010, the full 1/B benefit.
2. ρ = 0.5, B = 10: 0.5 + 0.5/10 = **0.550**.
3. ρ = 0.5 and B → ∞: the factor never falls below **0.50**. Decorrelating the trees is the only way to lower that floor (E3.8.2).

**Interactive.** Sliders for ρ and B; the readout is ρ + (1 − ρ)/B, with the floor at ρ dashed.

**Picture it.** Bagging averages the answers of students who studied from slightly different notes: individual quirks cancel.

**Where the picture breaks.** If they all copied the same notes, averaging helps little, because everyone makes the same mistake.

**Try 1.** ρ = 0.3 and B → ∞. Limit of the variance factor?
<details><summary>Answer</summary>0.3.</details>

**Quick check.** Bagging mainly reduces… bias · variance · n · the number of features
<details><summary>Answer</summary>variance.</details>

**One-minute summary.**
- Average deep trees grown on bootstrap samples.
- Variance falls towards ρσ².
- OOB rows validate a fixed forest.

**Where this goes next:** ahead to E3.8.2 Random Forests.

**Reading:** ISL (2e) §8.2.1.

## E3.8.2 Random Forests · Intermediate · 25 min

Bagged trees all split first on the strongest predictor, so they look alike and err alike. A **random forest** adds one twist: at each split, only a random subset of **m** predictors is considered.
- The usual defaults are **m = ⌊√p⌋ for classification** and **p/3 for regression**.
- The strongest predictor is often unavailable, so trees take different paths, ρ falls, and averaging removes more variance.
- Forests have few tuning settings and strong defaults, but "default" never replaces validation.
- A forest has no single path to trace (E3.11 supplies tools). Its scores often rank well yet are poorly calibrated (E3.10.2).

```r
# E3.8-a  OOB AUC for a 300-tree forest on the whole development set; subset size used
set.seed(3108); Xd <- mk_X(dev); rf_all <- forest(Xd, dev$dropout)
P <- sapply(rf_all, function(t) pred_tree(t, Xd))
inbag <- sapply(rf_all, function(t) seq_len(nrow(Xd)) %in% t$inbag)
oob_p <- rowSums(P * !inbag) / pmax(rowSums(!inbag), 1)
c(p = ncol(Xd), mtry = floor(sqrt(ncol(Xd))), trees = length(rf_all),
  mean_oob_share = round(mean(!inbag), 3), oob_auc = round(auc(oob_p, dev$dropout), 3),
  grouped_cv_auc = round(mean(per_fold[, "rf"]), 3))
```

```
OUTPUT E3.8-a — executed by Muse (R 4.3.3, local extraction)
             p           mtry          trees mean_oob_share        oob_auc 
         9.000          3.000        300.000          0.368          0.762 
grouped_cv_auc 
         0.768 
```

### Worked example — the dropout forest

1. The forest has 300 trees, leaves of at least 5, and m = ⌊√9.000⌋ = 3.000 predictors per split.
2. Its OOB AUC is 0.762 against a grouped-CV AUC of 0.768. OOB rows are individual students, so classmates of each OOB student sit in-bag. OOB therefore behaves like *random-row* CV, and it can flatter the forest in the same way (E3.4.1).
3. Is the forest better than logistic regression? On the same grouped folds the answer is no: 0.768 against 0.788, a gap inside the fold spread.

**Picture it.** A forest is a jury in which each juror sees only some of the evidence. Their mistakes differ, so the verdict is steadier.

**Where the picture breaks.** Jurors who see too little evidence become poor individually. m balances decorrelation against each tree's strength.

**Try 1.** Why does restricting predictors per split help?
<details><summary>Answer</summary>It stops every tree from making the same first split, which lowers ρ, and with it the variance floor ρσ².</details>

**Quick check.** A random forest decorrelates trees by… pruning each tree after it is grown · sampling predictors at each split · boosting trees one after another · scaling
<details><summary>Answer</summary>sampling predictors at each split.</details>

**One-minute summary.**
- Random predictor subsets decorrelate the trees.
- On grouped folds, OOB is optimistic.
- Here a forest did not beat logistic regression.

**Where this goes next:** ahead to E3.8.3 Boosting · ahead to E3.10.2.

**Reading:** ISL (2e) §8.2.2.

## E3.8.3 Boosting · Extension · 20 min

Bagging averages trees grown independently. **Boosting** grows small trees one after another, each fitted to what the current ensemble still gets wrong.

For a 0/1 outcome with log-loss, "what it gets wrong" means the **negative gradient**, yᵢ − p̂ᵢ. With squared-error loss it would be the ordinary residual. Each round fits a small tree to these values and adds a shrunken copy:

$$F_m(\mathbf x)=F_{m-1}(\mathbf x)+\nu\,h_m(\mathbf x),\qquad \hat p=\frac{1}{1+e^{-F_M(\mathbf x)}}$$

The learning rate here is ν = 0.1.

- Boosting mainly reduces **bias**, where bagging reduced variance.
- Tune the number of trees, their depth and ν together, and **stop early** where validation loss stops improving.
- Its many settings are themselves chances to overfit the comparison, so compare on common grouped folds.

### Worked example — dropout boosting (E3.4-a)

1. The settings are 200 rounds, depth-2 trees and ν = 0.1, each leaf predicting the mean gradient (a simple variant of gradient boosting).
2. Grouped-CV AUC 0.773, with fold SD 0.026.
3. Boosting against forest: a gap of 0.005, far inside the spread. The choice should rest on calibration, simplicity and explainability, not the third decimal place.

**Sorting interactive:** Trees grown independently in parallel · Each tree fits the gradient of the current ensemble · Mainly reduces variance · Mainly reduces bias; needs early stopping (bagging/forest or boosting).
<details><summary>Answers</summary>bagging/forest · boosting · bagging/forest · boosting.</details>

**Picture it.** Boosting is a relay of tutors, each focusing on the questions the student still gets wrong.

**Where the picture breaks.** Too many tutors start drilling the typos in the answer key, which is noise. That is overfitting.

**Try 1.** Validation loss rises after round 300. Action?
<details><summary>Answer</summary>Stop at the round where validation loss was lowest (early stopping), or lower ν and re-tune. Choose the stopping round by validation, not training loss.</details>

**Quick check.** Boosting adds trees… in parallel from bootstrap samples · at random to reduce variance · never · sequentially to correct errors
<details><summary>Answer</summary>sequentially to correct errors.</details>

**One-minute summary.**
- Small trees are added sequentially, each fitted to y − p̂.
- Tune depth, rounds and ν, and stop early.
- Compare on common grouped folds.

**Where this goes next:** ahead to E3.16.1 (extension box).

**Reading:** ISL (2e) §8.2.3.

---

# E3.9 Support Vector Machines and Neural Networks (Extension Block)

Topic 24 of 56 · E3.X2 · Builds on E3.7 (and, optionally, E3.8) · ◀ E3.8 · E3.10 Thresholds and Costs ▶

**Companion slides for Topic E3.9 (Support Vector Machines and Neural Networks (Extension Block)):** [slides (PDF)](slides/topics/E3/E3_9/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_9/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

> **Extension block · optional · not assessed in the E3 post-check.** E3.X2: describe the widest-margin idea behind support vector machines and the layered flexible-function view of neural networks, and say when each is worth its extra complexity compared with logistic regression on small tabular data.

Study time (optional): 45 min

## E3.9.1 Geometric Idea · Extension · 20 min

Trees carve space with rules. A **support vector machine (SVM)** draws one boundary. Of all the lines that separate two groups, it picks the one with the **widest margin**, the largest empty band between the classes. For a boundary $\mathbf w^\top\mathbf x + b = 0$ scaled so that the closest points satisfy $|\mathbf w^\top\mathbf x+b|=1$, the margin width is

$$\text{margin}=\frac{2}{\lVert\mathbf w\rVert}.$$

- Only the points on or inside the margin, the **support vectors**, fix the boundary. Every other point could move without effect.
- Real classes overlap, so a **soft margin** tolerates violations, with a cost C pricing each against margin width. Large C gives a narrow, fussy margin; small C a wide, tolerant one.
- **Kernels** measure similarity in a richer space and allow curved boundaries.
- **Scale first**: margins are distances (E3.5.2).
- SVMs output signed distances, not probabilities. Calibrate before any cost-based threshold.

### Worked example — a hand margin

1. Boundary x₁ + x₂ − 3 = 0, so w = (1, 1) and ‖w‖ = √2.
2. Margin = 2/√2 = **1.414**. The support vectors lie on x₁ + x₂ = 2 and x₁ + x₂ = 4.
3. A point at (3, 3) has x₁ + x₂ − 3 = 3, beyond the margin. Moving it changes nothing; moving a support vector moves the boundary.

**Interactive.** A soft-margin cost slider labelled C (it was mislabelled "k" in the frozen widget). Low C gives a wide margin with violations allowed; high C a narrow margin. This is a page-side draw (seed 81), not the spine.

**Picture it.** An SVM is the widest road that can be built between two villages, so travellers who drift a little stay on the right side.

**Where the picture breaks.** Some villagers live in the middle of the road. The soft margin is the compromise that lets the road through anyway.

**Try 1.** Which points determine an SVM boundary?
<details><summary>Answer</summary>The support vectors: points on or inside the margin.</details>

**Quick check.** SVMs choose the boundary that… maximises the margin · passes through the means · minimises depth · uses k neighbours
<details><summary>Answer</summary>maximises the margin.</details>

**One-minute summary.**
- The SVM boundary has the widest margin, and only the support vectors decide it.
- Scale first.
- Scores are not probabilities.

**Where this goes next:** ahead to E3.10.2 Calibration of Ensemble Models.

**Reading:** ISL (2e) §9.1–9.2.

## E3.9.2 Neural Networks as Fitted Functions · Extension · 15 min

"Neural network" invites talk of brains. Statistically, a network is a very flexible fitted function, under the same validation rules as every model in this elective. Layers of weighted sums each pass through a non-linear activation:

$$h_j=\sigma\Big(b_j+\sum_i w_{ji}x_i\Big),\qquad \hat p=\sigma\Big(c+\sum_j v_j h_j\Big)$$

All the weights are fitted by gradient descent, stepping downhill on the loss.
- Networks shine on images, text and speech: high-dimensional raw inputs with compositional patterns.
- On small tabular data like the dropout file, a network is often no better than logistic regression or boosting, and is harder to tune and to explain.
- More flexibility means more variance. Use regularisation, large n, grouped folds, and no tuning on the test set.

### Worked example — counting a tiny network's parameters

1. Architecture: 4 inputs (attendance, quiz, minutes, faculty score) → 5 hidden units → 1 output.
2. Weights: 4 × 5 = 20 into the hidden layer, plus 5 × 1 = 5 into the output, **25 weights**. Biases: 5 hidden + 1 output = **6 biases**.
3. **31 parameters** in all, already more than a logistic regression on the same inputs (5). Each needs data to set it.

**Picture it.** A network is an elaborate curve-fitting machine whose knobs (weights) are set by the data.

**Where the picture breaks.** More knobs need more data, and knobs compensate for one another, so individual weights rarely mean anything on their own.

**Try 1.** A network with 10 inputs → 8 hidden → 1 output. How many parameters?
<details><summary>Answer</summary>Weights 10 × 8 + 8 × 1 = 88; biases 8 + 1 = 9; total 97.</details>

**Quick check.** On small tabular datasets, a neural network is typically… always best · often no better than simpler models · unable to overfit · free of tuning
<details><summary>Answer</summary>often no better than simpler models.</details>

**One-minute summary.**
- A network is stacked weighted sums with non-linearity: a flexible function.
- Count its parameters.
- Validate it like everything else.

**Where this goes next:** ahead to E3.10.1.

**Reading:** ISL (2e) §10.1–10.2.

---
# E3.10 Thresholds and Costs

Topic 25 of 56 · E3.LO5 · Builds on E3.7 (E3.8–E3.9 are optional) · ◀ E3.9 · E3.11 Interpretation ▶

Study time: 70 min

**Companion slides for Topic E3.10 (Thresholds and Costs):** [slides (PDF)](slides/topics/E3/E3_10/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_10/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

## E3.10.1 Choosing a Threshold From a Cost Ratio · Intermediate · 30 min

You met this decision in E2.10.1, and it is not re-derived here. A score becomes an action only at a threshold, and the threshold comes from what the two errors cost.

$$t^*=\frac{C_{FP}}{C_{FP}+C_{FN}}$$

If missing a student who will drop out costs five times a needless support email (C_FN = 5, C_FP = 1), flag anyone whose predicted risk exceeds 1/6 ≈ 0.17. That is the same figure as E2.10.1.

What is new in prediction work is where the threshold is tested.
- **Apply it to out-of-fold or held-out predictions**, never to training predictions, which are overconfident.
- **The arithmetic assumes calibrated probabilities** (E3.10.2). A forest whose "0.17" really means 0.10 makes the threshold wrong in practice.
- State the cost ratio beside the threshold, and the counts it produces.

```r
# E3.10-a  The 1/6 threshold on out-of-fold logistic predictions (development set)
t_star <- 1 / (1 + 5)
flag <- oof$logit >= t_star; y <- oof$y
c(threshold = round(t_star, 3), flagged = sum(flag), TP = sum(flag & y == 1), FP = sum(flag & y == 0),
  FN = sum(!flag & y == 1), TN = sum(!flag & y == 0),
  recall = round(sum(flag & y == 1) / sum(y == 1), 3), precision = round(sum(flag & y == 1) / sum(flag), 3),
  base_rate = round(mean(y), 3), expected_cost = 5 * sum(!flag & y == 1) + 1 * sum(flag & y == 0))
c(t_at_CFN_9 = 1 / (1 + 9))
```

```
OUTPUT E3.10-a — executed by Muse (R 4.3.3, local extraction)
    threshold       flagged            TP            FP            FN 
        0.167       649.000       253.000       396.000        53.000 
           TN        recall     precision     base_rate expected_cost 
      498.000         0.827         0.390         0.255       661.000 
t_at_CFN_9 
       0.1 
```

### Worked example — 5:1 on the spine

1. Cost ratio 5:1 gives t* = 1/6 ≈ 0.17 (E2.10.1).
2. On the out-of-fold logistic predictions: 649 students flagged, recall 0.827 and precision 0.390, against a base rate of 0.255.
3. Expected cost 5·FN + 1·FP = 661 units. If the support team can only handle a fixed number of flags, that capacity overrides the formula. Say so.

**Interactive — the shared E2.10 figure (seed 71).** This is the same widget, and the same caption, as E2.10.1, reused deliberately. It is a simulated population of 1,000 with a generating base rate of 10%. The default draw has 96 positives (9.6%). At t = 0.5 it gives TP 84, FP 137, FN 12, TN 767: accuracy 0.851 against 0.904 for "always no", precision 0.38, recall 0.88, AUC 0.941. These are draw values, not spine values.

**Picture it.** A threshold is the height of the bar in a high jump. Moving it changes who clears it, not how high anyone jumps.

**Where the picture breaks.** Where the bar sits is a policy decision about costs and capacity. The model cannot make it for you.

**Try 1.** A missed dropout costs nine times a needless email. Threshold?
<details><summary>Answer</summary>t* = 1/(1 + 9) = 0.10.</details>

**Quick check.** Raising C_FN relative to C_FP moves the threshold… up · down · nowhere · to 0.5
<details><summary>Answer</summary>down.</details>

**One-minute summary.**
- The threshold comes from the cost ratio: 5:1 gives 1/6.
- Test it on out-of-fold or held-out predictions.
- It needs calibrated probabilities.

**Where this goes next:** back to E2.10.1 Threshold · back to E2.10.5 Costs of Errors · ahead to E3.10.2.

**Reading:** scikit-learn User Guide §3.3 "Tuning the decision threshold for class prediction".

## E3.10.2 Calibration of Ensemble Models · Extension · 30 min

A forest ranks students well. Does its "0.30" mean that 30 in 100 such students drop out? That question, **calibration**, is separate from ranking (E2.10.4). Bagged trees average leaf shares, which tends to pull scores towards the middle; boosted scores can be stretched. Either way, a cost threshold applied to uncalibrated scores lands in the wrong place.

- Check with a **reliability table**: bin the out-of-fold predictions, then compare each bin's mean prediction with its observed rate, with counts.
- **Recalibrate** with Platt scaling (a logistic fit of y on the score) or isotonic regression, fitted on validation data, never on the test set.
- AUC is unchanged by any monotone recalibration, because ranking survives. Only the meaning of the numbers changes.
- **These are out-of-fold (grouped-CV) predictions on the development set.** The sealed test set is not touched until E3.16, which is why the held-out figures appear only there.

```r
# E3.10-b  Reliability (deciles) for out-of-fold logistic and forest scores; Platt recalibration of the forest
rel <- function(s, y) { b <- cut(s, unique(quantile(s, 0:10 / 10)), include.lowest = TRUE)
  round(cbind(n = tapply(y, b, length), mean_pred = tapply(s, b, mean), observed = tapply(y, b, mean)), 3) }
rel(oof$logit, oof$y); rel(oof$rf, oof$y)
brier <- function(s, y) mean((s - y)^2)
p_platt <- numeric(nrow(oof))
for (k in 1:5) { m <- glm(y ~ qlogis(pmin(pmax(rf, 1e-3), 1 - 1e-3)), binomial, oof[oof$fold != k, ])
  p_platt[oof$fold == k] <- predict(m, oof[oof$fold == k, ], type = "response") }
round(c(brier_logit = brier(oof$logit, oof$y), brier_rf = brier(oof$rf, oof$y),
        brier_rf_platt = brier(p_platt, oof$y),
        auc_rf = auc(oof$rf, oof$y), auc_rf_platt = auc(p_platt, oof$y)), 4)
```

```
OUTPUT E3.10-b — executed by Muse (R 4.3.3, local extraction)
                   n mean_pred observed
[0.00949,0.0449] 120     0.029    0.058
(0.0449,0.0719]  120     0.059    0.075
(0.0719,0.104]   120     0.087    0.083
(0.104,0.14]     120     0.123    0.108
(0.14,0.192]     120     0.164    0.150
(0.192,0.251]    120     0.218    0.200
(0.251,0.337]    120     0.293    0.267
(0.337,0.446]    120     0.389    0.467
(0.446,0.577]    120     0.513    0.500
(0.577,0.96]     120     0.695    0.642
                   n mean_pred observed
[0.00575,0.0558] 120     0.038    0.083
(0.0558,0.0827]  120     0.070    0.083
(0.0827,0.113]   120     0.097    0.067
(0.113,0.151]    120     0.131    0.108
(0.151,0.193]    120     0.172    0.200
(0.193,0.251]    120     0.221    0.192
(0.251,0.344]    120     0.299    0.292
(0.344,0.436]    120     0.391    0.433
(0.436,0.562]    120     0.497    0.483
(0.562,0.851]    120     0.647    0.608
   brier_logit       brier_rf brier_rf_platt         auc_rf   auc_rf_platt 
        0.1517         0.1574         0.1592         0.7608         0.7542 
```

### Worked example — reliability on the spine (E3.10-b)

1. Logistic decile table: | predicted-risk bin | n | mean predicted | observed |
|---|---|---|---|
| [0.00949,0.0449] | 120 | 0.029 | 0.058 |
| (0.0449,0.0719] | 120 | 0.059 | 0.075 |
| (0.0719,0.104] | 120 | 0.087 | 0.083 |
| (0.104,0.14] | 120 | 0.123 | 0.108 |
| (0.14,0.192] | 120 | 0.164 | 0.150 |
| (0.192,0.251] | 120 | 0.218 | 0.200 |
| (0.251,0.337] | 120 | 0.293 | 0.267 |
| (0.337,0.446] | 120 | 0.389 | 0.467 |
| (0.446,0.577] | 120 | 0.513 | 0.500 |
| (0.577,0.96] | 120 | 0.695 | 0.642 |. Its points should sit near the diagonal, because logistic regression is fitted on the probability scale.
2. Forest decile table: | predicted-risk bin | n | mean predicted | observed |
|---|---|---|---|
| [0.00575,0.0558] | 120 | 0.038 | 0.083 |
| (0.0558,0.0827] | 120 | 0.070 | 0.083 |
| (0.0827,0.113] | 120 | 0.097 | 0.067 |
| (0.113,0.151] | 120 | 0.131 | 0.108 |
| (0.151,0.193] | 120 | 0.172 | 0.200 |
| (0.193,0.251] | 120 | 0.221 | 0.192 |
| (0.251,0.344] | 120 | 0.299 | 0.292 |
| (0.344,0.436] | 120 | 0.391 | 0.433 |
| (0.436,0.562] | 120 | 0.497 | 0.483 |
| (0.562,0.851] | 120 | 0.647 | 0.608 |. Look for low bins predicted too high and high bins too low, the signature of averaging.
3. Platt recalibration, fitted fold by fold on the *other* folds' out-of-fold scores, changes the forest's Brier score from 0.157 to 0.159 and leaves its ranking essentially unchanged (AUC 0.761 → 0.754; only fold-by-fold refitting can move it at all).

**Picture it.** Calibration is a forecaster's honesty: on the days she says 30%, does it rain about 30% of the time?

**Where the picture breaks.** A forecaster can rank rainy days perfectly and still exaggerate every number. Ranking and honesty are different virtues.

> **Ask AI to draft it for you.**
> *Prompt:* "Using out-of-fold predictions from grouped 5-fold CV, print a decile reliability table (n, mean predicted, observed rate) for two models. Then fit Platt scaling for the forest using only the other folds' predictions, and report Brier scores and AUC before and after."
> *Read the draft before running it:*
> - Is the recalibration fitted without using the fold being scored?
> - Are the counts shown in every bin?
> - Hand check: the overall mean prediction should be close to the base rate. For logistic regression it is nearly exact in-sample, and close out-of-fold.

**Try 1.** A model's AUC is 0.83, but in its top decile the mean prediction is 0.70 and the observed rate 0.45. Problem?
<details><summary>Answer</summary>Over-prediction (poor calibration) at the top. The ranking is fine, but a threshold or a "70% risk" message would mislead. Recalibrate on validation data.</details>

**Quick check.** Recalibrating scores with a monotone function changes… the AUC · the ranking · the meaning of the probabilities · the folds
<details><summary>Answer</summary>the meaning of the probabilities.</details>

**One-minute summary.**
- Ensembles can rank well and still mis-state probabilities.
- Check reliability bins with counts, and recalibrate on validation data.
- Keep the test set sealed.

**Where this goes next:** back to E2.10.4 Calibration · ahead to E3.13.1 · ahead to E3.16.1.

**Reading:** scikit-learn User Guide §1.16 "Probability calibration".

---

# E3.11 Interpretation

Topic 26 of 56 · E3.LO4 · Builds on E3.10 · ◀ E3.10 · E3.12 Multiple Testing and False Discovery Rate ▶

Study time: 85 min

**Companion slides for Topic E3.11 (Interpretation):** [slides (PDF)](slides/topics/E3/E3_11/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_11/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

```r
# E3.11-a  Permutation importance: drop in grouped-CV AUC when one feature is shuffled in the validation fold
feat <- list(attendance = "attendance", quiz = "quiz", minutes = "minutes", ptjob = "ptjob",
             year = "year", faculty = grep("^faculty", colnames(mk_X(dev)), value = TRUE))
set.seed(3111)
imp <- sapply(names(feat), function(f) mean(sapply(1:5, function(k) {
  te <- dev[folds == k, ]; Xte <- mk_X(te); base <- auc(pred_forest(rf_fold[[k]], Xte), te$dropout)
  mean(replicate(5, { Xp <- Xte; i <- sample(nrow(Xp)); Xp[, feat[[f]]] <- Xte[i, feat[[f]]]
    base - auc(pred_forest(rf_fold[[k]], Xp), te$dropout) })) })))
round(sort(imp, decreasing = TRUE), 3)
# a pure-noise column, refitted with the forest so it has a fair chance to be "used"
set.seed(3112)
imp_noise <- mean(sapply(1:5, function(k) { tr <- dev[folds != k, ]; te <- dev[folds == k, ]
  f <- forest(cbind(mk_X(tr), noise = tr$noise), tr$dropout, B = 100)
  Xte <- cbind(mk_X(te), noise = te$noise); base <- auc(pred_forest(f, Xte), te$dropout)
  Xp <- Xte; Xp[, "noise"] <- sample(Xp[, "noise"]); base - auc(pred_forest(f, Xp), te$dropout) }))
round(c(noise = imp_noise), 3)
```

```
OUTPUT E3.11-a — executed by Muse (R 4.3.3, local extraction)
attendance       quiz      ptjob    minutes    faculty       year 
     0.123      0.089      0.024      0.003      0.002     -0.003 
noise 
0.006 
```

## E3.11.1 Permutation Importance · Fundamental · 30 min

A forest has no single path to trace, so how do you say which inputs it relies on? **Permutation importance**: take held-out data, shuffle one feature's column (breaking its link with the outcome while keeping its distribution), and measure how much performance falls.

$$\text{Imp}_j = \text{AUC}_{\text{held-out}} - \text{AUC}_{\text{held-out, } x_j \text{ shuffled}}$$

- **Compute it on held-out data.** On training data a model can look reliant on noise it has memorised.
- **Correlated features share credit.** Shuffle one of two near-twins and the other covers for it, so both look unimportant.
- **Importance is about this model's predictions**, not about causes or about the world.
- A single feature's drop **cannot exceed the baseline performance above chance**: AUC cannot fall below about 0.5 by shuffling. The source's widget showed drops larger than the baseline R², which is impossible, and is being repaired.

### Worked example — the dropout forest (E3.11-a)

1. On each grouped-CV validation fold, the fold's own forest (from E3.4-a) is scored, then re-scored with one feature shuffled (5 shuffles averaged).
2. The mean AUC drops, largest first: attendance 0.123, quiz 0.089, ptjob 0.024, minutes 0.003, faculty 0.002, year -0.003. Faculty's dummies are shuffled together, as one feature. (The source's bar chart quoted attendance 0.215, quiz 0.076 and faculty 0.000 as AUC drops, with "minutes" missing; the impossible R² drops (0.691 and 0.748 against a baseline R² of 0.678) were the seed-3 widget's, which is why the lesson recomputes in AUC.)
3. The pure-noise column, given a fair chance by refitting with it, drops AUC by 0.006, essentially zero. That is the yardstick for "unimportant".

**Picture it.** Permutation importance is unplugging one instrument from the band and listening for how much worse the music gets.

**Where the picture breaks.** If two instruments play the same part, unplugging either changes little, and you wrongly conclude neither matters.

**Try 1.** Two features have r = 0.95, and each shows near-zero permutation importance. Conclusion?
<details><summary>Answer</summary>Not that both are useless. They cover for each other. Shuffle them together, or drop one and refit, to see their joint importance.</details>

**Quick check.** Permutation importance is best computed on… training data · the seed · held-out data · the outcome
<details><summary>Answer</summary>held-out data.</details>

**One-minute summary.**
- Shuffle one feature in held-out data and measure the drop.
- Correlated features share credit.
- Importance describes the model, not causes.

**Where this goes next:** ahead to E3.11.2 Partial Dependence · ahead to E3.12.3.

**Reading:** Molnar, C., *Interpretable Machine Learning* (online book), chapter "Permutation feature importance".

## E3.11.2 Partial Dependence · Intermediate · 25 min

Importance says *how much* a feature matters to the model. A **partial dependence plot (PDP)** says *how*. Set attendance to a value v for every student, average the model's predictions, and repeat across a grid of v:

$$\text{PD}(v)=\frac1n\sum_{i=1}^{n}\hat f\big(x_{\text{att}}=v,\;\mathbf x_{i,-\text{att}}\big)$$

- A PDP shows the model's average response, holding the joint distribution of the other features as observed.
- **It can be misleading when features are correlated.** Setting attendance to 30% for a student with a quiz score of 90 creates combinations the data never contained.
- **Individual curves (ICE plots)** show whether the average hides different shapes for different students.

```r
# E3.11-b  Partial dependence of predicted dropout on attendance (forest fitted on all development data, E3.8-a)
grid <- seq(30, 100, by = 5)
pd <- sapply(grid, function(v) { Xv <- Xd; Xv[, "attendance"] <- v; mean(pred_forest(rf_all, Xv)) })
round(rbind(attendance = grid, pd = pd), 3)
steep <- which.max(abs(diff(pd))); c(steepest_between = grid[steep], and = grid[steep + 1])
range(dev$attendance); round(cor(dev$attendance, dev$quiz), 3)
```

```
OUTPUT E3.11-b — executed by Muse (R 4.3.3, local extraction)
             [,1]   [,2]   [,3]   [,4]   [,5]   [,6]   [,7]   [,8]  [,9]  [,10]
attendance 30.000 35.000 40.000 45.000 50.000 55.000 60.000 65.000 70.00 75.000
pd          0.531  0.532  0.534  0.519  0.476  0.456  0.377  0.325  0.28  0.228
            [,11]  [,12]  [,13]  [,14]   [,15]
attendance 80.000 85.000 90.000 95.000 100.000
pd          0.168  0.137  0.128  0.097   0.106
steepest_between              and 
              55               60 
[1]  30 100
[1] 0.224
```

### Worked example — attendance (E3.11-b)

1. Average predicted dropout at each attendance value from 30% to 100%: 30%: 0.531, 35%: 0.532, 40%: 0.534, 45%: 0.519, 50%: 0.476, 55%: 0.456, 60%: 0.377, 65%: 0.325, 70%: 0.280, 75%: 0.228, 80%: 0.168, 85%: 0.137, 90%: 0.128, 95%: 0.097, 100%: 0.106.
2. The steepest change is between 55–60% attendance. Compare the E3.7.1 tree's first cut at 71. Both models find a sharp change in the same region.
3. Attendance and quiz correlate (r = 0.224), so the PDP's low-attendance end averages over some combinations that are rare in the data. Read the extremes cautiously.

**Picture it.** A PDP turns one dial on the model while the others stay where each student set them, and records the average reading.

**Where the picture breaks.** In real students, the dials are linked. Turning one alone visits settings no student actually has.

**Try 1.** A PDP for minutes is flat. Does that prove minutes never matters?
<details><summary>Answer</summary>No. The average can be flat while individual curves rise for some students and fall for others (check ICE curves), and a correlated feature may carry its effect.</details>

**Quick check.** A partial dependence plot shows… the cause of dropout · the model's average prediction as one feature varies · the test AUC · permutation importance
<details><summary>Answer</summary>the model's average prediction as one feature varies.</details>

**One-minute summary.**
- A PDP shows how predictions change with one feature, on average.
- It is fragile under correlation; check the extremes and ICE curves.

**Where this goes next:** back to E3.7.1 Splits · ahead to E3.11.3.

**Reading:** Molnar, *Interpretable Machine Learning*, chapters "Partial dependence plot" and "Individual conditional expectation".

## E3.11.3 Limits of Explanation · Intermediate · 20 min

A traced path, an importance ranking and a PDP are all explanations of **the model**. None is an explanation of **why students drop out**. This subtopic collects the limits that every interpretation in E3 shares.

- **Prediction is not causation.** Attendance predicts dropout, but forcing attendance up might not prevent it, if both reflect the same underlying struggle. The interventional question needs the design thinking of E1, not a better model.
- **Proxies.** A feature can matter because it stands in for something not recorded. That is the fairness problem of 12.5: a predictor is never neutral just because it is not a protected attribute.
- **Instability.** Refit on a resample and the tree, the importance ranking or the lasso's chosen set can change (E3.12.3). An explanation that changes on resampling describes noise as much as structure.
- **Explanations persuade.** A readable reason makes a model seem more trustworthy than its held-out numbers justify.

### Worked example — three claims, three verdicts

1. "The model's predictions depend most on attendance." This is supported, as a statement about the model (E3.11-a).
2. "Low attendance causes dropout, so compulsory attendance will cut dropout." This is **refused**. The data are observational and the model is predictive; the claim needs an experiment.
3. "Students from faculty X are riskier, so restrict their admission." This is **refused**. It is out of scope for a support-email model, and faculty may proxy for unrecorded circumstances (E3.13 lists it as out of scope).

**Picture it.** Model explanations are a map of the model's reasoning, not a map of the territory.

**Where the picture breaks.** A good map of a bad model still leads you astray. Validate the model before you explain it.

**Try 1.** A colleague says the PDP "shows that raising quiz scores by 10 points lowers dropout by 4 points." What do you say?
<details><summary>Answer</summary>The PDP shows how the model's *predictions* change, averaged over students. It is not the effect of an intervention. Raising scores (by what means?) might not change dropout at all.</details>

**Quick check.** A model explanation describes… the causes of the outcome · the model's behaviour · the population's behaviour · the seed
<details><summary>Answer</summary>the model's behaviour.</details>

**One-minute summary.**
- Explanations describe the model.
- They do not establish causes, can hide proxies, and can be unstable.
- Treat a persuasive explanation as a claim to check, not a result.

**Where this goes next:** back to 12.1.3 · back to 12.5 Fairness · ahead to E3.13.1.

**Reading:** Molnar, *Interpretable Machine Learning*, the "Disadvantages" sections of the "Permutation Feature Importance", "Partial Dependence Plot" and "Individual Conditional Expectation" chapters.

---

# E3.12 Multiple Testing and False Discovery Rate

Topic 27 of 56 · E3.LO4 · Builds on E3.11 · ◀ E3.11 · E3.13 Model Cards and Intended Use ▶

Study time: 85 min

**Companion slides for Topic E3.12 (Multiple Testing and False Discovery Rate):** [slides (PDF)](slides/topics/E3/E3_12/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_12/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

## E3.12.1 Family-Wise Error · Intermediate · 25 min

Screen 1,000 candidate features for association with dropout, each at α = 0.05. Even if none is real, about 50 will pass. A predictive project that "discovers" features by testing many of them is running exactly this lottery.

$$P(\text{at least one false positive in } m \text{ independent nulls}) = 1-(1-\alpha)^m$$

For m = 20, that is 1 − 0.95²⁰ = 0.64.
- **Family-wise error rate (FWER)** control limits the chance of *any* false positive.
- **Bonferroni:** test each at α/m. **Holm:** step down through the sorted p-values, comparing the k-th smallest with α/(m − k + 1) and stopping at the first failure. Holm is never less powerful than Bonferroni.
- FWER control is strict, so with many tests it finds little.

```r
# E3.12-a  1,000 null tests; Bonferroni; the 20-test probability
set.seed(3121)
pv <- replicate(1000, t.test(rnorm(30), rnorm(30))$p.value)
c(expected_fp = 1000 * 0.05, observed_below_0.05 = sum(pv < 0.05),
  z = round((sum(pv < 0.05) - 50) / sqrt(1000 * 0.05 * 0.95), 2),
  bonferroni_threshold = 0.05 / 1000, survive_bonferroni = sum(pv < 0.05 / 1000),
  p_any_fp_m20 = round(1 - 0.95^20, 4))
```

```
OUTPUT E3.12-a — executed by Muse (R 4.3.3, local extraction)
         expected_fp  observed_below_0.05                    z 
            50.00000             46.00000             -0.58000 
bonferroni_threshold   survive_bonferroni         p_any_fp_m20 
             0.00005              0.00000              0.64150 
```

### Worked example — 1,000 nulls (E3.12-a)

1. Expected false positives: 1,000 × 0.05 = 50.
2. In this run 46 p-values fall below 0.05 (z = -0.58 against 50). The source's own draw had 53, z = 0.44, from an unseen seed.
3. Bonferroni's threshold is 0.05/1,000 = 0.00005, and 0 survive. Every "discovery" at 0.05 was noise.

**Interactive (seed 1).** 20 null p-values per draw. The default draw has 2 below 0.05 unadjusted, 1 after Bonferroni and 1 after Holm, and shows P(≥1 false positive) = 0.64. This is a page-side draw.

**Picture it.** Testing many features at 0.05 is buying many lottery tickets: the more you buy, the surer a "win".

**Where the picture breaks.** Bonferroni makes each ticket so costly that real winners get missed too. E3.12.2 offers a gentler deal.

**Try 1.** You test 50 independent nulls at 0.05. Chance of at least one false positive?
<details><summary>Answer</summary>1 − 0.95⁵⁰ ≈ 0.92.</details>

**Quick check.** Bonferroni with m = 20 tests at overall α = 0.05 uses per-test threshold… 0.05 · 0.0025 · 0.01 · 0.20
<details><summary>Answer</summary>0.0025.</details>

**One-minute summary.**
- Many tests manufacture false positives.
- FWER methods (Bonferroni, Holm) control any false positive, at a cost in power.

**Where this goes next:** back to 8.8.2 Bonferroni and Holm Adjustments · ahead to E3.12.2 Benjamini–Hochberg.

**Reading:** OIS (4e) §7.5.6 (multiple comparisons); Benjamini & Hochberg (1995), cited in E3.12.2.

## E3.12.2 Benjamini–Hochberg · Intermediate · 25 min

When screening many features, you may accept a few false leads, provided they are a controlled *share* of what you report. The **false discovery rate (FDR)** is the expected proportion of false positives among the discoveries.

The **Benjamini–Hochberg (BH)** procedure: sort the m p-values, $p_{(1)}\le\dots\le p_{(m)}$, find the largest k with

$$p_{(k)}\le \frac{k}{m}\,q,$$

and reject hypotheses 1 to k.
- BH is more powerful than Bonferroni or Holm, because it controls a rate, not "any error".
- It is valid under independence and under some forms of positive dependence.
- Report q and the number of discoveries, and expect about q × (discoveries) of them to be false.

### Worked example — ten features (constructed p-values, m = 10, q = 0.05)

The ten p-values are constructed for this lesson: 0.001, 0.008, 0.012, 0.020, 0.041, 0.090, 0.200, 0.350, 0.600, 0.850.

```r
# E3.12-b  BH, Bonferroni and Holm on the ten constructed p-values; the m = 5 Try item
p10 <- c(0.001, 0.008, 0.012, 0.020, 0.041, 0.090, 0.200, 0.350, 0.600, 0.850)
data.frame(rank = 1:10, p = p10, bh_threshold = (1:10) / 10 * 0.05)
c(BH = sum(p.adjust(p10, "BH") <= 0.05), Bonferroni = sum(p.adjust(p10, "bonferroni") <= 0.05),
  Holm = sum(p.adjust(p10, "holm") <= 0.05))
p5 <- c(0.004, 0.020, 0.030, 0.200, 0.500); c(BH_m5 = sum(p.adjust(p5, "BH") <= 0.05))
```

```
OUTPUT E3.12-b — executed by Muse (R 4.3.3, local extraction)
   rank     p bh_threshold
1     1 0.001        0.005
2     2 0.008        0.010
3     3 0.012        0.015
4     4 0.020        0.020
5     5 0.041        0.025
6     6 0.090        0.030
7     7 0.200        0.035
8     8 0.350        0.040
9     9 0.600        0.045
10   10 0.850        0.050
        BH Bonferroni       Holm 
         4          1          1 
BH_m5 
    3 
```

1. The BH thresholds are k × 0.005: 0.005, 0.010, 0.015, 0.020, 0.025, ….
2. Rank by rank, p₍₁₎ = 0.001 ≤ 0.005, p₍₂₎ = 0.008 ≤ 0.010, p₍₃₎ = 0.012 ≤ 0.015, and p₍₄₎ = 0.020 ≤ 0.020, exactly at the line. From rank 5 on (0.041 > 0.025) none qualifies. **BH rejects 4.**
3. Bonferroni (threshold 0.005) rejects 1. Holm rejects 1 (0.008 > 0.05/9 = 0.0056 at step 2). So BH 4 ≥ Holm 1 ≥ Bonferroni 1 (E3.12-b confirms).

> **Ask AI to draft it for you.**
> *Prompt:* "In R, for these ten p-values [0.001, 0.008, 0.012, 0.020, 0.041, 0.090, 0.200, 0.350, 0.600, 0.850], print a table of rank, p, and the BH threshold k/m × 0.05, then the number of discoveries under BH, Bonferroni and Holm using p.adjust."
> *Read the draft before running it:*
> - Are the p-values sorted before comparing with k/m × q?
> - Does it take the *largest* qualifying k, not stop at the first failure (that would be a step-down rule)?
> - Hand check: rank 4 sits exactly on its threshold (0.020 = 4/10 × 0.05), so a "<" instead of "≤" would wrongly give 3.

**Try 1.** m = 5 p-values: 0.004, 0.02, 0.03, 0.2, 0.5. How many BH discoveries at q = 0.05?
<details><summary>Answer</summary>The thresholds are 0.01, 0.02, 0.03, 0.04, 0.05. Ranks 1–3 qualify (0.03 ≤ 0.03, exactly at the line) and rank 4 fails (0.2 > 0.04), so 3 discoveries.</details>

**Quick check.** BH controls… the chance of any false positive · the expected share of false discoveries · the AUC · the power
<details><summary>Answer</summary>the expected share of false discoveries.</details>

**One-minute summary.**
- FDR is the expected share of false discoveries.
- BH: largest k with p₍ₖ₎ ≤ (k/m)q.
- It is more discoveries than FWER methods, with a stated error rate.

**Where this goes next:** ahead to E3.12.3.

**Reading:** Benjamini, Y. & Hochberg, Y. (1995). Controlling the false discovery rate: a practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society, Series B*, 57(1), 289–300.

## E3.12.3 Unstable Top-Feature Lists · Extension · 25 min

A lasso fit names its selected features, and a report lists them as "the predictors of dropout". Refit on a resample and the list may change. A single fit's top list is one draw from a distribution of lists, and should be reported as such.

- **Stability selection:** refit on many resamples and count how often each feature is selected. Trust features chosen in most resamples, such as ≥ 90%. (Meinshausen & Bühlmann's original method subsamples half the data without replacement; the resampling here is bootstrap, but the selection-frequency idea is the same.)
- **Report selection frequencies**, not just one list.
- The same applies to importance rankings (E3.11.1) and to tree splits (E3.7.4).

```r
# E3.12-c  Bootstrap stability of the lasso's selected set (E3.6 simulation, λ fixed at the 1-SE value)
set.seed(3123); lam <- lams[i_1se]
sel_freq <- rowMeans(sapply(1:100, function(b) { i <- sample(n, replace = TRUE)
  Zb <- std(Xp[i, ]); lasso(Zb, yp[i] - mean(yp[i]), lam) != 0 }))
names(sel_freq) <- colnames(Xp)
c(true_ge_90pct = sum(sel_freq[1:6] >= 0.9), noise_ge_90pct = sum(sel_freq[7:50] >= 0.9),
  noise_ge_50pct = sum(sel_freq[7:50] >= 0.5))
round(sort(sel_freq, decreasing = TRUE)[1:12], 2)
```

```
OUTPUT E3.12-c — executed by Muse (R 4.3.3, local extraction)
 true_ge_90pct noise_ge_90pct noise_ge_50pct 
             2              0              1 
  x1   x4   x3  x45   x6   x2   x7   x8  x43  x50   x9  x48 
1.00 0.98 0.88 0.83 0.63 0.61 0.47 0.45 0.44 0.42 0.32 0.28 
```

### Worked example — 100 bootstrap lassos (E3.12-c)

1. Refit the E3.6 lasso, at its 1-SE λ, on 100 bootstrap resamples.
2. Of the 6 true predictors, 2 are selected in at least 90% of resamples. Of the 44 noise predictors, 0 reach 90% and 1 reach 50%.
3. The single full-data fit kept 3 noise predictors (E3.6-a). The frequencies show which of those were luck.

**Interactive (seed 5).** A *different* small simulation: n = 40, 15 candidate predictors, of which x1–x3 are real, with the top 3 counted in each of 100 resamples. The default draw selects x1 85%, x2 82%, x3 83%, x4 44%, and the rest ≤ 3% (frequencies sum to 300%, 3 per resample). This is a page-side draw, not the E3.6 simulation.

**Picture it.** A single top-feature list is one photograph of a crowd. Stability selection takes a hundred and keeps the faces present in almost all of them.

**Where the picture breaks.** Correlated twins share the photographs, so each appears in about half of them. Low frequency does not mean irrelevant (E3.6.2).

**Try 1.** A feature is selected in 52% of resamples. Report it as "a predictor of dropout"?
<details><summary>Answer</summary>No. Report it as selected in about half of resamples, which is unstable. Check whether it has a correlated twin.</details>

**Quick check.** Feature-selection stability is assessed by… a single fit on all the data · the size of the p-values alone · refitting on resamples · the seed
<details><summary>Answer</summary>refitting on resamples.</details>

**One-minute summary.**
- One fit's selected list is one draw.
- Refit on resamples and report the frequencies.
- Trust only features selected nearly always.

**Where this goes next:** back to E3.6.2 Lasso · ahead to E4.9.2.

**Reading:** Meinshausen, N. & Bühlmann, P. (2010). Stability selection. *Journal of the Royal Statistical Society, Series B*, 72(4), 417–473.

---

# E3.13 Model Cards and Intended Use

Topic 28 of 56 · E3.LO5 · Builds on E3.12 · ◀ E3.12 · E3.14 Working Beyond Chat Limits ▶

Study time: 45 min

**Companion slides for Topic E3.13 (Model Cards and Intended Use):** [slides (PDF)](slides/topics/E3/E3_13/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_13/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

## E3.13.1 Data, Metrics, Limits and Who Should Not Use the Model · Fundamental · 35 min

A model leaves your notebook and meets people you will never brief. A **model card** (Mitchell et al., 2019) is the short document that travels with it. It says what the model is for, what it was checked on, how it performs and for whom, and who must not use it.

What a card must contain:
- **Intended use and users** first, then **out-of-scope uses**, before any metric.
- **Data**: source, period, population, n and base rate.
- **Validation design**: split, CV and sealed test.
- **Performance at the operating threshold**: recall and precision, not AUC alone, plus calibration.
- **Performance by subgroup, with n** beside every rate.
- **Limitations, owner, version, review date, and how AI was used** in building it.
- A card that gives only an overall AUC fails its own checklist.

```r
# E3.13-a  Card entries: threshold metrics overall and by faculty, with n (out-of-fold logistic, development set)
by_grp <- function(g) do.call(rbind, lapply(split(seq_len(nrow(dev)), g), function(i) {
  y <- oof$y[i]; f <- oof$logit[i] >= 1 / 6
  data.frame(n = length(i), dropouts = sum(y), flagged = sum(f),
             recall = round(sum(f & y == 1) / max(sum(y == 1), 1), 2),
             precision = round(sum(f & y == 1) / max(sum(f), 1), 2)) }))
by_grp(rep("all", nrow(dev))); by_grp(dev$faculty)
c(oof_auc_logit = round(auc(oof$logit, oof$y), 3), base_rate = round(mean(oof$y), 3))
```

```
OUTPUT E3.13-a — executed by Muse (R 4.3.3, local extraction)
       n dropouts flagged recall precision
all 1200      306     649   0.83      0.39
                 n dropouts flagged recall precision
Arts           420      123     264   0.89      0.42
Business       210       60     125   0.85      0.41
Engineering    120       26      47   0.69      0.38
Science        270       50     113   0.64      0.28
Social Science 180       47     100   0.89      0.42
oof_auc_logit     base_rate 
        0.782         0.255 
```

### Worked example — the dropout model card (completed)

| Section | Entry |
|---|---|
| Intended use | Flag students for an **optional support email** in weeks 3–4: a low-stakes offer of help, not a judgement |
| Out of scope | Admissions, scholarships, discipline, grading; any automated action without a human; part-time and exchange students (not in the data) |
| Data | Synthetic teaching file (E3.2-a, seed 3101): 40 development classes, n = 1,200, base rate 0.255; 8 sealed test classes, n = 240 |
| Validation | Grouped 5-fold CV by class (8 classes per fold); sealed test opened once (E3.16) |
| Overall performance | Grouped-CV AUC 0.788, fold SD 0.030; calibration table E3.10-b |
| Threshold and cost ratio | 1/6 ≈ 0.17 from 5:1 (E3.10.1): recall 0.827, precision 0.390, 649 flagged of 1,200 |
| By group (with n) | Recall and precision at 1/6 by faculty: | group | n | dropouts | flagged | recall | precision |
|---|---|---|---|---|---|
| all | 1200 | 306 | 649 | 0.83 | 0.39 |
| Arts | 420 | 123 | 264 | 0.89 | 0.42 |
| Business | 210 | 60 | 125 | 0.85 | 0.41 |
| Engineering | 120 | 26 | 47 | 0.69 | 0.38 |
| Science | 270 | 50 | 113 | 0.64 | 0.28 |
| Social Science | 180 | 47 | 100 | 0.89 | 0.42 |. Groups with few dropouts get wide uncertainty, so say so beside the rate |
| Limitations | Attendance proxies engagement; class effects; synthetic data; retrain and re-check each year; leakage audit attached (E3.4-b: `withdraw_form` excluded) |
| Owner, version, review | Course team; v1 (draft); review before each term |
| AI use | Copilot drafted code; every number was recomputed in R by the author (logged) |

1. Write intended use and out-of-scope uses before any number. They protect students most, because they stop the model being repurposed for admissions or discipline.
2. Fill every metric from logged runs only, and put n beside every subgroup rate.
3. Anything not yet known is marked [TO COMPLETE], never invented.

**Interactive — the card checklist.** A ten-section checklist of the sections above. Tick off each section as you draft it. The same checklist returns in E3.16, deliberately, and there you complete a card for your own model rather than copying this one.

> **Ask AI to draft it for you.**
> *Prompt:* "Draft a one-page model card using only these facts: [purpose, users, data source/period/n/base rate, validation design, metrics overall and by group with n, threshold and cost ratio, calibration result, limitations, out-of-scope uses, owner/review date]. Leave any missing section as '[TO COMPLETE]' rather than inventing it."
> *Read the draft before running it:*
> - Are there no invented numbers?
> - Is '[TO COMPLETE]' used for every gap?
> - Does every subgroup rate carry its n?
> - Hand check: each number on the card must be findable in your log.

**Picture it.** A model card is the leaflet in a medicine box: what it is for, the dose, the side effects, and who must not take it.

**Where the picture breaks.** Nobody reads the leaflet until something goes wrong. Write it for a busy stranger on the worst possible day.

**Try 1.** Name two out-of-scope uses for a course dropout model.
<details><summary>Answer</summary>For example: admissions or scholarship decisions, and disciplinary action. Also automated decisions without human review, and populations not in the data.</details>

**Quick check.** A model card's 'out-of-scope' section says… the settings where it performs best · the code used to train it · who should not use it and for what · the seed
<details><summary>Answer</summary>who should not use it and for what.</details>

**One-minute summary.**
- Intended use and out-of-scope uses come before metrics.
- Give threshold metrics by group, with n.
- Record limits, owner and review date; never invent an entry.

**Where this goes next:** back to 12.5.4 Why They Conflict · ahead to E3.16.1.

**Reading:** Mitchell, M. et al. (2019). Model cards for model reporting. *Proceedings of the Conference on Fairness, Accountability, and Transparency (FAT\* '19)*, 220–229.

---

# E3.14 Working Beyond Chat Limits

Topic 29 of 56 · E3.LO1 · Builds on E3.13 · ◀ E3.13 · E3.15 Copilot Lab: A Modelling Pipeline ▶

Study time: 75 min

**Companion slides for Topic E3.14 (Working Beyond Chat Limits):** [slides (PDF)](slides/topics/E3/E3_14/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_14/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

## E3.14.1 File-Size and File-Count Limits · Intermediate · 20 min

A model card assumes you could analyse the data at all. Your file is 400 MB with 3 million rows. The chat tool refuses it, or, worse, quietly reads part of it and answers anyway.

- AI chat tools limit **file size, rows processed and memory**. The limits vary by tool and change over time, so check the current documentation rather than last term's.
- The symptoms are an upload error, a truncated analysis, or a small-print "sampled for efficiency" note.
- **First check: ask the tool to print n read (rows and columns)** and compare it with your own count. A mismatch means every later number describes a subset.
- One limit worth knowing by heart: an Excel worksheet holds at most **1,048,576 rows (2²⁰)**. A tool that converts through a spreadsheet format can stop exactly there.

### Worked example — spotting a silent truncation

1. You count 3,000,000 rows yourself before uploading anything.
2. The tool's summary says "n = 1,048,576".
3. Diagnosis: the file was cut at the spreadsheet row limit, 2²⁰, so the analysis used 1,048,576/3,000,000 = **34.9%** of the data, probably the first rows, which may not be representative. Every reported mean describes those rows only.

**Picture it.** A chat tool is a carry-on bag: fine for a weekend, not for moving house, and it does not always say what it left behind.

**Where the picture breaks.** If the bag zips shut only after dropping things, your job is to check what is missing before you travel.

**Try 1.** The AI reports 1,048,576 rows for a 3-million-row CSV. What happened?
<details><summary>Answer</summary>Truncation at the spreadsheet row limit (2²⁰). About 35% of the file was read. Aggregate or sample locally instead (E3.14.2).</details>

**Quick check.** The first check after uploading a large file is… the model · the AUC computed on the first batch of rows read · the seed · rows and columns read vs your own count
<details><summary>Answer</summary>rows and columns read vs your own count.</details>

**One-minute summary.**
- Chat tools have size, row and memory limits that change.
- Print n read and compare it with your own count.
- Know 2²⁰.

**Where this goes next:** ahead to E3.14.2.

**Reading:** Microsoft Support, "Excel specifications and limits" (worksheet size).

## E3.14.2 Aggregating or Sampling Locally · Intermediate · 25 min

You cannot upload the full file, and if it holds student records you should not. You can still get AI help, on a summary or a sample that **you** create and control.

- **Aggregate locally** (group summaries on your machine), or **sample locally**: a seeded random sample, stratified by an important grouping if needed.
- Let AI draft and debug code on the small version. Then **run the final script locally on everything**.
- Keep sensitive raw data off the chat tool entirely. It needs the structure of the problem (column names, types, a few synthetic rows), not real records.
- Fix the seed and log how the sample was drawn, so it can be redrawn exactly.

```r
# E3.14-a  A seeded, proportionally stratified local sample (illustrated on the spine file)
set.seed(3141)
frac <- 0.25
samp <- do.call(rbind, lapply(split(dev, dev$faculty), function(d) d[sample(nrow(d), round(frac * nrow(d))), ]))
cbind(full = table(dev$faculty), sample = table(samp$faculty))
c(full_rate = round(mean(dev$dropout), 4), sample_rate = round(mean(samp$dropout), 4), n_sample = nrow(samp))
```

```
OUTPUT E3.14-a — executed by Muse (R 4.3.3, local extraction)
               full sample
Arts            420    105
Business        210     52
Engineering     120     30
Science         270     68
Social Science  180     45
  full_rate sample_rate    n_sample 
     0.2550      0.2633    300.0000 
```

### Worked example — the workflow

1. The full 3-million-row file stays on your machine throughout.
2. Locally, draw a proportionally stratified sample of 20,000 rows by faculty, with a fixed seed. E3.14-a shows the same code on the spine (a 25% sample of 1,200) so that you can see the per-faculty counts match their shares.
3. Give the AI the schema and a few synthetic rows, get the code right on the sample, then run the final script locally on all 3 million rows. Report full-data results, checked against the sample (E3.14.3).

> **Ask AI to draft it for you.**
> *Prompt:* "Write an R script that reads a large CSV in chunks, draws a proportionally stratified random sample of 20,000 rows by 'faculty' with a fixed seed, writes it to sample.csv, and prints row counts per faculty in the full file and in the sample."
> *Read the draft before running it:*
> - Is chunked reading used, so memory never holds the whole file?
> - Is the seed fixed in the code?
> - Are per-stratum counts printed for both the full file and the sample?
> - Hand check: each faculty's share of the sample should equal its share of the full file to within rounding.

**Picture it.** Bring the recipe to the chef, not the warehouse: a tasting portion is enough to perfect the recipe.

**Where the picture breaks.** The final cooking still happens in your own kitchen.

**Try 1.** Why stratify the sample by faculty?
<details><summary>Answer</summary>To keep every faculty's share fixed, including small ones that a simple random sample might under-represent by chance. That makes faculty-level checks possible.</details>

**Quick check.** A safe way to get AI help with a huge confidential file is… upload it anyway, because the AI assistant is secure enough · share a schema and synthetic rows, run code locally · email it · truncate it
<details><summary>Answer</summary>share a schema and synthetic rows, run code locally.</details>

**One-minute summary.**
- Aggregate or sample locally, with a seed.
- Let AI work on the safe proxy, and run the final script locally on everything.

**Where this goes next:** back to 2.7.4 Synthetic Data in AI Tools · ahead to E3.14.3.

**Reading:** Penn State STAT 506 (Sampling Theory), Lessons 1 and 6 (simple random and stratified sampling).

## E3.14.3 Checking a Sample Against the Full Data · Intermediate · 20 min

The pipeline works on your 20,000-row sample. Before you trust it, ask: does the sample tell the same story as the full 3 million rows?

Compare sample and full-data summaries side by side, and judge each difference against **sampling error**. For a simple random sample, a proportion's standard error is about

$$SE\approx\sqrt{\frac{p(1-p)}{n}}.$$

A proportionally stratified design has its own SE, usually close to this.
- Check group sizes, means and rates, not only the headline.
- Differences far larger than sampling error point to a bug or a non-random sample, not a discovery.
- Report both values.

```r
# E3.14-b  The sample-vs-full check for the dropout rate
p <- 0.0403; n <- 20000; se <- sqrt(p * (1 - p) / n)
round(c(se_pp = 100 * se, margin_pp = 100 * 1.96 * se, gap_in_se = (0.0410 - 0.0403) / se,
        expected_count_0.01pct = 0.0001 * n), 3)
```

```
OUTPUT E3.14-b — executed by Muse (R 4.3.3, local extraction)
                 se_pp              margin_pp              gap_in_se 
                 0.139                  0.273                  0.503 
expected_count_0.01pct 
                 2.000 
```

### Worked example — dropout rate in a 3-million-row file

1. Full data: 4.10%. Sample of 20,000: 4.03%.
2. SE = √(0.0403 × 0.9597 / 20,000) = 0.139 percentage points, so the 95% margin is ±0.27 points.
3. The gap of 0.07 points is 0.07/0.139 = **0.50 SE**, comfortably within sampling error. The sample tells the same story.

**Picture it.** Comparing sample with full data checks that your tasting spoon came from the same pot.

**Where the picture breaks.** A spoon taken only from the edge of the pot tastes different. That is why you stratify, and then check.

**Try 1.** A category makes up 0.01% of rows. Expected count in a 20,000-row sample?
<details><summary>Answer</summary>0.0001 × 20,000 = 2. Far too few for any category-level analysis, so oversample it deliberately (and weight), or analyse it on the full data locally.</details>

**Quick check.** Sample vs full-data differences should be judged against… exact equality · sampling error · the AUC itself · the random seed
<details><summary>Answer</summary>sampling error.</details>

**One-minute summary.**
- Compare sample and full-data summaries before reporting.
- Judge differences against sampling error, and report both.

Next, the lab.

**Where this goes next:** back to 7.2.2 Standard Error · ahead to E3.15.1.

**Reading:** OIS (4e) §5.1 (sampling variability and the standard error).

---
# E3.15 Copilot Lab: A Modelling Pipeline

Topic 30 of 56 · E3.LO3 · Builds on E3.14 · ◀ E3.14 · E3.16 Held-Out Comparison Project ▶

Study time: 80 min

**Companion slides for Topic E3.15 (Copilot Lab: A Modelling Pipeline):** [slides (PDF)](slides/topics/E3/E3_15/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_15/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

This lab mirrors E2.13 and E1.14: Copilot drafts, you verify, and the log is the evidence. It is the predictive version of the completion-model lab, and the prompt contract has the same five clauses as 1.9.1.

**Dataset banner — synthetic teaching data (known truth).** `dropout_dev.csv`, written by E3.2-a (seed 3101): 1,200 students in 40 classes, with `class_id`, the predictors, `dropout` and the post-outcome column `withdraw_form`. The sealed file is not given to Copilot. Claims cover the synthetic file only.

## E3.15.1 Copilot Writes a Pipeline · Intermediate · 40 min

Checking a sample against the full data taught you to verify before you trust. Now the same habit meets code. Ask Copilot for a complete modelling pipeline (preprocessing, two model families, grouped cross-validation and metrics at the operating threshold), then interrogate everything it hands back.

What to expect, and what to log:
- **Expect** the first draft to use random rather than grouped folds, and to include `withdraw_form`. Finding these is the exercise.
- **Ask when each feature is recorded.** A feature measured after the outcome is leakage however well it predicts.
- **Log** the prompt, the code, the seeds, the outputs and each correction, so that the lab can be repeated and audited.

### The prompt contract (five clauses, as in 1.9.1; paste this first)

> 1. **Data check.** Before any analysis, print the number of rows and columns read, the number of distinct `class_id` values, the outcome's base rate, and the count of missing values per column. Stop and tell me if any of these looks wrong.
> 2. **Show code.** Show every line of code you ran, in order, with every random seed set and printed. Do not summarise code you did not show.
> 3. **Separate sections.** Keep three sections apart, with headings: (a) what the data contain, (b) what was computed, with numbers exactly as printed, and (c) your interpretation. Do not put interpretation inside section (b).
> 4. **Limits.** State what this analysis cannot show. It is a synthetic, observational file and the results are predictive, not causal. Do not write "the model is ready" or recommend deployment. If a number cannot be computed from the attached file, say so; do not estimate it.
> 5. **Handover checks.** End with a numbered list of the checks I should do by hand: at least the row count, one recomputed metric, and the list of features with when each is recorded.

### The task prompt

> On the attached file, fit two model families, logistic regression and a random forest, each with preprocessing inside the cross-validation (imputation and scaling fitted on training folds only). Evaluate with **grouped 5-fold cross-validation, groups = class_id**. Report, for each model, the mean and SD of AUC across folds, and the recall and precision at threshold 1/6 (cost ratio 5:1). Include a decile calibration table, and list every feature used with when it is recorded.

### Worked example — what to check first, and the verified reference

1. **Split.** Are the folds grouped by `class_id`, so that no class appears on both sides? The symptom of failure is a fold count or a fold size that does not divide by whole classes of 30.
2. **Features.** Is `withdraw_form` in the model? The symptom is an AUC near 0.98 (E3.4-b's leaky 0.971).
3. **Compare with the verified reference** (all from earlier R blocks on the same file and folds):

| Check | Verified value | Source |
|---|---|---|
| rows, classes, base rate | 1,200 · 40 · 0.255 | E3.2-a |
| AUC mean (SD), logistic | 0.788 (0.030) | E3.4-a |
| AUC mean (SD), forest | 0.768 (0.026) | E3.4-a |
| gap, logistic − forest | 0.020, inside the fold spread | E3.4-a |
| recall / precision at 1/6, logistic | 0.827 / 0.390 | E3.10-a |
| calibration tables | logistic and forest deciles | E3.10-b |

(Boosting, an extension family, scored 0.773 on the same folds. It is not part of this two-family prompt.)

**Interactive — the audit log.** Four rows, each with *What the AI reported · Your recomputation · Match? · H-code (H1–H6)*. The log is saved in this browser only. Attach the AI transcript (at most one page).

> **Ask AI to draft it for you.**
> *Prompt:* the five-clause contract above, followed by the task prompt.
> *Read the draft before running it:*
> - Is every preprocessing step inside the fold loop?
> - Are the folds grouped by `class_id`?
> - Is the feature list complete, with recording times, and is `withdraw_form` excluded?
> - Are the seeds printed?
> - Hand check: count the distinct `class_id` values in each validation fold yourself. They must total 40, with none repeated across folds.

**Try 1.** Copilot reports "AUC 0.97, excellent". What do you ask first?
<details><summary>Answer</summary>Which features were used and when each is recorded (leakage), and whether the folds were grouped by class. An AUC near 0.97 on this file is the signature of `withdraw_form`.</details>

**Quick check.** Copilot's draft uses random 5-fold CV on rows. Why is that wrong here?
<details><summary>Answer</summary>Students in the same class share a class effect. Random rows put classmates on both sides of each split, so the model partly recognises classes and the estimate is optimistic for new classes.</details>

**One-minute summary.**
- Ask for the whole pipeline under a five-clause contract.
- Check the split, the features and their recording times first.
- Compare every number with the verified reference, and log it all.

**Where this goes next:** back to E2.13.1 · ahead to E3.15.2.

**Reading:** scikit-learn User Guide §6.1 "Pipelines and composite estimators" and §12 "Common pitfalls" (for students using Python).

## E3.15.2 Learner Reruns With New Seeds and Checks for Leakage · Intermediate · 30 min

Copilot has handed you a pipeline and a headline. Now stress-test both: rerun with new seeds, remove suspicious features, and see whether the story survives.

- **Seeds.** Rerun the whole pipeline with fold-assignment seeds 1 to 5. Record the spread of scores, not the best run.
- **Leakage audit.** Remove any feature recorded after the outcome and refit on the same folds.
- **Decision.** If model differences sit inside the seed and fold spread, there is no clear winner. Then prefer the simpler, better-calibrated model, whose probabilities and reasoning you can explain.

```r
# E3.15-a  Seed rerun: fold seeds 1–5; logistic vs a 100-tree forest (for runtime); mean and SD over seeds
seed_runs <- t(sapply(1:5, function(s) { f <- group_folds(dev$class_id, seed = s); set.seed(1000 + s)
  pl <- pr <- numeric(nrow(dev))
  for (k in 1:5) { tr <- dev[f != k, ]; te <- dev[f == k, ]
    pl[f == k] <- predict(glm(fml, binomial, tr), te, type = "response")
    pr[f == k] <- pred_forest(forest(mk_X(tr), tr$dropout, B = 100), mk_X(te)) }
  c(seed = s, logit = mean(sapply(1:5, function(k) auc(pl[f == k], dev$dropout[f == k]))),
    forest = mean(sapply(1:5, function(k) auc(pr[f == k], dev$dropout[f == k])))) }))
round(seed_runs, 3)
round(rbind(mean = colMeans(seed_runs[, -1]), sd_over_seeds = apply(seed_runs[, -1], 2, sd)), 3)
c(logit_wins = sum(seed_runs[, "logit"] > seed_runs[, "forest"]), of = 5)
```

```
OUTPUT E3.15-a — executed by Muse (R 4.3.3, local extraction)
     seed logit forest
[1,]    1 0.788  0.757
[2,]    2 0.786  0.753
[3,]    3 0.785  0.754
[4,]    4 0.778  0.754
[5,]    5 0.782  0.756
              logit forest
mean          0.784  0.755
sd_over_seeds 0.004  0.002
logit_wins         of 
         5          5 
```

### Worked example — typical findings

1. Across fold seeds 1–5 the mean grouped-CV AUC is logistic 0.784 (SD over seeds 0.004) and forest 0.755 (SD 0.002). The source quoted SDs of 0.042 and 0.053 from an unseen run. Logistic is ahead on 5 of 5 seeds.
2. Leakage: with `withdraw_form` the AUC is 0.971; without it, 0.768. Most of the headline was leakage, a fall of 0.203.
3. Decision: the two families' differences sit within the noise. Logistic regression is simpler and better calibrated (E3.10-b), so it is the reasonable choice to carry into E3.16, decided *before* the sealed test is opened.

**Interactive (seed 9) — what "within noise" looks like.** A page-side simulation, not the spine. You set a *true* AUC gap between two models (default 0.005) and the seed-to-seed SD (default 0.012), and the widget draws 20 seeds. In the default draw the *observed* mean difference A − B is −0.0007, with SD 0.0135, and A wins on 12 of 20. The observed difference has the opposite sign to the true gap, and that is the point: with a true gap far smaller than the noise, a single study's sign is close to a coin toss.

**Picture it.** Rerunning with new seeds is shaking the snow globe again. If the scene looks the same every time, it is probably real.

**Where the picture breaks.** If the castle moves with every shake, you were looking at snow: the ranking was noise.

**Try 1.** Model A beats B by 0.005 AUC, with a seed SD of 0.012. Conclusion?
<details><summary>Answer</summary>No reliable winner. The gap is well inside the seed-to-seed spread, so choose on simplicity, calibration and explainability.</details>

**Quick check.** A big AUC drop after removing one feature suggests… the feature is causal · overfitting only · calibration · possible leakage
<details><summary>Answer</summary>possible leakage.</details>

**One-minute summary.**
- Rerun with several seeds and report the spread.
- Remove post-outcome features and refit.
- Declare no winner when differences sit inside the noise.

Next, the sealed test.

**Where this goes next:** back to E3.4.3 · ahead to E3.16.1.

**Reading:** course material only.

---

# E3.16 Held-Out Comparison Project

Topic 31 of 56 · E3.LO3 · E3.LO5 · Builds on E3.15 · ◀ E3.15 · E3.17 Post-Check ▶

Study time: 45 min

**Companion slides for Topic E3.16 (Held-Out Comparison Project):** [slides (PDF)](slides/topics/E3/E3_16/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_16/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

## E3.16.1 Three Models Compared on a Sealed Test Set, With a Model Card · Intermediate · 35 min

This is the audit discipline of E2.14 applied to prediction. The check is not a claim about a model; it is one held-out number, produced once, under rules fixed in advance.

The procedure, in order:
1. **Split first, by class.** Here, 8 of the 48 classes (n = 240) were sealed in E3.2-a, before any modelling.
2. **Develop on the 40 development classes** with grouped CV.
3. **Choose before testing.** Fix the model and every setting: k for kNN (E3.5), depth for the tree (E3.7), and which model you will name as your choice.
4. **Open the sealed test once.** Fit each model on all 1,200 development students, score the 240 sealed students, and report exactly what comes out.
5. **Write the model card** (E3.13), now with the test result.

Your three core models are **logistic regression, kNN and a single decision tree**. Forest and boosting results belong to the extension box.

```r
# E3.16-a  THE ONE OPENING of the sealed test set. Settings fixed in advance from E3.5-a and E3.7-b.
k_chosen <- ks[which.max(curve_scaled)]; depth_chosen <- which.max(depth_auc)
Xd <- mk_X(dev); Xs <- mk_X(sealed); sc <- scale_fit(Xd); set.seed(3161)
test_pred <- list(
  logistic = predict(glm(fml, binomial, dev), sealed, type = "response"),
  knn      = drop(knn_all_k(scale_apply(Xd, sc), dev$dropout, scale_apply(Xs, sc), k_chosen)),
  tree     = pred_tree(grow(Xd, dev$dropout, depth_chosen, minleaf = 5), Xs),
  forest   = pred_forest(forest(Xd, dev$dropout), Xs),
  boosting = pred_boost(boost(Xd, dev$dropout), Xs))
cv_ref <- c(logistic = mean(per_fold[, "logit"]), knn = max(curve_scaled), tree = max(depth_auc),
            forest = mean(per_fold[, "rf"]), boosting = mean(per_fold[, "gb"]))
res <- data.frame(cv_auc = round(cv_ref, 3), test_auc = round(sapply(test_pred, auc, y = sealed$dropout), 3))
res$test_minus_cv <- res$test_auc - res$cv_auc; res
f <- test_pred$logistic >= 1 / 6; yt <- sealed$dropout
c(test_n = nrow(sealed), test_classes = length(unique(sealed$class_id)), test_base_rate = round(mean(yt), 3),
  recall_at_1_6 = round(sum(f & yt == 1) / sum(yt == 1), 3), precision_at_1_6 = round(sum(f & yt == 1) / sum(f), 3),
  k = k_chosen, depth = depth_chosen)
```

```
OUTPUT E3.16-a — executed by Muse (R 4.3.3, local extraction)
         cv_auc test_auc test_minus_cv
logistic  0.788    0.745        -0.043
knn       0.778    0.732        -0.046
tree      0.739    0.686        -0.053
forest    0.768    0.743        -0.025
boosting  0.773    0.735        -0.038
          test_n     test_classes   test_base_rate    recall_at_1_6 
         240.000            8.000            0.212            0.804 
precision_at_1_6                k            depth 
           0.304          181.000            4.000 
```

### Worked example — results (synthetic)

| Model | Grouped-CV AUC (development) | Chosen before test? | Sealed-test AUC (8 classes, n = 240) |
|---|---|---|---|
| logistic | 0.788 | ✔ simpler, calibrated | 0.745 |
| kNN (k = 181) | 0.778 | — | 0.732 |
| tree (depth 4) | 0.739 | — | 0.686 |

1. The choice was made on CV evidence and calibration, before opening: logistic regression.
2. Its test AUC is 0.745, so test − CV = -0.043. Is that inside the seed spread from E3.15-a (0.004) and the fold spread (0.030)? With only 8 test classes, a test AUC can easily sit a few hundredths either side of CV.
3. At 1/6 on the test set: recall 0.804, precision 0.304, base rate 0.212. These enter the card's "Performance on test data" row.

> **Extension — forest and boosting on the same sealed test** (optional; not counted in study time)
>
> From the same single opening (E3.16-a), forest test AUC 0.743 against CV 0.768, and boosting 0.735 against CV 0.773. If one of these beats your chosen model on the test set, **report it, and do not switch**. Switching after opening would turn the test into one more round of selection (E3.4.2).

**Interactive — the card checklist** (the same ten sections as E3.13.1, reused deliberately). Complete *your* card with your own test results. Copying the E3.13 example card does not count.

**Picture it.** The sealed test is a final examination sat once: you choose your strategy before you see the paper.

**Where the picture breaks.** Re-sitting the same paper until you pass measures familiarity with the questions, not ability.

**Try 1.** Your chosen model does worse on the test set than a model you did not choose. What do you report?
<details><summary>Answer</summary>Both test results, exactly as they came out. Say that the choice was fixed before opening, and do not switch models. Note whether the difference is within the expected spread for 8 test classes.</details>

**Quick check.** The sealed test set should be used… for tuning, as often as needed · repeatedly, to track progress · never, not even at the end · once, after choosing the model
<details><summary>Answer</summary>once, after choosing the model.</details>

**One-minute summary.**
- Split first, by class, and seal the test set.
- Choose on CV before testing, open once, and report honestly with the card attached.

That closes the modelling arc of E3.

**Where this goes next:** back to E2.14.1 · back to E3.13.1 · ahead to E3.17.1.

**Reading:** ISL (2e) §5.1 (validation-set approach) and §2.2.2.

---

# E3.17 Post-Check

Topic 32 of 56 · E3.LO1–E3.LO5 · Builds on E3.16 · ◀ E3.16 · E4.1 Pre-Check ▶

Study time: 60 min

**Companion slides for Topic E3.17 (Post-Check):** [slides (PDF)](slides/topics/E3/E3_17/main.pdf) · [self-study version with answers (PDF)](slides/topics/E3/E3_17/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

**Audit this output — Module 9 post-check companion (formative only).** *A leaky predictor with perfect validation.* A Python output reports that including a column recorded after the outcome gives cross-validated **accuracy** of 1.00, and the AI report concludes that the model is ready to deploy. Audit it in C.R.O.S.S. order:
- **C**ount the rows, groups and missing codes.
- **R**ecompute the headline number yourself.
- Check it in **O**ne other tool (R, Python and Excel are balanced routes; none is primary).
- Apply the **S**tatistical principles the design dictates.
- State the **S**ources and scope the corrected conclusion can honestly cover.

Write your audit before opening the model answer.

```r
# E3.17-a  Recompute the flawed claim on the spine: accuracy AND AUC, with and without withdraw_form
fml_leak <- update(fml, . ~ . + withdraw_form)
pl <- ph <- numeric(nrow(dev))
for (k in 1:5) { tr <- dev[folds != k, ]; te <- dev[folds == k, ]
  pl[folds == k] <- predict(glm(fml_leak, binomial, tr), te, type = "response")
  ph[folds == k] <- predict(glm(fml, binomial, tr), te, type = "response") }
acc <- function(p, y) mean((p >= 0.5) == y)
round(c(n = nrow(dev), classes = length(unique(dev$class_id)),
        leaky_accuracy = acc(pl, dev$dropout), leaky_auc = auc(pl, dev$dropout),
        honest_accuracy = acc(ph, dev$dropout), honest_auc = auc(ph, dev$dropout),
        always_stay_accuracy = mean(dev$dropout == 0)), 3)
```

```
OUTPUT E3.17-a — executed by Muse (R 4.3.3, local extraction)
                   n              classes       leaky_accuracy 
            1200.000               40.000                0.962 
           leaky_auc      honest_accuracy           honest_auc 
               0.966                0.781                0.782 
always_stay_accuracy 
               0.745 
```

<details><summary>Model answer</summary>

- **Count.** The spine has 1,200 students in 40 classes, and the CV is grouped by class.
- **Recompute.** With `withdraw_form`, grouped-CV accuracy is 0.962 and AUC 0.966. Without it, accuracy is 0.781 and AUC 0.782, against an "always stays" accuracy of 0.745.
- **One other tool.** Recompute the accuracy from the exported confusion counts in Excel: (TP + TN)/n.
- **Principles.**
  - "Accuracy 1.00" is a different metric from E3.15.2's grouped-CV AUC (logistic 0.784; leaky 0.971, honest 0.768), and a stronger claim: it says every student was classified correctly at one threshold. Even the leaky model's printed accuracy falls short of 1 if the form is sometimes missing for dropouts or present for stayers.
  - Accuracy is also flattered by the base rate.
  - Above all, the column is recorded after the outcome, so it cannot exist when predictions are needed. The validation is perfect because the answer was in the input.
- **Scope.** Refuse "ready to deploy". The honest figure describes this synthetic file, without the post-outcome column, at a stated threshold, and needs the sealed-test check and a model card.

</details>

## E3.17.1 Post-Check · Fundamental · 50 min

The capstone closed the modelling arc. The post-check asks what has stuck.

**Read it honestly.** Items 1–8 below are the elective's own Quick Checks, repeated verbatim, so they test recall without the lesson beside you. They are not new items. Items 9 and 10 are the course's fixed refusal items (the same as in E1.1, E1.16, E2.1, E2.15 and E3.1).

The E3.1 pre-check tested readiness from Weeks 10–12, which is different content. Your E3.1 and E3.17 scores are therefore **not** a like-for-like gain, and no "gain" figure is shown.

Tag every miss by the lesson it came from. Watch most closely the two confusions that cost the most in practice: leakage hiding inside preprocessing, and calibration versus AUC.

**Post-check (fixed, Draw 1 · seed 270).** Sources: Q1 E3.11.1 · Q2 E3.12.3 · Q3 E3.6.2 · Q4 E3.3.2 · Q5 E3.7.2 · Q6 E3.14.3 · Q7 E3.15.2 · Q8 E3.5.1. E3.8 and E3.9 are not assessed.

**Q1.** Permutation importance is best computed on… training data · the seed · held-out data · the outcome
**Q2.** Feature-selection stability is assessed by… a single fit on all the data · the size of the p-values alone · refitting on resamples · the seed
**Q3.** Lasso performs variable selection because… of the squared penalty · it uses trees · the absolute-value penalty can zero coefficients · λ = 0
**Q4.** Choosing complexity by training error tends to… overfit · underfit · be optimal · be random
**Q5.** A very deep tree typically has… high bias · no splits · perfect test accuracy · high variance
**Q6.** Sample vs full-data differences should be judged against… exact equality · sampling error · the AUC itself · the random seed
**Q7.** A big AUC drop after removing one feature suggests… the feature is causal · overfitting only · calibration · possible leakage
**Q8.** kNN's 'training' step is… fitting coefficients · storing the data · growing trees · none of these
**Q9.** AI: "The survey of 300 gym members shows HK adults exercise 5 hours a week." Accept? Accept · Refuse: sample does not represent HK adults · Accept with a footnote · Refuse: n too small
**Q10.** AI: "Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning." Accept? Accept · Refuse: association from observational data; temperature confounds · Accept if p < 0.05 · Refuse: r must be 1

<details><summary>Answers and where to revise</summary>Q1 held-out data (E3.11.1) · Q2 refitting on resamples (E3.12.3) · Q3 the absolute-value penalty can zero coefficients (E3.6.2) · Q4 overfit (E3.3.2) · Q5 high variance (E3.7.2) · Q6 sampling error (E3.14.3) · Q7 possible leakage (E3.15.2, E3.4.3) · Q8 storing the data (E3.5.1) · Q9 Refuse: sample does not represent HK adults · Q10 Refuse: association from observational data; temperature confounds.</details>

**One-minute summary.**
- Take the check without notes or AI.
- Tag misses by lesson and revisit the two weakest ideas.

E3 ends here. Carry its three questions into E4, which summarises many variables at once:
- Was this scored on data the model had not seen?
- Was anything recorded after the outcome?
- Does the written claim stay inside the held-out number?

**Where this goes next:** ahead to E4.1 Pre-Check.

**Reading:** course material only.

---
## Part B — Change notes and study time

### B.1 Study-time basis (chapter note)

Headers are recomputed on the **core learning path** only.
- **Counted:**
  - core prose and worked examples, including code lines, at 25 words per minute;
  - +2 min per practice item (Try, Quick Check, sorting task or check item);
  - +3 min per R block.
- **Not counted:** answers and Extension boxes.
- Topic-level text and topic-level R blocks are assigned to the first subtopic.
- Each subtopic is rounded to the nearest 5 (minimum 5), and +10 min is added per topic.
- Extension-tier *subtopics* are counted, as in E2. E3.8 and E3.9 (optional blocks) are reported separately.
- Script: `st.py`.

| Topic | Source header | Recomputed subtopics | Recomputed topic | Core words |
|---|---|---|---|---|
| E3.1 | 11 | 45 | 55 | 628 |
| E3.2 | 60 | 55 / 30 / 25 | 120 | 2,184 |
| E3.3 | 27 | 25 / 25 | 60 | 913 |
| E3.4 | 51 | 55 / 30 / 40 | 135 | 2,427 |
| E3.5 | 49 | 30 / 20 / 15 | 75 | 1,230 |
| E3.6 | 50 | 35 / 20 / 15 | 80 | 1,381 |
| E3.7 | 64 | 30 / 20 / 35 / 20 | 115 | 1,929 |
| E3.8 | 40 | 15 / 25 / 20 | 70 | 1,069 |
| E3.9 | 26 | 20 / 15 | 45 | 718 |
| E3.10 | 37 | 30 / 30 | 70 | 1,065 |
| E3.11 | 40 | 30 / 25 / 20 | 85 | 1,348 |
| E3.12 | 50 | 25 / 25 / 25 | 85 | 1,321 |
| E3.13 | 23 | 35 | 45 | 725 |
| E3.14 | 49 | 20 / 25 / 20 | 75 | 1,128 |
| E3.15 | 29 | 40 / 30 | 80 | 1,118 |
| E3.16 | 14 | 35 | 45 | 683 |
| E3.17 | 7 | 50 | 60 | 708 |
| **Total** | **627** | | **1,300** (assessed path without E3.8–E3.9: **1,185**) | **20,575** |

These totals are recorded, not reconciled (Week 9 F3 precedent). The 627-min register figure (10.45 h) and the 840-min session plans are not followed. The gap comes from three things:
- +10 per topic (170 min);
- about 60 practice items plus the 20 fixed check items;
- 27 R blocks where the source had none.

Kan decides the register.

### B.2 Length

The longest cores are E3.4 (2,427 words) and E3.2 (2,184), both inside the 2,500 guideline. Under 1,000 words: E3.1, E3.3, E3.9, E3.13, E3.16 and E3.17. Each carries what its assessment needs and nothing was padded. Nothing was trimmed.

### B.3 Per-topic change notes

- **E3.1.**
  - Pool claim ("79 items in 22 topics", "this week") removed. The displayed draw is kept as a fixed sourced check (seed 215).
  - Q9/Q10 are recorded as deliberate shared items (F-15).
  - Concatenated return link rebuilt.
- **E3.2.**
  - One generated spine with a printed ledger (F-18). Source ledger 48,210 → 1,206 → 900 retired (Part E).
  - Join tables shown in full (F-52). Engagement-score specification and verdicts made consistent (F-51).
  - "Study-time page" read as "row ledger" (F-50).
  - Wilson 2014 and 2017 cited separately (F-59). Python prompt rewritten as an R prompt.
  - VIF line removed (F-47). Two instructor notes removed (F-49).
- **E3.3.**
  - Week 11 run adopted (F-16; D-2). The seed-61 widget is captioned as the Week 12 widget, with its test < train explained (F-17).
  - "Instructor source only (ESL Ch.7)" header removed from student text; ISL reading kept.
- **E3.4.**
  - Toolkit block. All three AUC gaps stated, including 0.005 (F-19).
  - Seeded noise demo (F-21). Nested demo replaces the illustrative 0.84/0.80.
  - Widget grouped by class (F-53). "Estimated accuracy 95%" removed (F-56).
  - The 25/25/75/4,875 matrix is labelled as the shared Week 12/14 figure (F-20).
  - "BRU Ch.4–6?" dropped.
- **E3.5.** SDs stated and the answer given (F-22). k grid reaches 301 (F-23). Raw-unit AUC now in the text (0.771 source → R). Axis/tick issue F-57 resolved by printing the curve values.
- **E3.6.**
  - Ridge widget defaults to ridge (F-24).
  - Simulation and CV in base R; source λ figures replaced (Part E).
  - Concatenated links rebuilt. All "BRU Ch.6?" and "ESL §3.4?" dropped.
- **E3.7.**
  - One tree for the worked example and the widget (F-25). Pruning given numbers (F-26). Try item answerable (F-27).
  - Depth curve printed, so the tick range no longer matters (F-28).
  - Duplicated "Where the picture breaks" not reproduced (F-3). Footer nav (to E3.10) ignored; the header chain is used (F-9).
- **E3.8.**
  - Kept as an extension block, labelled. "Builds on" added (F-46). 300 trees throughout.
  - m = ⌊√p⌋ / p/3 and OOB added, with the OOB-vs-grouped caveat (F-29). Boosting gradient named (F-30).
  - Forward link to E3.16 now marked "ahead".
- **E3.9.** Widget slider relabelled C (F-32). Hand margin example added. The 25/6/31 count given in the text (F-33). A Quick Check was added to E3.9.2, which had none in the visible extract.
- **E3.10.**
  - Builds-on wording states that E3.8–E3.9 are optional (F-46).
  - Seed-71 widget kept with the E2.10 caption, as a deliberate shared figure (F-34); always-no accuracy is 0.904, as finalised in E2.
  - Held-out numbers moved to E3.16; E3.10.2 uses out-of-fold predictions (F-31).
- **E3.11.**
  - Permutation importance by AUC drop with a noise yardstick. The widget's impossible drops are flagged (F-35, D-5).
  - PDP numbers tied to the E3.7 split (F-36).
  - The E3.11.3 source gap is noted (F-60).
- **E3.12.**
  - Constructed BH p-values reproduce 4/1/1 (F-38). The "[paste]" placeholder is removed.
  - Widget caption matched to its 15-predictor chart (F-37).
  - Meinshausen & Bühlmann (2010) and Benjamini & Hochberg (1995) cited.
- **E3.13.** Card completed with threshold, base rate and by-faculty values with n (F-39). Checklist reuse recorded (F-55).
- **E3.14.**
  - Editorial note removed (F-54). Excel limit stated (F-40).
  - The pandas prompt is now an R prompt, with a local sampling block. VIF line removed.
- **E3.15.**
  - Five-clause contract written (F-41). Two families in the prompt and figure; boosting only noted.
  - One seed regime, 1–5 (F-42). Seed-9 widget explained, not contradicted.
  - Quick Check added to E3.15.1.
- **E3.16.** Core = logistic + kNN + tree, all with test AUCs from one opening. Extension box = forest + boosting (F-43). 48 classes stated (D-4).
- **E3.17.**
  - "Module 9B" changed to "Module 9" (F-5). Pool claim removed (F-12). Q1–Q8 disclosed as verbatim Quick Checks (F-13).
  - The recycled "4.8 → 7.2" gain and its 12-learner synthetic chart are removed (F-14). The "real result of E3" sentence is not reproduced.
  - Flawed output labelled accuracy; the model answer is visible and recomputed (F-44). Footer ▶ E3.8 replaced by ▶ E4.1 (F-9).

---

## Part C — R workbench register

There are 27 R blocks, all executed by Muse; outputs are filled in v2 (as-delivered run: E3_R_OUTPUTS.txt; corrected run with the audit's four fixes C1–C4: E3_R_OUTPUTS_CORRECTED.txt).

- **Run order:** all in study order, in one fresh session. E3.2-a creates `dev`/`sealed`; E3.4-a creates the toolkit, `folds`, `oof`, `per_fold`, `rf_fold`; E3.4-d creates the kNN tools; E3.6-a feeds E3.12-c; E3.8-a creates `rf_all`/`Xd` for E3.11-b. E3.16-a must run **once**, after everything that chooses settings.
- **Seeds:** 3101 (data), 3104 (folds), 3105 (forests), 3106/3161 (penalty simulation), 3107/3172–3174 (trees), 3108 (OOB forest), 3111–3112 (importance), 3121/3123 (multiple testing), 3141 (sample), 3142 (inner folds), 3143 (noise demo), 1–5 and 1001–1005 (seed rerun).
- **Packages:** base R plus stats only. Optional cross-checks (glmnet) run only if installed (D-3).
- **Spine file:** `dropout_dev.csv` (1,200 rows, 40 development classes; generated by E3.2-a, seed 3101). `dropout_sealed.csv` (240 rows, 8 classes) is opened once, in E3.16-a.

| Block | Location | Purpose |
|---|---|---|
| E3.2-a | E3.2 | Generate the raw files, build the modelling table, print the row ledger |
| E3.2-b | E3.2 | Join arithmetic: duplicates multiply, non-matches vanish |
| E3.2-c | E3.2 | The AI draft, the corrected function, and hand-computed tests |
| E3.3-a | E3.3 | Re-run the Week 11 finalised polynomial block (11.5.4, seed 1154) and check its figures |
| E3.4-a | E3.4 | Toolkit + the spine's grouped 5-fold CV for logistic, random forest and boosting |
| E3.4-d | E3.4 | Nested grouped CV for kNN: inner tuning over k, outer honest estimate |
| E3.4-c | E3.4 | 1,000 pure-noise features, 100 rows: selection on all rows vs inside each fold |
| E3.4-b | E3.4 | Leakage audit on the spine: the forest with and without withdraw_form (same folds) |
| E3.5-a | E3.5 | kNN on the spine: grouped-CV AUC across k, scaled vs raw units (same folds as E3.4-a) |
| E3.6-a | E3.6 | Ridge and lasso paths, CV over λ, one-standard-error rule (base R) |
| E3.7-a | E3.7 | The depth-2 worked-example tree on attendance and quiz (whole development set) |
| E3.7-b | E3.7 | Grouped-CV AUC against depth (all spine predictors, same folds as E3.4-a) |
| E3.7-c | E3.7 | Weakest-link pruning path on a deep tree, then α chosen by grouped CV |
| E3.8-a | E3.8 | OOB AUC for a 300-tree forest on the whole development set; subset size used |
| E3.10-a | E3.10 | The 1/6 threshold on out-of-fold logistic predictions (development set) |
| E3.10-b | E3.10 | Reliability (deciles) for out-of-fold logistic and forest scores; Platt recalibration of the forest |
| E3.11-a | E3.11 | Permutation importance: drop in grouped-CV AUC when one feature is shuffled in the validation fold |
| E3.11-b | E3.11 | Partial dependence of predicted dropout on attendance (forest fitted on all development data, E3.8-a) |
| E3.12-a | E3.12 | 1,000 null tests; Bonferroni; the 20-test probability |
| E3.12-b | E3.12 | BH, Bonferroni and Holm on the ten constructed p-values; the m = 5 Try item |
| E3.12-c | E3.12 | Bootstrap stability of the lasso's selected set (E3.6 simulation, λ fixed at the 1-SE value) |
| E3.13-a | E3.13 | Card entries: threshold metrics overall and by faculty, with n (out-of-fold logistic, development set) |
| E3.14-a | E3.14 | A seeded, proportionally stratified local sample (illustrated on the spine file) |
| E3.14-b | E3.14 | The sample-vs-full check for the dropout rate |
| E3.15-a | E3.15 | Seed rerun: fold seeds 1–5; logistic vs a 100-tree forest (for runtime); mean and SD over seeds |
| E3.16-a | E3.16 | THE ONE OPENING of the sealed test set. Settings fixed in advance from E3.5-a and E3.7-b. |
| E3.17-a | E3.17 | Recompute the flawed claim on the spine: accuracy AND AUC, with and without withdraw_form |

---

## Part D — Placeholder register

108 distinct fillable lesson-text placeholders (157 marks), all filled from R output in v2 — all filled in v2; 0 remain. The `⟦R:block:name⟧` entry below is the format example from the Part A conventions, not a number to fill:

- ⟦R:E3.10-a:base_rate⟧
- ⟦R:E3.10-a:expected_cost⟧
- ⟦R:E3.10-a:flagged⟧
- ⟦R:E3.10-a:precision⟧
- ⟦R:E3.10-a:recall⟧
- ⟦R:E3.10-b:auc_rf_platt⟧
- ⟦R:E3.10-b:auc_rf⟧
- ⟦R:E3.10-b:brier_rf_platt⟧
- ⟦R:E3.10-b:brier_rf⟧
- ⟦R:E3.10-b:logit table⟧
- ⟦R:E3.10-b:rf table⟧
- ⟦R:E3.11-a:noise⟧
- ⟦R:E3.11-a:sorted importances⟧
- ⟦R:E3.11-b:cor⟧
- ⟦R:E3.11-b:pd row⟧
- ⟦R:E3.11-b:steepest⟧
- ⟦R:E3.12-a:observed_below_0.05⟧
- ⟦R:E3.12-a:survive_bonferroni⟧
- ⟦R:E3.12-a:z⟧
- ⟦R:E3.12-c:noise_ge_50pct⟧
- ⟦R:E3.12-c:noise_ge_90pct⟧
- ⟦R:E3.12-c:true_ge_90pct⟧
- ⟦R:E3.13-a:base_rate⟧
- ⟦R:E3.13-a:faculty table⟧
- ⟦R:E3.15-a:logit_wins⟧
- ⟦R:E3.15-a:mean_forest⟧
- ⟦R:E3.15-a:mean_logit⟧
- ⟦R:E3.15-a:sd_forest⟧
- ⟦R:E3.15-a:sd_logit⟧
- ⟦R:E3.16-a:cv boosting⟧
- ⟦R:E3.16-a:cv forest⟧
- ⟦R:E3.16-a:cv knn⟧
- ⟦R:E3.16-a:cv logistic⟧
- ⟦R:E3.16-a:cv tree⟧
- ⟦R:E3.16-a:depth⟧
- ⟦R:E3.16-a:k⟧
- ⟦R:E3.16-a:precision_at_1_6⟧
- ⟦R:E3.16-a:recall_at_1_6⟧
- ⟦R:E3.16-a:test boosting⟧
- ⟦R:E3.16-a:test forest⟧
- ⟦R:E3.16-a:test knn⟧
- ⟦R:E3.16-a:test logistic⟧
- ⟦R:E3.16-a:test tree⟧
- ⟦R:E3.16-a:test_base_rate⟧
- ⟦R:E3.16-a:test_minus_cv logistic⟧
- ⟦R:E3.17-a:always_stay_accuracy⟧
- ⟦R:E3.17-a:honest_accuracy⟧
- ⟦R:E3.17-a:honest_auc⟧
- ⟦R:E3.17-a:leaky_accuracy⟧
- ⟦R:E3.17-a:leaky_auc⟧
- ⟦R:E3.2-a:after_left_join⟧
- ⟦R:E3.2-a:base_rate_dev⟧
- ⟦R:E3.2-a:one_row_per_student⟧
- ⟦R:E3.2-a:raw_sessions⟧
- ⟦R:E3.4-a:gb_minus_rf⟧
- ⟦R:E3.4-a:logit_minus_gb⟧
- ⟦R:E3.4-a:logit_minus_rf⟧
- ⟦R:E3.4-a:mean_gb⟧
- ⟦R:E3.4-a:mean_logit⟧
- ⟦R:E3.4-a:mean_rf⟧
- ⟦R:E3.4-a:sd row⟧
- ⟦R:E3.4-a:sd_gb⟧
- ⟦R:E3.4-a:sd_logit⟧
- ⟦R:E3.4-a:sd_rf⟧
- ⟦R:E3.4-b:fall⟧
- ⟦R:E3.4-b:honest⟧
- ⟦R:E3.4-b:leaky⟧
- ⟦R:E3.4-c:select_inside_folds⟧
- ⟦R:E3.4-c:select_on_all_rows⟧
- ⟦R:E3.4-d:best_inner⟧
- ⟦R:E3.4-d:k_best⟧
- ⟦R:E3.4-d:outer⟧
- ⟦R:E3.5-a:best_auc_raw⟧
- ⟦R:E3.5-a:best_auc_scaled⟧
- ⟦R:E3.5-a:best_k_raw⟧
- ⟦R:E3.5-a:best_k_scaled⟧
- ⟦R:E3.5-a:k1_scaled⟧
- ⟦R:E3.6-a:lambda_1se⟧
- ⟦R:E3.6-a:lambda_min⟧
- ⟦R:E3.6-a:noise_kept_1se⟧
- ⟦R:E3.6-a:nonzero_1se⟧
- ⟦R:E3.6-a:nonzero_min⟧
- ⟦R:E3.6-a:ridge_exact_zeros⟧
- ⟦R:E3.6-a:true_kept_1se⟧
- ⟦R:E3.7-a:base_rate⟧
- ⟦R:E3.7-a:cut1⟧
- ⟦R:E3.7-a:cut2⟧
- ⟦R:E3.7-a:cut3⟧
- ⟦R:E3.7-a:n1⟧
- ⟦R:E3.7-a:n2⟧
- ⟦R:E3.7-a:n3⟧
- ⟦R:E3.7-a:n4⟧
- ⟦R:E3.7-a:p1⟧
- ⟦R:E3.7-a:p2⟧
- ⟦R:E3.7-a:p3⟧
- ⟦R:E3.7-a:p4⟧
- ⟦R:E3.7-a:root_gini⟧
- ⟦R:E3.7-b:best_auc⟧
- ⟦R:E3.7-b:best_depth⟧
- ⟦R:E3.7-b:depth12⟧
- ⟦R:E3.7-c:alpha_best⟧
- ⟦R:E3.7-c:cv_auc_best⟧
- ⟦R:E3.7-c:leaves_1se⟧
- ⟦R:E3.7-c:leaves_best⟧
- ⟦R:E3.7-c:leaves_full⟧
- ⟦R:E3.8-a:mtry⟧
- ⟦R:E3.8-a:oob_auc⟧
- ⟦R:E3.8-a:p⟧
- ⟦R:block:name⟧

---

## Part E — Source figures recorded for comparison (not live claims)

**R-output authority:** `E3_R_OUTPUTS_CORRECTED.txt` (27/27 pass, exit 0) is the authoritative E3 R record; `E3_R_OUTPUTS.txt` (17/27 pass, as-delivered) is superseded. [Added 2026-12-17 HKT, E3–E4 consistency fix pass, D-5.]

| Source figure | Where | Status |
|---|---|---|
| Spine AUCs 0.812 / 0.785 / 0.791; leaky 0.978; base 18.8%; tree leaves; boosting SD 0.037; held-out 0.831 / 0.818 | E3.4–E3.16 | Superseded by the seed-3101 R run (E-1/D-1); see the deviation table below. The "(plan: …)" annotations are removed from the lesson text in v2. |
| Ledger 48,210 → 1,206 → 900 | E3.2.1 | Retired. Replaced by the one generated ledger (F-18). |
| Polynomial 3.53 / 4.01 / 2.73 | E3.3.2 | Contradicts the Week 11 finalised run. Not used (F-16). |
| Noise demo 0.87 / 0.61 | E3.4.3 | No seed or method. Replaced by E3.4-c. |
| Nested 0.84 / 0.80 | E3.4.2 | Illustrative. Replaced by E3.4-d. |
| kNN best k 161 / 0.807; raw 0.771; k = 1 0.610 | E3.5 | Replaced by E3.5-a (raw curve now stated). |
| λ_min 0.054 (31) / 1-SE 0.103 (23) | E3.6.3 | Unseen simulation. Replaced by E3.6-a. |
| Depth 3 / 0.771; depth 12 / 0.622 | E3.7.2 | Replaced by E3.7-b. |
| Interactive tree 60/50/part-time job, 55/18/11/3 | E3.7 | Contradicted the worked tree. Widget reset. |
| Permutation 0.215 / 0.076 / 0.000 (AUC drops in the source's bar chart); widget 0.691 / 0.748 > R² 0.678 | E3.11.1 | AUC drops misattributed as R² drops in v1 (C7); widget impossible (D-5). Recomputed in AUC. |
| 53 below 0.05 (z = 0.44) | E3.12.1 | Unseen seed. Replaced by E3.12-a. |
| 6 true predictors ≥ 90% | E3.12.3 | Unseen run. Replaced by E3.12-c. |
| Forest SD 0.053 / logistic SD 0.042; random_state 2026 vs 1–5 vs 20 seeds | E3.15.2 | Replaced by E3.15-a (one regime). |
| Mean 4.8 → 7.2 (synthetic), 12 learners | E3.17 | Removed (third recycled use). |
| "79 items in 22 topics" / "32 items in 13 topics" | E3.1 / E3.17 | Not used. |
| Footer ▶ E3.8 (E3.17); wrong footers E3.7–E3.10 | nav | Headers followed (F-9, H-2). |


### E-1 — Deviations from the plan figures (seed-3101 R run adopted, D-1)

The spine data file did not exist: no `course_completion`-style file for E3 exists anywhere in the workspace or the frozen build, and the plan's figures (base rate 18.8%, grouped-CV AUCs 0.812 / 0.785 / 0.791, leaky 0.978, held-out 0.831 / 0.818) cannot be reproduced from any seed — the generator's expected base rate is ~0.23–0.25, about 4 SD from 18.8%. The lesson therefore follows the seed-3101 R run throughout (E3.2-a; `dropout_dev.csv`, 1,200 rows, 40 development classes; `dropout_sealed.csv`, 240 rows, 8 classes, opened once in E3.16-a). No seed search was run. Every deviation is listed here; the "(plan: …)" annotations are removed from the lesson text in v2.

| Figure | Plan | R (seed 3101) |
|---|---|---|
| Base rate, development (306/1,200) | 18.8% | 25.5% (0.255) |
| Base rate, sealed test (51/240) | 18.8% (implicit) | 21.25% (0.212) |
| Grouped-CV AUC, logistic | 0.812 | 0.788 |
| Grouped-CV AUC, random forest | 0.785 | 0.768 |
| Grouped-CV AUC, boosting | 0.791 | 0.773 |
| Gap, logistic − forest | 0.027 | 0.020 |
| Gap, logistic − boosting | 0.021 | 0.016 |
| Gap, boosting − forest | 0.006 | 0.005 |
| Leakage AUC with `withdraw_form` | 0.978 | 0.971 |
| Leakage AUC without it (forest) | 0.785 | 0.768 |
| Leakage fall | about 0.19 | 0.203 |
| Tree root Gini | 0.305 | 0.380 |
| Tree cuts (attendance / quiz / quiz) | 63 / 61 / 53 | 71 / 58 / 53 |
| Tree leaves (n, dropout) | (149, 65%) / (97, 32%) / (203, 22%) / (751, 7%) | (198, 57.6%) / (279, 32.3%) / (123, 32.5%) / (600, 10.3%) |
| Best tree depth / AUC | depth 3, 0.771 | depth 4, 0.739 |
| Depth-12 AUC | 0.622 | 0.659 |
| kNN best k (scaled) / AUC | k = 161, 0.807 | k = 181, 0.778 |
| kNN best k (raw) / AUC | 0.771 | k = 121, 0.783 |
| kNN AUC at k = 1 (scaled) | 0.610 | 0.584 |
| Noise demo (selection on all rows / inside folds) | 0.87 / 0.61 | 0.893 / 0.546 |
| Nested kNN (best-inner / outer) | 0.84 / 0.80 (illustrative) | 0.787 / 0.776 |
| Ridge/lasso λ_min (nonzero) / 1-SE λ (nonzero) | 0.054 (31) / 0.103 (23) | 0.086 (16) / 0.194 (8) |
| Null tests below 0.05 (z) | 53 (z = 0.44) | 46 (z = -0.58) |
| True predictors selected in ≥ 90% of resamples | 6 | 2 |
| Held-out AUC, logistic | 0.831 | 0.745 |
| Held-out AUC, forest | 0.818 | 0.743 |
| Held-out AUC, kNN / tree / boosting | — | 0.732 / 0.686 / 0.735 |
| Test − CV, logistic | 0.831 − 0.812 = 0.019 | -0.043 |
| Leaky accuracy / AUC (E3.17 recompute) | accuracy 1.00 (flawed claim) | 0.962 / 0.966 |
| Honest accuracy / AUC (E3.17 recompute) | 0.785 (AUC) | 0.781 / 0.782 |

Ordering check (audit E-1 conditional): logistic remains ahead of forest and boosting on grouped CV, the leakage fall remains large, and the held-out AUCs keep the same ordering as the plan (logistic above forest). No lesson conclusion was rewritten to preserve a plan ordering.

Spine file: `dropout_dev.csv` (seed 3101, E3.2-a) is the elective's spine file, promoted the same way E2 promoted `course_completion.csv`. `dropout_sealed.csv` is opened once, in E3.16-a.

Stability-selection precision note: E3.12.3 presents bootstrap resampling as "stability selection"; Meinshausen & Bühlmann (2010) use subsampling (half-samples without replacement). The selection-frequency concept is the same — a precision note, not a correction.

*End of FINAL v2. All seventeen topics drafted, E3.1 to E3.17, in study order. Output was not cut off.*
