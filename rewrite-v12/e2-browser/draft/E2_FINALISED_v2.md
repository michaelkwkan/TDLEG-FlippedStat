# FlippedStat v12.x — Elective E2 FINAL v2: Categorical Outcomes, Risk and Logistic Regression

**Prepared for:** Muse (Architect, task organiser and auditor). **Drafted by:** Copilot (Brain and content writer). **Date:** 16 December 2026 (HKT).
**Status:** FINAL v2. Not for publication. The live site (v11.33) stays frozen and untouched. Kan is Director; publishing and release decisions are his alone.

**Governing documents read for this draft:** E2_CHAPTER_PLAN.txt (read in full, 723 lines) and E2_FROZEN_SOURCE_EXTRACT.txt (read in full, 4,838 lines), both opened from the SharePoint folder *FlippedStat W7 Copilot*. Source is raw material only: no source sentence is carried over.

Study order = numbering order: E1.16 → E2.1 → E2.2 → … → E2.15 → E3.1.

---

## Part 0 — Pre-drafting checks

### 0.A Files

The attachments did not reach the container (upload folder empty on both attempts). I reached the files through SharePoint instead. SharePoint gives me text views, not byte streams, so **I cannot compute byte sizes or SHA-256 for any of the eight files.** I am recording what I could access, not issuing a PASS.

| # | File | Your size / SHA-256 | Accessed | Size / hash verified |
|---|---|---|---|---|
| 1 | E1_DRAFT_AUDIT.md | 25,710 · 55c9b3ae… | Not opened | No |
| 2 | E1_R_OUTPUTS.txt | 27,533 · 696ef684… | Not opened | No |
| 3 | E1_FINALISED_v2.md | 196,443 · 9d5dbcc2… | Found in SharePoint, snippet only | No |
| 4 | MANIFEST-2CHUNK.txt | 1,379 · bf10ff8c… | Not opened | No |
| 5 | FlippedStat_v11.33 part 1 of 2 | 11,941,794 · a904fc73… | Not opened | No |
| 6 | FlippedStat_v11.33 part 2 of 2 | 11,941,794 · dc506fff… | Not opened | No |
| 7 | E2_CHAPTER_PLAN.txt | 45,259 · 50e21ee5… | Opened, read in full | No |
| 8 | E2_FROZEN_SOURCE_EXTRACT.txt | 275,211 · b1d9b407… | Opened, read in full | No (the plan records the same hash, b1d9b407…, for the extract) |

What this means for the draft:
- It is written from the plan and the extract, which is the fallback the extract was built for. Plan Flag H-1 applies: only step 1 of each multi-step worked example is visible in the extract.
- The course-completion data file behind the spine model was not in the build; it was regenerated with documented seed 2483 in v2 (see 0.D, D-1).

### 0.B The plan, confirmed back in my own words

- **Arc.** When the outcome is a category rather than a number, how do you describe it, compare it, model it, and stop an odds ratio passing itself off as a risk?
  - **Vocabulary (E2.2–E2.6):** outcome types and how a table was sampled; risks, odds and their differences and ratios, plus NNT; what each design can estimate; exact and paired tests; stratification and Mantel–Haenszel pooling.
  - **Model (E2.7–E2.12):** the logit link and odds ratios with intervals; predicted probabilities and why an effect depends on its baseline; deviance, residuals, separation and sparse cells; thresholds, confusion matrices, ROC/AUC, calibration and costs; counts, rates, offsets and overdispersion; ordinal and multinomial outcomes.
  - **Discipline (E2.13–E2.15):** a Copilot lab, an audit lab on odds are not risks, and the post-check and memo.
- **Thread.** "The check is the work: name the error, log the run, show the rows", now applied to scales. Every claim says which scale it is on (risk, odds, log-odds, rate), what baseline it assumes, and who recomputed it.
- **Study order.** E2.1 → E2.15 in numbering order, with no footer jumps. E2.1 ◀ E1.16; E2.15 ▶ E3.1.
- **Spine model** (E2.7–E2.10, E2.13): course completion.
  - Data: n = 400, with 159 completions and 241 non-completions.
  - Coefficients: intercept −3.18; sessions b = 0.250 (SE 0.025, OR 1.28, 95% CI 1.22–1.35); group B b = 0.094 (SE 0.250, OR 1.10, 95% CI 0.67–1.79).
  - Fit: deviance 537.6 → 392.6, so LR χ² = 145.0 on 2 df; McFadden 0.27.
  - Confusion matrix at t = 0.5, in-sample: TP 108, FP 46, FN 51, TN 195.
  - One fixed conversion, identical everywhere it appears: OR = 2 at a 30% baseline gives odds 0.429 → 0.857, a risk of 46.2%, RR 1.54, RD 16.2 points and NNT ≈ 6.2.
  - Résumé model (experiment framing from W12 12.6.3; fitted figures from the published model via the frozen source, built on rather than re-taught): 4,870 résumés, race coefficient 0.4429, OR 1.56 (1.26–1.92), p̂ 0.0835 vs 0.0553.
- **Handovers.**
  - E1.16 → E2.1 builds on the post-check pattern without re-teaching it.
  - E1.13 → E2.4 treats design as the protocol discipline at the planning stage.
  - E1.15 → E2.14: the audit question moves from the unit of analysis to the measure.
  - No quiz items are invented. Neither draw-pool claim is used. E2.15's items are not presented as new.
  - The recycled 4.8 clinic memo is replaced and flagged.
  - Salem: the accused were hanged.
- **Excluded-textbook position.** Decision C applies in full. The two E2.5 LSR credit lines (§10.6 Fisher, §10.7 McNemar) are dropped, the E2.5 R is rewritten from scratch, and the excluded textbook's name appears nowhere in this file, lesson text or records.

### 0.C Decisions taken in this draft (one version each)

| Source problem | Resolution in the draft |
|---|---|
| F-8 stale E2.1 draw ("68 items in 20 topics") | Pool claim not used. E2.1 shows the displayed ten items as a **fixed sourced 10-item check** (Draw 1, seed 214, verbatim), the E1.1/E1.16 precedent. Its framing is corrected: it checks readiness from the core, not risk and odds (see F-N1). |
| F-9/F-10 E2.15 draw ("38 items in 13 topics", seed 267) | Pool claim not used. The ten items are shown as a fixed check and described honestly: **Q1–Q8 are all verbatim E2 Quick Checks** (not just Q1–Q3, see F-N3) and Q9/Q10 are the fixed refusal items. It is called a recall check, not "new items". |
| F-12 E2.3.4 switches tables | E2.3.4 opens with the tutorial-system OR 0.55 (protective), then **explicitly bridges** to the 30/70 vs 15/85 table (harmful, OR 2.43), saying why a second table is needed (a common outcome, and the table E2.5.1 tests). |
| F-13 stratum-2 counts absent | A complete two-stratum table is supplied. Stratum 1 is the source's 10/40 vs 5/45 (OR 2.67). Stratum 2 is constructed as 30/50 vs 10/50, so its OR is 6.00 by hand. Crude and MH ORs come from R (E2.6-b). The source's 3.50 / 4.16 are recorded as non-reproducible (Part E). |
| F-14 hospital outcome unlabelled; admissions rates chart-only | The hospital table is labelled: the outcome is **post-operative complications** (bad), so a higher % is worse. The admissions example gets **constructed illustrative counts** that reproduce the source's 52% / 36% headline (E2.6-c). |
| F-15 model tables incomplete | Every model table is produced by R (E2.7-a). The intercept SE becomes a placeholder. The 8-predictor résumé table is dropped from the core: no numbers exist, and the dataset is not in base R. The résumé conversion uses the four published figures only. |
| F-16 b₀ = −3, b₁ = 0.3 widget | Widget defaults are reset to the fitted model (−3.18, 0.250) and labelled "the fitted course model". A learner who moves the sliders sees a "your model, not the fitted one" caption. |
| F-17 E2.8.2 QC "0.5" | Option rewritten to "about 41%, in the middle of the range". The text states the exact 1/(1 + √2) = 41.4%, a gain of 17.2 points. |
| F-18 QC β = 0.244 | Replaced by the fitted 0.250: five extra sessions give OR = e^1.252 ≈ 3.50. |
| F-19 E2.10 widget is a third dataset | Kept, labelled as a **randomised draw (seed 71), generating base rate 10%, drawn base rate 9.6%**, and separated from the course model's numbers. Its AUC 0.941 is labelled as a draw value. The course-model AUC comes from R (E2.10-a); the source's 0.836 is recorded for comparison. |
| F-20 RR 1.50 vs 1.73 | 1.50 is the hand example e^0.405, now a labelled Try item only. The worked example uses one synthetic dataset generated in R (seed 2111), and every number in it is a placeholder. |
| F-21 "Binomial(30, 0.1)" label | The widget is relabelled Poisson(λ) with an optional Binomial(n, λ/n) overlay, named as such. |
| F-22 E2.12 has zero numbers | Constructed illustrative count tables are added for both subtopics, fitted in base R (E2.12-a/b). All figures are placeholders. |
| F-23 E2.13 promises LRT and profile probabilities; "[Paste prompt contract.]" | A prompt contract is written in full. E2.13-a delivers the LRT, profile probabilities with CIs and a 10-fold cross-validated AUC (seed 2131). Widget statements are corrected to 1.28 / 28% for sessions and 1.10 for group B. |
| F-24 McNemar +10 points omitted | Stated: 55% → 65%, +10 points, with a Wald CI from R (E2.5-d). |
| F-25 df cost unstated | Stated: 2 df. |
| F-26 AFL panel | Removed (wrong topic). Replaced by the McNemar recompute. |
| F-27 call/output mismatch | One object name throughout (`salem`). Output from R. |
| F-28 E2.14 pass mark | Stated in E2.14 itself: ≥ 7/10 with line 5 refusing. |
| F-29 recycled clinic memo and "4.8 → 7.2" | Both removed. The E2.14 memo is written fresh from the E2.14 case. The E2.15.2 memo uses the E2.15 audit companion (30/100 vs 20/100). No gain figure: the pre- and post-checks cover different content, so no like-for-like gain exists (see E2.15.1). |
| F-30 garbled HK$ sentence | Reconstructed: a 40% discount on a HK$25 item saves HK$10, while a 1% discount on a HK$1,000 item saves the same HK$10. |
| F-31 Salem | Hanged. The table is labelled invented. |
| F-32/F-38/F-4/F-40 links | Every "where this goes next" list is rebuilt with separators. Backward links are marked "back to"; forward links are marked "ahead". E2.7.1 → 12.3.2 is written as "back to 12.3.2" (Week 12 precedes E2 in study order, so it is not a forward jump). |
| F-33 200 vs 200 sleepers / 100 vs 300 dropouts | One scenario per purpose. The intro keeps the phone-and-sleep trio, and the sorting widget's dropout row is reworded as a separate case. |
| F-34 VIF boilerplate | Not reproduced. Each Ask-AI checklist ends with a topic-specific hand check. |
| F-35 promised Ask-AI drafting | Session plans are not reproduced. Ask-AI boxes appear only where they add a check: E2.3.4, E2.6.2, E2.7.4, E2.8.2, E2.11.2, E2.13.1. |
| F-36 instructor notes | Removed from the student reading lists. |
| F-41 "?" readings | All nine dropped. |
| F-42 E2.3 "no extra reading needed" | Dropped. Readings are listed once per subtopic. |
| F-5/F-6 "Module 9A" / Pre-Check | "Module 9" everywhere. Titles are "Pre-Check" and "Post-Check" in Title Case per the house rule (5.1). Confirm if you prefer the rendered "Pre-check". |
| F-7/F-48 LO codes | One mapping: LO1 measures and designs (E2.1–E2.4, E2.14); LO2 tests for tables (E2.5–E2.6); LO3 logistic modelling (E2.7–E2.9, E2.13); LO4 classification (E2.10); LO5 counts and ordered/unordered outcomes (E2.11–E2.12); E2.15 covers LO1–LO5. |
| F-44 Think Stats panels | One optional Python cross-check Extension box in each of E2.7.1 and E2.11.1. No book content or datasets. |

### 0.D Flags for Muse (new, or needing your decision)

- **D-1 Course-completion data file (blocking for 8 R blocks) — resolved in v2 (E-1).** E2.7-a, E2.8-a, E2.9-a, E2.9-c, E2.10-a/b/c and E2.13-a refit the spine model. No such file existed anywhere in the build or workspace, so the file was regenerated with documented seed 2483 (generator `runs/gen_seed2483.R`: sessions ~ Uniform{0,…,20}, group A/B, complete ~ Bernoulli(logit(−3.11 + 0.251 × sessions + 0.108 × group B)), conditioned on 159 completions). The promoted data file is `course_completion.csv` (n = 400, 159 completions; SHA-256 `719f84d9…`; the generated file is kept at `runs/course_completion_seed2483.csv`). The code reads `course_completion.csv` (columns `complete` 0/1, `sessions`, `group` A/B) and **stops** unless n = 400 and the completion count is 159. The lesson follows the regenerated R numbers; every deviation from the published figures is recorded in Part E.
- **D-2 AGPP direction (new source error, F-N2).** The source's matrix `c(65, 5, 25, 5)` (column-major) gives "yes" 10 before and 30 after, so intention **rose**. The source prose says people were *less* likely to vote AGPP afterwards. The draft follows the table and states the rise. χ² is unaffected (b and c swap).
- **D-3 Base-R only.** Your R is a local r-base-core extraction, so recommended packages (MASS, nnet) may be missing. E2.11 and E2.12 are written in base R: optim for proportional odds, and closed-form relative risk ratios for the saturated multinomial. MASS/nnet cross-checks run only `if (requireNamespace(...))`.
- **D-4 Prompt contract (E2.13) — resolved in v2 (E-4/C3).** The contract is reframed on the house five-clause contract from 1.9.1 (data check / show code / separate sections / limits / handover checks), with the E2-specific rules as topic additions. This is the first full writing of the contract since 1.9.1 (E1.14 carries the same literal placeholder).
- **D-5 Pre-Check items.** The ten E2.1 items test core readiness (regression, confounding, refusal), which matches the title "readiness from the core" but not the source's concept text ("ten items on risk, odds…"). The draft keeps the items and corrects the framing.
- **D-6 Résumé model.** The 4,870-résumé dataset is not in base R. E2.7-b recomputes only from the four published figures (b, SE, two p̂ values). If you want the full refit, the openintro `resume` data would be needed. Kan's call, since it is a third-party dataset.

### 0.E Python cross-checks (R governs; these are not lesson numbers)

| Item | Python | Status |
|---|---|---|
| Stratum ORs 10/40 vs 5/45; 30/50 vs 10/50 | 2.667; 6.000 | Matches the hand arithmetic |
| Crude OR (collapsed 40/90 vs 15/95) | 4.267 | For R E2.6-b (source 3.50 does not reproduce from these counts) |
| MH OR | 4.44 | For R E2.6-b (source 4.16 does not reproduce from these counts) |
| AGPP marginals | yes 10 → 30 | D-2 |
| McNemar AGPP | corrected 12.03; −0.5 variant 12.68; uncorrected 13.33 | Matches the plan |
| McNemar 100: exact p; Wald CI for +10 pts | 0.0414; (0.0146, 0.1854) | For R E2.5-d |
| Salem Fisher | p = 0.03571, OR 0 | Matches the plan |
| e^(5 × 0.2505) | 3.498 | QC E2.7.3 |
| Max gain for OR = 2 | p₀ = 0.4142, gain 0.1716 | Matches the plan (41.4%, 17.2 pts) |

---
## Part A — Lesson text

Conventions used below:
- ⟦R:block:name⟧ marks a number that Muse's R run fills.
- ⟦ST:…⟧ marks a study-time header filled by the recompute in Part B.
- Answers sit in collapsible answer blocks.
- Extension boxes are blockquotes headed **Extension**. Both are outside the core path.

---

# E2.1 Pre-Check: Readiness from the Core

Module 9 (optional extra): Advanced Modelling — Categorical, Predictive and Multivariate · Topic 1 of 56 · E2.LO1 · ◀ E1.16 Post-Check and Memo · E2.2 Categorical Outcomes ▶

Study time: 60 min

**Companion slides for Topic E2.1 (Pre-Check: Readiness from the Core):** [slides (PDF)](slides/topics/E2/E2_1/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_1/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

## E2.1.1 Ten Items · Fundamental · 50 min

You finished the design elective by checking what had stuck. This elective opens the same way, with one difference. The question it serves is about outcomes that are categories: completed or not, admitted or not, MTR or bus. With categories, a single phrase does a great deal of damage: "twice as likely".

The ten items below check readiness from the core rather than knowledge of this elective. They cover the ideas E2 leans on: holding a variable fixed, confounding, influential points, prediction intervals, and refusing a claim the evidence does not carry. Answer without notes or AI. The record should show your own judgement, not a tool's fluency, and the post-check in E2.15 is read against it.

### Worked example — a preview of the elective's central conversion

Course completion in group A is 30%. A report says group B has an odds ratio of 2. Before reading on, write down your guess for group B's completion rate.

1. Turn the baseline risk into odds: 0.30 / 0.70 = 0.429.
2. Apply the odds ratio: 0.429 × 2 = 0.857.
3. Turn the odds back into a risk: 0.857 / 1.857 = 0.462, so 46.2%.
4. Compare on the risk scale: the risk ratio is 46.2 / 30 = 1.54, the risk difference is 16.2 percentage points, and the NNT is 1 / 0.162 ≈ 6.2.

If you guessed 60%, you doubled the risk. An odds ratio of 2 does not do that at this baseline. That instinct is what the elective is built to repair, and E2.3, E2.8.2 and E2.14.1 return to exactly these numbers.

**Try 1.** Risk 10% in one group and 20% in another. Give the risk ratio and the risk difference.
<details><summary>Answer</summary>RR = 0.20 / 0.10 = 2.0; RD = +10 percentage points. A ratio and a difference, both needed.</details>

### The check (fixed sourced items, Draw 1 · seed 214)

This is a fixed ten-item check taken from the course's existing items. It is the same for everyone and is not a sample from a larger pool. Items 9 and 10 ask you to refuse a claim rather than compute one.

**Q1.** How many verified sources are required for the capstone question? none · at least ten · only AI-suggested ones · two or three
**Q2.** Which design balances unmeasured confounders? multiple regression · larger n · random assignment · adding interactions
**Q3.** "Holding x₂ fixed" in observational data means… x₂ was held constant by the experimenter in a trial · comparing units with the same x₂ within the model · x₂ has been removed from the dataset · x₂ is shown to cause the outcome
**Q4.** An influential point typically has… low leverage but a very large residual · high leverage and a residual against the trend · only an unusually large y value · only an x value far from x̄ and on the trend
**Q5.** Which verb is acceptable for observational data? drives the outcome up · leads to a rise in · causes a change in · is associated with
**Q6.** A slope that flips sign between similar samples suggests… multicollinearity · a strong effect · a big n · random assignment
**Q7.** Age is a confounder here because it is related to… the score but not district · district but not the score · both district and score · neither district nor score
**Q8.** A prediction interval is wider than a CI for the mean because… it uses z instead of t · it includes individual scatter · n is smaller for predictions · it is two-sided and the CI is not
**Q9.** AI: "The survey of 300 gym members shows HK adults exercise 5 hours a week." Accept? Accept · Refuse: sample does not represent HK adults · Accept with a footnote · Refuse: n too small
**Q10.** AI: "Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning." Accept? Accept · Refuse: association from observational data; temperature confounds · Accept if p < 0.05 · Refuse: r must be 1

<details><summary>Answers</summary>Q1 two or three · Q2 random assignment · Q3 comparing units with the same x₂ within the model · Q4 high leverage and a residual against the trend · Q5 is associated with · Q6 multicollinearity · Q7 both district and score · Q8 it includes individual scatter · Q9 Refuse: sample does not represent HK adults · Q10 Refuse: association from observational data; temperature confounds.</details>

**One-minute summary.** This is a baseline, not a grade. Odds are not risks, and an odds ratio is not a risk ratio. When a claim sits on the wrong scale, refuse it. Next, the four kinds of outcome this elective handles.

**Where this goes next:** ahead to E2.3.6 When the Odds Ratio Approximates the Risk Ratio · ahead to E2.14.1 Converting an Odds Ratio to Risks at a Stated Baseline · ahead to E2.15.1 Post-Check.

**Reading:** course material only.

---

# E2.2 Categorical Outcomes

Topic 2 of 56 · E2.LO1 · Builds on E2.1 · ◀ E2.1 · E2.3 Risks and Odds ▶

Study time: 60 min

**Companion slides for Topic E2.2 (Categorical Outcomes):** [slides (PDF)](slides/topics/E2/E2_2/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_2/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

## E2.2.1 Binary, Nominal, Ordinal and Count Responses · Fundamental · 25 min

A CUHK student-records file holds four columns that look alike in a spreadsheet: *completed the course* (yes/no), *faculty*, *satisfaction* (1 to 5) and *absences*. They are four different kinds of outcome. Each has its own honest summary and its own model, and the first error in this elective is to treat them as one kind.

| Type | Example | Summarise with | Model with |
|---|---|---|---|
| Binary | completed / not | risk, odds | logistic regression (E2.7) |
| Nominal | faculty; commute mode | proportions per category | multinomial logit (E2.12.2) |
| Ordinal | satisfaction 1–5; grade band A–F | cumulative percentages | proportional odds (E2.12.1) |
| Count | absences; clinic visits | rates per unit exposure | Poisson or negative binomial (E2.11) |

Three rules follow.
- **Name the type before choosing anything.** The type picks the summary and the model family.
- **Never average category codes.** Coding Medicine 1, Engineering 2 and Arts 3 does not make "mean faculty = 1.9" meaningful. That is labels treated as quantities (H2).
- **Counts need denominators.** Six visits in six months and six visits in three years are not the same behaviour. Compare rates, not raw tallies.

### Worked example — classify four outcomes

1. *Completed, yes/no*: binary. Report the completion risk (and odds if a model needs them). Model with logistic regression.
2. *Faculty*: nominal. Report the share in each faculty. If faculty is the outcome, use multinomial logit with a named reference faculty.
3. *Satisfaction 1–5*: ordinal. Report the cumulative percentage at or below each level. Use proportional odds, not a mean of 1–5 codes.
4. *Absences in a term*: a count. Report absences per teaching week, which is fair when students are enrolled for different lengths of time. Use Poisson, checking for overdispersion.

**Picture it.** The outcome type is the shape of a hole and the model is the peg. An ordinary straight-line regression forced onto a yes/no outcome sort of fits, but it wobbles: it predicts "probabilities" below 0 and above 1.

**Where the picture breaks.** Some outcomes can legitimately be reshaped. "Any absence, yes/no" turns a count into a binary outcome. The reshaping throws information away, so make it a declared choice, never a convenience.

**Sorting interactive** (one choice per row): Dropped out (yes/no) · Preferred study place (library/home/café) · Pain none/mild/moderate/severe · Library visits this month · Grade band A–F.
<details><summary>Answers</summary>binary · nominal · ordinal · count · ordinal.</details>

**Try 1.** Why is linear regression awkward for a yes/no outcome?
<details><summary>Answer</summary>Its fitted line is unbounded, so it can predict values below 0 or above 1. Its errors cannot be normal with constant variance when y takes only two values. Logistic regression models log-odds instead, keeping every fitted probability inside (0, 1).</details>

**Quick check.** "Number of late submissions" is… binary · nominal · count · ordinal
<details><summary>Answer</summary>count.</details>

**One-minute summary.** Name the outcome type first. Four families cover this elective: binary, nominal, ordinal and count. Never average category codes. Next: even once the type is clear, how a table was sampled decides what it can estimate.

**Where this goes next:** ahead to E2.7.1 Logit Link · ahead to E2.11.1 Poisson Regression · ahead to E2.12 Ordinal and Multinomial Outcomes.

**Reading:** OIS 4e §1.2 (types of variables).

## E2.2.2 Sampling Schemes for Tables · Extension · 25 min

Two studies can produce the same four-cell table of exposure by outcome and still license different conclusions. The difference is not in the numbers. It is in **which totals the researcher fixed** before any outcome was observed.

| Design | What is fixed | What the table can estimate |
|---|---|---|
| Cross-sectional survey | the grand total only | prevalences; prevalence RD, RR and OR |
| Cohort | the exposure groups (rows) | risks in each group; RD, RR, OR |
| Case-control | the outcome groups (columns) | the odds ratio only |

In a case-control study the researcher chooses how many cases to recruit. Any "risk" read down a column is therefore a design choice, not a property of the population. The odds ratio survives: it gives the same value whichever margin was fixed. That is why case-control studies report odds ratios and nothing else. The habit to build is one you already have from E1: before reading any proportion in a table, ask how the rows or columns were chosen, just as you asked who was randomised before trusting a trial.

### Worked example — same table, different meaning

1. A cohort follows 500 students who live in a hall and 500 who commute, and counts who misses a deadline. The rows were fixed, so each row's risk is a real risk.
2. A case-control study recruits 200 students who missed a deadline and 200 who did not, then asks where each lives. The columns were fixed at 200 and 200. "50% of the sample missed a deadline" describes the design, not CUHK.
3. In both, the odds ratio for hall versus commuting is estimable. In the second, the risk difference is not.

**Picture it.** Fixed margins are the parts of a recipe the cook chose in advance. You cannot taste the finished dish and "discover" how much salt nature added.

**Where the picture breaks.** One flavour survives every recipe: the odds ratio is unchanged by which margin was fixed. That is precisely why it can travel between cohort and case-control studies.

**Sorting interactive:** Random survey of 1,000 adults · Recruit 300 vaccinated and 300 unvaccinated · Recruit 150 patients with the disease and 150 without (total fixed / rows fixed / columns fixed).
<details><summary>Answers</summary>total fixed · rows fixed (exposure) · columns fixed (outcome).</details>

**Try 1.** A case-control study has 200 cases and 200 controls. What is wrong with "the risk of disease was 50%"?
<details><summary>Answer</summary>The 50% was set by the researcher's recruitment, not by the population. Case-control designs cannot estimate risk; they support the odds ratio only.</details>

**Quick check.** Which design fixes the outcome totals? cohort · cross-sectional · experiment · case-control
<details><summary>Answer</summary>case-control.</details>

**One-minute summary.** Sampling fixes margins, and fixed margins limit what can be estimated. Case-control designs give odds ratios, never risks read off the table. Write the design beside every table.

**Where this goes next:** ahead to E2.4.1 Cohort, Case-Control and Cross-Sectional Designs.

**Reading:** none beyond this page (the source's NUS reference was a fixed-vs-random-variables page, not sampling schemes, so it is dropped).

---

# E2.3 Risks and Odds

Topic 3 of 56 · E2.LO1 · Builds on E2.2 · ◀ E2.2 · E2.4 Study Designs and What They Estimate ▶

Study time: 145 min

**Companion slides for Topic E2.3 (Risks and Odds):** [slides (PDF)](slides/topics/E2/E2_3/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_3/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

One running example carries this topic. In a first-year statistics course, the failure rate was 20% under the old tutorial system and 12% under the new one. Four measures describe that single comparison. Each answers a different question, and two of them are routinely confused.

All numbers in this topic come from one R block:

```r
# E2.3-a  Risks, odds and their comparisons (one run serves E2.3.1–E2.3.6)
p0 <- 0.20; p1 <- 0.12                     # tutorial system: old, new
c(RD = p1 - p0, RR = p1 / p0,
  odds_old = p0 / (1 - p0), odds_new = p1 / (1 - p1),
  OR = (p1 / (1 - p1)) / (p0 / (1 - p0)),
  NNT = 1 / abs(p1 - p0))

or_to_risk <- function(p0, OR) { o <- OR * p0 / (1 - p0); o / (1 + o) }
base <- c(0.05, 0.10, 0.30, 1 / (1 + sqrt(2)), 0.50, 0.70)
p_new <- or_to_risk(base, 2)
round(data.frame(baseline = base, odds0 = base / (1 - base), new_risk = p_new,
                 RR = p_new / base, RD_pts = 100 * (p_new - base),
                 NNT = 1 / (p_new - base)), 4)

# The 30/70 vs 15/85 table (shared with E2.5.1)
tab <- matrix(c(30, 15, 70, 85), 2,
              dimnames = list(group = c("exposed", "unexposed"),
                              outcome = c("event", "no_event")))
a <- tab[1, 1]; b <- tab[1, 2]; c <- tab[2, 1]; d <- tab[2, 2]
r1 <- a / (a + b); r0 <- c / (c + d)
rr <- r1 / r0; se_lrr <- sqrt(1/a - 1/(a + b) + 1/c - 1/(c + d))
or <- (a * d) / (b * c); se_lor <- sqrt(1/a + 1/b + 1/c + 1/d)
rd <- r1 - r0; se_rd <- sqrt(r1 * (1 - r1) / (a + b) + r0 * (1 - r0) / (c + d))
round(rbind(RD = c(rd, rd - 1.96 * se_rd, rd + 1.96 * se_rd),
            RR = c(rr, exp(log(rr) + c(-1, 1) * 1.96 * se_lrr)),
            OR = c(or, exp(log(or) + c(-1, 1) * 1.96 * se_lor))), 3)
```

```
OUTPUT E2.3-a — executed by Muse (R 4.3.3, local extraction): RD −0.08, RR 0.60, OR 0.545 (1.211–4.870); OR = 2 table 5% → 9.52% … 70% → 82.35%; 30/70 vs 15/85: RD 0.150 (0.036–0.264), RR 2.000 (1.149–3.482), OR 2.429 (1.211–4.870)
```

## E2.3.1 Risk Difference · Fundamental · 35 min

Here **risk** means a proportion over a stated period, not a feeling of danger:

$$\text{risk} = \frac{\text{events}}{\text{people at risk over the period}}$$

The **risk difference** compares two risks on the headcount scale:

$$RD = p_1 - p_0$$

It is reported in percentage points: per 100 people, how many more or fewer events occur in group 1 than in group 0. The sign gives the direction.

The risk difference is the measure a decision-maker can act on directly, because it counts people. It is never complete without the baseline beside it. Eight fewer failures per 100 is a large share of a 20% risk and a small share of a 90% risk. Its 95% interval uses the unpooled two-proportion standard error from the core, so the uncertainty is reported in headcount terms too.

### Worked example — tutorial system

1. Write the two risks separately: old 20, new 12 failures per 100 students.
2. Subtract: RD = 12 − 20 = −8 percentage points, so 8 fewer failures per 100 students (E2.3-a: −0.08).
3. Report it with the baseline: "Failure fell from 20% to 12%, 8 fewer per 100 students."

**Picture it.** The risk difference is a headcount, which is why committees find it the clearest of the four measures.

**Where the picture breaks.** A headcount still needs its baseline. "8 per 100" means something different for a common outcome and a rare one.

**Interactive (shared by E2.3.1, E2.3.4–E2.3.6, E2.8.2, E2.14.1).** Move the baseline and the odds ratio. At the default (baseline 30%, OR 2) the readout is: odds 0.429 × 2 = 0.857 → risk 46.2% · RR 1.54 · RD 16.2 points · NNT ≈ 6.2 (E2.3-a, row "0.30").

**Try 1.** Infection 5% vs 3%. RD?
<details><summary>Answer</summary>RD = −2 percentage points: 2 fewer infections per 100 people.</details>

**Quick check.** An RD of −0.08 means… 8% relative reduction · 8 fewer per 100 · OR 0.08 · p = 0.08
<details><summary>Answer</summary>8 fewer per 100.</details>

**One-minute summary.** Risk is events over people at risk, for a stated period. The RD is a headcount per 100, in percentage points. Always give the baseline. Next, the same comparison on a relative scale.

**Where this goes next:** back to 8.3.4 Risk Difference · ahead to E2.3.2 Risk Ratio.

**Reading:** OIS 4e §6.2 (difference of two proportions).

## E2.3.2 Risk Ratio · Fundamental · 20 min

A headline writer would rather say "the new system cuts failure by 40%". That is also true: 12% is 40% below 20%. The **risk ratio** and the **relative risk reduction** express the comparison relative to the baseline:

$$RR = \frac{p_1}{p_0}, \qquad RRR = 1 - RR$$

Here RR = 0.12 / 0.20 = 0.60, so the new risk is 0.60 times the old: a 40% lower risk.

Relative measures sound larger when the outcome is rare. The same RR of 0.60 applied to a 2% baseline gives 1.2%, a fall of just 0.8 percentage points. A careful report gives both measures. The relative one says how strong the effect is; the absolute one says how many people it touches.

### Worked example — two framings, one result

1. Relative: RR 0.60, "40% lower failure risk".
2. Absolute: RD −8 points, "8 fewer failures per 100 students".
3. For a budget decision, lead with the RD (it counts students) and add the RR (it says how strong the change is).

**Picture it.** The RR is a percentage discount; the RD is the money saved. A 40% discount on a HK$25 item saves HK$10. A 1% discount on a HK$1,000 item saves the same HK$10, though "40%" sounds far bigger.

**Where the picture breaks.** Shoppers, and readers of research, need both price tags, the percentage and the amount, before judging whether the offer is worth having.

**Try 1.** A side effect occurs in 1 in 10,000 vs 2 in 10,000. RR and RD?
<details><summary>Answer</summary>RR = 2.0 (a "doubled risk"); RD = +0.01 percentage points, 1 extra case per 10,000. The relative headline is dramatic, the headcount tiny.</details>

**Quick check.** RR = 0.60 means the risk is… 60% lower · 0.6 points lower · 40% lower · odds 0.6
<details><summary>Answer</summary>40% lower.</details>

**One-minute summary.** RR = new / baseline. Relative measures can sound bigger than the headcount behind them, especially for rare outcomes. Report both. Next, a third language for the same comparison: odds.

**Where this goes next:** back to 3.1.5 Percentage Versus Percentage-Point Change · ahead to E2.3.3 Odds.

**Reading:** PSU STAT 504 Lesson 3, "Two-way tables" (relative risk, odds ratio).

## E2.3.3 Odds · Fundamental · 15 min

A bookmaker's "3 to 1 against" and a statistician's "odds 0.33" describe the same chance: 25%. Odds compare the event with its absence rather than with everything:

$$\text{odds} = \frac{p}{1-p}, \qquad p = \frac{\text{odds}}{1+\text{odds}}$$

So p = 0.25 gives odds of 1/3, p = 0.5 gives odds of 1, and p = 0.8 gives odds of 4.

| p | 0.12 | 0.20 | 0.25 | 0.50 | 0.80 |
|---|---|---|---|---|---|
| odds | 0.136 | 0.250 | 0.333 | 1.000 | 4.000 |

Two properties matter later:
- For small p, the odds are close to p, because 1 − p is close to 1.
- Odds run from 0 to infinity and explode as p approaches 1. That stretching is exactly what makes the log-odds scale useful for modelling in E2.7.

### Worked example — conversions

1. New system: p = 0.12 → odds 0.12 / 0.88 ≈ 0.136.
2. Old system: p = 0.20 → odds 0.20 / 0.80 = 0.25.
3. Back again: odds 0.25 → p = 0.25 / 1.25 = 0.20. Always check the round trip.

**Picture it.** Odds are a win–loss record (3 wins to 1 loss); probability is a win rate (3 of 4 games). Same record, different denominators.

**Where the picture breaks.** The two agree for rare wins and disagree badly for frequent ones. Never read an odds value as if it were a probability.

**Try 1.** Odds 1.5. Probability?
<details><summary>Answer</summary>p = 1.5 / 2.5 = 0.60.</details>

**Quick check.** p = 0.5 corresponds to odds… 0 · 0.5 · 1 · 2
<details><summary>Answer</summary>1.</details>

**One-minute summary.** Odds = p / (1 − p). They are close to p only when the event is rare, and unbounded above. Convert back with p = odds / (1 + odds). Next, two groups' odds compared directly.

**Where this goes next:** ahead to E2.3.4 Odds Ratio · ahead to E2.7.1 Logit Link.

**Reading:** none beyond this page.

## E2.3.4 Odds Ratio · Fundamental · 25 min

The tutorial example has odds of about 0.136 (new) and 0.25 (old). Their ratio, the **odds ratio**, is about 0.55. That is further from 1 than the risk ratio of 0.60. Is that a contradiction? No: the two ratios answer different questions.

For a 2 × 2 table with cells a, b (group 1: event, no event) and c, d (group 0: event, no event):

$$OR = \frac{a/b}{c/d} = \frac{ad}{bc}$$

An OR of 1 means no association. Its 95% interval is built on the log scale, where sampling variation is roughly symmetric, and then exponentiated:

$$\exp\!\Big(\ln OR \pm 1.96\sqrt{\tfrac1a+\tfrac1b+\tfrac1c+\tfrac1d}\Big)$$

Three facts to carry forward:
- The OR is not the RR unless the outcome is rare in both groups (E2.3.6).
- The OR is symmetric in exposure and outcome. Swap rows and columns and it is unchanged, which is why case-control designs can use it (E2.2.2, E2.4.1).
- It is what logistic regression estimates (E2.7.3).

### Worked example — from the protective table to a common harmful one

1. Tutorial system: OR = 0.136 / 0.25 = 0.545 against RR 0.60. The OR sits further from 1, on the protective side.
2. **Why a second table.** Failure at 12–20% is fairly common, but to see clearly how far the OR drifts, and to have one table you can also *test* in E2.5.1, we switch to a harmful exposure with a common outcome: 30 events among 100 exposed and 15 among 100 unexposed students.
3. Compute: OR = (30 × 85) / (70 × 15) = 2.43, with 95% CI (1.211, 4.870). The risk ratio is 0.30 / 0.15 = 2.00, with CI (1.149, 3.482).
4. Read the gap. Both point the same way. The OR is further from 1 because the outcome is common. "2.43 times as likely" would be wrong; "twice as likely" is the RR's claim, and it is correct here.

**Figure (shared with E2.5.1).** RR and OR with 95% intervals on a log axis, both computed in E2.3-a.

**Picture it.** An OR compares two win–loss records; an RR compares two win rates. The denominators are what differ.

**Where the picture breaks.** For rare wins the two nearly match; for common ones the win–loss record exaggerates. Always name the ratio you report.

> **Ask AI to draft it for you.**
> *Prompt:* "Write R code that, for the 2×2 table [[30,70],[15,85]] (rows exposed/unexposed, columns event/no event), prints the two risks, RD, RR and OR, each with a 95% CI (Wald on the log scale for RR and OR). Label every row."
> *Read the draft before running it:*
> - Is OR = ad/bc with a = 30 (exposed, event) and d = 85 (unexposed, no event)?
> - Are the RR and OR intervals formed on the log scale and then exponentiated, so they are asymmetric around the estimate?
> - Hand check: (30 × 85)/(70 × 15) = 2550/1050 = 2.43. If the draft disagrees, the cells are in the wrong places.

**Try 1.** a = 10, b = 40, c = 5, d = 45. OR?
<details><summary>Answer</summary>OR = (10 × 45)/(40 × 5) = 450/200 = 2.25.</details>

**Quick check.** OR = 2.43 and RR = 2.0 from the same table. Which describes "how many times as likely"? OR · RR · both · neither
<details><summary>Answer</summary>RR. "Likely" is a statement about probability.</details>

**One-minute summary.** OR = ad / bc, the ratio of two groups' odds. Its CI is built on the log scale. It differs from the RR unless the outcome is rare. Next, the absolute difference becomes a planning number.

**Where this goes next:** ahead to E2.3.6 When the Odds Ratio Approximates the Risk Ratio · ahead to E2.5.1 Chi-Square and Fisher's Exact Tests Revisited · ahead to E2.7.3 Odds Ratios.

**Reading:** none beyond this page.

## E2.3.5 Number Needed to Treat · Intermediate · 20 min

"Eight fewer failures per 100 students" is already clear. Turned upside down, it becomes clearer still for a budget holder: "put about 13 students through the new system to prevent one failure".

$$NNT = \frac{1}{|RD|}$$

This is the number of people who must receive the intervention, over the stated period, for one extra event to be prevented. When the difference runs the harmful way, the same calculation is called the **number needed to harm**.

- Here NNT = 1 / 0.08 = 12.5. People come whole, so report 13.
- Multiply by the cost per student to get the cost per failure prevented. That is the number a budget comparison actually needs.
- State the period and the baseline with it. Thirteen students for one term and thirteen for a whole degree are different commitments.

### Worked example — planning number

1. Start from the RD you trust: 0.08.
2. Invert: 12.5, so 13 students per term per failure prevented.
3. Check against the conversion thread: at a 30% baseline with OR 2, RD = 0.162, so the number needed to *gain one completion* is 1/0.162 ≈ 6.2 (E2.3-a, row "0.30").

**Picture it.** The NNT is "how many tickets for one prize", which is exactly why it suits budgeting.

**Where the picture breaks.** A cheap ticket with long odds can be worth buying and an expensive one not. The NNT needs costs and benefits beside it before it supports a decision.

**Try 1.** Risk 6% vs 4%. NNT?
<details><summary>Answer</summary>RD = 0.02, so NNT = 50 per event prevented over the stated period.</details>

**Quick check.** RD = 0.25 gives NNT… 0.25 · 2.5 · 4 · 25
<details><summary>Answer</summary>4.</details>

**One-minute summary.** NNT = 1 / |RD|. Round up to whole people, and give the period and the baseline. Pair it with costs. Next, how far the OR drifts from the RR.

**Where this goes next:** ahead to E2.10.5 Costs of Errors.

**Reading:** Cook, R. J. & Sackett, D. L. (1995). The number needed to treat: a clinically useful measure of treatment effect. *BMJ*, 310, 452–454.

## E2.3.6 When the Odds Ratio Approximates the Risk Ratio · Extension · 20 min

For a rare disease, an OR of 2 and an RR of 2 are nearly interchangeable, and many writers treat them as one. For course completion at a 30% baseline they are not interchangeable at all. This subtopic measures the gap, so that no later odds ratio is misread as a risk.

The OR approximates the RR only when the outcome is rare in both groups, roughly below 10% in each. As the baseline rises, the OR sits further from 1 than the RR: above it for harmful or positive associations, below it for protective ones. The OR exaggerates the *distance from no effect*. To make a probability statement, convert through odds at a stated baseline.

### Worked example — OR = 2 at several baselines (all from E2.3-a)

| Baseline | New risk | RR | RD (pts) |
|---|---|---|---|
| 5% | 9.5% | 1.90 | +4.5 |
| 10% | 18.2% | 1.82 | +8.2 |
| 30% | 46.2% | 1.54 | +16.2 |
| 41.4% | 58.6% | 1.41 | +17.2 (the largest gain) |
| 50% | 66.7% | 1.33 | +16.7 |
| 70% | 82.4% | 1.18 | +12.4 |


At 30% the RR is 1.54, not 2. "Twice as likely" would overstate the probability ratio by almost half.

**Picture it.** Odds and risks are two maps of the same country. Near the coast, where events are rare, they agree. Inland, where events are common, the odds map stretches distances.

**Where the picture breaks.** A stretched map is not wrong; it must be labelled. State which measure you are reading, and convert before making probability claims.

**Try 1.** OR 3 at baseline 40%. New risk?
<details><summary>Answer</summary>odds 0.4/0.6 = 0.667; × 3 = 2.0; risk = 2/3 = 66.7%. RR = 1.67.</details>

**Quick check.** OR ≈ RR when… the outcome is common · n is large · p < 0.05 · the outcome is rare
<details><summary>Answer</summary>the outcome is rare.</details>

**One-minute summary.** Rare outcome: OR ≈ RR. Common outcome: the OR sits further from 1. Convert at a stated baseline. Next, E2.4 asks where such numbers come from.

**Where this goes next:** ahead to E2.8.2 Effects Depend on the Baseline · ahead to E2.14.1 Converting an Odds Ratio to Risks at a Stated Baseline.

**Reading:** PSU STAT 504 Lesson 3.

---

# E2.4 Study Designs and What They Estimate

Topic 4 of 56 · E2.LO1 · Builds on E2.3 · ◀ E2.3 · E2.5 Tests for Tables ▶

Study time: 60 min

**Companion slides for Topic E2.4 (Study Designs and What They Estimate):** [slides (PDF)](slides/topics/E2/E2_4/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_4/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

E1.13 taught you to write the protocol before the data. This topic is the same discipline applied to categorical outcomes: the design, chosen in advance, decides which of E2.3's measures can be estimated at all. Keep the **stock** (prevalence) and the **flow** (incidence) apart throughout; mixing them is the commonest reading error here.

## E2.4.1 Cohort, Case-Control and Cross-Sectional Designs · Fundamental · 30 min

Take one question: is heavy late-night phone use associated with poor sleep among CUHK students? It can be studied three ways.
- **Cohort:** follow 1,000 students forward and record who develops poor sleep.
- **Case-control:** compare 200 students who already sleep poorly with 200 who sleep well, and ask about their earlier phone use.
- **Cross-sectional:** survey everyone once, about both.

| | Cohort | Case-control | Cross-sectional |
|---|---|---|---|
| Starts from | exposure | outcome | neither: one snapshot |
| Direction | forward in time | looks back | one moment |
| Estimates | risks, RD, RR, OR | OR only | prevalence, prevalence OR |
| Main weakness | cost when outcomes are rare; loss to follow-up | recall bias; choice of controls | which came first? |

All three are observational, so confounding remains possible whichever is chosen. Randomisation, from E1, is the only design feature that balances unmeasured confounders.

### Worked example — match design to question

1. A rare outcome, such as hospital admission for exhaustion during exams: a case-control design is efficient. Sample the few cases directly rather than following thousands.
2. A question of time order, such as whether phone use precedes poor sleep: a cohort, because exposure is recorded before the outcome.
3. A planning number, such as how many students sleep poorly now: a cross-sectional survey, read as prevalence, with no causal language.

**Where you meet it.** The early evidence linking smoking and lung cancer came from case-control studies, which could assemble enough cases quickly (Doll & Hill, 1950). Large cohort studies later established the time order.

**Picture it.** A cohort watches a river downstream from a factory to see whether the fish fall ill. A case-control study starts with the sick fish and asks where they swam. A cross-sectional study takes one photograph of the river.

**Where the picture breaks.** Each view misses something the others see (timing, efficiency, or the present-day level). Choose the design for the question, not from habit.

**Sorting interactive:** Follow 2,000 students from Year 1 to graduation · A separate study compares 100 students who dropped out with 300 who did not, on earlier part-time work · One survey of current stress and sleep · Recruit patients with a rare disease and matched healthy people.
<details><summary>Answers</summary>cohort · case-control · cross-sectional · case-control.</details>

**Try 1.** Which design can estimate risk directly?
<details><summary>Answer</summary>The cohort, because it fixes exposure groups and counts new outcomes over time.</details>

**Quick check.** A case-control study can estimate… risk · risk ratio · incidence · odds ratio
<details><summary>Answer</summary>odds ratio.</details>

**One-minute summary.** The three designs differ in where they start and which way they look. They estimate risks, odds ratios or prevalence respectively. All three remain open to confounding. Next, the two quantities they produce.

**Where this goes next:** back to E2.2.2 Sampling Schemes for Tables · back to 2.3.1 Census, Sample Survey, Experiment, Observational Study · back to E1.13 Protocols · ahead to E2.5.2 McNemar's Test for Matched Pairs (matched case-control pairs).

**Reading:** OIS 4e §1.3.4 (prospective and retrospective studies); Doll, R. & Hill, A. B. (1950). Smoking and carcinoma of the lung. *BMJ*, 2, 739–748.

## E2.4.2 Prevalence and Incidence · Intermediate · 20 min

"20% of students have anxiety" and "5% develop anxiety each term" are different numbers answering different questions.
- **Prevalence** is the share with the condition at a stated time: a stock built up from the past.
- **Incidence** counts new cases over a period among those at risk: a flow into the stock. It needs a population at risk (excluding people who already have the condition) and a period. Without both it has no meaning.

In a steady state the two are linked by the average duration D:

$$P \approx I \times D$$

Long-lasting conditions build up a high prevalence even from a low incidence.

### Worked example — the bath-tub check

1. Incidence: 2 new cases per 100 unaffected students per month.
2. Average duration: 6 months.
3. Prevalence ≈ 2% × 6 = 12%, using the small-prevalence approximation. Exact compounding over six months gives 1 − 0.98⁶ = 0.1142, which is close but not identical. Name which you used.

```r
# E2.4-a  Prevalence ≈ incidence × duration: approximation vs compounding
inc <- 0.02; months <- 6
c(approx = inc * months, compounded = 1 - (1 - inc)^months)
```

```
OUTPUT E2.4-a — executed by Muse (R 4.3.3, local extraction): approx 0.12, compounded 0.1142
```

**Picture it.** Prevalence is the water in the bath, incidence is the tap, and recovery or leaving is the drain.

**Where the picture breaks.** A slow drain fills the bath even from a trickle. A high level does not by itself prove a fast tap.

**Try 1.** A new treatment makes a chronic illness non-fatal but not curable. What happens to prevalence?
<details><summary>Answer</summary>It rises. Incidence is unchanged but duration lengthens, so more people stay in the stock.</details>

**Quick check.** New cases over a period are… prevalence · odds · RR · incidence
<details><summary>Answer</summary>incidence.</details>

**One-minute summary.** Prevalence is a stock; incidence is a flow. P ≈ I × D in a steady state. Never compare one with the other as if they were the same quantity. Next, E2.5 returns to the 2 × 2 table and tests it.

**Where this goes next:** ahead to E2.11.2 Exposure and Offsets.

**Reading:** US CDC, *Principles of Epidemiology in Public Health Practice*, Lesson 3 "Measures of Risk".

---
# E2.5 Tests for Tables

Topic 5 of 56 · E2.LO2 · Builds on E2.4 · ◀ E2.4 · E2.6 Stratified Tables ▶

Study time: 70 min

**Companion slides for Topic E2.5 (Tests for Tables):** [slides (PDF)](slides/topics/E2/E2_5/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_5/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

## E2.5.1 Chi-Square and Fisher's Exact Tests Revisited · Intermediate · 30 min

Back to one table: 30 of 100 exposed and 15 of 100 unexposed students had the outcome, the table you summarised in E2.3.4. The habit here is **test, then estimate**:
- **Test:** is the table compatible with no association? Use Pearson's χ² test (no continuity correction) when expected counts are comfortable, and Fisher's exact test when they are small.
- **Estimate:** how big is the association? Report the RD, RR and OR from E2.3 with their 95% intervals, naming each interval's method.

A p-value says nothing about size, as Week 8 insisted. The measure you lead with should fit the design and the audience: RD for headcounts, RR for relative statements, OR where the design or the model requires it.

### Worked example — 30/100 vs 15/100

```r
# E2.5-a  Test, then estimate: the shared 30/70 vs 15/85 table
tab <- matrix(c(30, 15, 70, 85), 2,
              dimnames = list(group = c("exposed", "unexposed"),
                              outcome = c("event", "no_event")))
chisq.test(tab, correct = FALSE)          # Pearson, no continuity correction
chisq.test(tab, correct = FALSE)$expected # are all expected counts >= 5?
fisher.test(tab)                          # exact test, for comparison
```

```
OUTPUT E2.5-a — executed by Muse (R 4.3.3, local extraction): χ² 6.4516, df 1, p 0.01109; expected counts 22.5 / 77.5; Fisher p 0.01715, OR 2.418 (1.154–5.246)
```

1. Test and report it in full: χ² = 6.4516 on 1 df, p = 0.01109 (the plan's verified figures are 6.45 and 0.011). All expected counts are ≥ 5, so the approximation is fine.
2. Estimate: RD +15 points, RR 2.00 and OR 2.43, with intervals from E2.3-a.
3. For a school principal, say: "15 more students per 100 had the outcome in the exposed group (30% vs 15%); the evidence against no difference is moderately strong."

**Picture it.** The test rings the doorbell: something is probably there. The effect measure tells you who is at the door and how big they are.

**Where the picture breaks.** Never report the doorbell alone. A tiny effect in a huge sample and a large effect in a small one can ring it equally loudly.

> **Extension — when expected counts are too small: Fisher's exact test** (optional; not counted in study time)
>
> The χ² p-value is a large-sample approximation. When expected counts are tiny, and collecting more data is impossible or unethical, Fisher's exact test computes the p-value directly. It treats both margins (row totals R₁, R₂ and column totals C₁, C₂) as fixed and asks how probable each possible table is under no association. With the margins fixed, the top-left count follows the hypergeometric distribution:
> $$P(O_{11}=k \mid R_1, R_2, C_1, C_2) = \frac{\binom{C_1}{k}\binom{C_2}{R_1-k}}{\binom{N}{R_1}}$$
> The two-sided p-value adds the probabilities of every table *no more probable* than the one observed. That is one reading of "at least as extreme", and the one R uses.
>
> *An invented table set in Salem.* The 1692 Salem witch trials ended in hangings (nineteen people were hanged). The table below is deliberately absurd and wholly invented. Sixteen people, among the accused and their neighbours, are recorded as *accused* or not, and as *calm* or not, on the eve of the trials. The counts are kept tiny on purpose, so that no large-sample approximation could be trusted.
>
> ```r
> # E2.5-b  Fisher's exact test on a tiny invented table (N = 16)
> salem <- matrix(c(0, 10, 3, 3), 2,
>                 dimnames = list(accused = c("yes", "no"), calm = c("yes", "no")))
> salem
> chisq.test(salem)$expected   # expected counts far below 5
> fisher.test(salem)           # two-sided exact p; conditional MLE odds ratio
> ```
> ```
> OUTPUT E2.5-b — executed by Muse (R 4.3.3, local extraction): Fisher two-sided p 0.03571; sample OR 0 (95% CI 0–1.203)
> ```
> None of the 10 accused people is recorded as calm, against 3 of the 6 others. The exact two-sided p is 0.03571 (plan-verified: 0.03571), and the sample odds ratio is 0 because one cell is empty. In 1922 that sum over tables was daunting by hand. Now it is one line.
>
> *Choosing an analysis.* Fisher's test is one branch of a decision that follows the design: independent groups with comfortable expected counts → χ²; small expected counts → Fisher; the same people measured twice → McNemar (E2.5.2); strata → Mantel–Haenszel (E2.6.2).

**Small-table interactive.** Enter a 2 × 2 table. The widget shows expected counts, Pearson χ² and both Fisher p-values. At its default, 3/12 vs 0/11, two expected counts are below 5, so the widget recommends Fisher. These widget numbers are computed by the page, not by R. E2.5-c reproduces them.

```r
# E2.5-c  The widget's default table, 3/12 vs 0/11
small <- matrix(c(3, 0, 9, 11), 2)
fisher.test(small)$p.value
fisher.test(small, alternative = "greater")$p.value
chisq.test(small, correct = FALSE)
```

```
OUTPUT E2.5-c — executed by Muse (R 4.3.3, local extraction): Fisher two-sided p 0.2174, one-sided (greater) p 0.1242; χ² 3.1625, p 0.07535 (approximation warning, as the lesson notes)
```

(Plan-verified: one-sided 0.1242, two-sided 0.2174, χ² 3.16, p 0.0753. R will warn that the approximation may be incorrect; that warning is the lesson.)

**Try 1.** Expected counts in a 2 × 2 table include 3.1 and 4.2. Which test?
<details><summary>Answer</summary>Fisher's exact test: two expected counts are below 5.</details>

**Quick check.** Yates' continuity correction makes a 2 × 2 χ² test… more liberal · an exact test · invalid for any table · more conservative
<details><summary>Answer</summary>more conservative.</details>

**One-minute summary.** Test, then estimate. Report the RD, RR and OR with named intervals. Use Fisher when expected counts are small. Next, the same people measured twice.

**Where this goes next:** back to 8.5.2 Test of Independence · ahead to E2.5.2 McNemar's Test for Matched Pairs.

**Reading:** OIS 4e §6.4 (testing for independence in two-way tables).

## E2.5.2 McNemar's Test for Matched Pairs · Extension · 30 min

The same 100 students answer one quiz question before and after a lesson. That is 200 answers but only 100 people, and each person's two answers are linked. The χ² test of independence would pretend otherwise.

With paired binary data, only the **discordant pairs** carry information about change: b students went right → wrong, and c went wrong → right. Students who were right both times or wrong both times look the same before and after, however many of them there are.

$$\chi^2 = \frac{(b-c)^2}{b+c}\ \text{(uncorrected)}, \qquad \chi^2_{cc} = \frac{(|b-c|-1)^2}{b+c}\ \text{(R's default)}, \quad df = 1$$

When b + c is small, use the exact binomial test of c against b + c with probability ½. Always report the change in proportion with its interval beside the test.

### Worked example — 100 students, before and after

| | after: right | after: wrong | total |
|---|---|---|---|
| before: right | 50 | 5 | 55 |
| before: wrong | 15 | 30 | 45 |
| total | 65 | 35 | 100 |

```r
# E2.5-d  McNemar for 100 students: test, exact test, and the change with its CI
quiz <- matrix(c(50, 15, 5, 30), 2,
               dimnames = list(before = c("right", "wrong"), after = c("right", "wrong")))
b <- quiz["right", "wrong"]; c <- quiz["wrong", "right"]; n <- sum(quiz)
mcnemar.test(quiz, correct = FALSE)
mcnemar.test(quiz)                      # with continuity correction, for comparison
binom.test(c, b + c, 0.5)$p.value       # exact test on discordant pairs
diff <- (c - b) / n                     # change in proportion right
se <- sqrt((b + c) - (c - b)^2 / n) / n # Wald SE for a paired difference
round(c(before = sum(quiz["right", ]) / n, after = sum(quiz[, "right"]) / n,
        diff = diff, lo = diff - 1.96 * se, hi = diff + 1.96 * se), 4)
```

```
OUTPUT E2.5-d — executed by Muse (R 4.3.3, local extraction): uncorrected χ² 5.0, p 0.02535; corrected χ² 4.05, p 0.04417; exact binomial p 0.04139; before 0.55, after 0.65, change +0.10, Wald 95% CI (0.0146, 0.1854)
```

1. Use only the changers: c = 15 (wrong → right), b = 5 (right → wrong).
2. Test: uncorrected χ² = (15 − 5)²/20 = 5.0, p = 0.02535 (plan: 0.025). Exact binomial p = 0.04139 (plan: 0.041). With only 20 changers, report the exact p.
3. Estimate: 55% right before, 65% after, a change of **+10 percentage points**, 95% CI (0.0146, 0.1854).

**Picture it.** McNemar watches only the drivers who changed lanes. Those who stayed put tell you nothing about which way the traffic shifted.

**Where the picture breaks.** With very few lane-changers the χ² approximation wobbles. Use the exact test.

> **Extension — the AGPP advertisement and the two continuity corrections** (optional; not counted in study time)
>
> A fictional Australian Generic Political Party (AGPP) shows its advertisement to 100 voters, asking about their intention to vote AGPP before and after.
>
> ```r
> # E2.5-e  AGPP: McNemar with and without correction; the marginals first
> agpp <- matrix(c(65, 5, 25, 5), 2,
>                dimnames = list(before = c("no", "yes"), after = c("no", "yes")))
> agpp
> c(yes_before = sum(agpp["yes", ]), yes_after = sum(agpp[, "yes"]))
> mcnemar.test(agpp)                 # R default: subtract 1 from |b - c|
> mcnemar.test(agpp, correct = FALSE)
> b <- agpp["no", "yes"]; c <- agpp["yes", "no"]
> c(minus1 = (abs(b - c) - 1)^2 / (b + c), minus_half = (abs(b - c) - 0.5)^2 / (b + c))
> ```
> ```
> OUTPUT E2.5-e — executed by Muse (R 4.3.3, local extraction): yes 10 → 30; corrected χ² 12.033, p 0.0005226; uncorrected χ² 13.333, p 0.0002607
> ```
> Read the marginals first: "yes" rises from 10 to 30 of 100, so the advertisement is associated with *more* stated intention to vote AGPP. The discordant pairs are 25 (no → yes) and 5 (yes → no). R's default subtracts 1: (|25 − 5| − 1)²/30 = 361/30 = 12.03, p 0.0005226 (plan: 0.00052). Subtracting 0.5 instead gives 12.68 (E2.5-e). Never mix the two conventions when checking someone's output.
>
> *Same table, two questions.* If each person chooses two playing cards in turn (the Week 8.5 card study), cross-tabulating first choice against second supports two questions. "Does the second choice depend on the first?" is a test of independence. "Are suits chosen with different frequencies the second time?" compares row totals with column totals for the same people, which is McNemar's question. Choose the question before the test.

**Sorting interactive:** Same students before and after (yes/no) · Two independent samples, yes/no · Matched case-control pairs on exposure (McNemar / χ² of independence).
<details><summary>Answers</summary>McNemar · χ² of independence · McNemar.</details>

**Try 1.** b = 8, c = 2. Uncorrected McNemar χ²?
<details><summary>Answer</summary>(8 − 2)²/10 = 3.6 on 1 df. With only 10 changers, prefer the exact binomial test.</details>

**Quick check.** McNemar uses… only discordant pairs · all four cells · the row and column totals · expected counts
<details><summary>Answer</summary>only discordant pairs.</details>

**One-minute summary.** Paired binary data are summarised by the people who changed. Use McNemar, stating the correction, or the exact test when changers are few. Report the change in proportion with its CI. Next, a third variable enters the table.

**Where this goes next:** back to 7.9.3 Paired Differences · ahead to E2.6.1 Simpson's Paradox.

**Reading:** none beyond this page.

---

# E2.6 Stratified Tables

Topic 6 of 56 · E2.LO2 · Builds on E2.5 · ◀ E2.5 · E2.7 Logistic Regression ▶

Study time: 75 min

**Companion slides for Topic E2.6 (Stratified Tables):** [slides (PDF)](slides/topics/E2/E2_6/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_6/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

## E2.6.1 Simpson's Paradox · Fundamental · 35 min

Two Hong Kong hospitals report post-operative complication rates. Here a complication is the bad outcome, so a higher percentage is worse. Overall, Hospital A looks twice as bad as Hospital B. Within every severity group, A is better. Both statements are arithmetically true.

| Complications | Severe cases | Mild cases | Overall |
|---|---|---|---|
| Hospital A | 160 of 800 (20%) | 6 of 200 (3%) | 166 of 1,000 (16.6%) |
| Hospital B | 50 of 200 (25%) | 32 of 800 (4%) | 82 of 1,000 (8.2%) |

(Illustrative counts.)

**Simpson's paradox** is when the collapsed association differs from the association within every stratum. It happens because the stratifying variable is related to both the grouping and the outcome. Here, A treats mostly severe cases and severe cases have more complications for everyone, so A's overall rate is dragged up by its case mix. Which comparison to headline depends on the causal question. To compare the hospitals' care, compare like with like within severity.

```r
# E2.6-a  The hospital table: within-stratum and collapsed rates
comp <- array(c(160, 50, 640, 150,    6, 32, 194, 768), dim = c(2, 2, 2),
              dimnames = list(hospital = c("A", "B"),
                              outcome = c("complication", "none"),
                              severity = c("severe", "mild")))
round(prop.table(comp, c(1, 3))[, "complication", ], 3)   # rates within strata
crude <- apply(comp, c(1, 2), sum)
round(prop.table(crude, 1)[, "complication"], 3)          # collapsed rates
```

```
OUTPUT E2.6-a — executed by Muse (R 4.3.3, local extraction): severe A 0.20 / B 0.25; mild A 0.03 / B 0.04; collapsed A 0.166 / B 0.082
```

### Worked example — university admissions (illustrative, after Bickel et al., 1975)

1. Collapsed: 520 of 1,000 men (52%) and 360 of 1,000 women (36%) are admitted, an apparent 16-point gap.
2. Within departments: in Department 1 (easier), 480 of 800 men (60%) and 140 of 200 women (70%) are admitted. In Department 2 (harder), 40 of 200 men (20%) and 220 of 800 women (27.5%).
3. Explanation: women applied mostly to the harder department, so their overall rate mixes their admission chances with where they applied.

```r
# E2.6-c  Constructed admissions counts reproducing the 52% / 36% headline
adm <- array(c(480, 140, 320, 60,   40, 220, 160, 580), dim = c(2, 2, 2),
             dimnames = list(sex = c("men", "women"), result = c("admit", "reject"),
                             dept = c("D1", "D2")))
round(prop.table(adm, c(1, 3))[, "admit", ], 3)
round(prop.table(apply(adm, c(1, 2), sum), 1)[, "admit"], 3)
```

```
OUTPUT E2.6-c — executed by Muse (R 4.3.3, local extraction): D1 men 0.60 / women 0.70; D2 men 0.20 / women 0.275; collapsed men 0.52 / women 0.36
```

**Picture it.** Collapsing a table is pouring several glasses of different juices into one jug. The jug's flavour depends on how much of each you poured, not only on the juices.

**Where the picture breaks.** Taste each glass before blaming the jug: look within strata before interpreting any collapsed association.

**Interactive.** Slide the share of severe cases treated at Hospital A. At 0.8 (the table above), A looks worse overall although it is better within each severity group. At 0.2 the overall comparison flips back.

**Try 1.** Why does stratifying by department change the admission comparison?
<details><summary>Answer</summary>Department is related both to who applies (sex) and to the admission rate, so the collapsed comparison mixes admission chances with application patterns.</details>

**Quick check.** Simpson's paradox in tables requires a third variable related to… only the outcome · only the exposure · both · neither
<details><summary>Answer</summary>both.</details>

**One-minute summary.** Collapsing can weaken, hide or reverse an association. Stratify on a variable that drives both group composition and outcome rates. The causal question chooses the headline. Next, pooling the strata into one adjusted estimate.

**Where this goes next:** back to 11.3.2 Simpson's Paradox · ahead to E2.6.2 Mantel–Haenszel Idea.

**Reading:** Bickel, P. J., Hammel, E. A. & O'Connell, J. W. (1975). Sex bias in graduate admissions: data from Berkeley. *Science*, 187, 398–404. IMS §3.2.

## E2.6.2 Mantel–Haenszel Idea · Extension · 30 min

Stratifying leaves you with one odds ratio per stratum. Reports usually want a single adjusted figure. The question is whether one number can honestly represent the strata, and how to weight it.

$$OR_{MH} = \frac{\sum_i a_i d_i / n_i}{\sum_i b_i c_i / n_i}$$

Each stratum is weighted by its information, not averaged naively. Compare the pooled figure with the **crude** OR from the collapsed table. A large gap is a warning about the stratifier. It may reflect confounding, or it may reflect the **non-collapsibility** of odds ratios: ORs can change on pooling even without confounding. The pooled estimate assumes a common OR, so check homogeneity and show the stratum estimates first. Logistic regression with the stratifier as a covariate (E2.7) gives a similar adjusted answer and extends the idea to several variables.

### Worked example — two strata, every count shown

| Stratum | Exposed: events / n | Unexposed: events / n | Stratum OR |
|---|---|---|---|
| 1 | 10 / 40 | 5 / 45 | (10 × 40)/(30 × 5) = 2.67 |
| 2 | 30 / 50 | 10 / 50 | (30 × 40)/(20 × 10) = 6.00 |

(Illustrative counts. Stratum 2 is constructed for this lesson.)

```r
# E2.6-b  Stratum ORs, crude OR, Mantel–Haenszel OR and a homogeneity check
st <- array(c(10, 5, 30, 40,    30, 10, 20, 40), dim = c(2, 2, 2),
            dimnames = list(exposure = c("yes", "no"), outcome = c("event", "none"),
                            stratum = c("1", "2")))
or_s <- apply(st, 3, function(t) (t[1, 1] * t[2, 2]) / (t[1, 2] * t[2, 1]))
crude <- apply(st, c(1, 2), sum)
c(stratum = or_s, crude = (crude[1, 1] * crude[2, 2]) / (crude[1, 2] * crude[2, 1]))
mantelhaen.test(st)                 # pooled OR with 95% CI and CMH test
# Woolf test of homogeneity of the stratum log-ORs (base R)
lor <- log(or_s); w <- 1 / apply(st, 3, function(t) sum(1 / t))
X2 <- sum(w * (lor - sum(w * lor) / sum(w))^2)
c(woolf_X2 = X2, df = dim(st)[3] - 1, p = pchisq(X2, dim(st)[3] - 1, lower.tail = FALSE))
```

```
OUTPUT E2.6-b — executed by Muse (R 4.3.3, local extraction): stratum ORs 2.667 / 6.000; crude 4.267; MH 4.4375 (2.188–9.001); CMH p 4.0e-05; Woolf p 0.281
```

1. Estimate within each stratum: 2.67 and 6.00.
2. Pool: OR_MH = 4.4375 (95% CI (2.188, 9.001)). It lies between the two stratum values, as a weighted summary must.
3. Compare with the crude OR 4.267 and check homogeneity (Woolf p = 0.281). Stratum ORs of 2.67 and 6.00 are far apart in size. With these small strata the test may still be inconclusive, so report both stratum ORs whether or not you pool.

**Picture it.** The MH estimate is a fair judge averaging scores from several heats of a race, giving the bigger, more informative heats more weight.

**Where the picture breaks.** If the heats measured different things, so that the stratum ORs genuinely differ, an average hides the story. Report the strata separately.

> **Ask AI to draft it for you.**
> *Prompt:* "Write R code for two 2×2 tables that prints each stratum's odds ratio, the crude odds ratio, the Mantel–Haenszel odds ratio with its 95% CI, and a test of whether the stratum odds ratios are equal."
> *Read the draft before running it:*
> - Are the stratum ORs printed **before** the pooled one?
> - Is a homogeneity test reported with its result, not skipped?
> - Hand check: stratum 1 = (10 × 40)/(30 × 5) = 2.67. If the draft prints 0.375, it has inverted the table.

**Try 1.** Stratum ORs are 0.5 and 4.0. Report a single MH OR?
<details><summary>Answer</summary>No. The association reverses direction between strata (effect modification), so report the stratum ORs separately.</details>

**Quick check.** Mantel–Haenszel assumes… equal stratum sizes · no confounding · similar ORs across strata · a rare outcome in every stratum
<details><summary>Answer</summary>similar ORs across strata.</details>

**One-minute summary.** Pool stratum tables with MH weights. Compare crude and adjusted ORs, reading a gap as a warning rather than proof. Check homogeneity before pooling. Next, E2.7 replaces stratification with a model.

**Where this goes next:** ahead to E2.7.2 Coefficients.

**Reading:** PSU STAT 504 Lesson 5, "Three-way tables" (Cochran–Mantel–Haenszel).

---

# E2.7 Logistic Regression

Topic 7 of 56 · E2.LO3 · Builds on E2.6 · ◀ E2.6 · E2.8 Predicted Probabilities ▶

Study time: 110 min

**Companion slides for Topic E2.7 (Logistic Regression):** [slides (PDF)](slides/topics/E2/E2_7/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_7/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

**Dataset banner — the course-completion file** (E2.7–E2.10, E2.13). 400 students: whether each completed the course (1/0), the number of support sessions attended, and their tutorial group (A or B, with A as the reference). 159 completed and 241 did not. Provenance: FlippedStat teaching file, generated with documented seed 2483 (runs/gen_seed2483.R; see Part C). Claims cover this file, not CUHK.

```r
# E2.7-a  Fit the spine model once; every later course-model number comes from here
course <- read.csv("course_completion.csv")          # data file: seed 2483 (see Part C)
course$group <- factor(course$group, levels = c("A", "B"))
stopifnot(nrow(course) == 400, sum(course$complete) == 159)
fit0 <- glm(complete ~ 1, family = binomial, data = course)
fit  <- glm(complete ~ sessions + group, family = binomial, data = course)
summary(fit)$coefficients                            # b, SE, z, p (incl. intercept SE)
cbind(OR = exp(coef(fit)), exp(confint.default(fit)))  # Wald 95% CIs
exp(confint(fit))                                    # profile-likelihood CIs, for comparison
exp(10 * coef(fit)["sessions"])                      # OR for 10 extra sessions
```

```
OUTPUT E2.7-a — executed by Muse (R 4.3.3, local extraction): intercept −3.178 (SE 0.343); sessions 0.2505 (SE 0.0255), OR 1.285 (Wald 1.222–1.350); group B 0.094 (SE 0.250), OR 1.099 (0.673–1.794); null dev 537.588, resid dev 392.631; OR for 10 sessions 12.24. Profile CIs (exp(confint(fit))): intercept (0.021, 0.079); sessions (1.225, 1.353); group B (0.673, 1.797) — agree with the Wald CIs to 2 dp; Wald CIs govern the lesson
```

## E2.7.1 Logit Link · Fundamental · 35 min

Stratification handles one extra variable at a time. A model handles several together. In the course file, completion rises with sessions attended. A probability cannot exceed 1, but a straight line fitted to probabilities eventually would. Logistic regression fixes this by modelling a stretched scale:

$$\operatorname{logit}(p) = \ln\frac{p}{1-p} = \beta_0 + \beta_1 x_1 + \dots + \beta_k x_k, \qquad p = \frac{1}{1 + e^{-(\beta_0 + \beta_1 x_1 + \dots)}}$$

The log-odds run over the whole real line, so the fitted curve for p stays inside (0, 1) whatever the predictors.
- The model is **linear on the log-odds scale and S-shaped on the probability scale**, bending towards 0 and 1 instead of crossing them.
- It is fitted by **maximum likelihood**: the coefficients that make the observed pattern of completions most probable, not least squares.
- Its coefficients are log-odds ratios, which must be exponentiated before they can be read as E2.3.4's odds ratios (E2.7.3).

### Worked example — the course file on two scales

1. Anchor in the data: 159 of 400 completed, 39.75%, about 40%.
2. On the log-odds scale the fitted group-A line is −3.18 + 0.250 × sessions, a straight line.
3. On the probability scale the same model is an S-curve: about 0.13 at 5 sessions and 0.46 at 12 (E2.8-a gives the exact values).

**Picture it.** The logit is a funhouse mirror that stretches the cramped ends of the probability scale, so that a ruler can lie straight along it.

**Where the picture breaks.** Decisions live in the normal mirror. Back on the probability scale the straight ruler bends into an S, so always convert back before interpreting.

### Worked example — one binary predictor: honours on a résumé

You met the résumé field experiment in Week 12.6.3 (Bertrand & Mullainathan, 2004): fictitious résumés sent to real job adverts, with the name used as a randomised signal. The outcome Yᵢ = 1 if résumé *i* received a callback. With honours as the only predictor, the published fit is:

$$\ln\frac{p}{1-p} = -2.4998 + 0.8668 \times \text{honours}$$

1. Without honours: p̂ = 1/(1 + e^{2.4998}) = 0.0759 (plan: 0.076), about 8 callbacks per 100.
2. With honours: η = −2.4998 + 0.8668 = −1.6330, so p̂ = 0.1634 (plan: 0.163).
3. Read it carefully: honours carry some signal about callbacks. E2.7.4 adds other attributes before drawing any conclusion.

**Interactive — the fitted course model.** The sliders start at the fitted values b₀ = −3.18 and b₁ = 0.250 (group A), showing P(complete) against sessions. If you move them, the caption changes to "your model, not the fitted one". This keeps the fitted curve and a learner's experiment from being confused.

> **Extension — Python cross-check (optional; not counted in study time).** Fit the same model with `statsmodels.formula.api.logit("complete ~ sessions + C(group, Treatment('A'))", data)`. Compare every coefficient and SE with E2.7-a to three decimal places. Python is a cross-check here, never the source of a lesson number.

**Try 1.** logit(p) = 0. p?
<details><summary>Answer</summary>p = 0.5, because odds e⁰ = 1.</details>

**Quick check.** Logistic regression models a linear function of… the probability · the odds · the log-odds · the outcome y
<details><summary>Answer</summary>the log-odds.</details>

**One-minute summary.** The model is linear in log-odds and S-shaped in probability, and it is fitted by maximum likelihood. Next, reading its coefficients one at a time.

**Where this goes next:** back to 12.3.2 Confusion Matrix · back to 12.6.3 (the résumé experiment) · ahead to E2.7.2 Coefficients.

**Reading:** OIS 4e §9.5 (logistic regression).

## E2.7.2 Coefficients · Fundamental · 20 min

Software prints a small table: intercept, sessions, group B. Before quoting any of it, give each number a sentence saying what it means and which scale it lives on.
- **b₁ (sessions)** is the change in log-odds of completion per extra session, *holding group fixed*. This is the same adjustment logic as multiple regression in the core, moved to the log-odds scale.
- **b₂ (group B)** is the difference in log-odds between group B and the **reference** group A at the same number of sessions. A coefficient for B means nothing until the reader knows it is compared with A.
- **The intercept** is the fitted log-odds for group A at 0 sessions. It is rarely of interest in itself.

### Worked example — the course model

| Term | b | SE | OR = e^b | 95% CI for OR |
|---|---|---|---|---|
| intercept | −3.18 | 0.343 | — | — |
| sessions | 0.250 | 0.025 | 1.28 | 1.22–1.35 |
| group B (vs A) | 0.094 | 0.250 | 1.10 | 0.67–1.79 |

n = 400; 159 completions, 241 non-completions. The smaller outcome count, 159, governs how much any estimate can be trusted (E2.9.4). Figures are plan-verified; Muse confirms each against E2.7-a.

1. Sessions: +0.250 log-odds per extra session, holding group fixed (SE 0.025).
2. Group B: +0.094 log-odds against group A at the same sessions (SE 0.250, larger than the estimate itself).
3. For a lay reader, report the OR column (or, better, the probabilities in E2.8), never the b column.

**Picture it.** Log-odds coefficients are prices quoted in a foreign currency: correct, but you convert them before telling anyone what anything costs.

**Where the picture breaks.** Convert at the border. Odds ratios and predicted probabilities are the local currencies, so do not ask readers to do the exchange.

**Try 1.** The coefficient for "part-time job" is −0.5. Direction?
<details><summary>Answer</summary>Lower log-odds of completion for students with a part-time job, holding the other predictors fixed. OR = e^−0.5 ≈ 0.61.</details>

**Quick check.** A logistic coefficient of 0 means… p = 0 · OR = 1 (no association) · p = 0.5 · perfect fit
<details><summary>Answer</summary>OR = 1 (no association).</details>

**One-minute summary.** Coefficients are log-odds changes, one predictor at a time, holding the others fixed. Name the reference category. Next, exponentiate.

**Where this goes next:** back to 11.2 Multiple Regression · ahead to E2.7.3 Odds Ratios.

**Reading:** OIS 4e §9.5.

## E2.7.3 Odds Ratios · Fundamental · 15 min

Exponentiating converts a coefficient into an odds ratio. Each extra session multiplies the odds of completion by a fixed factor.

$$OR = e^{b}, \qquad OR_{k \text{ units}} = e^{k b} = (e^{b})^k$$

An OR of 1 means no association, above 1 higher odds, below 1 lower odds, as in E2.3.4.

### Worked example — convert

1. Sessions: e^0.250 = 1.28. Each extra session multiplies the odds of completion by 1.28, holding group fixed. That is a statement about odds, not probability.
2. Ten extra sessions: e^(10 × 0.2505) ≈ 12.24. The multipliers compound; it is **not** 10 × 28%.
3. Group B: e^0.094 ≈ 1.10. The odds of completion are about 1.10 times group A's at the same sessions, before uncertainty (E2.7.4).

**Picture it.** An OR is a multiplier on a lever: each extra unit pulls the odds up by the same factor, so repeated units compound.

**Where the picture breaks.** Pulling the odds does not pull the probability evenly. Near 0 or 1 the probability barely moves however large the multiplier.

**Try 1.** b = −0.69. OR?
<details><summary>Answer</summary>e^−0.69 ≈ 0.50: the odds are roughly halved per unit.</details>

**Quick check.** b = 0.250 per session. OR for 5 extra sessions? 1.26 · e^1.252 ≈ 3.50 · 5 × 1.28 · 1.28
<details><summary>Answer</summary>e^(5 × 0.2505) = e^1.252 ≈ 3.50.</details>

**One-minute summary.** OR = e^b. Effects multiply on the odds scale, so k units give e^{kb}. ORs are not probability ratios. Next, their intervals.

**Where this goes next:** back to E2.3.4 Odds Ratio · ahead to E2.7.4 Confidence Intervals.

**Reading:** IMS §9.2 (log-odds).

## E2.7.4 Confidence Intervals · Intermediate · 30 min

Group B's OR of 1.10 sounds like a small advantage. Its interval decides what may honestly be concluded. Build it where the coefficient lives, on the log-odds scale, as a Wald interval, then exponentiate both ends:

$$b \pm 1.96\,SE \;\Rightarrow\; \big(e^{\,b-1.96SE},\; e^{\,b+1.96SE}\big)$$

The OR interval is asymmetric around the estimate. It excludes 1 exactly when the evidence against no association is clear at the 5% level.

### Worked example — group B

1. Log scale: 0.094 ± 1.96 × 0.250 = (−0.396, 0.584).
2. Exponentiate: (0.67, 1.79).
3. Read it: the interval includes 1. The data are compatible with lower, equal or higher odds in group B, so no clear difference can be claimed. For sessions, 1.22–1.35 comfortably excludes 1.

**Figure.** A forest plot of both ORs on a logarithmic axis. Equal multiplicative distances look equal there, and the reference line at 1 sits in the middle.

**Picture it.** Building on the log scale and converting back is like measuring a road on a flat map and projecting it onto the globe: the two ends come out unequal.

**Where the picture breaks.** A *symmetric* interval around an OR is a red flag for a calculation error, because exponentiation cannot preserve symmetry.

### Worked example — the résumé model: from coefficient to probabilities

In the published multi-attribute résumé model, the coefficient for a name read as White (against one read as Black) is b = 0.4429 with SE 0.1080. For one fixed profile, the fitted callback probabilities are 0.0835 (name read as White) and 0.0553 (name read as Black), with every other attribute held fixed.

```r
# E2.7-b  Résumé and honours figures, recomputed from the published coefficients
b <- 0.4429; se <- 0.1080
round(c(OR = exp(b), lo = exp(b - 1.96 * se), hi = exp(b + 1.96 * se)), 3)
round(c(log_lo = b - 1.96 * se, log_hi = b + 1.96 * se), 3)
round(c(RR_profile = 0.0835 / 0.0553, RD_pts = 100 * (0.0835 - 0.0553)), 3)
plogis(c(no_honours = -2.4998, honours = -2.4998 + 0.8668))
```

```
OUTPUT E2.7-b — executed by Muse (R 4.3.3, local extraction): OR 1.557 (1.260–1.924); RR 1.51, RD 2.82 pts; p̂ 0.0759 vs 0.1634
```

1. OR = e^0.4429 ≈ 1.56, with 95% CI (1.26, 1.92) from (0.231, 0.655) on the log scale.
2. That is an odds ratio. For this profile the risk ratio is 0.0835/0.0553 ≈ 1.51, and the gap is about 2.8 callbacks per 100 applications.
3. What the experiment cannot say: which individual employers discriminated. It shows discrimination in aggregate, which is exactly why randomised aggregate evidence carries weight where individual cases are hard to prove.

> **Ask AI to draft it for you.**
> *Prompt:* "Write R code to fit a logistic regression of complete on sessions and group (reference A). Print n used, coefficients, SEs, odds ratios = exp(coefficient), and 95% CIs obtained by exponentiating the coefficient intervals. Say which group is the reference."
> *Read the draft before running it:*
> - Are the OR intervals exponentiated **coefficient** intervals, not ± on the OR scale?
> - Is the reference category named?
> - Is n the number of rows actually used after missing values were dropped?
> - Hand check: exp(0.094 ± 1.96 × 0.250) = (0.67, 1.79).

**Try 1.** b = 0.5, SE 0.2. 95% CI for the OR?
<details><summary>Answer</summary>0.5 ± 0.392 = (0.108, 0.892), giving (1.11, 2.44) around OR 1.65.</details>

**Quick check.** A 95% CI for an OR of (0.80, 2.10)… shows a significant effect · includes 1, so no clear evidence of association · is symmetric · is impossible
<details><summary>Answer</summary>includes 1, so no clear evidence of association.</details>

**One-minute summary.** Build on the log scale, exponentiate both ends. The interval is asymmetric and belongs on a log axis. An interval containing 1 means no clear evidence. Next, back to probabilities.

**Where this goes next:** ahead to E2.8.1 From Log-Odds to Probabilities · ahead to E2.13.2 Learner Reproduces It · ahead to E2.14.1.

**Reading:** Bertrand, M. & Mullainathan, S. (2004). Are Emily and Greg more employable than Lakisha and Jamal? *American Economic Review*, 94(4), 991–1013. OIS 4e §9.5.3.

---

# E2.8 Predicted Probabilities

Topic 8 of 56 · E2.LO3 · Builds on E2.7 · ◀ E2.7 · E2.9 Model Checking ▶

Study time: 50 min

**Companion slides for Topic E2.8 (Predicted Probabilities):** [slides (PDF)](slides/topics/E2/E2_8/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_8/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

```r
# E2.8-a  Profile probabilities with 95% CIs built on the log-odds scale
prof <- expand.grid(sessions = c(5, 10, 12, 15, 20), group = factor(c("A", "B"), levels = c("A", "B")))
pr <- predict(fit, newdata = prof, type = "link", se.fit = TRUE)
prof$eta <- pr$fit
prof$p   <- plogis(pr$fit)
prof$lo  <- plogis(pr$fit - 1.96 * pr$se.fit)
prof$hi  <- plogis(pr$fit + 1.96 * pr$se.fit)
round(prof[, -2], 3); prof$group
range(course$sessions)                      # are profiles inside the observed range?
```

```
OUTPUT E2.8-a — executed by Muse (R 4.3.3, local extraction): profiles 5/10/12/15/20: A 0.127/0.338/0.457/0.641/0.862, B 0.138/0.359/0.481/0.662/0.873; observed sessions range 0–20
```

## E2.8.1 From Log-Odds to Probabilities · Fundamental · 20 min

Managers do not think in log-odds, and neither do most readers. Give them probabilities for recognisable profiles: real numbers of sessions, in each group.

$$\hat\eta = b_0 + b_1 x_1 + \dots, \qquad \hat p = \frac{1}{1 + e^{-\hat\eta}}$$

- Go in stages, profile → η → p̂, checking each stage rather than trusting one black-box number.
- Show a range of profiles, few sessions to many, so readers see the curve rise.
- Give 95% intervals, built on the log-odds scale and converted, so they stay inside 0–1.
- Keep profiles inside the observed data. A "50-session student" is extrapolation.

### Worked example — profiles (group A / group B)

1. 5 sessions: η_A = −3.178 + 0.2505 × 5 ≈ −1.925, so p̂_A ≈ 0.13. For group B, p̂_B ≈ 0.14. Completion is low either way, so early support matters more than group membership here.
2. 12 sessions: η_A = −3.178 + 3.006 = −0.172 ≈ −0.17, so p̂_A = 0.457 ≈ 0.46. For group B, p̂_B ≈ 0.48, near even odds for both.
3. Intervals: A: 5 → 0.127 (0.083–0.190), 12 → 0.457 (0.376–0.540); B: 5 → 0.138 (0.090–0.205), 12 → 0.481 (0.392–0.570).

**Picture it.** Predicted probabilities translate the model back into the language of the people who will use it.

**Where the picture breaks.** A translation cannot be more certain than the original. Keep the interval beside every probability.

**Try 1.** η = 1.0. p̂?
<details><summary>Answer</summary>1/(1 + e^−1) ≈ 0.73.</details>

**Quick check.** η = 0 corresponds to p̂ = 0 · 0.5 · 1 · e
<details><summary>Answer</summary>0.5.</details>

**One-minute summary.** Convert log-odds to probabilities for named, realistic profiles, with intervals. Next, why the same OR buys different gains at different baselines.

**Where this goes next:** ahead to E2.8.2 Effects Depend on the Baseline.

**Reading:** OIS 4e §9.5.

## E2.8.2 Effects Depend on the Baseline · Fundamental · 20 min

The same OR of 2 adds about 8 percentage points for one student and about 17 for another, depending only on where each started. On the probability scale, a fixed OR's effect depends on the baseline. It is small near 0 and 1, because probabilities cannot leave that range however hard the odds are pushed. It is largest in the middle: for OR 2 the maximum is at a baseline of

$$p_0 = \frac{1}{1+\sqrt{2}} \approx 41.4\%,$$

where the gain is 17.2 points.

- Report probabilities at stated baselines, and say whose baseline it is.
- Never describe an OR as a fixed probability or percentage-point change. Both readings smuggle in a baseline.
- This is also why effects can look different across groups on the probability scale (an apparent interaction) even when the model has no interaction term on the log-odds scale.

### Worked example — OR 2 at four baselines (the thread from E2.3.6)

| Baseline | 10% | 30% | 50% | 70% |
|---|---|---|---|---|
| With OR 2 | 18.2% | 46.2% | 66.7% | 82.4% |
| Gain (pts) | +8.2 | +16.2 | +16.7 | +12.4 |

At 30% this is the conversion you have now met four times: odds 0.429 → 0.857, risk 46.2%, RR 1.54, RD 16.2, NNT ≈ 6.2 (all from E2.3-a).

**Picture it.** A fixed OR is a fixed push on a swing. A swing near the bottom moves a lot; one near the top barely rises.

**Where the picture breaks.** A push is not a destination. Report where each swing started.

> **Ask AI to draft it for you.**
> *Prompt:* "Using the fitted logistic model `fit` in R, print predicted completion probabilities with 95% CIs for sessions = 5, 10, 15, 20 in each group, computing the CIs on the link scale and transforming them."
> *Read the draft before running it:*
> - Are the CIs transformed from the log-odds scale rather than ± on the probability scale (which can stray outside 0–1)?
> - Are all the profiles inside the observed range of sessions?
> - Hand check: group A at 12 sessions, η = −3.178 + 0.2505 × 12 = −0.172, so p̂ = 0.457.

**Try 1.** OR 3 at baseline 5%. New probability and RD?
<details><summary>Answer</summary>odds 0.0526 × 3 = 0.158 → p = 13.6%; RD ≈ +8.6 points.</details>

**Quick check.** A fixed OR produces the largest probability change when the baseline p is… near 0 · near 1 · any value equally · in the middle range (for OR 2, about 41%)
<details><summary>Answer</summary>in the middle range (for OR 2, about 41%).</details>

**One-minute summary.** Same OR, different probability gains: largest in the middle (41% for OR 2). Report probabilities at stated baselines. Next, does the model fit at all?

**Where this goes next:** back to E2.3.6 · ahead to E2.14.1 Converting an Odds Ratio to Risks at a Stated Baseline.

**Reading:** none beyond this page.

---
# E2.9 Model Checking

Topic 9 of 56 · E2.LO3 · Builds on E2.8 · ◀ E2.8 · E2.10 Classification ▶

Study time: 95 min

**Companion slides for Topic E2.9 (Model Checking):** [slides (PDF)](slides/topics/E2/E2_9/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_9/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

Revisit this topic whenever software reports an enormous coefficient with an enormous standard error.

## E2.9.1 Deviance · Intermediate · 25 min

Linear regression has SSE and R² to say how well it fits. Logistic regression has **deviance**, its distance from a perfect fit:

$$D = 2\big(\ell_{\text{saturated}} - \ell_{\text{model}}\big)$$

For ungrouped 0/1 data the saturated log-likelihood is 0, so D = −2ℓ_model.

- On the same data, a smaller deviance means a better fit.
- **Likelihood-ratio test** for nested models: the deviance drop is χ² with df equal to the number of extra parameters. It is logistic regression's version of the nested F test (11.5.2).
- **McFadden pseudo-R²** = 1 − ℓ_model / ℓ_null. It is a likelihood-improvement ratio, *not* variance explained. Values well below familiar R² can still belong to a useful model.

### Worked example — the course model

```r
# E2.9-a  Deviance, LR test, McFadden, and residuals for the course model
c(null_dev = fit$null.deviance, df_null = fit$df.null,
  resid_dev = fit$deviance, df_resid = fit$df.residual)
anova(fit0, fit, test = "Chisq")                  # LR chi-square on 2 df
1 - as.numeric(logLik(fit)) / as.numeric(logLik(fit0))   # McFadden
r_p <- residuals(fit, type = "pearson")
summary(r_p); sum(abs(r_p) > 3)                   # extreme Pearson residuals
ph <- fitted(fit); bins <- cut(ph, unique(quantile(ph, 0:10 / 10)), include.lowest = TRUE)  # ties in fitted values can merge bins
round(cbind(n = tapply(course$complete, bins, length),
            mean_pred = tapply(ph, bins, mean),
            observed = tapply(course$complete, bins, mean)), 3)  # binned check
```

```
OUTPUT E2.9-a — executed by Muse (R 4.3.3, local extraction): null dev 537.588, resid dev 392.631, LR χ² 144.96 (2 df, p 3.3e-32), McFadden 0.2696; 4 Pearson |r| > 3 (max 4.90); 10-bin table as in E2.9.1
```

1. Null deviance 537.6 on 399 df: the intercept-only model, giving every student the same probability.
2. Residual deviance 392.6 after adding sessions and group.
3. Drop = 145.0 = the LR χ² on **2 df**, because two parameters were added. p = 3.3e-32, far below 0.001. McFadden = 1 − 392.6/537.6 = 0.27, a likelihood ratio, not 27% of variance explained.

**Picture it.** Deviance is a "distance from perfect" odometer. Useful predictors wind it back, and the amount wound back is itself a test statistic.

**Where the picture breaks.** Winding back a little with many predictors may just be overfitting. Judge the drop against the df spent.

**Try 1.** Adding one predictor drops the deviance by 6.2. p?
<details><summary>Answer</summary>χ² = 6.2 on 1 df, p ≈ 0.013 (`pchisq(6.2, 1, lower.tail = FALSE)`).</details>

**Quick check.** Comparing nested logistic models uses… the likelihood-ratio χ² (deviance difference) · an F test on residual sums of squares · a paired t test on fitted values · the change in R²
<details><summary>Answer</summary>the likelihood-ratio χ² (deviance difference).</details>

**One-minute summary.** Deviance is distance from a saturated fit, −2ℓ for 0/1 data. Use the LR test for nested models, with df equal to the parameters added. Pseudo-R² is not R². Next, where the misfit sits.

**Where this goes next:** back to 11.5.2 Nested F Test · ahead to E2.9.2 Residuals.

**Reading:** none beyond this page.

## E2.9.2 Residuals · Intermediate · 20 min

Deviance gives one number for the whole fit. Residuals show *where* the misfit sits. For a 0/1 outcome every raw residual is either 1 − p̂ or −p̂, so a residual plot forms two bands by construction, not by failure.

$$r^{P}_i = \frac{y_i - \hat p_i}{\sqrt{\hat p_i(1-\hat p_i)}}$$

- Pearson and deviance residuals put the misfit on a roughly standard scale. Very large values flag cases worth inspecting.
- Do not read single binary residuals as you would linear ones: one student's 0 or 1 is mostly luck. Patterns appear only when cases are grouped.
- **Binned residuals:** sort cases by p̂, cut them into bins, and compare each bin's observed rate with its mean prediction, keeping the bin counts visible (E2.9-a, last table).
- Also look for **leverage**: unusual predictor values that pull the curve towards themselves.

### Worked example — the course model

1. Pearson residuals: completers have r > 0 (y = 1 > p̂); non-completers have r < 0. The two bands follow from the formula.
2. Extremes: 4 cases have |r| > 3.
3. Binned check: bin by bin, the observed rates sit near the mean predictions (n 45/44/38/36/46/37/38/37/43/36; mean predicted 0.049/0.090/0.142/0.198/0.310/0.440/0.552/0.669/0.775/0.853; observed 0.067/0.045/0.158/0.222/0.283/0.514/0.474/0.703/0.791/0.833). This is an in-sample check only.

> **Extension — the two conditions of logistic regression, on the résumé experiment** (optional; not counted in study time)
>
> (1) Outcomes are independent of one another. (2) Each predictor is linear in the log-odds, holding the others fixed. In the résumé experiment, independence is plausible because résumé attributes were randomly assigned. Linearity is checked by grouping résumés into buckets by predicted probability and comparing each bucket's observed callback rate (with its 95% interval) with the diagonal. In the published diagnostics every bucket's interval contains the line y = x, so the fit looks reasonable. With 4,870 résumés there is enough data to see this; with 40 there would not be.

**Interactive (seed 22, shared with E2.10.4).** Choose a scenario: *correct model*, *missing curvature* or *new population with a lower base rate*. The widget draws simulated data and shows the calibration plot and binned residuals with ±2 SE bars. Numbers come from a randomised draw (seed 22), not from the course file.

**Try 1.** Binned residuals are positive at low and high predicted probabilities and negative in the middle. What does that suggest?
<details><summary>Answer</summary>Curvature the model is missing: a predictor's relationship with the log-odds is not linear. Try a squared term or a spline.</details>

**Quick check.** For binary outcomes, a useful residual plot is… the raw residual against x · binned residuals against predicted probability · a QQ-plot of y · a histogram of y
<details><summary>Answer</summary>binned residuals against predicted probability.</details>

**One-minute summary.** Binary residuals form two bands by construction. Standardise before judging extremes. Check fit in bins, with counts. Next, a fit that is too perfect.

**Where this goes next:** back to 10.5 Residual Plots · ahead to E2.10.4 Calibration.

**Reading:** OIS 4e §9.5.4 (diagnostics); IMS §26.1.

## E2.9.3 Separation · Extension · 20 min

Software reports an odds ratio of 4 × 10⁹ with a standard error of 3,000. Nothing crashed: the data have **separated**. A predictor perfectly sorts the outcome in this dataset, so the maximum-likelihood estimate is infinite. The software stops at an arbitrary huge value with a huge SE. Neither number is a finding.

- Symptoms: absurd coefficients, giant SEs, and warnings such as "fitted probabilities numerically 0 or 1 occurred", which users too often ignore.
- Remedies, roughly in order of preference: penalised likelihood (Firth), exact methods, merging categories where that is meaningful, or reporting the perfect split as counts.
- Common causes: small samples, sparse categories, or **leakage**, a predictor recorded after the outcome.

### Worked example — a perfect split

```r
# E2.9-b  Complete separation: every student with > 10 sessions completes
sep <- data.frame(sessions = 1:20, complete = as.integer(1:20 > 10))
fs <- glm(complete ~ sessions, family = binomial, data = sep)   # expect warnings
summary(fs)$coefficients
table(sessions_over_10 = sep$sessions > 10, complete = sep$complete)
```

```
OUTPUT E2.9-b — executed by Muse (R 4.3.3, local extraction): separation: intercept −433.39 (SE 273,195.8), sessions b 41.275 (SE 25,989.2); perfect split 10/0 vs 0/10
```

1. Every student with more than 10 sessions completed and none with 10 or fewer did. A vertical boundary at 10 separates the outcomes.
2. The fit returns a coefficient of 41.275 with SE 25,989.2. Both are artefacts of where the algorithm stopped.
3. The honest report is the 2 × 2 count table: "10 of 10 above the boundary, 0 of 10 at or below".

**Picture it.** A perfectly sorted pile of marbles has an infinitely steep boundary, because no finite steepness sorts them better.

**Where the picture breaks.** Real data rarely sort perfectly. When they do, check whether *you* sorted them, for example with a variable recorded after the outcome.

**Try 1.** An OR of 10⁸ for "withdrawal form submitted". Diagnosis?
<details><summary>Answer</summary>Separation via leakage: submitting a withdrawal form is part of not completing. Remove the predictor.</details>

**Quick check.** A huge coefficient with a huge SE suggests… separation · a strong effect · good fit · small deviance
<details><summary>Answer</summary>separation.</details>

**One-minute summary.** Separation sends estimates to infinity. Spot it by huge b with huge SE. Penalise, merge or report counts. Next, its milder cousin.

**Where this goes next:** ahead to E2.9.4 Sparse Cells.

**Reading:** Heinze, G. & Schemper, M. (2002). A solution to the problem of separation in logistic regression. *Statistics in Medicine*, 21, 2409–2419.

## E2.9.4 Sparse Cells · Extension · 20 min

A faculty with 6 students, all completers. A commute category with 3 students. Cells that small cannot support the estimates asked of them, and they invite **quasi-separation**. A working guide is **events per variable (EPV)**: the smaller outcome count divided by the number of parameters fitted, which should be at least about 10.

- Merge rare categories meaningfully: groups you would defend as similar *before* seeing outcomes.
- Use fewer predictors chosen in advance, or penalisation that shrinks unstable coefficients.
- Report the cell counts, so readers see how little evidence a striking estimate rests on.

### Worked example — EPV check

```r
# E2.9-c  Events per variable
events <- min(table(course$complete))   # smaller outcome count
c(events = events, EPV_2 = events / 2, EPV_14 = events / 14, max_params = floor(events / 10))
```

```
OUTPUT E2.9-c — executed by Muse (R 4.3.3, local extraction): events 159, EPV_2 79.5, EPV_14 11.36, max params 15
```

1. Smaller outcome count = min(159, 241) = 159.
2. Two predictors: EPV = 159/2 ≈ 79, comfortably above 10.
3. Adding faculties and interactions to reach 14 parameters: 159/14 ≈ 11.4, close to the guide. The intervals widen and the estimates become less stable.

**Picture it.** Sparse cells are tasting a dish from a single spoonful: confident verdicts from almost no evidence.

**Where the picture breaks.** Merging categories pools spoonfuls. You lose detail, but get a more reliable taste of the groups you keep.

**Try 1.** 40 events, 8 parameters. EPV?
<details><summary>Answer</summary>5, well below 10. Simplify the model or penalise.</details>

**Quick check.** EPV below about 10 suggests… unstable estimates · a great model · no need for CIs · separation always
<details><summary>Answer</summary>unstable estimates.</details>

**One-minute summary.** Sparse cells destabilise estimates. Keep EPV at about 10 or more, counting parameters. Merge meaningfully, penalise, and report counts. Next, from fitting to deciding.

**Where this goes next:** back to 11.5.4 Overfitting · ahead to E2.10.1 Threshold.

**Reading:** none beyond this page.

---

# E2.10 Classification

Topic 10 of 56 · E2.LO4 · Builds on E2.9 · ◀ E2.9 · E2.11 Counts and Rates ▶

Study time: 125 min

**Companion slides for Topic E2.10 (Classification):** [slides (PDF)](slides/topics/E2/E2_10/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_10/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

**Bridge from Week 12.** Week 12 met thresholds and confusion matrices on a different file with a very different base rate. The ideas transfer; the numbers do not. Every number here belongs to one of three named sources:
- **Course model:** n = 400, base rate 39.75%. Its figures come from R.
- **Illustrative 1,000:** the cost example.
- **Widget draw:** seed 71.

```r
# E2.10-a  Course model: confusion matrices at two thresholds, ROC and AUC (in-sample)
ph <- fitted(fit); y <- course$complete
cm <- function(t) { pred <- as.integer(ph >= t)
  TP <- sum(pred == 1 & y == 1); FP <- sum(pred == 1 & y == 0)
  FN <- sum(pred == 0 & y == 1); TN <- sum(pred == 0 & y == 0)
  c(t = t, TP = TP, FP = FP, FN = FN, TN = TN,
    sens = TP / (TP + FN), spec = TN / (TN + FP), PPV = TP / (TP + FP),
    acc = (TP + TN) / length(y)) }
round(rbind(cm(0.5), cm(0.2)), 3)
c(base_rate = mean(y), always_no_acc = mean(y == 0))
auc <- function(s, y) { r <- rank(s); n1 <- sum(y == 1); n0 <- sum(y == 0)
  (sum(r[y == 1]) - n1 * (n1 + 1) / 2) / (n1 * n0) }   # Mann–Whitney form
auc(ph, y)
```

```
OUTPUT E2.10-a — executed by Muse (R 4.3.3, local extraction): t = 0.5: TP 108, FP 46, FN 51, TN 195; sens 0.679, spec 0.809, PPV 0.701, acc 0.757; t = 0.2: TP 146, FP 106, FN 13, TN 135; sens 0.918, spec 0.560; base rate 0.3975; AUC 0.833
```

## E2.10.1 Threshold · Fundamental · 35 min

The model says a student has a 0.32 probability of *not* completing. Should the student-support team contact them? That is a decision, and it needs a threshold chosen for a reason. 0.5 is a software default, not a law of nature. The right threshold depends on what each kind of error costs.

If a missed at-risk student costs C_FN and a needless contact costs C_FP, act when the predicted risk exceeds

$$t^* = \frac{C_{FP}}{C_{FP} + C_{FN}}.$$

With C_FN = 5 and C_FP = 1, t* = 1/6 ≈ 0.17: act once the risk passes about one in six.

- The arithmetic assumes **calibrated** probabilities: groups predicted at 30% really do fail about 30% of the time (E2.10.4).
- State the threshold *and* the cost ratio behind it, so others can challenge the values instead of guessing them.

### Worked example — costs

1. A missed at-risk student who then drops out: cost 5.
2. A support call to a student who would have completed anyway: cost 1.
3. Threshold on P(not complete) = 1/(1 + 5) ≈ 0.17, far below the default 0.5. E2.10.5 shows the expected-cost curve.

**Picture it.** A threshold is the height of the bar in a high jump. The athletes (the probabilities) do not change when you move it; only who clears it does.

**Where the picture breaks.** Where to set the bar is a policy choice about costs and capacity, not a statistical one the model can make for you.

**Interactive (randomised draw, seed 71).** A simulated population of 1,000 with a generating base rate of 10%. In the default draw, 96 are positives (9.6%). Move the threshold and watch the confusion matrix and ROC point. At t = 0.5 the draw gives TP 84, FP 137, FN 12, TN 767: accuracy 0.851 against 0.904 for "always no", precision 0.38, recall 0.88, AUC 0.941. These are draw values, not course-model values. A new seed gives different numbers.

**Try 1.** C_FP = 2, C_FN = 2. Threshold?
<details><summary>Answer</summary>2/(2 + 2) = 0.5. Equal costs give the default.</details>

**Quick check.** Lowering the threshold usually… raises both recall and precision · lowers recall, raises precision · changes p̂ · raises recall, lowers precision
<details><summary>Answer</summary>raises recall, lowers precision.</details>

**One-minute summary.** Choose the threshold from the costs of the two errors. 0.5 is a default. Cost-based thresholds need calibrated probabilities. Next, counting what a threshold does.

**Where this goes next:** back to 12.3.1 Thresholds · ahead to E2.10.5 Costs of Errors · ahead to E3.10.1 Choosing a Threshold From a Cost Ratio.

**Reading:** none beyond this page.

## E2.10.2 Confusion Matrix · Fundamental · 15 min

A threshold is a promise about trade-offs. The confusion matrix is where you count whether it was kept. **Note the positive class:** here the course model predicts *completion*, the reverse of E2.10.1's at-risk flag, so check which outcome is being flagged before comparing numbers.

Report together:
- **sensitivity** TP/(TP + FN) and **specificity** TN/(TN + FP);
- **PPV** TP/(TP + FP);
- the **base rate**.

Never report accuracy alone. "Predict the majority class for everyone" already scores 60% here (241/400), and in a rare-event problem it can look excellent.

### Worked example — predicting completion, in-sample

| t = 0.5 | actual complete | actual not |
|---|---|---|
| predicted complete | TP 108 | FP 46 |
| predicted not | FN 51 | TN 195 |

1. Sensitivity 108/159 = 0.68; specificity 195/241 = 0.81; PPV 108/154 = 0.70. Base rate 159/400 = 39.75%.
2. At t = 0.2: sensitivity 0.918, specificity 0.560 (the source stated 0.91 and 0.54 without counts). One dial, two opposing readings.
3. These counts are in-sample and flatter the model. Held-out figures come in E2.13 (E2.13-a, cross-validated).

**Picture it.** One confusion matrix is one frame of a film; the ROC curve is the whole film.

**Where the picture breaks.** Decision-makers act on one frame, the threshold they will actually use. Show them that frame's counts.

**Try 1.** TP 40, FN 10, FP 30, TN 120. Sensitivity and PPV?
<details><summary>Answer</summary>Sensitivity 40/50 = 0.80; PPV 40/70 = 0.57.</details>

**Quick check.** Which should accompany a confusion matrix? only accuracy · the seed · the base rate · R²
<details><summary>Answer</summary>the base rate.</details>

**One-minute summary.** Build the matrix at a stated threshold, with the positive class named. Report several metrics and the base rate. Prefer held-out data. Next, every threshold at once.

**Where this goes next:** back to 12.3.2 Confusion Matrix · ahead to E2.10.3 ROC and AUC.

**Reading:** ISL (James et al., 2nd ed.) §4.4.2.

## E2.10.3 ROC and AUC · Intermediate · 15 min

Rather than choose one threshold blind, plot them all. The **ROC curve** plots sensitivity against the false-positive rate (1 − specificity) across every threshold. The **AUC** is the probability that a randomly chosen positive scores higher than a randomly chosen negative, which is exactly the Mann–Whitney statistic you met in E1.

- The diagonal is useless: sensitivity bought by flagging at random. The top-left corner is perfect.
- AUC measures **ranking** (discrimination), not calibration.
- Choose the operating point by costs and capacity, *after* the curve shows the options.

### Worked example — the course model

1. AUC = 0.833 (the source stated 0.836, to be compared). Read it as: a random completer outscores a random non-completer about that often.
2. Mark t = 0.5 and t = 0.2 on the curve. The second sits further right and higher: more completers caught, more false alarms.
3. Nearer the corner is not automatically better for a support team. Their costs decide (E2.10.5).

**Picture it.** AUC is a tournament: pair every positive with every negative and count how often the model ranks the positive higher.

**Where the picture breaks.** Winning the ranking tournament does not make the scores honest. A model can rank perfectly while calling every chance twice too high.

**Try 1.** AUC = 0.5. Interpretation?
<details><summary>Answer</summary>No discrimination: the model ranks positives above negatives no better than a coin.</details>

**Quick check.** AUC measures… discrimination (ranking) · calibration · accuracy at 0.5 · cost
<details><summary>Answer</summary>discrimination (ranking).</details>

**One-minute summary.** The ROC curve shows every threshold. AUC summarises ranking only. Choose the operating point by costs. Next, the question AUC cannot answer.

**Where this goes next:** ahead to E2.10.4 Calibration · ahead to E3.10.2 Calibration of Ensemble Models.

**Reading:** Altman, D. G. & Bland, J. M. (1994). Diagnostic tests 3: receiver operating characteristic plots. *BMJ*, 309, 188.

## E2.10.4 Calibration · Intermediate · 25 min

The model says 30% for a group of students. Do about 30% of them actually not complete? That is **calibration**: predicted probabilities matching observed frequencies, group by group. Check it with a calibration plot. Bin by prediction, then plot each bin's observed rate against its mean prediction, against the diagonal, with the bin counts shown.

- Good AUC with poor calibration is common, because ranking is easier than getting each group's percentage right.
- Recalibrate on validation data if needed (logistic recalibration or isotonic regression), then re-check on fresh data.
- Cost-based thresholds need calibration, because their arithmetic treats p̂ as a real frequency.

### Worked example — the course model, in-sample

```r
# E2.10-b  Decile calibration (in-sample) and 10-fold cross-validated AUC, seed 2101
dec <- cut(ph, unique(quantile(ph, 0:10 / 10)), include.lowest = TRUE)
round(cbind(n = tapply(y, dec, length), mean_pred = tapply(ph, dec, mean),
            observed = tapply(y, dec, mean)), 3)
set.seed(2101); folds <- sample(rep(1:10, length.out = nrow(course)))
cv_p <- numeric(nrow(course))
for (k in 1:10) { m <- glm(complete ~ sessions + group, binomial, data = course[folds != k, ])
  cv_p[folds == k] <- predict(m, course[folds == k, ], type = "response") }
c(auc_in_sample = auc(ph, y), auc_cv10 = auc(cv_p, y))
```

```
OUTPUT E2.10-b — executed by Muse (R 4.3.3, local extraction): decile table as in E2.10.4; 10-fold CV AUC 0.823 (seed 2101), in-sample AUC 0.833
```

1. Up to ten bins by predicted probability (fitted values tie, because sessions are whole numbers, so some bins may merge); keep every bin count visible.
2. Compare: mean predicted 0.049/0.090/0.142/0.198/0.310/0.440/0.552/0.669/0.775/0.853 against observed 0.067/0.045/0.158/0.222/0.283/0.514/0.474/0.703/0.791/0.833 by decile (n 45/44/38/36/46/37/38/37/43/36). Points above the diagonal mean the model under-predicts there; points below mean it over-predicts.
3. Ten-fold cross-validated AUC = 0.823 against in-sample 0.833. The gap is the optimism of judging a model on the data it was fitted to.

**Picture it.** Calibration is a forecaster's honesty: of all the days she said "30% chance of rain", did it rain on about 30%?

**Where the picture breaks.** A forecaster can rank rainy days well and still exaggerate every number. Ranking and honesty are different virtues.

**Interactive (seed 22, shared with E2.9.2).** The scenario *new population, lower base rate* shows the commonest real failure. Ranking survives, but every prediction is too high, so the points sit below the diagonal.

**Try 1.** A bin's mean prediction is 0.6 but its observed rate is 0.35. Problem?
<details><summary>Answer</summary>Over-prediction (poor calibration) in that range. Recalibrate on validation data before using cost-based thresholds.</details>

**Quick check.** Which statement is correct? An AUC of 0.85 guarantees calibration · a calibrated model must have AUC > 0.85 · calibration and AUC are the same property · AUC measures ranking; calibration asks whether probabilities match observed rates
<details><summary>Answer</summary>AUC measures ranking; calibration asks whether probabilities match observed rates.</details>

**One-minute summary.** Calibrated means predicted ≈ observed, bin by bin. Show it against the diagonal with counts. Check again on new data. Next, prices on the two errors.

**Where this goes next:** back to 13.6.2 Confidence Survey (calibrating your own confidence) · ahead to E3.10.2 Calibration of Ensemble Models.

**Reading:** scikit-learn User Guide §1.16 "Probability calibration".

## E2.10.5 Costs of Errors · Intermediate · 25 min

Calibration makes the probabilities trustworthy; costs decide what to do with them. Missing a student who drops out costs a lost place and a wasted year. A false alarm costs a phone call. State those unequal prices openly:

$$\text{Expected cost}(t) = C_{FN}\cdot FN(t) + C_{FP}\cdot FP(t)$$

Choose the t that minimises it.
- Costs can be money, staff time, capacity or harm. Agree them with the people who bear them; do not invent them at the keyboard.
- Run a sensitivity analysis on the cost ratio. If the best threshold barely moves, the decision is robust; if it swings, say so.
- Report the consequences: how many flagged, how many missed, at what expected cost.

### Worked example — two thresholds, 1,000 students (illustrative)

1. In an illustrative 1,000 students at t = 0.5: FN 60, FP 40, so the expected cost is 5 × 60 + 1 × 40 = **340 units**. This is the same illustrative figure as in E2.10.1's cost curve, deliberately reused.
2. On the course model, the expected-cost curve for flagging non-completion, in-sample:

```r
# E2.10-c  Expected cost against threshold on P(not complete), course model (in-sample)
risk <- 1 - ph; t_grid <- seq(0.05, 0.95, by = 0.01)
cost <- sapply(t_grid, function(t) { flag <- risk >= t
  5 * sum(!flag & y == 0) + 1 * sum(flag & y == 1) })
c(t_best = t_grid[which.min(cost)], cost_best = min(cost),
  cost_at_0.5 = cost[t_grid == 0.5], theory = 1 / 6)
c(t_best_3to5 = t_grid[which.min(sapply(t_grid, function(t) { flag <- risk >= t
  5 * sum(!flag & y == 0) + 3 * sum(flag & y == 1) }))])
```

```
OUTPUT E2.10-c — executed by Muse (R 4.3.3, local extraction): t_best 0.13 (cost 155; cost at 0.5 = 281; theory 1/6 ≈ 0.167); t_best_3to5 0.34
```

3. The minimum is at t = 0.13, near the theoretical 1/6. The curve is fairly flat nearby, so small threshold changes are cheap. If a false alarm costs 3 rather than 1, the best threshold moves *up*, to 0.34.

**Picture it.** Error costs are the weights on a decision's scale. Equal weights are themselves a choice with consequences, not a neutral default.

**Where the picture breaks.** With the wrong weights, a precise, well-calibrated model takes bad decisions very efficiently.

**Try 1.** You can contact only 100 students. How does that change the threshold?
<details><summary>Answer</summary>Capacity sets it: rank by predicted risk and contact the top 100. Report the implied threshold and the expected misses.</details>

**Quick check.** The cost-minimising threshold falls when… false positives become more costly · AUC rises · false negatives become more costly · n rises
<details><summary>Answer</summary>false negatives become more costly.</details>

**One-minute summary.** Expected cost = C_FN·FN + C_FP·FP. Minimise it, test its sensitivity to the cost ratio, and agree the costs with stakeholders. Next, a new outcome type: counts.

**Where this goes next:** back to E2.3.5 Number Needed to Treat · ahead to E3.10.1 Choosing a Threshold From a Cost Ratio.

**Reading:** scikit-learn User Guide §3.3 "Tuning the decision threshold".

---

# E2.11 Counts and Rates

Topic 11 of 56 · E2.LO5 · Builds on E2.10 · ◀ E2.10 · E2.12 Ordinal and Multinomial Outcomes ▶

Study time: 75 min

**Companion slides for Topic E2.11 (Counts and Rates):** [slides (PDF)](slides/topics/E2/E2_11/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_11/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

**Dataset banner — synthetic clinic visits.** Generated for FlippedStat in E2.11-a with seed 2111, so the generating truth is known. 600 students; off-campus residence; years followed (0.5–3); visits to the campus clinic. Claims cover this synthetic file, not the University Health Service.

```r
# E2.11-a  Generate the synthetic visits file (known truth) and fit Poisson models
set.seed(2111)
n <- 600
off <- rbinom(n, 1, 0.5)
years <- sample(c(0.5, 1, 2, 3), n, replace = TRUE)
frailty <- rgamma(n, shape = 0.6, rate = 0.6)          # mean 1: person-to-person spread
mu <- years * exp(log(0.8) + log(1.7) * off) * frailty # true rate ratio 1.7
visits <- rpois(n, mu)
clinic <- data.frame(visits, off, years)
round(tapply(clinic$visits / clinic$years, clinic$off, mean), 3)   # mean visits per year
p1 <- glm(visits ~ off, family = poisson, data = clinic)           # no offset
p2 <- glm(visits ~ off + offset(log(years)), family = poisson, data = clinic)
round(rbind(no_offset = exp(coef(p1)), offset = exp(coef(p2))), 3)
round(exp(confint.default(p2)), 3)
```

```
OUTPUT E2.11-a — executed by Muse (R 4.3.3, local extraction): mean visits/year on campus 0.774, off campus 1.406; RR no offset 1.735, with offset 1.666 (1.473–1.884)
```

## E2.11.1 Poisson Regression · Intermediate · 30 min

So far the outcome was yes or no. Now count instead: clinic visits per year, 0, 1, 2, … Linear regression can predict negative visits, which no student has ever made. Counts need a model that respects the floor at zero:

$$\ln E[Y] = \beta_0 + \beta_1 x, \qquad \text{rate ratio} = e^{\beta_1}$$

- The log link keeps every predicted mean positive.
- A rate ratio of 1.5 means 50% more expected visits, *multiplicatively*. It is not 1.5 extra visits and not 50 percentage points.
- Check overdispersion before trusting the SEs (E2.11.3).

### Worked example — off-campus students (synthetic)

1. Mean visits per year: on campus 0.774, off campus 1.406.
2. Fitted rate ratio (with offset): 1.666, 95% CI (1.473, 1.884). The truth built into the file is 1.70, so you can see whether the method recovers it.
3. Does the ratio of the two bar heights match the fitted coefficient? It should, because with one binary predictor and an offset the Poisson fit reproduces the two groups' rates.

**Picture it.** Poisson regression is logistic regression's cousin for counts: a log link instead of a logit, a rate ratio instead of an odds ratio, and the same exponentiate-the-coefficient habit.

**Where the picture breaks.** The same cautions travel with the cousin. Interpret on the multiplicative scale, and give the baseline rate beside every ratio.

**Interactive — Poisson probabilities.** Set λ and k. The widget shows the Poisson(λ) bars and, if you tick the overlay, a **Binomial(n, λ/n)** comparison, labelled as such. At λ = 3: P(X = 0) = 0.0498 and P(X ≥ 8) = 0.0119 (E2.11-d). In Excel, `=POISSON.DIST(0,3,FALSE)`.

> **Extension — Python cross-check (optional; not counted in study time).** Fit `statsmodels` `GLM(visits, X, family=Poisson(), offset=np.log(years))` on the exported synthetic file and compare the rate ratio with E2.11-a to three decimals. It is a cross-check, never a source.

**Try 1.** β = −0.223. Rate ratio? And β = 0.405?
<details><summary>Answer</summary>e^−0.223 ≈ 0.80 (20% fewer expected events); e^0.405 ≈ 1.50 (50% more). These are hand examples, not the clinic fit.</details>

**Quick check.** e^β in Poisson regression is a… probability · odds ratio · rate ratio · risk difference
<details><summary>Answer</summary>rate ratio.</details>

**One-minute summary.** A log link keeps counts positive, and e^b is a rate ratio. Check dispersion. Next, unequal observation time.

**Where this goes next:** back to 6.3.1 Rate Parameter · ahead to E2.11.2 Exposure and Offsets.

**Reading:** PSU STAT 504 Lesson 9 (Poisson regression).

## E2.11.2 Exposure and Offsets · Extension · 15 min

Student A made 4 visits over 2 years; student B made 3 in 6 months. Who visits more, and who visits more *often*? They are different questions. As rates, A makes 2 visits per year and B makes 6, so B is the frequent visitor despite the smaller count.

When exposure differs, model the rate by adding ln(exposure) as an **offset**: a term whose coefficient is fixed at 1, not estimated.

$$\ln E[Y_i] = \ln(t_i) + \beta_0 + \beta_1 x_i \iff \ln\frac{E[Y_i]}{t_i} = \beta_0 + \beta_1 x_i$$

Offsets also handle population size (cases per district) wherever the denominator of exposure varies. Without one, long-observed units look high-use simply for being watched longer.

### Worked example — rates, then the fitted comparison

1. A: 4 / 2 = 2 visits per year. B: 3 / 0.5 = 6 per year.
2. In the synthetic file: rate ratio without offset 1.735 against with offset 1.666. Exposure was assigned independently of residence, so the two should be similar. Had off-campus students been followed longer, the no-offset ratio would be inflated.

**Picture it.** An offset sets every runner's stopwatch to the same distance before comparing laps.

**Where the picture breaks.** Forgetting it compares a marathon with a sprint and credits the marathoner with more laps.

> **Ask AI to draft it for you.**
> *Prompt:* "Write R code for a Poisson GLM of `visits` on `off` with `offset(log(years))`. Print rate ratios exp(coef) with 95% CIs, the Pearson χ²/df dispersion, and state the reference group."
> *Read the draft before running it:*
> - Is the offset **log(years)**, not years?
> - Are the coefficients exponentiated into rate ratios with CIs?
> - Is the Pearson dispersion printed?
> - Hand check: one student's rate, visits / years.

**Try 1.** Why log the exposure for the offset?
<details><summary>Answer</summary>The model is on the log scale, and log(μ/t) = log μ − log t. So a log-exposure term with coefficient 1 turns a count model into a rate model.</details>

**Quick check.** An offset is used when… counts are large · units have different exposure times · the outcome is yes/no · n is small
<details><summary>Answer</summary>units have different exposure times.</details>

**One-minute summary.** Different exposure means modelling rates, with ln(exposure) as an offset fixed at 1. Next, counts that vary more than Poisson allows.

**Where this goes next:** back to E2.4.2 Prevalence and Incidence · ahead to E2.11.3 Overdispersion.

**Reading:** PSU STAT 504 Lesson 9 §9.3 "Modeling rate data".

## E2.11.3 Overdispersion · Extension · 20 min

A Poisson model assumes the variance equals the mean. Real counts usually vary more. People differ: a few students visit constantly and most rarely, and one mean cannot describe both. Under **overdispersion** the coefficients stay roughly right, but the SEs are too small, intervals too narrow and p-values too optimistic.

- Estimate the dispersion as φ̂ = Pearson χ² / df. Near 1 suits Poisson; well above 1 announces overdispersion.
- Quasi-Poisson multiplies the SEs by √φ̂. A negative binomial model represents the extra variance explicitly.
- Report φ̂ beside the model.

### Worked example — the synthetic visits

```r
# E2.11-c  Dispersion, quasi-Poisson, and (if available) negative binomial
y_rate <- clinic$visits
c(mean = mean(y_rate), var = var(y_rate), var_to_mean = var(y_rate) / mean(y_rate))
phi <- sum(residuals(p2, type = "pearson")^2) / p2$df.residual
c(pearson_dispersion = phi, se_multiplier = sqrt(phi))
q2 <- glm(visits ~ off + offset(log(years)), family = quasipoisson, data = clinic)
round(rbind(poisson = summary(p2)$coefficients["off", 1:2],
            quasi   = summary(q2)$coefficients["off", 1:2]), 4)
if (requireNamespace("MASS", quietly = TRUE)) {
  nb <- MASS::glm.nb(visits ~ off + offset(log(years)), data = clinic)
  print(round(c(RR_nb = exp(coef(nb)["off"]), theta = nb$theta), 3)) }
```

```
OUTPUT E2.11-c — executed by Muse (R 4.3.3, local extraction): mean 1.82, var 10.378, ratio 5.702; Pearson dispersion 3.825, √φ 1.956; Poisson coef 0.5102 (SE 0.0628), quasi-Poisson SE 0.1228
```

1. Raw spread: mean 1.82, variance 10.378, variance-to-mean ratio 5.702. This mixes exposure and groups, so it is only a first look.
2. Pearson dispersion 3.825, which conditions on each student's fitted mean. Quasi-Poisson SEs are multiplied by √φ̂ = 1.956.
3. The rate ratio is unchanged and the interval widens. Report both φ̂ and the widened interval.

> **Extension — the weekly-admissions widget and a theoretical check** (optional; not counted in study time)
>
> The widget simulates ten years (520 weeks) of weekly admissions. With week-to-week variability set to 0, the default draw (seed 3, a page-side draw) shows a mean of 4.00 and a variance of 3.79, a ratio of 0.95: close to Poisson. It records 0 weeks with 12 or more admissions. Poisson(4) predicts how many such weeks you should expect:
> ```r
> # E2.11-d  Poisson tail checks used by the widgets
> c(P0_lambda3 = dpois(0, 3), P_ge8_lambda3 = 1 - ppois(7, 3),
>   expected_weeks_ge12 = 520 * (1 - ppois(11, 4)))
> ```
> ```
> OUTPUT E2.11-d — executed by Muse (R 4.3.3, local extraction): P(X = 0 | λ = 3) 0.0498; P(X ≥ 8 | λ = 3) 0.0119; expected weeks ≥ 12 in 520 at λ = 4: 0.476
> ```
> Expected weeks ≥ 12 ≈ 0.476 (plan: 0.48 ≈ 0.5), so seeing none is unremarkable. Raise the variability slider and watch the tail fatten. That is overdispersion appearing.

**Try 1.** Pearson χ²/df = 1.1. Concern?
<details><summary>Answer</summary>Little. That is close to 1, so Poisson SEs are about right.</details>

**Quick check.** Overdispersion makes Poisson SEs… too large · exact · too small · zero
<details><summary>Answer</summary>too small.</details>

**One-minute summary.** Overdispersion means variance well above the mean. Unadjusted SEs are too small. Use quasi-Poisson or negative binomial, and report φ̂. Next, ordered categories.

**Where this goes next:** back to 6.3.3 Overdispersion Warning · ahead to E2.12.1 Proportional-Odds Model.

**Reading:** PSU STAT 504 Lesson 9 (overdispersion).

---

# E2.12 Ordinal and Multinomial Outcomes

Topic 12 of 56 · E2.LO5 · Builds on E2.11 · ◀ E2.11 · E2.13 Copilot Lab: A Completion Model ▶

Study time: 75 min

**Companion slides for Topic E2.12 (Ordinal and Multinomial Outcomes):** [slides (PDF)](slides/topics/E2/E2_12/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_12/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

Both subtopics keep their Extension tier. The core of the elective is complete without them, but the first one shows E2.3's odds machinery at work on ordered categories, and the second shows it on unordered ones.

## E2.12.1 Proportional-Odds Model · Extension · 35 min

Satisfaction scored 1–5 is ordered, but not equally spaced: the step from 1 to 2 need not equal the step from 4 to 5. Treating it as a number smuggles in an assumption. The **proportional-odds model** uses cumulative logits at each cut-point:

$$\operatorname{logit} P(Y \le k) = \theta_k - \beta x, \qquad k = 1, \dots, K-1$$

One β is shared by every cut. That sharing is the proportional-odds assumption. With this sign convention, e^β is the odds ratio for a *higher* rather than a lower category.

- The model respects the order without assuming equal spacing.
- Check the assumption cut by cut: fit a separate binary logit at each cut and compare the ORs.
- Report the predicted probability of each category for each group, so readers see the whole distribution shift.

### Worked example — satisfaction in two tutorial groups (illustrative counts)

| Satisfaction | 1 | 2 | 3 | 4 | 5 | n |
|---|---|---|---|---|---|---|
| Group A | 12 | 20 | 34 | 24 | 10 | 100 |
| Group B | 6 | 12 | 30 | 34 | 18 | 100 |

```r
# E2.12-a  Proportional odds by maximum likelihood in base R, plus cut-by-cut ORs
A <- c(12, 20, 34, 24, 10); B <- c(6, 12, 30, 34, 18)
cut_or <- sapply(1:4, function(k) {               # OR for "above cut k", B vs A
  oB <- sum(B[(k + 1):5]) / sum(B[1:k]); oA <- sum(A[(k + 1):5]) / sum(A[1:k]); oB / oA })
round(cut_or, 3)
nll <- function(par) { th <- cumsum(c(par[1], exp(par[2:4]))); b <- par[5]
  cp <- function(x) c(plogis(th - b * x), 1); pr <- function(x) diff(c(0, cp(x)))
  -(sum(A * log(pr(0))) + sum(B * log(pr(1)))) }
op <- optim(c(-2, 0, 0, 0, 0), nll, method = "BFGS", hessian = TRUE)
b_hat <- op$par[5]; se_b <- sqrt(diag(solve(op$hessian)))[5]
round(c(OR_common = exp(b_hat), lo = exp(b_hat - 1.96 * se_b), hi = exp(b_hat + 1.96 * se_b)), 3)
th <- cumsum(c(op$par[1], exp(op$par[2:4])))
round(rbind(A_fit = diff(c(0, plogis(th), 1)), B_fit = diff(c(0, plogis(th - b_hat), 1)),
            A_obs = A / 100, B_obs = B / 100), 3)
if (requireNamespace("MASS", quietly = TRUE)) {
  d <- data.frame(y = factor(rep(rep(1:5, 2), c(A, B)), ordered = TRUE),
                  g = rep(0:1, each = 100))
  print(exp(coef(MASS::polr(y ~ g, data = d)))) }    # cross-check
```

```
OUTPUT E2.12-a — executed by Muse (R 4.3.3, local extraction): cut ORs 2.136 / 2.144 / 2.103 / 1.976; common OR 2.096 (1.263–3.478); fitted A 0.119/0.199/0.342/0.243/0.097, B 0.061/0.121/0.299/0.336/0.183
```

1. Cut by cut, the B-vs-A odds of being above each cut are 2.136, 2.144, 2.103, 1.976. If these are similar, one common OR is a fair summary.
2. Common OR = 2.096 (95% CI (1.263, 3.478)): group B has higher odds of a more satisfied response at every cut.
3. Fitted category probabilities for each group are A 0.119/0.199/0.342/0.243/0.097; B 0.061/0.121/0.299/0.336/0.183, beside the observed shares. Report this table, not the OR alone.

**Picture it.** The proportional-odds model is one escalator serving every floor: the same push upwards between each pair of floors.

**Where the picture breaks.** If some floors need a lift and others the stairs (different shifts at different cuts), one escalator misleads. Report separate effects.

**Try 1.** Separate binary logits give ORs 1.8, 1.7 and 3.5 at three cuts. Assumption?
<details><summary>Answer</summary>Doubtful: the top cut's OR is about twice the others. Report cut-specific effects or use a partial proportional-odds model.</details>

**Quick check.** In a proportional-odds model, e^β is… the mean change in the outcome · a rate ratio · a common OR for higher vs lower categories · the probability of the highest category
<details><summary>Answer</summary>a common OR for higher vs lower categories.</details>

**One-minute summary.** Cumulative logits at each cut, one OR if proportionality holds. Check it cut by cut, and report category probabilities. Next, categories with no order.

**Where this goes next:** back to E1.8.4 Reporting Distributions Rather Than Means · ahead to E2.12.2 Multinomial Logit.

**Reading:** none beyond this page.

## E2.12.2 Multinomial Logit · Extension · 30 min

Commute mode (MTR, bus, minibus, walk) has no order. No mode is "higher" than another, so each is compared with a chosen **reference**:

$$\ln\frac{P(\text{bus})}{P(\text{MTR})} = \beta_{0,\text{bus}} + \beta_{1,\text{bus}}\,x \quad (\text{and likewise for minibus and walk})$$

e^β is a **relative risk ratio (RRR)**: how the ratio P(category)/P(reference) changes between groups. It is *not* a risk ratio for the category alone, and that is the misreading to avoid.

- Each category-versus-reference comparison has its own coefficients, so one predictor can favour walking while disfavouring the bus.
- Choose a meaningful reference (here the MTR, the default commute) and name it in every sentence.
- Report predicted probabilities for every category by group. They must sum to 1, a quick arithmetic check.

### Worked example — hall residents vs home commuters (illustrative counts)

| | MTR | bus | minibus | walk | n |
|---|---|---|---|---|---|
| Hall | 30 | 10 | 10 | 50 | 100 |
| Home | 55 | 20 | 15 | 10 | 100 |

```r
# E2.12-b  Multinomial logit with one binary predictor (saturated: closed form in base R)
hall <- c(MTR = 30, bus = 10, minibus = 10, walk = 50)
home <- c(MTR = 55, bus = 20, minibus = 15, walk = 10)
lrrr <- log((hall[-1] / hall["MTR"]) / (home[-1] / home["MTR"]))
se <- sqrt(1 / hall[-1] + 1 / hall["MTR"] + 1 / home[-1] + 1 / home["MTR"])
round(cbind(RRR = exp(lrrr), lo = exp(lrrr - 1.96 * se), hi = exp(lrrr + 1.96 * se)), 3)
round(rbind(hall = hall / sum(hall), home = home / sum(home)), 3)   # fitted = observed
c(sum_hall = sum(hall / sum(hall)), sum_home = sum(home / sum(home)))
if (requireNamespace("nnet", quietly = TRUE)) {
  d <- data.frame(mode = factor(rep(rep(names(hall), 2), c(hall, home)), levels = names(hall)),
                  hall = rep(1:0, c(sum(hall), sum(home))))
  print(exp(coef(nnet::multinom(mode ~ hall, data = d, trace = FALSE)))) }  # cross-check
```

```
OUTPUT E2.12-b — executed by Muse (R 4.3.3, local extraction): RRR bus 0.917 (0.380–2.210), minibus 1.222 (0.489–3.053), walk 9.167 (4.071–20.641); fitted = observed shares
```

1. Reference: MTR. Every coefficient compares a mode with taking the MTR.
2. RRRs, hall vs home: bus 0.917 (0.380–2.210), minibus 1.222 (0.489–3.053), walk 9.167 (4.071–20.641). Walking against the MTR differs most.
3. With one binary predictor the model is saturated, so the fitted probabilities equal the observed shares and each row sums to 1 (E2.12-b). "Hall residents are more likely to walk" is a statement about probabilities (50% vs 10%); the RRR alone does not say it.

**Picture it.** A multinomial logit is a panel of judges each comparing one dish with the house special: bus against MTR, minibus against MTR, walk against MTR.

**Where the picture breaks.** A new dish can change how the judges see the old ones. The independence-of-irrelevant-alternatives assumption hopes it will not, and a new transport line can violate it.

**Sorting interactive:** Satisfaction very low → very high · Preferred study place · Grade band A–F · Commute mode (proportional odds / multinomial logit).
<details><summary>Answers</summary>proportional odds · multinomial · proportional odds · multinomial.</details>

**Try 1.** 4 categories, 3 predictors plus intercepts. Number of coefficients?
<details><summary>Answer</summary>(4 − 1) × (3 + 1) = 12.</details>

**Quick check.** Multinomial logit is for… unordered categories · ordered categories · counts · binary outcomes only
<details><summary>Answer</summary>unordered categories.</details>

**One-minute summary.** One logit per category against a named reference. e^β is a relative risk ratio, not a risk. Report probabilities summing to 1. Next, you audit Copilot doing all this.

**Where this goes next:** back to E2.2.1 Binary, Nominal, Ordinal and Count Responses · ahead to E2.13.1.

**Reading:** none beyond this page.

---
# E2.13 Copilot Lab: A Completion Model

Topic 13 of 56 · E2.LO3 · Builds on E2.12 · ◀ E2.12 · E2.14 Audit Lab: Odds Are Not Risks ▶

Study time: 55 min

**Companion slides for Topic E2.13 (Copilot Lab: A Completion Model):** [slides (PDF)](slides/topics/E2/E2_13/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_13/main-selfstudy.pdf)

**Lesson video:** Video produced; manual frame review pending — no public link yet.

This lab mirrors E1.14. Copilot drafts, you verify, and the log is the evidence. The file is the course-completion file of E2.7–E2.10. The prompt contract below follows the house five-clause form from 1.9.1 (data check / show code / separate sections / limits / handover checks), with E2-specific rules added.

## E2.13.1 Copilot Fits and Interprets a Logistic Model · Intermediate · 30 min

You now hold the whole categorical toolkit, so it is time to audit an AI using it. In this lab, Copilot fits the completion model and writes: *"Group B students are more likely to complete (OR 1.10)."* Your job is to find everything that sentence gets wrong, and to make Copilot's full report checkable.

What to demand, and what to expect:
- **Demand** n, coefficients, SEs, ORs with 95% CIs, the reference category, the likelihood-ratio test against the null model, and predicted probabilities with CIs for named profiles.
- **Expect** the H2 error, odds read as likelihood, whenever an OR becomes "more likely" without a baseline conversion.
- **Expect** missing CIs. They hide exactly the uncertainty that decides whether a claim stands.
- **Log** the prompt, the output, your recomputations and your verdicts, so someone else can retrace the audit.

### The prompt contract (paste this first)

> You are drafting an analysis that a human will audit line by line. The prompt contract has five clauses, in this order:
> 1. **Data check.** State the file and the number of rows actually used. If a number cannot be computed from the attached file, say so. Do not estimate it.
> 2. **Show code.** Show every line of code you ran.
> 3. **Separate results, interpretation and assumptions.** Keep results, interpretation and assumptions in separate sections. Separate in-sample results from cross-validated results, and label which is which.
> 4. **Limits on claims.** Report every estimate with its standard error and 95% interval, and name the method of each interval. State the reference category for every categorical predictor. Describe odds ratios as changes in **odds**. Do not write "more likely", "less likely" or "times as likely" unless you have converted to probabilities at a stated baseline and shown the conversion. Use association language. This file is observational.
> 5. **Handover checks.** Log the prompt, the output, your recomputations and your verdicts, so someone else can retrace the audit.

### The task prompt

> Fit a logistic regression of `complete ~ sessions + group` (reference group A) on the attached file. Report n; coefficients, SEs and z-tests; odds ratios with 95% Wald CIs; the likelihood-ratio test against the intercept-only model; predicted completion probabilities with 95% CIs at 5, 10 and 15 sessions for each group; and the 10-fold cross-validated AUC with the seed you used.

### Worked example — what the verified run shows

```r
# E2.13-a  The lab's reference run: LRT, profile probabilities with CIs, CV AUC (seed 2131)
anova(fit0, fit, test = "Chisq")
prof <- expand.grid(sessions = c(5, 10, 15), group = factor(c("A", "B"), levels = c("A", "B")))
pr <- predict(fit, prof, type = "link", se.fit = TRUE)
round(cbind(prof["sessions"], p = plogis(pr$fit),
            lo = plogis(pr$fit - 1.96 * pr$se.fit), hi = plogis(pr$fit + 1.96 * pr$se.fit)), 3)
prof$group
set.seed(2131); folds <- sample(rep(1:10, length.out = nrow(course)))
cv_p <- numeric(nrow(course))
for (k in 1:10) { m <- glm(complete ~ sessions + group, binomial, data = course[folds != k, ])
  cv_p[folds == k] <- predict(m, course[folds == k, ], type = "response") }
auc(cv_p, course$complete)
```

```
OUTPUT E2.13-a — executed by Muse (R 4.3.3, local extraction): LRT χ² 144.96 (2 df, p < 2.2e-16); profiles 5/10/15: A 0.127/0.338/0.641, B 0.138/0.359/0.662; 10-fold CV AUC 0.829 (seed 2131)
```

1. The fitted model: n = 400. Sessions OR 1.28 per extra session (1.22–1.35). Group B OR 1.10 (0.67–1.79) against group A.
2. LR test: χ² = 145.0 on 2 df, p < 2.2e-16. Profile probabilities: A: 5 → 0.127, 10 → 0.338, 15 → 0.641; B: 5 → 0.138, 10 → 0.359, 15 → 0.662 (95% CIs as in E2.8-a). Cross-validated AUC: 0.829 (seed 2131).
3. Against the sentence: the **interval** for group B contains 1, so "more likely" is unsupported on any scale. Even the point estimate is an odds ratio, not a probability ratio.

**Interactive — the audit log.** Four rows, each with *What the AI reported · Your recomputation · Match? · H-code (H1–H6)*. The log is saved in this browser only. Attach the AI transcript (at most one page).

> **Ask AI to draft it for you.**
> *Prompt:* the contract above, followed by the task prompt.
> *Read the draft before running it:*
> - Are ORs described as odds, never as "more likely", unless a baseline conversion is shown?
> - Is the reference group named?
> - Is the AUC cross-validated, with its seed, or quoted from the training data?
> - Hand check: e^0.094 = 1.10, and exp(0.094 ± 1.96 × 0.250) = (0.67, 1.79).

**Try 1.** Copilot reports "AUC 0.84" without saying how it was computed. What do you ask?
<details><summary>Answer</summary>In-sample or cross-validated? With what folds and seed? In-sample AUC is optimistic; compare it with the cross-validated value from the same file.</details>

**Quick check.** Copilot writes "Group B students are more likely to complete (OR 1.10, 95% CI 0.67–1.79)." The main problem is… the OR is wrong · the CI includes 1 and odds are read as likelihood · n is missing · the reference group is A
<details><summary>Answer</summary>the CI includes 1 and odds are read as likelihood.</details>

**One-minute summary.** Demand the full output: n, b, SE, OR with CI, reference group, LRT, profile probabilities and cross-validated AUC. Audit every sentence for odds-as-likelihood. Next, reproduce the numbers yourself.

**Where this goes next:** back to E1.14 Copilot Design Lab · ahead to E2.13.2 Learner Reproduces It.

**Reading:** OIS 4e §9.5.

## E2.13.2 Learner Reproduces It · Intermediate · 15 min

Copilot has drafted; the verification is yours. Reproduce the key numbers by an independent route, and rewrite every sentence that turns odds into likelihood.
- **Count** the n actually used, allowing for missing data.
- **Recompute** one OR with its CI from b and SE, and one predicted probability from η, by hand.
- **Rewrite** each odds-as-risk sentence in supported language.

### Worked example — recompute

1. OR: e^0.094 = 1.10. CI: e^(0.094 ± 1.96 × 0.250) = (0.67, 1.79).
2. Probability: group A at 12 sessions, η = −3.178 + 0.2505 × 12 = −0.172 ≈ −0.17, so p̂ = 1/(1 + e^0.172) = 0.457 ≈ 0.46, near even odds.
3. Rewrite: "Group B had 1.10 times the odds of completing (95% CI 0.67–1.79); the interval includes 1, so there is no clear difference from group A."

**Figure.** Both ORs on a log axis, with group B's interval straddling 1.

**Sorting interactive:** "Odds of completion 28% higher per extra session" · "Group B is 10% more likely to complete" · "Each session multiplies the odds by 1.28" · "Each session raises completion by 28 points" (correct / needs fixing).
<details><summary>Answers</summary>Correct. · Needs fixing: it reads odds as likelihood, and the CI includes 1. · Correct. · Needs fixing: an OR is not a percentage-point change.</details>

**Try 1.** Fix: "Each extra session raises the chance of completing by 28%."
<details><summary>Answer</summary>"Each extra session multiplies the odds of completing by 1.28 (95% CI 1.22–1.35), holding group fixed. In group A, the predicted probability rises from about 0.13 at 5 sessions to about 0.46 at 12."</details>

**Quick check.** OR 1.28 means… 28% more likely · p = 0.28 · RR 1.28 · 28% higher odds
<details><summary>Answer</summary>28% higher odds.</details>

**One-minute summary.** Recompute one OR with its CI and one probability from η. Fix every odds-as-risk sentence. Next, the audit lab.

**Where this goes next:** ahead to E2.14.1 Converting an Odds Ratio to Risks at a Stated Baseline.

**Reading:** course material only.

---

# E2.14 Audit Lab: Odds Are Not Risks

Topic 14 of 56 · E2.LO1 · Builds on E2.13 · ◀ E2.13 · E2.15 Post-Check and Memo ▶

Study time: 45 min

**Companion slides for Topic E2.14 (Audit Lab: Odds Are Not Risks):** [slides (PDF)](slides/topics/E2/E2_14/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_14/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

E1.15's audit asked about the unit of analysis: four classrooms, not forty students. This audit asks about the **measure**. The question is the same: is the number on the scale the sentence claims?

## E2.14.1 Converting an Odds Ratio to Risks at a Stated Baseline · Fundamental · 35 min

The AI writes: *"Students in group B are twice as likely to complete (OR = 2.0)."* Baseline completion in group A is 30%. Everything you need to judge that sentence is now in your hands.

Convert through odds, never by multiplying the risk:

$$\text{odds}_0 = \frac{0.30}{0.70} = 0.429 \;\rightarrow\; \times 2 = 0.857 \;\rightarrow\; p_1 = \frac{0.857}{1.857} = 46.2\%$$

So RR = 1.54, RD = 16.2 points and NNT ≈ 6.2. That is not "twice as likely". The sentence commits H2, odds read as likelihood. Completion is common at a 30% baseline, so the OR overstates the RR. The rarer the outcome, the closer they sit.

```r
# E2.14-a  The conversion, and the same OR at 10% and 5%
or_to_risk <- function(p0, OR) { o <- OR * p0 / (1 - p0); o / (1 + o) }
b0 <- c(0.30, 0.10, 0.05); p1 <- or_to_risk(b0, 2)
round(data.frame(baseline = b0, odds0 = b0 / (1 - b0), odds1 = 2 * b0 / (1 - b0),
                 p1 = p1, RR = p1 / b0, RD_pts = 100 * (p1 - b0), NNT = 1 / (p1 - b0)), 4)
```

```
OUTPUT E2.14-a — executed by Muse (R 4.3.3, local extraction): OR = 2 at 30% → 46.15% (RR 1.5385, RD 16.15 pts, NNT 6.19); at 10% → 18.18%; at 5% → 9.52%
```

### Worked example — the conversion and the memo

1. Count: one claim, one OR, one baseline (group A 30%). No interval was supplied.
2. Recompute: odds 0.429 → 0.857 → 46.2%, so RR 1.54 and RD 16.2 points (E2.14-a, row 0.30).
3. Change the baseline and see what moves: at 10%, OR 2 gives 18.2% (RR 1.82); at 5%, 9.5% (RR 1.90). "Twice as likely" comes close to true only for rare outcomes.

**Interactive.** The shared baseline/OR widget, so you can recompute live.

### The five-line memo (write it, then self-mark)

| Line | Points | Pass condition |
|---|---|---|
| 1. What the file contains | 1 | The source, n and the outcome are stated |
| 2. What may be missing or biased | 2 | A design or reporting limitation is named |
| 3. Recomputed number | 3 | The expression and the result can be reproduced |
| 4. Supported claim | 2 | The claim stays inside the recomputed evidence |
| 5. Refused claim | 2 | The unsupported claim is refused, with the reason |

**Pass mark: at least 7/10, with line 5 refusing the unsupported claim.** A high score cannot compensate for endorsing a sentence the evidence will not carry.

**Model memo (this case).**
1. *Contains:* one AI sentence reporting OR = 2.0 for completion, group B vs group A, with a group-A baseline of 30%. No n and no interval were given.
2. *Missing or biased:* no confidence interval, no n and no design. The comparison is observational unless groups were randomised, and without an interval its precision is unknown.
3. *Recomputed:* odds₀ = 0.30/0.70 = 0.429; × 2 = 0.857; p₁ = 0.857/1.857 = 46.2%; RR = 1.54; RD = +16.2 points.
4. *Supported (conditional on the stated OR and baseline):* "Group B's completion is about 46% against 30% in group A, about 1.5 times as high."
5. *Refused:* "'Twice as likely' misreads an odds ratio as a risk ratio. At a 30% baseline, OR 2 corresponds to RR 1.54, and without an interval even that cannot be called a clear difference."

**Try 1.** The same OR at a baseline of 5%?
<details><summary>Answer</summary>odds 0.0526 × 2 = 0.105 → 9.5%; RR 1.90. Close to "twice", because the outcome is rare.</details>

**Quick check.** At baseline 30%, OR 2.0 corresponds to a risk of about… 15% · 32% · 46% · 60%
<details><summary>Answer</summary>46%.</details>

**One-minute summary.** Convert through odds at the stated baseline. At 30%, RR = 1.54, not 2. Refuse "twice as likely" and report both risks. Pass: at least 7/10 with line 5 refusing.

**Where this goes next:** back to E1.15 Audit Lab · back to E2.3.6 When the Odds Ratio Approximates the Risk Ratio · ahead to E2.15.2 Memo.

**Reading:** course material only.

---

# E2.15 Post-Check and Memo

Topic 15 of 56 · E2.LO1–E2.LO5 · Builds on E2.14 · ◀ E2.14 · E3.1 Pre-Check ▶

Study time: 75 min

**Companion slides for Topic E2.15 (Post-Check and Memo):** [slides (PDF)](slides/topics/E2/E2_15/main.pdf) · [self-study version with answers (PDF)](slides/topics/E2/E2_15/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

**Audit this output — Module 9 post-check companion (formative only).** An Excel sheet shows risks of 30/100 and 20/100 and an odds ratio of 1.71. The AI's report concludes that "the first group has 71% higher risk". Audit it in C.R.O.S.S. order:
- **C**ount the rows, groups and missing codes.
- **R**ecompute the headline number.
- Check it in **O**ne other tool (R, Python and Excel are balanced routes; none is primary).
- Apply the **S**tatistical principles the design dictates.
- State the **S**ources and scope the corrected conclusion can cover.

Write your audit before opening the model answer.

```r
# E2.15-a  The flawed Excel output, recomputed
a <- 30; n1 <- 100; c0 <- 20; n0 <- 100
p1 <- a / n1; p0 <- c0 / n0
or <- (p1 / (1 - p1)) / (p0 / (1 - p0)); rr <- p1 / p0; rd <- p1 - p0
se_lrr <- sqrt(1/a - 1/n1 + 1/c0 - 1/n0); se_lor <- sqrt(1/a + 1/(n1 - a) + 1/c0 + 1/(n0 - c0))
se_rd <- sqrt(p1 * (1 - p1) / n1 + p0 * (1 - p0) / n0)
round(rbind(OR = c(or, exp(log(or) + c(-1, 1) * 1.96 * se_lor)),
            RR = c(rr, exp(log(rr) + c(-1, 1) * 1.96 * se_lrr)),
            RD = c(rd, rd + c(-1, 1) * 1.96 * se_rd)), 3)
```

```
OUTPUT E2.15-a — executed by Muse (R 4.3.3, local extraction): OR 1.714 (0.895–3.285), RR 1.500 (0.916–2.456), RD 0.100 (−0.019–0.219)
```

<details><summary>Model answer</summary>Count: two groups of 100, 30 and 20 events, no missing codes shown. Recompute: OR = (0.30/0.70)/(0.20/0.80) = 0.4286/0.25 = 1.71, but RR = 0.30/0.20 = 1.50 and RD = +10 points. One other tool: Excel `=(30/70)/(20/80)` gives 1.714, and `=0.3/0.2` gives 1.5. Principle: "71% higher risk" reads an odds ratio as a risk ratio (H2). The risk is 50% higher, and every ratio needs its interval (E2.15-a: OR CI (0.895, 3.285), RR CI (0.916, 2.456), RD CI (−0.019, 0.219)). Scope: these 200 people only. No design is stated, so association language applies.</details>

## E2.15.1 Post-Check · Fundamental · 50 min

The audit lab was the elective in miniature. The post-check asks what has stuck.

**Read it honestly.** The ten items below are fixed, and eight of them are the elective's own Quick Checks, repeated verbatim. They test whether you now get these right without the lesson beside you. They are recall of items you have seen, not new transfer items. Items 9 and 10 are the course's two fixed refusal items, the same as in E1.1 and E2.1.

The E2.1 pre-check tested readiness from the core, which is different content. Your E2.1 and E2.15 scores are therefore **not** a like-for-like gain and should not be subtracted. Instead, tag every miss by the lesson it came from, and watch the two distinctions that slip most easily: odds ratio versus risk ratio, and calibration versus ranking.

**Post-check (fixed, Draw 1 · seed 267).** Sources: Q1 from E2.13.2, Q2 from E2.12.2, Q3 from E2.14.1, Q4 from E2.7.2, Q5 from E2.10.2, Q6 from E2.6.2, Q7 from E2.5.2, Q8 from E2.8.1.

**Q1.** OR 1.28 means… 28% more likely · p = 0.28 · RR 1.28 · 28% higher odds
**Q2.** Multinomial logit is for… unordered categories · ordered categories · counts · binary outcomes only
**Q3.** At baseline 30%, OR 2.0 corresponds to a risk of about… 15% · 32% · 46% · 60%
**Q4.** A logistic coefficient of 0 means… p = 0 · OR = 1 (no association) · p = 0.5 · perfect fit
**Q5.** Which should accompany a confusion matrix? only accuracy · the seed · the base rate · R²
**Q6.** Mantel–Haenszel assumes… equal stratum sizes · no confounding · similar ORs across strata · a rare outcome in every stratum
**Q7.** McNemar uses… only discordant pairs · all four cells · the row and column totals · expected counts
**Q8.** η = 0 corresponds to p̂ = 0 · 0.5 · 1 · e
**Q9.** AI: "The survey of 300 gym members shows HK adults exercise 5 hours a week." Accept? Accept · Refuse: sample does not represent HK adults · Accept with a footnote · Refuse: n too small
**Q10.** AI: "Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning." Accept? Accept · Refuse: association from observational data; temperature confounds · Accept if p < 0.05 · Refuse: r must be 1

<details><summary>Answers and where to revise</summary>Q1 28% higher odds (E2.7.3, E2.13) · Q2 unordered categories (E2.12.2) · Q3 46% (E2.3.6, E2.14) · Q4 OR = 1 (E2.7.2) · Q5 the base rate (E2.10.2) · Q6 similar ORs across strata (E2.6.2) · Q7 only discordant pairs (E2.5.2) · Q8 0.5 (E2.8.1) · Q9 Refuse: sample does not represent HK adults · Q10 Refuse: association from observational data; temperature confounds.</details>

**One-minute summary.** Take the check without notes. Tag misses by lesson. Do not read a pre/post difference as a gain. Revisit the two lessons behind your misses. Next, compress the elective into five lines.

**Where this goes next:** ahead to E2.15.2 Memo.

**Reading:** course material only.

## E2.15.2 Memo · Fundamental · 15 min

Imagine your E2 memo on a manager's desk. Its headline discipline is the one this elective began with: odds are not risks, and every claim names its scale, its baseline and its uncertainty. Use the five lines and the rubric from E2.14.1. The standard is the same: **at least 7/10, with line 5 refusing.** Show the conversion arithmetic itself, so a reader can check the refusal rather than trust it, and keep every line traceable to your log.

### Worked example — memo on the flawed Excel output

1. *Contains:* an Excel sheet with two groups of 100 (30 and 20 events), an OR of 1.71, and an AI conclusion of "71% higher risk".
2. *Missing or biased:* no design and no intervals. Whether the groups are comparable is unknown, so association language only.
3. *Recomputed:* OR = (30/70)/(20/80) = 1.71. RR = 0.30/0.20 = 1.50. RD = +10 points. Intervals from E2.15-a.
4. *Supported:* "The first group's risk was 30% against 20%, 10 more per 100 and 1.5 times as high (RR 95% CI (0.916, 2.456))."
5. *Refused:* "'71% higher risk' reports the odds ratio as a risk ratio. The risk is 50% higher, and only with the interval shown."

A refusal that names exactly what is wrong (the scale) and what is missing (the interval, the design) is a finding in its own right. It is where the audit proves it was an audit and not a summary.

**One-minute summary.** Five lines: contains, missing or biased, recomputed, supported, refused. Show the arithmetic. Refuse in line 5.

That closes this elective. You can now move between risks, odds and log-odds without confusing them; fit and check logistic, Poisson, ordinal and multinomial models; choose thresholds from costs with calibrated probabilities; and audit AI wording on any of these scales. The next elective is E3, on Predictive Modelling and Machine Learning. Carry the same three questions into it: which scale is this claim on, what baseline does it assume, and who checked the number?

**Where this goes next:** back to E2.14.1 · ahead to E3.1 Pre-Check.

**Reading:** course material only.

---
## Part B — Change notes and study time

### B.1 Study-time basis (chapter note)

Headers are recomputed on the **core learning path only**:
- **Counted:** core prose and worked examples, including code lines, as words at 25 words/minute; +2 min per practice item (each Try, Quick Check, sorting task and check item); +3 min per core R block.
- **Not counted:** answers and Extension boxes.
- Topic-level preambles and topic-level R blocks are assigned to the first subtopic.
- Each subtopic is rounded to the nearest 5 minutes (minimum 5). Each topic then gets +10 min for AI and workbench.
- Script: `st.py` (Python word split, the BRIEF B40 method).

| Topic | Source header (min) | Recomputed subtopics (min) | Recomputed topic (min) |
|---|---|---|---|
| E2.1 | 11 | 50 | 60 |
| E2.2 | 30 | 25 / 25 | 60 |
| E2.3 | 93 | 35 / 20 / 15 / 25 / 20 / 20 | 145 |
| E2.4 | 29 | 30 / 20 | 60 |
| E2.5 | 31 | 30 / 30 | 70 |
| E2.6 | 37 | 35 / 30 | 75 |
| E2.7 | 67 | 35 / 20 / 15 / 30 | 110 |
| E2.8 | 36 | 20 / 20 | 50 |
| E2.9 | 53 | 25 / 20 / 20 / 20 | 95 |
| E2.10 | 66 | 35 / 15 / 15 / 25 / 25 | 125 |
| E2.11 | 49 | 30 / 15 / 20 | 75 |
| E2.12 | 26 | 35 / 30 | 75 |
| E2.13 | 30 | 30 / 15 | 55 |
| E2.14 | 13 | 35 | 45 |
| E2.15 | 15 | 50 / 15 | 75 |
| **Total** | **586** | | **1175** |

**Recorded, not reconciled (Week 9 F3 precedent):** the recompute gives **1,175 min** against the 586-min register figure (14.6.3, 9.77 h) and the 705-min session plans (not followed). The gap has three main causes:
- The fixed +10 per topic adds 150 min.
- The +2 per item adds about 2 min for each of 80 practice items (plus 10 pre-check items).
- 24 core R blocks now exist where the source had none.

No header was force-fitted. Kan decides whether the register changes.

### B.2 Per-topic change notes

- **E2.1.**
  - The stale pool claim ("68 items in 20 topics", "spread across the topics of this week") is removed. The displayed draw is kept as a fixed sourced check (seed 214).
  - The concept text is corrected: it checks core readiness, not risk and odds (D-5).
  - The OR = 2 preview is kept with the standard numbers.
- **E2.2.** Duplicated "Where the picture breaks" not reproduced. The NUS reading (fixed vs random variables, off-topic) is dropped. The worked example is completed to four steps.
- **E2.3.**
  - One R block feeds all six subtopics.
  - F-12 is bridged explicitly (protective → common harmful table).
  - F-30's HK$ sentence is reconstructed (HK$25 / HK$1,000, HK$10 each).
  - F-42 note and NUS "?" lines dropped. A five-row baseline table is added in E2.3.6, including the 41.4% maximum.
  - The VIF boilerplate is replaced by a 2550/1050 hand check.
- **E2.4.**
  - E1.13 handover stated.
  - F-33: the dropout row is reworded as a separate case, so the 200/200 sleepers intro stands alone.
  - Doll & Hill 1950 is now cited, with attribution.
  - Bath-tub exact compounding is computed by R (E2.4-a).
  - Backward links marked "back to". One forward link added (matched pairs → E2.5.2).
- **E2.5.**
  - Both LSR depth panels rewritten from scratch; credits dropped. The Fisher panel is an Extension; the McNemar panel's AGPP part is an Extension.
  - Salem: hanged (nineteen), table labelled invented, object named `salem` throughout (F-27). AFL panel removed (F-26).
  - +10 points and its CI added (F-24).
  - AGPP direction corrected to the table (D-2). The 1922 date for Fisher's exact test replaces "the 1920s".
  - Reading "NUS Ch.5?" dropped.
- **E2.6.**
  - Hospital outcome labelled (complications). Admissions counts constructed to reproduce 52% / 36% (E2.6-c).
  - Stratum-2 counts supplied. MH and crude ORs come from R; a Woolf homogeneity test is added in base R.
  - Bickel et al. (1975) cited. "NUS Ch.5?" dropped.
- **E2.7.**
  - One model fit (E2.7-a) for the whole spine. The intercept SE becomes a placeholder.
  - The widget defaults are reset to the fitted model (F-16). The QC uses β = 0.250 (F-18).
  - The 8-predictor table and the AIC walk-through are dropped (no numbers, dataset unavailable; D-6). The résumé figures are recomputed from the published coefficients (E2.7-b).
  - Practise items (possums, spam, Challenger) are dropped: title-only in the source, no data.
  - Think Stats panel → optional Python cross-check box. "IMS Ch.9?" and "Ch.26?" dropped. 12.6.3 reference kept (F-39).
- **E2.8.**
  - QC option fixed to "about 41%" (F-17).
  - Profile CIs from R (E2.8-a), with an observed-range check.
  - The interactive's b₀ = −3 model is removed (F-16).
- **E2.9.**
  - "2 df" stated (F-25). Binned check computed (E2.9-a).
  - A separation demo with explicit data (E2.9-b). EPV computed (E2.9-c).
  - The instructor note (F-36) and the CASI "partial" line are removed. The résumé diagnostics become an Extension. The horror-film practise item is dropped (no data).
- **E2.10.**
  - Bridge note to Week 12 added (H-2). The three number sources are named.
  - The seed-71 widget is labelled as a draw (9.6% drawn vs 10% generating rate).
  - t = 0.2 figures, AUC (rank formula, base R), decile calibration, 10-fold CV AUC (seed 2101) and the cost curve all come from R.
  - The 340-unit reuse is acknowledged (F-37). Four instructor notes and the BRU "?" lines are removed.
  - The always-no accuracy in the draw is 904/1000 = 0.904; the source's "0.90" is a rounding, kept as 0.904.
- **E2.11.**
  - One synthetic dataset (seed 2111, true RR 1.7, gamma frailty) replaces the unreproducible source dataset. The source figures (1.14 / 1.98 / 1.73 / 1.54 / 5.62 / 3.65 / 3.33 / 1.82) are recorded in Part E for comparison.
  - 1.50 is a hand Try only (F-20). The widget label is fixed (F-21). Concatenated links rebuilt (F-40).
  - Ask-AI box rewritten for R. "NUS Ch.11?" dropped.
- **E2.12.** Constructed count tables; base-R proportional odds (optim) and a closed-form multinomial with optional MASS/nnet cross-checks (D-3). Extension tier kept.
- **E2.13.**
  - A prompt contract is written (F-23, D-4).
  - LRT, profile CIs and CV AUC delivered (E2.13-a).
  - The widget sentences use 1.28 / 28% for sessions and 1.10 for group B. The b₀ = −3 slider is removed. A Quick Check is added to E2.13.1.
- **E2.14.**
  - E1.15 handover stated. The pass mark is stated in the lab (F-28).
  - The memo is written fresh, with rubric line names matching E2.15.2.
  - Concatenated link rebuilt (F-40).
- **E2.15.**
  - "Module 9A" → "Module 9" (F-5).
  - The pool claim is removed. Q1–Q8 are disclosed as verbatim Quick Checks (F-N3) and the "new items" claim is dropped (F-10).
  - The synthetic "4.8 → 7.2" gain figure is removed. The pre/post comparison is explained as not like-for-like.
  - The recycled clinic memo is removed (F-29), and the memo is written on the E2.15 audit companion.
  - The E2.15 RD of 10 points is now stated (plan item 13).
  - The "real result of E3" slip is not reproduced. The next elective is named as E3.

### B.3 Word counts (core path, Python split)

Core words per topic (Python split, answers and Extension boxes excluded): E2.1 785 · E2.2 1,023 · E2.3 2,659 · E2.4 958 · E2.5 1,120 · E2.6 1,201 · E2.7 1,915 · E2.8 776 · E2.9 1,536 · E2.10 2,242 · E2.11 1,185 · E2.12 1,256 · E2.13 848 · E2.14 730 · E2.15 1,065. Total core 19,299.

- **Over the guideline:** E2.3 is over 2,500 words. This is recorded, not trimmed: six subtopics share one conversion thread.
- **Under the guideline:** E2.1, E2.4, E2.8, E2.13 and E2.14 are under 1,000. They carry everything their assessments require, and nothing was padded.

---

## Part C — R workbench register

Twenty-seven R blocks: 24 core and 3 Extension (E2.5-b, E2.5-e, E2.11-d). Every output block carries its executed output (R 4.3.3, local extraction; see E2_R_OUTPUTS_V2.txt). Authority note: `E2_R_OUTPUTS_V2.txt` is authoritative; `E2_R_OUTPUTS.txt` is superseded v1 history (19/27 blocks, the 8 D-1 errors); `E2_R_OUTPUTS_SEED2483.txt` is value-identical to V2.

**Run order matters.** E2.7-a creates `fit0`, `fit` and `course`; E2.10-a defines `auc()`; E2.11-a creates `clinic` and `p2`. Run in study order, in one session.

Blocks that need the course file (D-1): E2.7-a, E2.8-a, E2.9-a, E2.9-c, E2.10-a, E2.10-b, E2.10-c, E2.13-a.

Data file: `course_completion.csv` (n = 400, 159 completions), generated with documented seed 2483 by `runs/gen_seed2483.R` (sessions ~ Uniform{0,…,20}); SHA-256 `719f84d9…`. The generated file is kept at `runs/course_completion_seed2483.csv`.

Seeds:
- 2101 (E2.10-b CV folds)
- 2111 (E2.11-a synthetic visits)
- 2131 (E2.13-a CV folds)

Widget seeds 22, 71 and 3 are page-side draws, not reproduced by R. The theoretical checks for them sit in E2.11-d.

Base R only, except the guarded optional MASS/nnet cross-checks (D-3). Profile-likelihood CIs in E2.7-a (`exp(confint(fit))`) need MASS; re-run 2026-12-17 on system R 4.3.3 (MASS present) gives intercept (0.021, 0.079), sessions (1.225, 1.353), group B (0.673, 1.797), agreeing with the Wald CIs to 2 dp; the lesson uses the Wald CIs (C6 closed).

| Block | Location | Purpose |
|---|---|---|
| E2.3-a | E2.3 (topic) | Tutorial measures; OR = 2 baseline table; 30/70 vs 15/85 RD/RR/OR with CIs |
| E2.4-a | E2.4.2 | Prevalence approximation vs compounding |
| E2.5-a | E2.5.1 | χ², expected counts, Fisher on the shared table |
| E2.5-b | E2.5.1 Ext | Salem invented table, Fisher |
| E2.5-c | E2.5.1 | Widget default 3/12 vs 0/11 |
| E2.5-d | E2.5.2 | McNemar 100 students, exact p, +10 pts CI |
| E2.5-e | E2.5.2 Ext | AGPP marginals, both corrections |
| E2.6-a | E2.6.1 | Hospital stratified rates |
| E2.6-c | E2.6.1 | Constructed admissions counts |
| E2.6-b | E2.6.2 | Stratum ORs, crude, MH, Woolf |
| E2.7-a | E2.7 (topic) | Spine model fit, OR CIs (Wald and profile), OR for 10 sessions |
| E2.7-b | E2.7.4 | Résumé and honours from published coefficients |
| E2.8-a | E2.8 (topic) | Profile probabilities with CIs |
| E2.9-a | E2.9.1 | Deviance, LRT, McFadden, Pearson residuals, binned check |
| E2.9-b | E2.9.3 | Separation demo |
| E2.9-c | E2.9.4 | EPV |
| E2.10-a | E2.10 (topic) | Confusion matrices at 0.5 / 0.2, AUC |
| E2.10-b | E2.10.4 | Decile calibration, CV AUC |
| E2.10-c | E2.10.5 | Cost curve, 5:1 and 5:3 |
| E2.11-a | E2.11 (topic) | Synthetic visits; Poisson with and without offset |
| E2.11-c | E2.11.3 | Dispersion, quasi-Poisson, optional NB |
| E2.11-d | E2.11.3 Ext | Poisson tail checks for the widgets |
| E2.12-a | E2.12.1 | Cut-wise ORs, proportional odds by optim |
| E2.12-b | E2.12.2 | Multinomial RRRs, probabilities sum to 1 |
| E2.13-a | E2.13.1 | LRT, profile CIs, CV AUC (seed 2131) |
| E2.14-a | E2.14.1 | OR → risk at 30 / 10 / 5% |
| E2.15-a | E2.15 (topic) | Flawed Excel output recomputed |

---

## Part D — Placeholder register

65 marks in the lesson text of the form ⟦R…⟧ (63 number occurrences, 61 unique names — RR_offset and RR_CI each occur twice — plus 1 instruction mark and 1 format example), all filled in v2 from the R output; 0 remain. There are no study-time placeholders left: headers are filled from B.1.

- ⟦R:E2.10-a:auc⟧
- ⟦R:E2.10-a:sens_0.2⟧
- ⟦R:E2.10-a:spec_0.2⟧
- ⟦R:E2.10-b:auc_cv10⟧
- ⟦R:E2.10-b:auc_in_sample⟧
- ⟦R:E2.10-b:decile table⟧
- ⟦R:E2.10-c:t_best_3to5⟧
- ⟦R:E2.10-c:t_best⟧
- ⟦R:E2.11-a:CI⟧
- ⟦R:E2.11-a:RR_no_offset⟧
- ⟦R:E2.11-a:RR_offset⟧
- ⟦R:E2.11-a:rate_off⟧
- ⟦R:E2.11-a:rate_on⟧
- ⟦R:E2.11-c:mean⟧
- ⟦R:E2.11-c:mult⟧
- ⟦R:E2.11-c:phi⟧
- ⟦R:E2.11-c:ratio⟧
- ⟦R:E2.11-c:var⟧
- ⟦R:E2.11-d:weeks⟧
- ⟦R:E2.12-a:CI⟧
- ⟦R:E2.12-a:OR_common⟧
- ⟦R:E2.12-a:cut_or⟧
- ⟦R:E2.12-a:fit rows⟧
- ⟦R:E2.12-b:bus⟧
- ⟦R:E2.12-b:minibus⟧
- ⟦R:E2.12-b:walk⟧
- ⟦R:E2.13-a:auc_cv⟧
- ⟦R:E2.13-a:profile table⟧
- ⟦R:E2.13-a:p⟧
- ⟦R:E2.15-a:OR_CI⟧
- ⟦R:E2.15-a:RD_CI⟧
- ⟦R:E2.15-a:RR_CI⟧
- ⟦R:E2.3-a:NNT⟧
- ⟦R:E2.3-a:OR_CI⟧
- ⟦R:E2.3-a:OR⟧
- ⟦R:E2.3-a:RD⟧
- ⟦R:E2.3-a:RR_CI⟧
- ⟦R:E2.3-a:RR⟧
- ⟦R:E2.3-a:odds_new⟧
- ⟦R:E2.3-a:table check — Muse to confirm each row against the output⟧
- ⟦R:E2.4-a:exact⟧
- ⟦R:E2.5-a:X2⟧
- ⟦R:E2.5-a:p⟧
- ⟦R:E2.5-b:p⟧
- ⟦R:E2.5-d:CI⟧
- ⟦R:E2.5-d:p_exact⟧
- ⟦R:E2.5-d:p_unc⟧
- ⟦R:E2.5-e:p⟧
- ⟦R:E2.6-b:CI⟧
- ⟦R:E2.6-b:OR_MH⟧
- ⟦R:E2.6-b:crude⟧
- ⟦R:E2.6-b:woolf_p⟧
- ⟦R:E2.7-a:OR10⟧
- ⟦R:E2.7-a:SE_int⟧
- ⟦R:E2.7-b:p_no⟧
- ⟦R:E2.7-b:p_yes⟧
- ⟦R:E2.8-a:CI rows for 5 and 12⟧
- ⟦R:E2.9-a:bins⟧
- ⟦R:E2.9-a:n_extreme⟧
- ⟦R:E2.9-a:p_LR⟧
- ⟦R:E2.9-b:SE⟧
- ⟦R:E2.9-b:b⟧
- ⟦R:block:name⟧

---

## Part E — Source figures recorded for comparison (not live claims)

| Source figure | Where | Status |
|---|---|---|
| Stratum-2 OR 6.00 / crude 3.50 / MH 4.16 | E2.6.2 | No counts in the source. With the constructed stratum 2 (30/50 vs 10/50), Python gives crude 4.27 and MH 4.44. R governs. |
| Course-model AUC 0.833 (published 0.836); t = 0.2 sens 0.918 / spec 0.560 (published 0.91 / 0.54) | E2.10 | Regenerated fit (seed 2483); R values from E2.10-a. The published figures are recorded in the audit. |
| Clinic bars 1.14 / 1.98, RR 1.737 / e^0.548 = 1.730; mean 1.54, var 5.62, ratio 3.65, φ 3.33, √φ 1.82 | E2.11 | No dataset in the source. Replaced by the seed-2111 synthetic file; these do not carry over. |
| "Binomial(30, 0.1)" label | E2.11.1 widget | Mislabel; corrected. |
| AGPP "less likely after" | E2.5.2 | Contradicts its own table; corrected (D-2). |
| b₀ = −3, b₁ = 0.3 (P(5) = 0.182, P(15) = 0.818, OR 1.350) | E2.7, E2.8, E2.13 widgets | Different model; removed as a default. |
| 1.28 / 28% | E2.13.2 widget | Corrected to 1.28 / 28% under the regenerated fit (seed 2483) — the source figure now stands. |
| Gain "4.8 → 7.2", 12 synthetic learners | E2.15.1 | Removed: duplicate of E1.16.1, not like-for-like. |
| 4.8 clinic memo (230 visits, 31 blank, 10.6, 10.7, 20.4, n = 199) | E2.15.2 | Removed: wrong elective (F-29). |
| "68 items in 20 topics" / "38 items in 13 topics" | E2.1 / E2.15 | Not used. |
| Course-completion file regenerated (seed 2483) | E2.7–E2.10, E2.13 | No file existed in the build or workspace. Generated by `runs/gen_seed2483.R` (sessions ~ Uniform{0,…,20}; group A/B; complete ~ Bernoulli(logit(−3.11 + 0.251 × sessions + 0.108 × group B)), conditioned on 159 completions); n = 400, 159 completions. Promoted data file `course_completion.csv` (SHA-256 `719f84d9…`). The lesson follows the regenerated R numbers. |
| Deviations from the published spine figures | E2.7–E2.10, E2.13 | Intercept −3.11 → −3.18; sessions 0.251 → 0.250 (OR 1.29 → 1.28, CI 1.22–1.35 unchanged); group B 0.108 → 0.094 (OR 1.11 → 1.10, CI 0.68–1.82 → 0.67–1.79); residual deviance 389.8 → 392.6; LR χ² 147.8 → 145.0; McFadden 0.27 unchanged; confusion FP 47 → 46, TN 194 → 195 (specificity 0.80 → 0.81, PPV 0.70 unchanged); AUC 0.836 → 0.833; t = 0.2 sens 0.91/spec 0.54 → 0.918/0.560; profiles at 5 sessions 0.14/0.15 → 0.127/0.138, at 12 sessions 0.48 → 0.457/0.481; η_A at 5 sessions −1.855 → −1.925, at 12 sessions −0.098 → −0.172. No lesson conclusion changes. |
| "E2 = Topics 17–31 of 56" | E2 plan / draft headers | Wrong: arithmetically impossible (16 + 15 + 17 + 14 + 13 = 75 ≠ 56) and contradicted by the site's breadcrumbs (E2 = 1–15, E3 = 16–32, E4 = 33–46, C2 = 47–50, C3 = 51–56; E1 is Module 6, 25 topics; E5 is Module 7, 13 topics). Corrected in v2: E2 = Topics 1–15 of 56. |
| E2.13 prompt contract | E2.13.1 | First full writing of the house five-clause contract since 1.9.1 (E1.14 carries the same literal placeholder). Reframed in v2 on the five clauses (data check / show code / separate sections / limits / handover checks), with the E2-specific rules as topic additions. |

**New flags found while drafting:**
- **F-N1:** the E2.1 concept text does not match its items (D-5).
- **F-N2:** AGPP direction (D-2).
- **F-N3:** E2.15 Q4–Q8 are also verbatim Quick Checks (E2.7.2, E2.10.2, E2.6.2, E2.5.2, E2.8.1), not only Q1–Q3.
- **F-N4:** the source's "always no = 0.90" is 0.904 in the seed-71 draw (rounding only).

*End of FINAL v2. All fifteen topics finalised, E2.1 to E2.15. Output was not cut off.*
