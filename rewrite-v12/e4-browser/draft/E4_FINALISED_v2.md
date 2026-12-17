# FlippedStat v12.x — Elective E4 FINAL v2: Multivariate Methods: Scales, Dimensions and Clusters

**Prepared for:** Muse （妙思） (Architect, task organiser and auditor). **Drafted by:** Copilot (Brain and content writer). **Date:** 17 December 2026 (HKT). **Status:** FINAL v2, finalised by Muse from draft v1 (see E4_DRAFT_AUDIT.md). The live site (v11.33) stays frozen and untouched. Kan is Director; publishing, deployment and release decisions are his alone.

**Module placement.** Module 9 (optional extra): Advanced Modelling — Categorical, Predictive and Multivariate. E4 = Topics 33–46 of Module 9's 56 (E2 = 1–15, E3 = 16–32, E4 = 33–46, C2 = 47–50, C3 = 51–56).

**Rule.** The frozen source is raw material only; no source sentence is carried over. Every lesson number that depends on data is a placeholder ⟦R:block:name⟧ for Muse's R 4.3.3 run. Hand-checkable arithmetic that the plan has already verified (four-point example, distances, association-rule counts, silhouette hand example) is stated, and an R block re-checks it.

---

## Part 0 — Pre-drafting checks

### 0.A Files (SharePoint folder "FlippedStat W7 Copilot")

Everything was read through SharePoint text views. Those views give no byte stream, so **no size or SHA-256 below is verified by me**; the "stated" column is your figure, and the last column compares it with figures stated inside the files themselves (not a hash check).

| # | File | Stated size · SHA-256 | What I could open | Consistency against figures inside the files |
|---|---|---|---|---|
| 1 | E3_DRAFT_AUDIT.md | 46,647 · ac21ce15… | Opened (search preview, §0–§2.3) | Verdict PASS WITH CORRECTIONS; §2.3 still reads "[PENDING]" — treated as history, as you instructed. |
| 2 | E3_R_OUTPUTS_CORRECTED.txt | 11,936 · 396e9fef… | Opened (preview) | "Exit 0; 27 BLOCK-ENDs; 0 BLOCK-ERRORs"; E3.4-a mean 0.788 / 0.768 / 0.773; E3.4-b 0.971 → 0.768, fall 0.203. Agrees with your message. |
| 3 | E3_FINALISED_v2.md | 198,651 · bb5c223c… | Opened, lines 60–1,270 of 4,806 (Part 0, Part A conventions, E3.1–E3.4 start) | Header FINAL v2; spine figures agree with your message; used as the format model. |
| 4 | E3_V2_VERIFICATION.md | 9,130 · 1d52dfee… | Opened (preview, full) | Its file table states E3_FINALISED_v2.md 198,651 · bb5c223c…, E3_R_OUTPUTS_CORRECTED.txt 11,936 · 396e9fef…, dropout_dev.csv 83da8589…, dropout_sealed.csv 42f45483… — all agree with your message. Held-out logistic 0.745 > forest 0.743; logistic wins 5/5 seeds. |
| 5 | MANIFEST-2CHUNK.txt | 1,379 · bf10ff8c… | Opened in full (16 lines) | Chunks 11,941,794 bytes each, a904fc73… / dc506fff…; original 23,883,588 · cc9072a1…. Agrees. |
| 6 | FlippedStat_v11.33_standalone.part1-of-2.txt | 11,941,794 · a904fc73… | **Found; did not open** — the viewer returned metadata only ("does not support reading this file") | Name matches the manifest; content not inspected. Not needed: the extract (file 9) carries E4. |
| 7 | FlippedStat_v11.33_standalone.part2-of-2.txt | 11,941,794 · dc506fff… | Not opened (same limitation expected) | Listed in the manifest. |
| 8 | E4_CHAPTER_PLAN.txt | 86,488 · 23f2714a… | **Opened and read in full**, lines 0–1,296 | Plan states the extract as 265,393 bytes, 43,552 words; Flags F-1…F-76 and Decisions D-1…D-16 read. |
| 9 | E4_FROZEN_SOURCE_EXTRACT.txt | 265,393 · 5d43e9e1… | Opened lines 0–1,195 of 4,674 in full (E4.1–E4.4.1); the remainder read by targeted search (E4.7–E4.14 passages: readings, widgets, quick checks, the E4.13 rubric, the E4.14 header and memo) | Header states frozen build cc9072a1…, 43,552 words, 37 subtopics — agrees with the manifest and plan. **Not read line by line:** extract lines ~1,196–4,674 outside the searched passages (most of E4.4.2–E4.6, E4.7.1–E4.7.3, E4.9.1–E4.9.2, E4.10.2, E4.11). For those I relied on the plan's verified numbers and flags. Nothing failed to open or looked truncated except files 6–7 (viewer limitation, not truncation). |

### 0.B The plan, confirmed back in my own words

- **Question.** When many variables move together, which summaries of them are honest, and how do you stop a tidy output — a component, a factor, a cluster, a rule, a map — from being reported as a discovery?
- **Arc.** Matrices and distance (E4.2) → summarising variables (PCA, E4.3–E4.4) → building a scale (reliability E4.5, factor models E4.6) → grouping students (k-means E4.7, hierarchical E4.8, validity E4.9) → co-occurrence (association rules E4.10) → low-dimensional maps (E4.11) → the toolkit under audit: Copilot segments a file (E4.12), an AI's "three customer types" is refused (E4.13), post-check and memo (E4.14).
- **Thread.** *A summary is not a discovery.* The pre-check opens with k-means returning exactly k groups on any data; the audit lab closes on the same fact.
- **Two datasets, both rebuilt from scratch with documented seeds (D-1, D-2):**
  - `wellbeing_items.csv` — 300 students, six 5-point items (study q1–q3, social q4–q6; q6 stored as worded, reverse-coded on the form). Generator E4.2-b, seed 4201. One correlation matrix; every eigenvalue, PVE, communality, α, item–total r, KMO, factor loading, widget and Try item comes from it. The frozen figure-family numbers (2.25/1.46…, α 0.66/0.73/0.65, item–total 0.43…0.33) and the interactive family (2.33/1.75…) are **both retired**; the rebuilt values replace them. The two-variable widget prints (1 + |r|)/2 from the rebuilt r₁₂ (the frozen 89.7% is wrong for r = 0.79; the correct value, 89.5%, is shown once as a hand check).
  - `engagement.csv` — 400 students, four variables named on first use: **minutes on the platform per week, forum posts per week, quiz attempts per week, and percentage of assigned videos completed**. Generator E4.7-a, seed 4701. The data are generated from a continuum (one engagement level plus one style dimension, no built-in groups) — the generating truth the audit lab relies on.
- **One seed regime for the engagement analysis:** data seed 4701; every "best of many starts" fit uses `fit_k(k)`, which sets seed 2026 and runs `nstart = 50` (the lab's prompt regime); single-start stability uses seeds 1–5 with `nstart = 1`; the bootstrap uses seed 4921; the noise contrast uses seed 4932. One (WSS, silhouette) pair at k = 3 follows: 752.562, 0.286.
- **Stability (D-3).** One story, told everywhere from the same R objects: single-start reruns (E4.7-d: distinct partitions at k = 2, 3, 4), bootstrap ARI and per-cluster Jaccard (E4.9-b), and scaling ARI (E4.7-c). The prose is written for the outcome the frozen widget describes and my Python design check made likely (several distinct partitions at k = 3), with every verdict tied to a printed number and a stated reading rule. The R run showed 3 distinct partitions (modal 2 of 5) but near-identical partitions (least-similar pair ARI 0.93) and bootstrap mean ARI 0.769 with all Jaccards above 0.75, so five of the fifteen stability sentences were corrected at fill time (audit C1) and the tags removed (Part E records the outcome). I do not decide the governance item "E4 cluster-stability"; I report what the rebuilt data show.
- **Study order.** E4.1 → E4.14, numbering order, "Builds on" fully sequential. E4.1 ◀ E3.17 (header and footer). E4.14 ▶ E5.1 (study order), with a note that C2.1 is the next topic in the Module 9 numbering and follows E5.
- **Working rules honoured.** Rewrite from scratch, one voice, CUHK/HK contexts, British English, Title Case. Core + labelled skippable Extension boxes. No absorbed-lesson material from the excluded workbench (the four credit lines are dropped with their material rewritten). Base R only — `kmeans`, `hclust`, `dist`, `eigen`, `prcomp`, `factanal` and `varimax` are all in base R's `stats`; silhouette, ARI, KMO, Jaccard and parallel analysis are written out in base R; t-SNE/UMAP get **no** R code. Python only in labelled Extension cross-checks. No invented sources, numbers or quiz-bank items; the E4.1 draw (seed 216) is kept verbatim with its pool claim dropped; E4.14 gets genuinely new post-check items, no pool claim. No audit notes in lesson text. H-codes defined in-topic.

### 0.C Decisions taken in this draft (one version each)

| Flag(s) | Resolution |
|---|---|
| F-3–F-8, F-10 (two-matrix problem) | One matrix, rebuilt (E4.2-b, seed 4201). All E4.2–E4.6 numbers are placeholders from it. Parallel-analysis values are printed in the lesson (E4.3-c), for n = 300 and for the widget's n = 60 and 1,000 options (F-68). |
| F-7 (89.7%) | Widget prints (1 + \|r₁₂\|)/2 from the rebuilt r₁₂ (E4.3-b); the hand check (1 + 0.79)/2 = 0.895 appears once, in a Try answer. |
| F-9 (bfi α 0.9084 panel), F-11/F-12 (bfi 46% vs 44%; parallel analysis not reported), F-16, F-69/F-70 (AFL panel) | **Dropped.** The bfi data ship in the `psych` package, which the base-R rule excludes, and the AFL panel is off-topic. The α recompute panel is rebuilt on `wellbeing_items.csv`, with Python and Excel routes in an Extension box. Recorded in Part E. |
| F-14 | E4.4.2 sign example uses PC2 for the study-vs-social contrast; PC1 is the general level. |
| F-15 | KMO guide written without the contradictory band: below 0.5 unacceptable; 0.5–0.6 miserable (proceed with caution); 0.6–0.7 mediocre; 0.7–0.8 middling; 0.8–0.9 meritorious; 0.9+ marvellous (Kaiser's 1974 labels, cited). |
| F-17–F-20, F-23–F-28, F-30 | One stability story from E4.7-d / E4.9-b / E4.7-c. Bootstrap ARI and Jaccard numbers supplied (D-4). k = 2 and k = 4 single-start counts are printed, so any "at k = 2…" sentence has a number behind it. The lowest-WSS-run point (F-25) is made a teaching point. Silhouettes for k ± 1 are attributed to their k. The E4.13 evidence chart reads counts with their denominator ("x of 5"). |
| F-21, F-22 | One (WSS, silhouette) pair. E4.7.2 Try 1 rewritten so it does not contradict the headline. |
| plan "k = 1 WSS = 1,600" | With `scale()` (SD divisor n − 1), total SS = (n − 1)p = 1,596, not 1,600. E4.7-b prints both; the lesson states the R value and explains the 4. Recorded in Part E. |
| F-31, F-32, F-33 | Navigation fixed (D-13); "Module 9C" replaced by "Module 9". |
| F-34, F-35 | E4.11 reordered: E4.11.1 Why Distances on Low-Dimensional Maps Mislead (Fundamental) before E4.11.2 t-SNE and UMAP (Extension). One figure, one caption, no dangling reference. |
| F-36, F-37 | Six toy points with **stated coordinates** (E4.8-a); the 40-student tree is the first 40 rows of `engagement.csv`, with its full merge-height list printed (E4.8-b). The two are introduced as different datasets. |
| F-40, F-44, F-45 | E4.14.1 uses eight new items written for this draft (covering E4.2–E4.13, including PCA) plus the two fixed refusal items; "new items" is true. "Topics of this week" removed. |
| F-48–F-50, F-52, F-54, F-55 | All 32 "?" readings dropped; where a precise section is known I cite it instead (ESL 2e §14.2, §14.3.6, §14.3.12, §14.5.1, §14.7.1 — **Muse to confirm section numbers against the print**). Instructor notes removed. Gap notes removed. Badges replaced by true counts (Part B). Rousseeuw (1987) cited in full. |
| F-53 / D-9 | CFA promise dropped (no later topic teaches CFA). |
| F-56–F-60 | Boilerplate purged; each Ask-AI box ends with a topic-specific hand check; no Ask-AI box added to match a session plan, and session plans no longer promise one where none exists. |
| F-62/F-63, F-64, F-66/F-67, F-73/F-74 | Prompt contract written in full (E4.12.1); the worked example meets every demand (k = 2..6 WSS and silhouette, segment means in original units, n per segment) from E4.12-a. A Quick Check is added to E4.12.1. Rubric Lines 1 and 3 are earnable from the page (file name, n, variables, seed; a reproducible expression). Memo lines 4–5 appear only in the model answer, after the task. H1–H6 defined in E4.12.1; H4 and H6 re-defined at first use in E4.13.1. The student → customer relabelling is explained as part of the AI's error. The E4.14 audit companion gets a real noise run (E4.9-c, seed 4932) with n and stability numbers. |
| F-65 | E4.13 model answer behind a collapsible block after the task. |
| F-68 (kNN widget in E4.2.2), F-71/F-72 (recycled gain and clinic memo) | New standardisation widget; fresh gain cohort (E4.14-a, seed 4414, 14 learners); fresh engagement memo. |
| E3.9.3 handover | E4.9.3 quotes E3 finalised held-out AUCs only (logistic 0.745, forest 0.743). |

### 0.D Flags for Muse (need a decision or an action)

- **D-1 Base-R availability.** Every block uses base R `stats`/`utils` only. `factanal()` (maximum-likelihood EFA) and `varimax()` are base. If anything in your extraction lacks `stats`, tell me before filling.
- **D-2 Stability wording.** Prose assumes single-start reruns at k = 3 disagree (≥ 2 distinct partitions) and the bootstrap ARI is well below 1. Sentences carrying that verdict were tagged in the draft; E4.7-d / E4.9-b printed 3 distinct partitions with least-similar pair ARI 0.93 and bootstrap mean ARI 0.769, so five sentences were corrected at fill time — Part E gives the list and the reading rule.
- **D-3 Tier labels I could not read directly** (E4.4.2–E4.4.3, E4.5.x, E4.6.x, E4.7.4): I followed the plan's tier counts and assigned E4.4.3 I, E4.5.2 F, E4.6.3 X, E4.6.4 X, E4.7.4 I. Please check against the rendered pages (minor).
- **D-4 Study time** is computed from this draft's core words (Part B). Output lines cannot be counted until filled; Part B states the provisional basis.
- **D-5 Readings** marked "retained" carry the source's own read/linked markers (`*`, `◊`); I did not re-verify them. New citations are from my knowledge of the published works and need your usual web check.

### 0.E Python cross-checks (design only — not lesson numbers)

Before writing the generators I checked the *designs* in Python (different RNG, so no number below may enter the lesson): a two-factor 5-point design of this shape gave two clear correlation blocks, parallel analysis keeping 2, standardised α in the low 0.6s; a one-continuum engagement design gave mean silhouette highest at k = 2, single-start ARIs at k = 3 as low as about 0.2–0.5, and scaling ARIs around 0.4–0.6. These justify the designs, not any figure.

---

## Part A — Lesson text

**Conventions.**
- ⟦R:block:name⟧ marks a number Muse's R run fills.
- Answers sit in collapsible `<details>` blocks; Extension boxes are blockquotes headed **Extension**. Neither counts towards study time.
- Every R block is labelled `E4.x-y` and was executed by Muse in study order in one fresh R 4.3.3 session (later blocks reuse objects from earlier ones).
- Stability-verdict tags were a drafting aid in draft v1 and were removed at fill time; five sentences were corrected on the R evidence (audit C1).

## E4.1 Pre-Check: Readiness From the Core

Module 9 (optional extra): Advanced Modelling — Categorical, Predictive and Multivariate · Topic 33 of 56 · Assessment (formative) · ◀ E3.17 Post-Check · E4.2 Multivariate Data and Distance ▶
Study time: 60 min
Session plan: 11 min attempt without notes or AI · 3 min read the feedback item by item · 1 min note two revision targets.

**Companion slides for Topic E4.1 (Pre-Check: Readiness From the Core):** [slides (PDF)](slides/topics/E4/E4_1/main.pdf) · [self-study version with answers (PDF)](slides/topics/E4/E4_1/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

### E4.1.1 Ten Items · Fundamental · 50 min

E3 ended by teaching you to distrust a score earned on data the model had already seen. E4 meets a quieter temptation. Its methods take many variables at once and hand back something tidy: two components instead of six questionnaire items, three groups instead of four hundred students, a rule instead of a thousand library loans. Tidy outputs are easy to mistake for findings. Throughout this elective the question is the same: when is a pattern in the output a fact about the students, and when did the method put it there?

The ten items below are a baseline, not a grade. They draw on Weeks 9 to 11, because multivariate methods lean hardest on what you learnt about confounding, residuals and regression with several predictors. Answer without notes or AI. At the end of E4 you will meet a post-check on this elective's own ideas; comparing the two is useful but cautious, because the forms are not equated.

#### Worked example — a preview of the elective's first trap

Ask k-means for three clusters and it returns three clusters. Every time.

- Imagine 400 points scattered as one round, featureless cloud. Ask for k = 3 and the algorithm still splits the cloud into three regions, because its job is to place three centres, not to decide whether three groups exist.
- Ask for k = 5 on the same cloud and you get five regions.
- So the *number* of groups in the output is the analyst's input. Groups appearing is not evidence that groups exist. E4.13 returns to this sentence with real data and real numbers.

**Interactive — k on a featureless cloud.** Slide k from 2 to 5 over a scatter of standardised minutes on the platform against standardised quiz attempts. Every setting returns exactly k coloured regions.

**Try 1.** If k-means always returns exactly k groups, what can the appearance of k groups tell you about the data?
<details><summary>Answer</summary>Nothing by itself. The count was chosen before the algorithm ran. Evidence about structure has to come from somewhere else: how well separated the groups are, whether they reappear when the data or the starting points change, and whether they mean something outside the clustering.</details>

#### The check (Draw 1 · seed 216)

Items 1–8 come from Weeks 9–11; items 9 and 10 are the course's two fixed refusal items, the same in every draw. Topics later in the study order are never used.

**Q1.** Age is a confounder here because it is related to… the score but not district · district but not the score · both district and score · neither district nor score
**Q2.** A curved residual plot suggests… unequal spread of residuals · the straight-line form is wrong · independence of the residuals · a few outliers and nothing else
**Q3.** A funnel-shaped residual plot indicates… non-linearity · independence · unequal variance · non-normal residuals
**Q4.** How many verified sources are required for the capstone question? none · at least ten · only AI-suggested ones · two or three
**Q5.** VIF = 9 multiplies the slope's SE by… 1 · 3 · 9 · 81
**Q6.** A significant slope shows… evidence of a non-zero linear association · that the exposure causes the outcome · a large proportion of variation explained · a good prediction model
**Q7.** Coding faculty as 1–5 in one numeric column… is fine because the codes are numbers · is required for any categorical predictor · forces a meaningless equal-step ordering · creates one indicator per faculty
**Q8.** 'Holding x₂ fixed' in observational data means… x₂ was held constant by the experimenter in a trial · comparing units with the same x₂ within the model · x₂ has been removed from the dataset · x₂ is shown to cause the outcome
**Q9.** AI: 'The survey of 300 gym members shows HK adults exercise 5 hours a week.' Accept? Accept · Refuse: sample does not represent HK adults · Accept with a footnote · Refuse: n too small
**Q10.** AI: 'Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning.' Accept? Accept · Refuse: association from observational data; temperature confounds · Accept if p < 0.05 · Refuse: r must be 1

<details><summary>Answers</summary>Q1 both district and score · Q2 the straight-line form is wrong · Q3 unequal variance · Q4 two or three · Q5 3 · Q6 evidence of a non-zero linear association · Q7 forces a meaningless equal-step ordering · Q8 comparing units with the same x₂ within the model · Q9 Refuse: sample does not represent HK adults · Q10 Refuse: association from observational data; temperature confounds.</details>

**One-minute summary.**
- This is a baseline taken unaided, not a grade.
- An algorithm asked for groups will always return groups.
- This elective teaches you to refuse the claim when the evidence is missing.

Next, the raw material of every multivariate method: one table showing how each variable moves with every other.
**Where this goes next:** ahead to E4.13.1 Unstable Clusters Presented as Natural Types · ahead to E4.14.1 Post-Check.
**Reading:** course material only.

## E4.2 Multivariate Data and Distance

Topic 34 of 56 · E4.LO1 · Builds on E4.1 · ◀ E4.1 Pre-Check · E4.3 Principal Component Analysis ▶
Study time: 120 min
Session plan: 5 min opening question · 25 min lessons, worked examples and R blocks · 10 min Try items and the Ask-AI box (E4.2.1) · 5 min quick checks and reflection.

**Companion slides for Topic E4.2 (Multivariate Data and Distance):** [slides (PDF)](slides/topics/E4/E4_2/main.pdf) · [self-study version with answers (PDF)](slides/topics/E4/E4_2/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

**Dataset banner — `wellbeing_items.csv` (E4.2 to E4.6).** Synthetic teaching data generated for FlippedStat in block E4.2-b (seed 4201), so the generating truth is known: two correlated underlying influences, one on three study items and one on three social items. 300 students answered six statements on a 5-point scale (1 = strongly disagree, 5 = strongly agree):
- q1 "I keep up with the weekly readings." · q2 "I start assignments well before the deadline." · q3 "I attend tutorials prepared." (study items)
- q4 "I have friends on campus I can talk to." · q5 "I take part in at least one society or hall activity." · q6 "I rarely see friends outside class." (social items; q6 is **reverse-worded**, so the file stores it as `q6_raw` and every analysis uses q6 = 6 − q6_raw).

Claims cover this synthetic file, not CUHK students.

### E4.2.1 Covariance and Correlation Matrices · Fundamental · 55 min

The pre-check warned that groups can appear whether or not they exist. Before any grouping, look at the evidence such claims would rest on: how each measured variable moves with every other. For six items that is fifteen pairs, and one table holds them all.

A **covariance matrix** puts each variable's variance on the diagonal and the covariance of each pair off it:

$$\operatorname{cov}(x,y)=\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar x)(y_i-\bar y),\qquad r=\frac{\operatorname{cov}(x,y)}{s_x\,s_y}.$$

A **correlation matrix** is the covariance matrix of the *standardised* variables, so every entry is unit-free, between −1 and 1, with 1s on the diagonal.

- Covariance carries the units of both variables (minutes × posts, say), so its size cannot be compared across pairs. Correlation can.
- Look for **blocks**: sets of items that correlate more with each other than with the rest. A block hints at a shared influence worth summarising. It does not prove one.
- PCA and factor analysis only rearrange what this matrix already contains. Read it first.

#### Worked example — four students, by hand (E4.2-a)

Take x = 2, 4, 6, 8 and y = 1, 3, 2, 6.
- Means: x̄ = 5, ȳ = 3. Deviations: x −3, −1, 1, 3; y −2, 0, −1, 3.
- var(x) = (9 + 1 + 1 + 9)/3 = 6.67; var(y) = (4 + 0 + 1 + 9)/3 = 4.67.
- cov(x, y) = (6 + 0 − 1 + 9)/3 = 14/3 = 4.67.
- r = 4.67 / √(6.67 × 4.67) = 4.67 / 5.58 = 0.84.
- Standardise both variables and compute their covariance: you get 0.84 again. That is the sense in which a correlation matrix *is* a covariance matrix of standardised data.

```r
# E4.2-a — executed by Muse (R 4.3.3, local extraction) — four-point hand example and the distance examples of E4.2.3
x <- c(2, 4, 6, 8); y <- c(1, 3, 2, 6)
round(c(var_x = var(x), var_y = var(y), cov_xy = cov(x, y), r = cor(x, y),
        cov_of_z = cov(as.vector(scale(x)), as.vector(scale(y)))), 2)
A <- c(1, 2); B <- c(4, 6)
c(euclidean = sqrt(sum((A - B)^2)), manhattan = sum(abs(A - B)),
  dist_euclid = as.numeric(dist(rbind(A, B))), dist_manhattan = as.numeric(dist(rbind(A, B), "manhattan")))
s1 <- c(1, 2, 3); s2 <- 2 * s1
c(correlation_distance = 1 - cor(s1, s2), euclidean_s1_s2 = round(sqrt(sum((s1 - s2)^2)), 3))
```
```
OUTPUT E4.2-a — executed by Muse (R 4.3.3, local extraction)
   var_x    var_y   cov_xy        r cov_of_z 
    6.67     4.67     4.67     0.84     0.84 
     euclidean      manhattan    dist_euclid dist_manhattan 
             5              7              5              7 
correlation_distance      euclidean_s1_s2 
               0.000                3.742 
```

#### Worked example — the wellbeing matrix (E4.2-b)

```r
# E4.2-b — executed by Muse (R 4.3.3, local extraction) — generate wellbeing_items.csv (seed 4201) and print its correlation matrix
set.seed(4201)
n_wb     <- 300
f_study  <- rnorm(n_wb)
f_social <- 0.3 * f_study + sqrt(1 - 0.3^2) * rnorm(n_wb)       # the two influences correlate 0.3
lam      <- c(0.76, 0.74, 0.70, 0.70, 0.68, 0.66)
fac      <- cbind(f_study, f_study, f_study, f_social, f_social, f_social)
cuts_std  <- c(-Inf, -1.3, -0.4, 0.4, 1.3, Inf)
cuts_easy <- c(-Inf, -2.0, -1.2, -0.3, 0.5, Inf)                  # q3 is an 'easy' item: answers bunch at 5
resp <- sapply(1:6, function(j) {
  z <- lam[j] * fac[, j] + sqrt(1 - lam[j]^2) * rnorm(n_wb)
  as.integer(cut(z, if (j == 3) cuts_easy else cuts_std)) })
wb <- data.frame(student_id = sprintf("W%03d", 1:n_wb),
                 q1 = resp[, 1], q2 = resp[, 2], q3 = resp[, 3],
                 q4 = resp[, 4], q5 = resp[, 5], q6_raw = 6L - resp[, 6])   # q6 stored as worded
write.csv(wb, "wellbeing_items.csv", row.names = FALSE)
X  <- cbind(as.matrix(wb[, c("q1", "q2", "q3", "q4", "q5")]), q6 = 6L - wb$q6_raw)   # recode q6
Rw <- cor(X)
c(n = nrow(X), complete_rows = sum(complete.cases(X)))
round(Rw, 2)
mean_offdiag <- function(M) mean(M[upper.tri(M)])
round(c(within_study = mean_offdiag(Rw[1:3, 1:3]), within_social = mean_offdiag(Rw[4:6, 4:6]),
        between = mean(Rw[1:3, 4:6]), rbar_all = mean_offdiag(Rw)), 3)
```
```
OUTPUT E4.2-b — executed by Muse (R 4.3.3, local extraction)
            n complete_rows 
          300           300 
     q1   q2   q3   q4   q5   q6
q1 1.00 0.59 0.53 0.16 0.11 0.15
q2 0.59 1.00 0.45 0.16 0.15 0.14
q3 0.53 0.45 1.00 0.15 0.10 0.18
q4 0.16 0.16 0.15 1.00 0.40 0.45
q5 0.11 0.15 0.10 0.40 1.00 0.42
q6 0.15 0.14 0.18 0.45 0.42 1.00
 within_study within_social       between      rbar_all 
        0.525         0.423         0.145         0.277 
```

- n = 300 students, all rows complete.
- Within the study block (q1–q3) the correlations average 0.525; within the social block (q4–q6) they average 0.423.
- Between blocks they average only 0.145.
- Two blocks, then. That is a pattern worth summarising in E4.3 — and a hypothesis about two influences, not yet a finding.

**Picture it.** A correlation matrix is a hall's seating plan at a high-table dinner: at a glance you see who sits near whom.
**Where the picture breaks.** The plan shows who sat together, never why, and never whether they would choose the same seats next week.

**Interactive — order the matrix.** Toggle the item order between *grouped by content* (q1–q3, q4–q6) and *interleaved* (q1, q4, q2, q5, q3, q6). The numbers in the heat map are the rebuilt matrix (E4.2-b). The blocks are obvious in one order and invisible in the other; the matrix has not changed, only your ability to see it.

**Ask AI to draft it for you.** *Goal:* a heat map a reader can interpret without guessing. *Prompt:* "In R, read wellbeing_items.csv, create q6 = 6 − q6_raw, print the number of complete rows, and draw a correlation heat map of q1–q6 with each value printed to 2 decimals, a diverging colour scale centred at 0, and items in the order q1–q6. Use base R graphics only."
*Read the draft before running it:*
- Is q6 recoded before the correlations are computed?
- Is the complete-row n printed, or is pairwise deletion stated?
- Is the colour scale centred at 0, so +0.3 and −0.3 look equally strong?
- *Hand check:* pick one pair, say q1 and q2, and confirm the printed value against the matrix from E4.2-b.

**Try 1.** Which entries of any correlation matrix are always exactly 1, and why?
<details><summary>Answer</summary>The diagonal: each variable correlates perfectly with itself.</details>

**Try 2.** If you forgot to recode q6, what would happen to its correlations with q4 and q5?
<details><summary>Answer</summary>They would change sign: q6_raw runs the opposite way, so a block of positive correlations would show a negative row and column for q6.</details>

**Quick check.** A correlation matrix is the covariance matrix of… the raw unscaled data · the standardised data · the ranks · the residuals
<details><summary>Answer</summary>the standardised data</details>

**One-minute summary.**
- Covariance carries units; correlation is the unit-free version.
- Look for blocks of items that move together before summarising anything.
- Recode reverse-worded items first.

Next, why the variables must share a scale before distances or components mean anything.
**Where this goes next:** ahead to E4.2.2 Standardisation · back to 10.1 correlation as description.
**Reading (retained):** PSUM Lesson 1 (covariance and correlation matrices)◊.

### E4.2.2 Standardisation · Fundamental · 30 min

The correlation matrix worked because every item was standardised. Leave a variable in its own units and the units take over. E3.5.2 met this with nearest neighbours; here it bites in variance-based methods.

**Standardise** each variable to mean 0 and SD 1:

$$z=\frac{x-\bar x}{s}.$$

- PCA, k-means and hierarchical clustering all work with variances or distances, so a variable with a large spread dominates them — whether or not it matters more.
- PCA on standardised variables is PCA on the correlation matrix.
- Raw (covariance) PCA is defensible only when all variables share units and their spreads are meaningful — say, six items on the same 1–5 scale, where you want an item that people disagree about more to count for more.
- Report the scaling choice. Without it a reader cannot interpret any component or cluster.

#### Worked example — income and age (E4.2-c)

Income in Hong Kong dollars has SD about 8,000; age in years has SD about 5 (the same SDs as E3.5.2).
- Variance ratio: 8,000² : 5² = 64,000,000 : 25 = 2,560,000 : 1.
- Run PCA on the raw variables and PC1 is income, almost entirely: its squared loading on income is 1.0000.
- Run it on standardised variables and the two squared loadings are 0.5 and 0.5. With two variables, standardised PC1 always weighs them equally; what changes with their correlation is how much variance PC1 captures, not the weights.
- Measure income in thousands of dollars instead, and the raw PC1 changes: its squared loading on income becomes 0.9867. A summary that changes when you change currency units was a summary of the units.

```r
# E4.2-c — executed by Muse (R 4.3.3, local extraction) — raw versus standardised PCA on income and age
set.seed(4223)
ia <- data.frame(income = rnorm(300, 25000, 8000), age = rnorm(300, 30, 5))
round(c(sd_income = sd(ia$income), sd_age = sd(ia$age), design_ratio = 8000^2 / 5^2), 1)
raw_pc1 <- eigen(cov(ia))$vectors[, 1]
std_pc1 <- eigen(cor(ia))$vectors[, 1]
k_pc1   <- eigen(cov(data.frame(income_k = ia$income / 1000, age = ia$age)))$vectors[, 1]
round(rbind(raw_sq = raw_pc1^2, std_sq = std_pc1^2, thousands_sq = k_pc1^2), 4)  # columns: income, age
```
```
OUTPUT E4.2-c — executed by Muse (R 4.3.3, local extraction)
   sd_income       sd_age design_ratio 
      7892.0          4.8    2560000.0 
               [,1]   [,2]
raw_sq       1.0000 0.0000
std_sq       0.5000 0.5000
thousands_sq 0.9867 0.0133
```

**Picture it.** Standardising is converting a bill in yen, euros and Hong Kong dollars into one currency before adding it up.
**Where the picture breaks.** If every price was already in Hong Kong dollars, converting changes nothing useful — and it can hide the fact that one item really does cost more.

**Interactive — units slider.** Rescale income (dollars → hundreds → thousands) and watch raw PC1's income share fall while the standardised share stays at 50%. The widget draws its values from the formulas in E4.2-c; its income–age sample is the seed-4223 draw.

**Try 1.** A raw PCA reports PC1 loading 0.99 on income. What is the problem, and what would you check?
<details><summary>Answer</summary>PC1 is probably income in disguise, because income's variance dwarfs everything else. Compare the variables' SDs; rerun on standardised variables and see whether PC1 still means the same thing.</details>

**Quick check.** PCA on standardised variables uses the… covariance matrix of raw data · distance matrix · correlation matrix · residuals
<details><summary>Answer</summary>correlation matrix</details>

**One-minute summary.**
- Large-unit variables dominate variance- and distance-based methods.
- Standardise unless shared units make spread meaningful.
- State the scaling in every report.

Next, once variables share a scale: what does "similar" mean?
**Where this goes next:** back to E3.5.2 Scaling · ahead to E4.7.3 Scaling.
**Reading (retained):** THU §4.12 (standardise before k-means)*.

### E4.2.3 Distance Measures · Intermediate · 20 min

With variables on one scale, a choice remains before any clustering: is student A more like B or like C? The answer depends on the distance, and no algorithm chooses it for you.

$$d_{\text{Euclid}}(x,x')=\sqrt{\textstyle\sum_j (x_j-x'_j)^2},\quad d_{\text{Manhattan}}(x,x')=\textstyle\sum_j |x_j-x'_j|,\quad d_{\text{cor}}(x,x')=1-r(x,x').$$

- **Euclidean** is straight-line distance; one large difference counts heavily because it is squared.
- **Manhattan** adds absolute differences, so one big difference counts less.
- **Correlation distance** compares the *shape* of two profiles and ignores their level.
- **Jaccard** distance compares yes/no profiles by overlap; **Gower** handles mixed variable types.
- k-means uses squared Euclidean distance, so its clusters inherit that geometry. Choose the distance to match what "similar" means in your question.

#### Worked example — A = (1, 2), B = (4, 6) (E4.2-a)

- Differences: 3 and 4.
- Euclidean: √(9 + 16) = 5.0. Manhattan: 3 + 4 = 7.
- Same two students, two distances. The measure is part of the answer.
- A student who studies 1, 2, 3 hours on three days and one who studies 2, 4, 6 hours have the same pattern at a different level: correlation distance 0, Euclidean distance 3.742.

**Picture it.** Euclidean is the crow flying from Sha Tin to Central; Manhattan is the taxi following the roads; correlation distance compares the shape of two skylines, not their height.
**Where the picture breaks.** Each picture quietly defines a different "similar". Pick the one your question travels.

**Interactive — match the distance.** Four rows: *straight-line distance on standardised scores*; *sum of absolute differences*; *weekly study-time pattern regardless of total hours*; *overlap of courses taken (yes/no)*. Choose Euclidean, Manhattan, correlation or Jaccard for each.

**Try 1.** Using E4.2-a, why is the correlation distance between (1, 2, 3) and (2, 4, 6) exactly 0?
<details><summary>Answer</summary>The second profile is the first doubled, so r = 1 and 1 − r = 0. Level differs; shape does not.</details>

**Quick check.** Which distance ignores overall level and compares pattern? correlation · Euclidean · Manhattan · Jaccard
<details><summary>Answer</summary>correlation</details>

**One-minute summary.**
- Different distances measure different kinds of similarity.
- Match the distance to the question.
- Report distance and scaling together.

Next, PCA summarises six items in fewer numbers.
**Where this goes next:** ahead to E4.8.1 Linkage Choices.
**Reading (retained):** MDSR §11.1.3 (Euclidean distance)*.

## E4.3 Principal Component Analysis

Topic 35 of 56 · Essential · E4.LO2 · Builds on E4.2 · ◀ E4.2 · E4.4 Interpreting and Misusing PCA ▶
Study time: 135 min
Session plan: 5 min opening question · 40 min lessons, worked examples and R blocks · 25 min Try items and interactives · 10 min Ask-AI boxes (E4.3.1, E4.3.4) · 10 min quick checks and reflection.

**Companion slides for Topic E4.3 (Principal Component Analysis):** [slides (PDF)](slides/topics/E4/E4_3/main.pdf) · [self-study version with answers (PDF)](slides/topics/E4/E4_3/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

### E4.3.1 Variance Explained · Fundamental · 40 min

You can read a correlation matrix and you know to standardise. Principal component analysis (PCA) asks a practical question: six numbers per student — could two carry most of the information?

PCA builds new variables, **components**, each a weighted sum of the standardised items. The weights are chosen so that PC1 has the largest possible variance, PC2 the largest remaining variance while uncorrelated with PC1, and so on. With p standardised items:

$$\lambda_1\ge\lambda_2\ge\dots\ge\lambda_p,\qquad \sum_{j=1}^{p}\lambda_j=p,\qquad \text{PVE}_j=\frac{\lambda_j}{p}.$$

The λⱼ are the **eigenvalues** of the correlation matrix: the variance each component carries. The total variance is p because each standardised item contributes variance 1.

- Components are uncorrelated, so they never double-count.
- A few components can summarise many correlated items.
- This is dimension reduction — a summary of what you measured — not the discovery of hidden entities.

#### Worked example — the wellbeing items (E4.3-a)

```r
# E4.3-a — executed by Muse (R 4.3.3, local extraction) — eigenvalues, PVE, loadings and communalities (needs E4.2-b)
e     <- eigen(Rw)
lam_w <- e$values
V     <- e$vectors
V[, 1] <- V[, 1] * sign(sum(V[, 1]))      # sign convention: PC1 loadings sum to a positive number
V[, 2] <- V[, 2] * sign(V[1, 2])          # sign convention: q1 loads positively on PC2
round(rbind(eigenvalue = lam_w, PVE = lam_w / 6, cumulative = cumsum(lam_w) / 6), 3)
c(sum_of_eigenvalues = sum(lam_w))
A2 <- V[, 1:2] %*% diag(sqrt(lam_w[1:2])); dimnames(A2) <- list(colnames(X), c("PC1", "PC2"))
h2 <- rowSums(A2^2)
round(cbind(A2, communality = h2), 2)
round(c(mean_communality = mean(h2), PVE_two = sum(lam_w[1:2]) / 6,
        discarded = 1 - sum(lam_w[1:2]) / 6), 3)
p <- prcomp(X, scale. = TRUE)
stopifnot(isTRUE(all.equal(p$sdev^2, lam_w)))    # prcomp agrees with eigen()
```
```
OUTPUT E4.3-a — executed by Muse (R 4.3.3, local extraction)
            [,1]  [,2]  [,3]  [,4]  [,5]  [,6]
eigenvalue 2.399 1.502 0.615 0.573 0.515 0.395
PVE        0.400 0.250 0.103 0.096 0.086 0.066
cumulative 0.400 0.650 0.753 0.848 0.934 1.000
sum_of_eigenvalues 
                 6 
    PC1   PC2 communality
q1 0.72  0.47        0.75
q2 0.70  0.43        0.68
q3 0.67  0.42        0.63
q4 0.57 -0.54        0.62
q5 0.52 -0.57        0.60
q6 0.57 -0.55        0.63
mean_communality          PVE_two        discarded 
            0.65             0.65             0.35 
```

- The six eigenvalues are 2.399, 1.502, 0.615, 0.573, 0.515, 0.395. They sum to 6, the number of standardised items.
- PC1 explains 0.400 of the variance; PC2 a further 0.250; together 0.650.
- The third would add 0.103 (cumulative 0.753). Whether that is worth having is E4.3.2's question.

**Picture it.** PCA is choosing camera angles for a sculpture in the University Library foyer: the first photograph shows the widest view, the second the widest view at right angles to the first.
**Where the picture breaks.** Two photographs never show the whole sculpture, and two components never keep all of six items. Some detail is always — knowingly — left out.

**Interactive — two items, one ellipse (seed 4201 data).** The scatter shows standardised q1 against q2 from `wellbeing_items.csv`. With two standardised variables, PC1's PVE is (1 + |r|)/2 and the loadings are ±0.707 whatever r is. The caption prints the rebuilt values: r₁₂ = 0.588, PC1 explains 0.794. A slider lets you set r yourself and watch the ellipse narrow as PVE climbs towards 1.

```r
# E4.3-b — executed by Muse (R 4.3.3, local extraction) — the two-variable PCA widget's numbers
r12 <- Rw[1, 2]; e12 <- eigen(Rw[1:2, 1:2])
round(c(r12 = r12, PVE1_formula = (1 + abs(r12)) / 2, PVE1_eigen = e12$values[1] / 2,
        abs_loading = abs(e12$vectors[1, 1])), 3)
```
```
OUTPUT E4.3-b — executed by Muse (R 4.3.3, local extraction)
         r12 PVE1_formula   PVE1_eigen  abs_loading 
       0.588        0.794        0.794        0.707 
```

**Ask AI to draft it for you.** *Goal:* PCA code that reports variance explained honestly. *Prompt:* "In R (base only), read wellbeing_items.csv, set q6 = 6 − q6_raw, keep complete rows and print n, run prcomp on q1–q6 with scale. = TRUE, and print the eigenvalues (sdev squared), the proportion of variance explained and the cumulative proportion, each to 3 decimals."
*Read the draft before running it:*
- Is `scale. = TRUE` set, so PCA sees standardised items?
- Do the proportions sum to 1 across all six components?
- Is n printed?
- *Hand check:* the eigenvalues must sum to 6. Add them yourself.

**Try 1.** Four standardised items have eigenvalues 2.0, 1.1, 0.6, 0.3. What is the PVE of PC1?
<details><summary>Answer</summary>2.0 / 4 = 0.50, or 50%. (Check first: the four eigenvalues sum to 4.0, as they must.)</details>

**Try 2.** An AI summary reports eigenvalues 3.0, 1.5, 0.9, 0.6 for four standardised items and says PC1 explains 75%. Accept?
<details><summary>Answer</summary>Refuse. Four standardised items have eigenvalues summing to 4, but these sum to 6.0, so at least one number is wrong; no PVE built on them can be trusted until the eigenvalues are recomputed.</details>

**Try 3.** For two standardised items with r = 0.79, what share does PC1 explain?
<details><summary>Answer</summary>(1 + 0.79)/2 = 0.895, i.e. 89.5%.</details>

**Quick check.** On standardised data the eigenvalues sum to… 1 · n · the number of variables · 100
<details><summary>Answer</summary>the number of variables</details>

**One-minute summary.**
- Components are uncorrelated weighted sums of the standardised items, ordered by variance.
- PVE = eigenvalue ÷ number of items.
- PCA summarises; it does not discover.

Next, how many components to keep.
**Where this goes next:** ahead to E4.3.2 Scree Plot.
**Reading (retained):** THU §4.11*; MDSR §12.2*; ISL (2e) §12.2 (principal components analysis)◊. **New:** ESL (2e) §14.5.1 Principal Components.

### E4.3.2 Scree Plot · Fundamental · 25 min

Nothing inside PCA says "stop at two". With six components of shrinking variance in front of you, where do you stop, and how do you defend it?

- **Scree plot.** Plot the eigenvalues in order and look for the elbow, where the steep fall becomes a gentle slope.
- **Parallel analysis** (Horn, 1965). Generate many random datasets with the same n and number of items and no correlation at all, compute their eigenvalues, and keep each observed component only while its eigenvalue beats the random benchmark (here the 95th percentile). This is the check this course recommends first.
- **Kaiser's rule** (eigenvalue above 1). Easy, and it often keeps too many, especially with many items.
- Use the criteria together, ask whether the kept components can be interpreted, and report the values, so a reader can see whether the choice was clear-cut or borderline.

#### Worked example — how many? (E4.3-c)

```r
# E4.3-c — executed by Muse (R 4.3.3, local extraction) — parallel analysis (seed 4331, 1,000 random datasets)
pa_bench <- function(n, p = 6, reps = 1000, seed = 4331) {
  set.seed(seed)
  ev <- replicate(reps, eigen(cor(matrix(rnorm(n * p), n, p)), only.values = TRUE)$values)
  apply(ev, 1, quantile, probs = 0.95) }
pa300 <- pa_bench(300)
round(rbind(observed = lam_w, random95_n300 = pa300), 2)
first_fail <- which(lam_w <= pa300)[1]
c(kaiser_keeps = sum(lam_w > 1), parallel_keeps = first_fail - 1)
round(rbind(random95_n60 = pa_bench(60), random95_n1000 = pa_bench(1000)), 2)  # widget options
```
```
OUTPUT E4.3-c — executed by Muse (R 4.3.3, local extraction)
              [,1] [,2] [,3] [,4] [,5] [,6]
observed      2.40 1.50 0.62 0.57 0.52 0.40
random95_n300 1.27 1.15 1.07 1.00 0.94 0.87
  kaiser_keeps parallel_keeps 
             2              2 
               [,1] [,2] [,3] [,4] [,5] [,6]
random95_n60   1.64 1.34 1.16    1 0.87 0.73
random95_n1000 1.15 1.09 1.04    1 0.97 0.93
```

- Observed: 2.40, 1.50, 0.62, 0.57, 0.52, 0.40.
- Random-data 95th percentiles for n = 300: 1.27, 1.15, 1.07, 1.00, 0.94, 0.87.
- The first two observed eigenvalues beat their random counterparts; the third, 0.615, falls below 1.07. Parallel analysis keeps 2; Kaiser keeps 2; the elbow sits after component 2.
- All three agree, and two components are interpretable (E4.3.3). That is a clear case. When the criteria disagree, say so.

**Picture it.** A scree plot is Lion Rock seen side-on: the cliff is signal, the rubble at the foot is noise.
**Where the picture breaks.** Some hills have no cliff, only a gentle slope. Then no rule convinces, and the honest report says the number is uncertain.

**Interactive — sample size.** Switch n between 60, 300 and 1,000. The gold line is the observed eigenvalues (n = 300 only; the file has 300 rows); the teal line is the random benchmark for the chosen n, from E4.3-c. Smaller samples produce larger random eigenvalues, so the bar to clear rises.

**Try 1.** Eigenvalues 2.1, 1.05, 0.98, 0.95, … for a set of items. How many does Kaiser keep, and is that convincing?
<details><summary>Answer</summary>Two (2.1 and 1.05 exceed 1). Not convincing: 1.05 barely clears 1 and sits in a gentle slope with 0.98 and 0.95. Parallel analysis would very likely keep only one.</details>

**Quick check.** Parallel analysis compares observed eigenvalues with… those from random data of the same size · 1 · the scree elbow · n
<details><summary>Answer</summary>those from random data of the same size</details>

**One-minute summary.**
- Scree, parallel analysis and Kaiser together; parallel analysis first.
- Interpretability is a criterion too.
- Report the rule and its numbers.

Next, what the two kept components mean.
**Where this goes next:** ahead to E4.6.2 Number of Factors.
**Reading (retained):** THU §10.1.2 (scree plot; elbow)*; ISL (2e) §12.2.4◊. **New:** Horn, J. L. (1965). A rationale and test for the number of factors in factor analysis. *Psychometrika*, 30(2), 179–185.

### E4.3.3 Loadings · Fundamental · 20 min

Parallel analysis kept two components. A component is only a recipe until you read its ingredients.

For standardised PCA, the **loading** of item i on component j is the correlation between the item and the component: aᵢⱼ = vᵢⱼ√λⱼ, where vᵢⱼ is the eigenvector weight. An item's **communality** is the share of its variance the kept components retain:

$$h_i^2=\sum_{j\ \text{kept}} a_{ij}^2 .$$

- Read the *pattern* of strong loadings (|a| above roughly 0.4–0.5) and their signs, not one weight alone.
- A component on which every item loads with the same sign is a **general level**: high scorers tend to be high on everything.
- A component that pits one group of items against another is a **contrast**: it describes a balance, not a level.

#### Worked example — two retained components (E4.3-a)

- PC1 loadings: 0.72, 0.70, 0.67, 0.57, 0.52, 0.57 — all positive (by the sign convention) and of similar size. A general level of agreement across all six statements.
- PC2 loadings: 0.47, 0.43, 0.42, −0.54, −0.57, −0.55 — positive for q1–q3, negative for q4–q6. A contrast between the study block and the social block.
- q1 loads (0.72, 0.47), so its communality is 0.72² + 0.47² = 0.75: that share of q1's variance survives in the two-number summary.
- Communalities for q1–q6: 0.75, 0.68, 0.63, 0.62, 0.60, 0.63. Their mean, 0.65, equals the two-component PVE, 0.650 — not a coincidence: both are total retained variance divided by 6.

**Picture it.** Loadings are a recipe: how much of each ingredient, and which way it is stirred.
**Where the picture breaks.** Flip every sign in a recipe and the dish is the same; flip every sign in a component and nothing changes but the label (E4.4.2).

**Interactive — loading bars.** Bars for PC1 and PC2 from E4.3-a, with a toggle that flips the sign of either component. Flipping changes the bars' direction and nothing else.

**Try 1.** PC2 loadings: q1 0.5, q2 0.5, q3 0.4, q4 −0.6, q5 −0.6, q6 −0.6. What does PC2 describe?
<details><summary>Answer</summary>A contrast: students high on PC2 lean towards the study items relative to the social items; low scorers the reverse. It is a balance between the blocks, not an overall level.</details>

**Quick check.** A component with similar, same-sign loadings on all items is usually… a contrast between item groups · noise that can be ignored · a general (overall) dimension · a sign of coding errors
<details><summary>Answer</summary>a general (overall) dimension</details>

**One-minute summary.**
- Loadings are item–component correlations in standardised PCA.
- Read patterns and signs together.
- Communality is the share of an item that the kept components retain.

Next, turning components into a position for each student.
**Where this goes next:** ahead to E4.4.1 Naming Components · ahead to E4.4.3 Information Lost.
**Reading (retained):** THU §4.11 (loadings, biplot)*.

### E4.3.4 Scores · Intermediate · 30 min

Every student now has a PC1 score and a PC2 score: two numbers in place of six. What may you legitimately do with them?

A **score** is a student's position on a component: the weighted sum of their standardised items with the fitted weights, sᵢⱼ = Σₖ zᵢₖ vₖⱼ.

- Scores on different components are uncorrelated by construction, and the variance of the PCⱼ scores equals λⱼ.
- Use them to plot students, to spot unusual cases, or as uncorrelated predictors in a later model — remembering each coefficient then describes a mixture of items.
- **Score new students with the old recipe**: the original means, SDs and weights. Refitting on the new students gives different axes, and scores on different axes cannot be compared.
- Plot the scores *before* clustering. A continuous cloud carved into groups is still a continuous cloud.

#### Worked example — score plot and a new student (E4.3-d)

```r
# E4.3-d — executed by Muse (R 4.3.3, local extraction) — PC scores, their properties, and scoring a new student
Z <- scale(X)
S <- Z %*% V[, 1:2]; colnames(S) <- c("PC1", "PC2")
round(c(var_PC1 = var(S[, 1]), var_PC2 = var(S[, 2]), cor_PC1_PC2 = cor(S[, 1], S[, 2])), 3)
round(apply(S, 2, quantile, probs = c(0, 0.25, 0.5, 0.75, 1)), 2)
new_student <- c(q1 = 4, q2 = 4, q3 = 5, q4 = 2, q5 = 2, q6 = 3)
z_new <- (new_student - attr(Z, "scaled:center")) / attr(Z, "scaled:scale")
round(drop(z_new %*% V[, 1:2]), 2)
```
```
OUTPUT E4.3-d — executed by Muse (R 4.3.3, local extraction)
    var_PC1     var_PC2 cor_PC1_PC2 
      2.399       1.502       0.000 
       PC1   PC2
0%   -3.88 -3.82
25%  -1.15 -0.80
50%   0.03  0.04
75%   1.05  0.84
100%  3.86  2.93
[1] 0.64 1.79
```

- The PC1 scores have variance 2.399 (= λ₁) and correlate 0.000 with the PC2 scores.
- The 300 points form one cloud: PC1 scores run from −3.88 to 3.86 with no gap. There is no visible split into groups, which is worth knowing before anyone runs k-means on these scores.
- A new student answering 4, 4, 5, 2, 2, 3 (after recoding q6) scores (0.64, 1.79): above average on PC1, and well towards the study end of PC2.

**Picture it.** Scores are each student's coordinates on the new map PCA has drawn.
**Where the picture breaks.** A map with mislabelled axes still gives coordinates. Saying what the axes mean is a separate, human step.

**Interactive — score plot.** All 300 students on PC1 against PC2, from E4.3-d. Hover a point to see its six answers.

> **Extension — PCA and factor analysis, side by side (skippable).** PCA and exploratory factor analysis (EFA, E4.6) are often run on the same items and often confused. PCA is a data-reduction method: it re-expresses the items as uncorrelated weighted sums and assumes nothing about *why* the items correlate. EFA writes down a model — each item is a loading times a few unobserved factors plus an error unique to that item — and estimates it, so it separates shared variance from item-specific noise. With many items and high communalities the two give similar loadings; with few items or low communalities, PCA loadings run higher because they absorb unique variance as well. Choose by question: *summarise these items* (PCA) or *model what they might share* (EFA).
>
> **Extension — the same scores in Python (cross-check only).** `from sklearn.pipeline import make_pipeline; from sklearn.preprocessing import StandardScaler; from sklearn.decomposition import PCA` — fit `make_pipeline(StandardScaler(), PCA(2))` on q1–q6 and compare `explained_variance_` with E4.3-a. Expect tiny differences: scikit-learn's scaler divides by n, R's by n − 1. Signs may be flipped (E4.4.2).

**Ask AI to draft it for you.** *Goal:* scores that new students can be added to correctly. *Prompt:* "In base R, fit PCA with prcomp(scale. = TRUE) on q1–q6 of wellbeing_items.csv (q6 = 6 − q6_raw), plot PC1 against PC2 scores with each axis labelled by its percentage of variance explained, and then score a new data frame of students with predict() on the SAME fitted object, without refitting."
*Read the draft before running it:*
- Are new students scored with `predict()` on the original fit, never with a new `prcomp()` call?
- Are the axes labelled with each component's PVE?
- Is q6 recoded in the new data too?
- *Hand check:* the variance of the PC1 scores must equal the first eigenvalue from E4.3-a.

**Try 1.** Why not refit PCA on next semester's students to score them?
<details><summary>Answer</summary>A refit gives new means, SDs and weights, so the axes change and the two semesters' scores no longer sit on the same map.</details>

**Quick check.** PC scores for new students should use… a PCA refitted on the new students alone · raw data · the original fitted means, SDs and weights · random weights
<details><summary>Answer</summary>the original fitted means, SDs and weights</details>

**One-minute summary.**
- Scores are positions: fitted weighted sums for each student.
- Plot them before claiming groups.
- New students are scored with the original recipe.

Next, the human step: naming a component without inventing a trait.
**Where this goes next:** ahead to E4.9.3 Clustering Versus Classification · ahead to E4.11.1.
**Reading (retained):** THU §4.11 (plotting component scores)*.

## E4.4 Interpreting and Misusing PCA

Topic 36 of 56 · E4.LO2 · Builds on E4.3 · ◀ E4.3 · E4.5 Scale Reliability ▶
Study time: 80 min
Session plan: 5 min opening question · 15 min lessons and worked examples · 5 min Try items · 5 min quick checks and reflection.

**Companion slides for Topic E4.4 (Interpreting and Misusing PCA):** [slides (PDF)](slides/topics/E4/E4_4/main.pdf) · [self-study version with answers (PDF)](slides/topics/E4/E4_4/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

### E4.4.1 Naming Components · Fundamental · 20 min

You call PC2 "introversion". A classmate looking at the same loadings calls it "academic focus". Who is right, and what evidence could settle it?

Naming a component is **interpretation, not discovery**. The mathematics delivers a weighted combination of items; the name is your reading of that combination.

- Build the name from the strongest loadings *and* the actual wording of those items.
- Check the weak and opposite-signed items: a good name must not contradict them.
- Write the evidence beside the name — which items, which direction, what wording — so readers can test your reading instead of trusting it.
- Prefer names that stay close to the items ("study items relative to social items") over grand traits ("introversion") that six questionnaire statements cannot carry.
- A loaded label attached to *people* is the error the course codes **H6** (a loaded or stigmatising label presented as if it were a finding; 1.5.4). It is just as much an error when you invent the label as when an AI does.

#### Worked example — naming PC2 (E4.3-a)

- Positive loadings: q1–q3 (readings, early starts, prepared for tutorials). High PC2 goes with agreeing with the study statements.
- Negative loadings: q4–q6 (friends to talk to, society activity, seeing friends outside class, after recoding). High PC2 goes with agreeing *less* with the social statements.
- So PC2 is a balance, not a level. A careful name: "study items relative to social items".
- "Introversion" fails the evidence check: no item asks about introversion, and a student high on PC2 may simply be very studious *and* sociable but more studious. "Academic focus" is closer, but still a trait claim the items do not test.

**Picture it.** Naming a component is like naming a cloud: the name helps you talk about it, but the cloud did not choose it.
**Where the picture breaks.** Two people can name the same cloud differently and both be reasonable — which is exactly why the loadings must be printed next to the name.

**Interactive — name it.** The PC1 and PC2 loading bars from E4.3-a, with the six item wordings beside them. Type a name for PC1, then tick which items support it and which would contradict it.

**Try 1.** Write a cautious name for a component that contrasts the study items with the social items.
<details><summary>Answer</summary>Something like "study relative to social engagement (items 1–3 versus 4–6)". It names the contrast and points to the items, without claiming a personality trait.</details>

**Quick check.** A component's name comes from… the default label the software prints · interpretation of loadings and item wording · the size of its eigenvalue alone · the random seed
<details><summary>Answer</summary>interpretation of loadings and item wording</details>

**One-minute summary.**
- Names are interpretations, not discoveries.
- Show the loadings and the wording behind each name.
- Keep names descriptive and close to the items.

Next, a quieter trap: the sign of a component is arbitrary.
**Where this goes next:** ahead to E4.4.2 Sign Indeterminacy · back to 13.4.2 Fair Group Comparisons.
**Reading (retained):** THU §4.11 Ex. 4.25 (what the components measure; partial)*; ISL (2e) §12.2.1–12.2.2◊.

### E4.4.2 Sign Indeterminacy · Fundamental · 25 min

Run the same PCA in two programs and PC2 may come back with every sign reversed. Neither program is wrong.

If v is an eigenvector of the correlation matrix, so is −v, with the same eigenvalue. A component and its mirror image explain exactly the same variance. Flipping a component's sign flips every loading *and* every score on it together, and leaves the PVE untouched.

- Never interpret the bare sign of one loading. Interpret signs *relative to each other*: which items share a sign, which oppose it.
- When you report, fix a convention (this course: PC1 loadings sum to a positive number; q1 loads positively on PC2) and say so.
- Be wary when comparing components across samples, software or years: a flipped sign can look like a reversed finding.

#### Worked example — two packages, one PC2 (E4.4-a)

- Package A reports PC2 with q1–q3 positive and q4–q6 negative.
- Package B reports q1–q3 negative and q4–q6 positive.
- In A, a high PC2 score means "study relative to social"; in B, a high score means "social relative to study". The students' positions are mirrored, the variance explained is identical, and the substantive reading — one contrast between the two blocks — is the same.
- E4.4-a flips PC1 to show the general case: PVE before 0.4, after 0.4; correlation between the original and flipped scores −1.0.

```r
# E4.4-a — executed by Muse (R 4.3.3, local extraction) — sign flip, and what two components leave out (needs E4.3-a, E4.3-d)
S1_flip <- Z %*% (-V[, 1])
round(c(PVE_before = lam_w[1] / 6, PVE_after = var(drop(S1_flip)) / 6,
        cor_scores = cor(S[, 1], drop(S1_flip))), 3)
round(cbind(communality = h2, lost = 1 - h2), 2)
resid <- Rw - A2 %*% t(A2); diag(resid) <- NA
round(c(max_abs_residual_corr = max(abs(resid), na.rm = TRUE),
        mean_abs_residual_corr = mean(abs(resid), na.rm = TRUE)), 3)
```
```
OUTPUT E4.4-a — executed by Muse (R 4.3.3, local extraction)
PVE_before  PVE_after cor_scores 
       0.4        0.4       -1.0 
   communality lost
q1        0.75 0.25
q2        0.68 0.32
q3        0.63 0.37
q4        0.62 0.38
q5        0.60 0.40
q6        0.63 0.37
 max_abs_residual_corr mean_abs_residual_corr 
                 0.204                  0.078 
```

**Picture it.** A component is an arrow through the cloud of students; its sign is which end you painted.
**Where the picture breaks.** Paint the other end and the arrow points the other way, but it still lies along the same line.

**Interactive — flip.** One button flips PC2. The loading bars, the score plot and the PVE readout update together; only the PVE stays fixed.

**Try 1.** Two reports disagree only in the sign of every PC2 loading. Do they disagree about the data?
<details><summary>Answer</summary>No. Same component, mirrored. Check that the pattern of agreements and oppositions among the items is identical.</details>

**Quick check.** Flipping all signs of a component changes… the variance explained · the direction of its scores and loadings only · the number of components · the data
<details><summary>Answer</summary>the direction of its scores and loadings only</details>

**One-minute summary.**
- Component signs are arbitrary.
- Loadings and scores flip together; PVE does not change.
- Read signs relative to each other, and state your convention.

Next, what the kept components leave out.
**Where this goes next:** ahead to E4.6.4 Non-Identifiability.
**Reading:** ISL (2e) §12.2.4 "More on PCA" (uniqueness of the principal components).

### E4.4.3 Information Lost · Intermediate · 20 min

Two components kept 0.650 of the variance. Where did the rest go, and does it matter?

Discarded variance is not spread evenly. Communalities tell you, item by item, how much each item kept; **1 − h²** is what it lost. The residual correlations (observed correlation minus the part the kept components reproduce) tell you which *relationships* the summary misses.

- An item with low communality is poorly represented: conclusions drawn from the scores say little about it.
- Large residual correlations mean a pattern the summary cannot see.
- Losing variance is the price of summarising, not a defect. Hiding the loss is the defect.

#### Worked example — item by item (E4.4-a)

- Communalities: 0.75, 0.68, 0.63, 0.62, 0.60, 0.63. The least well represented item is q5 (h² = 0.60), which loses 0.40 of its variance.
- Overall the two components discard 0.35 of the six items' variance.
- The largest residual correlation is 0.204 (mean absolute residual 0.078): the two-component summary reproduces the inter-item correlations to within that margin.
- What to write: "Two components retain 0.650 of the variance; q5 is least well represented (h² = 0.60)."

**Picture it.** Summarising six items in two numbers is packing for a weekend in Cheung Chau with one small bag: you choose what to leave behind.
**Where the picture breaks.** A traveller knows what was left at home; a report must list it, or the reader assumes nothing was.

**Interactive — keep k components.** Slide k from 1 to 6; each item's communality bar fills as k rises and reaches 1 at k = 6. Values from E4.3-a.

**Try 1.** An item has communality 0.25 on the kept components. What should a report say about it?
<details><summary>Answer</summary>That the summary keeps only a quarter of its variance, so the component scores say little about that item; analyse it separately if it matters to the question.</details>

**Quick check.** An item's communality on the kept components is… its loading on PC1 · the sum of its squared loadings on the kept components · its mean · its eigenvalue
<details><summary>Answer</summary>the sum of its squared loadings on the kept components</details>

**One-minute summary.**
- Communality is what each item keeps; 1 − h² is what it loses.
- Residual correlations show the relationships the summary misses.
- Report the loss, item by item.

Next, a different use of the same items: adding them up into a scale.
**Where this goes next:** ahead to E4.5.1 Item Analysis.
**Reading:** ISL (2e) §12.2.3 "The Proportion of Variance Explained".

## E4.5 Scale Reliability

Topic 37 of 56 · E4.LO3 · Builds on E4.4 · ◀ E4.4 · E4.6 Exploratory Factor Analysis ▶
Study time: 90 min

**Companion slides for Topic E4.5 (Scale Reliability):** [slides (PDF)](slides/topics/E4/E4_5/main.pdf) · [self-study version with answers (PDF)](slides/topics/E4/E4_5/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.
Software routes: R is the worked route; Python and Excel appear as balanced cross-check routes in the Extension box of E4.5.2. None is primary.
Session plan: 5 min opening question · 20 min lessons, worked examples and R blocks · 10 min Try items · 5 min Ask-AI box (E4.5.3) · 5 min quick checks and reflection.

### E4.5.1 Item Analysis · Intermediate · 20 min

Before you add six answers into a "wellbeing score", look at each item on its own. A total is only as good as its parts.

**Item analysis** checks each item before any total is formed:
- **Distribution:** mean, SD, and the share in the top and bottom categories. An item where nearly everyone picks the same answer cannot distinguish students.
- **Missing answers:** an item many students skip may be unclear or sensitive.
- **Direction:** reverse-worded items must be recoded before anything else; otherwise they pull the total the wrong way.
- **Fit with the rest:** whether the item correlates with the others (E4.5.3).

#### Worked example — six items, one by one (E4.5-a)

```r
# E4.5-a — executed by Muse (R 4.3.3, local extraction) — item analysis (needs E4.2-b)
item_tab <- t(sapply(as.data.frame(X), function(v)
  c(mean = mean(v), sd = sd(v), pct_top = 100 * mean(v == 5), pct_bottom = 100 * mean(v == 1),
    missing = sum(is.na(v)))))
round(item_tab, 2)
round(c(cor_q6raw_q4 = cor(wb$q6_raw, wb$q4), cor_q6_q4 = cor(X[, "q6"], X[, "q4"])), 2)
```
```
OUTPUT E4.5-a — executed by Muse (R 4.3.3, local extraction)
   mean   sd pct_top pct_bottom missing
q1 3.01 1.18   11.67      11.67       0
q2 3.00 1.12   11.00       9.00       0
q3 3.85 1.10   36.33       2.00       0
q4 3.03 1.16   12.33       9.33       0
q5 3.04 1.17   12.67       9.00       0
q6 2.97 1.22   12.00      13.33       0
cor_q6raw_q4    cor_q6_q4 
       -0.45         0.45 
```

- No item has missing answers (0 blanks in all).
- q3 ("I attend tutorials prepared") is the bunched item: 36.33% chose 5, against 11.67, 11.00, 12.33, 12.67, 12.00 for the other items. With answers piled at the top, q3 separates students less well, and its SD is 1.10 against 1.18, 1.12, 1.16, 1.17, 1.22 elsewhere.
- q6 as stored correlates −0.45 with q4; recoded, 0.45. Same size, opposite sign: the recode is not optional.

**Picture it.** Item analysis is a pre-match check of every player's boots, before anyone worries about the team.
**Where the picture breaks.** A player with perfect boots can still play badly with the others. That is the item–total question, two lessons on.

**Interactive — sort the symptoms.** Four item profiles to label *keep*, *recode*, *investigate*: "mean 3.1, SD 1.0, 2% missing"; "95% chose the top category"; "20% left it blank"; "reverse-worded, not yet recoded".

**Try 1.** An item has mean 4.8 on a 1–5 scale and SD 0.4. What is the risk in keeping it?
<details><summary>Answer</summary>A ceiling effect: almost everyone agrees, so the item barely distinguishes students and adds little but noise to a total.</details>

**Quick check.** A reverse-worded item should be… deleted · recoded before scoring · left as it is · averaged separately
<details><summary>Answer</summary>recoded before scoring</details>

**One-minute summary.**
- Inspect each item's distribution, blanks and direction before totalling.
- Bunched items discriminate poorly.
- Recode reverse-worded items first.

Next, whether the items hang together well enough to add up.
**Where this goes next:** ahead to E4.5.2 Cronbach's Alpha and Its Limits.
**Reading:** course material only.

### E4.5.2 Cronbach's Alpha and Its Limits · Fundamental · 30 min

Six items, one total. Would a second, similar set of items rank students the same way? Cronbach's α (Cronbach, 1951) is the usual index of that internal consistency.

$$\alpha=\frac{k}{k-1}\Bigl(1-\frac{\sum_i s_i^2}{s_T^2}\Bigr),\qquad \alpha_{\text{std}}=\frac{k\,\bar r}{1+(k-1)\,\bar r},$$

where k is the number of items, sᵢ² the item variances, s_T² the variance of the total, and r̄ the mean inter-item correlation. The first form uses the raw items; the second, **standardised α**, uses only r̄.

- α rises with r̄ *and* with k. Twenty weakly related items can reach a respectable α.
- α is **not** evidence of one dimension. Two separate blocks of items can still give a moderate α.
- Very high α (above about 0.95, by convention) can mean near-duplicate items rather than a better scale.
- α is a property of these items in this sample, not of the questionnaire for ever.

#### Worked example — the wellbeing scale (E4.5-b)

```r
# E4.5-b — executed by Muse (R 4.3.3, local extraction) — alpha, raw and standardised, whole scale and subscales (needs E4.2-b)
alpha_raw <- function(M) { k <- ncol(M); k / (k - 1) * (1 - sum(apply(M, 2, var)) / var(rowSums(M))) }
alpha_std <- function(R) { k <- ncol(R); rb <- mean(R[upper.tri(R)]); k * rb / (1 + (k - 1) * rb) }
round(c(rbar_all = mean_offdiag(Rw), alpha_std_all = alpha_std(Rw), alpha_raw_all = alpha_raw(X),
        rbar_study = mean_offdiag(Rw[1:3, 1:3]), alpha_std_study = alpha_std(Rw[1:3, 1:3]),
        alpha_raw_study = alpha_raw(X[, 1:3]),
        rbar_social = mean_offdiag(Rw[4:6, 4:6]), alpha_std_social = alpha_std(Rw[4:6, 4:6]),
        alpha_raw_social = alpha_raw(X[, 4:6])), 3)
slider <- function(rb, k) k * rb / (1 + (k - 1) * rb)
round(c(this_scale = slider(round(mean_offdiag(Rw), 2), 6), r015_k20 = slider(0.15, 20)), 2)
round(sapply(1:6, function(j) alpha_raw(X[, -j])), 3)       # alpha if item deleted, q1..q6
```
```
OUTPUT E4.5-b — executed by Muse (R 4.3.3, local extraction)
        rbar_all    alpha_std_all    alpha_raw_all       rbar_study 
           0.277            0.697            0.696            0.525 
 alpha_std_study  alpha_raw_study      rbar_social alpha_std_social 
           0.768            0.769            0.423            0.688 
alpha_raw_social 
           0.688 
this_scale   r015_k20 
      0.70       0.78 
[1] 0.640 0.645 0.654 0.661 0.676 0.660
```

- Mean inter-item correlation r̄ = 0.277, so α_std = 6 × 0.277 / (1 + 5 × 0.277) = 0.697. Raw α is 0.696.
- Study subscale (k = 3): r̄ = 0.525, α_std = 0.768. Social subscale: r̄ = 0.423, α_std = 0.688.
- Read it together with E4.2: each subscale hangs together better per item than the six-item total, because the six items are two blocks. The six-item α is moderate *despite* two dimensions — the clearest reason never to read α as proof of one.
- α if one item is deleted: 0.640, 0.645, 0.654, 0.661, 0.676, 0.660. No single deletion transforms the scale.

**Picture it.** α is how well a choir sings in tune together.
**Where the picture breaks.** Two sections singing two different tunes, each perfectly in tune with itself, can still score respectably overall — α cannot tell you there were two songs.

**Interactive — the α slider.** Set r̄ and k; the curve shows α_std. Start values are this scale's: r̄ = 0.28, k = 6 → α = 0.70. Move to r̄ = 0.15, k = 20 → α = 0.78: a long scale of weak items looks "acceptable".

> **Extension — recompute α by another route (skippable).** *Excel:* with q1, q2, q3, q4, q5 and recoded q6 in columns B–G and rows 2–301, put `=VAR.S(B2:B301)` under each column, the total in H as `=SUM(B2:G2)`, then α is `=6/5*(1-SUM(B302:G302)/VAR.S(H2:H301))`. *Python:* `X = df[[...]].to_numpy(); k = X.shape[1]; a = k/(k-1)*(1 - X.var(axis=0, ddof=1).sum()/X.sum(axis=1).var(ddof=1))`. Both must reproduce raw α from E4.5-b to three decimals. If one does not, the usual culprit is a population variance (`VAR.P`, `ddof=0`) in one place and a sample variance in another.

**Try 1.** A 20-item scale has r̄ = 0.15. Compute α_std. Is the scale "reliable"?
<details><summary>Answer</summary>20 × 0.15 / (1 + 19 × 0.15) = 3.0 / 3.85 ≈ 0.78. Respectable by convention, yet the items barely correlate with one another: the length is doing the work.</details>

**Quick check.** α can rise simply because you… add more items · use fewer items · change units · remove missing values
<details><summary>Answer</summary>add more items</details>

**One-minute summary.**
- α summarises internal consistency; it grows with r̄ and with k.
- It is not evidence of a single dimension.
- Report subscale α where the items form blocks.

Next, item by item: does each one belong in the total?
**Where this goes next:** ahead to E4.5.3 Item-Total Correlations · ahead to E4.6.1 Factor Model.
**Reading:** Cronbach, L. J. (1951). Coefficient alpha and the internal structure of tests. *Psychometrika*, 16(3), 297–334.

### E4.5.3 Item-Total Correlations · Intermediate · 25 min

α describes the whole scale. Which item is pulling its weight, and which is not?

The **corrected item–total correlation** correlates each item with the total of the *other* items:

$$r_{i,\,T-i}=\operatorname{cor}\bigl(x_i,\ \textstyle\sum_{j\ne i}x_j\bigr).$$

Leaving the item out of its own total stops it correlating with itself. Items below about 0.3 are conventionally worth a second look — at the wording, the direction, the distribution — before any decision to drop them.

#### Worked example — six items (E4.5-c)

```r
# E4.5-c — executed by Muse (R 4.3.3, local extraction) — corrected item-total correlations (needs E4.2-b)
itc <- sapply(1:6, function(j) cor(X[, j], rowSums(X[, -j])))
names(itc) <- colnames(X); round(itc, 2)
c(weakest = names(which.min(itc)))
round(c(uncorrected_q1 = cor(X[, 1], rowSums(X)), corrected_q1 = itc[[1]]), 2)
```
```
OUTPUT E4.5-c — executed by Muse (R 4.3.3, local extraction)
  q1   q2   q3   q4   q5   q6 
0.47 0.46 0.43 0.41 0.36 0.41 
weakest 
   "q5" 
uncorrected_q1   corrected_q1 
          0.67           0.47 
```

- Corrected item–total r for q1–q6: 0.47, 0.46, 0.43, 0.41, 0.36, 0.41. The weakest is q5 at 0.36.
- Uncorrected, q1's correlation with the total is 0.67; corrected, 0.47. The difference is q1 correlating with itself.
- Before deleting the weakest item, ask: is it worded differently, bunched (q3 was), or measuring the other block? Here the modest values partly reflect the two-block structure — each item correlates with three items from its own block and only weakly with the other three.

**Picture it.** An item–total correlation is how well one rower keeps time with the rest of the dragon-boat crew.
**Where the picture breaks.** A rower out of time may be in the wrong boat, not a bad rower — an item from a different block, not a bad item.

**Interactive — drop an item.** Remove any one item; the bars show every other item's corrected r and the new α. Values from E4.5-b and E4.5-c.

**Ask AI to draft it for you.** *Goal:* an item analysis table you could hand to a colleague. *Prompt:* "In base R, read wellbeing_items.csv, recode q6 = 6 − q6_raw, and print a table with one row per item: mean, SD, percentage choosing 5, corrected item–total correlation (item versus the sum of the OTHER items), and Cronbach's alpha if the item is deleted. Then print overall raw alpha."
*Read the draft before running it:*
- Is the item–total correlation *corrected* (the item left out of its own total)?
- Is q6 recoded before any total is formed?
- Does alpha use sample variances throughout?
- *Hand check:* q1's corrected value must match E4.5-c; overall α must match E4.5-b.

**Try 1.** An item correlates 0.12 with the rest. List three things to check before deleting it.
<details><summary>Answer</summary>Whether it is reverse-worded and not recoded; whether its answers are bunched or often missing; and whether it belongs to a different block (correlating well with a subset of items rather than with the total).</details>

**Quick check.** A corrected item–total correlation removes… the item from its own total · all missing values · outlying students · the reverse-worded items
<details><summary>Answer</summary>the item from its own total</details>

**One-minute summary.**
- Correct item–total correlations by leaving the item out of the total.
- Weak items need a diagnosis before deletion.
- Blocks in the matrix show up here too.

Next, a model for *why* items correlate: factor analysis.
**Where this goes next:** ahead to E4.6.1 Factor Model.
**Reading:** course material only.

## E4.6 Exploratory Factor Analysis

Topic 38 of 56 · E4.LO3 · Builds on E4.5 · ◀ E4.5 · E4.7 k-Means Clustering ▶
Study time: 115 min
Session plan: 5 min opening question · 35 min lessons, worked examples and R blocks · 20 min Try items and interactives · 5 min Ask-AI box (E4.6.3) · 10 min quick checks and reflection.

**Companion slides for Topic E4.6 (Exploratory Factor Analysis):** [slides (PDF)](slides/topics/E4/E4_6/main.pdf) · [self-study version with answers (PDF)](slides/topics/E4/E4_6/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

### E4.6.1 Factor Model · Intermediate · 25 min

PCA summarised the items. Exploratory factor analysis (EFA) tries something bolder: it proposes that a few unobserved **factors** produce the correlations, and estimates how strongly each item depends on each factor.

$$x_i=\ell_{i1}F_1+\ell_{i2}F_2+\dots+\ell_{im}F_m+u_i ,$$

with standardised items xᵢ, factors F, loadings ℓ, and a **unique** part uᵢ (item-specific variance plus error) that the factors do not share. Each item's variance splits into communality (shared) and uniqueness: 1 = hᵢ² + ψᵢ.

- Unlike PCA, EFA separates shared variance from unique variance, so its loadings are not inflated by item-specific noise.
- Before fitting, check the items are factorable. **Bartlett's test** asks whether the correlation matrix differs from the identity at all. The **Kaiser–Meyer–Olkin (KMO)** index compares correlations with partial correlations: near 1 when the correlations are shared through common factors. Kaiser's (1974) labels: below 0.5 unacceptable; 0.5–0.6 miserable; 0.6–0.7 mediocre; 0.7–0.8 middling; 0.8–0.9 meritorious; 0.9 and above marvellous.
- Factors are a model you propose. They are not observed, and the data cannot prove they exist.

#### Worked example — are the items factorable? (E4.6-a)

```r
# E4.6-a — executed by Muse (R 4.3.3, local extraction) — Bartlett's test and KMO in base R (needs E4.2-b)
p_wb <- ncol(X)
bart <- -(n_wb - 1 - (2 * p_wb + 5) / 6) * log(det(Rw)); df_b <- p_wb * (p_wb - 1) / 2
Ri <- solve(Rw); Pc <- -Ri / sqrt(outer(diag(Ri), diag(Ri))); diag(Pc) <- 0
R0 <- Rw; diag(R0) <- 0
kmo <- sum(R0^2) / (sum(R0^2) + sum(Pc^2))
kmo_item <- colSums(R0^2) / (colSums(R0^2) + colSums(Pc^2))
round(c(bartlett_chisq = bart, df = df_b, p_value = pchisq(bart, df_b, lower.tail = FALSE), KMO = kmo), 4)
round(kmo_item, 2)
```
```
OUTPUT E4.6-a — executed by Muse (R 4.3.3, local extraction)
bartlett_chisq             df        p_value            KMO 
      400.2920        15.0000         0.0000         0.7091 
  q1   q2   q3   q4   q5   q6 
0.67 0.71 0.76 0.71 0.71 0.70 
```

- Bartlett χ² = 400.29 on 15 df, p < 0.0001: the matrix is clearly not an identity matrix — a low bar, since any real correlations pass it with n = 300.
- KMO = 0.7091, which Kaiser's scale labels middling. Per-item KMO: 0.67, 0.71, 0.76, 0.71, 0.71, 0.70.
- With only six items in two blocks of three, a modest KMO is expected: each item shares variance with just two others.

**Picture it.** A factor model is a puppet show: we see the puppets (items) move together and infer hands (factors) above the stage.
**Where the picture breaks.** We never see the hands. Several different arrangements of hands could move the puppets in exactly the same way (E4.6.4).

**Interactive — shared or unique?** For each item, a bar split into communality and uniqueness from the two-factor fit (E4.6-b). Hover to see the numbers.

**Try 1.** KMO = 0.55 for a set of items. What do you conclude?
<details><summary>Answer</summary>"Miserable" on Kaiser's scale: factor analysis is not ruled out, but the shared structure is weak. Proceed cautiously, inspect per-item KMO, and consider whether some items share little with the rest.</details>

**Quick check.** In the factor model, an item's uniqueness is… the variance the factors explain · the variance specific to the item plus error · its loading · its mean
<details><summary>Answer</summary>the variance specific to the item plus error</details>

**One-minute summary.**
- EFA models items as loadings × factors + unique parts.
- Check Bartlett and KMO before fitting.
- Factors are proposed, not observed.

Next, how many factors.
**Where this goes next:** ahead to E4.6.2 Number of Factors.
**Reading:** Kaiser, H. F. (1974). An index of factorial simplicity. *Psychometrika*, 39(1), 31–36; ESL (2e) §14.7.1 Latent Variables and Factor Analysis.

### E4.6.2 Number of Factors · Intermediate · 20 min

E4.3.2 asked how many components to keep. EFA asks the same of factors, and has one extra tool.

- **Parallel analysis** on the correlation matrix: the E4.3-c benchmark applies unchanged.
- **Interpretability:** can each factor be described from its items?
- **A likelihood-ratio test** (with maximum-likelihood EFA): does m factors reproduce the correlations, or is there significant structure left? `factanal()` reports it. With six items, at most two factors can be tested — three would leave zero degrees of freedom: df = ((p − m)² − (p + m))/2 = ((6 − 3)² − 9)/2 = 0.

#### Worked example — one factor or two? (E4.6-b, first part)

- Parallel analysis (E4.3-c) keeps 2.
- One factor: χ² = 127.78 on 9 df, p < 0.0001. A single factor leaves significant structure unexplained.
- Two factors: χ² = 1.71 on 4 df, p = 0.789. Two factors are enough to reproduce the matrix.
- Both factors are interpretable (E4.6.3). Two it is — and the generating truth (E4.2-b) had exactly two influences, which you would not know in real data.

**Picture it.** Choosing the number of factors is choosing a map's scale: too few and Kowloon is a dot, too many and you are mapping every lamp-post.
**Where the picture breaks.** A map's scale is a choice you announce; with factors, readers assume the number was found. Say it was chosen, and how.

**Interactive — m = 1 or 2.** Switch between one and two factors; the residual correlations (observed minus reproduced) shrink to near zero at m = 2. Values from E4.6-b.

**Try 1.** Parallel analysis says 2, Kaiser says 3, and the third factor has one strong loading. Decide and justify.
<details><summary>Answer</summary>Two. Parallel analysis is the stronger check, and a "factor" defined by one item is that item's unique variance, not shared structure.</details>

**Quick check.** A one-item factor usually reflects… a strong latent trait · that item's unique variance · a coding error · too few students
<details><summary>Answer</summary>that item's unique variance</details>

**One-minute summary.**
- Use parallel analysis, the likelihood-ratio test and interpretability together.
- With few items, few factors can be tested.
- Say the number was chosen, and how.

Next, making the loadings readable: rotation.
**Where this goes next:** back to E4.3.2 Scree Plot · ahead to E4.6.3 Rotation.
**Reading:** course material only.

### E4.6.3 Rotation · Extension · 30 min

Unrotated factor loadings often look like PCA's: a general first factor and a contrast second. Rotation re-expresses the same two factors so each item loads mainly on one of them.

- **Varimax** (Kaiser, 1958) is an orthogonal rotation: it keeps the factors uncorrelated and pushes each loading towards 0 or ±1, so items line up behind one factor each.
- **Oblique** rotations (oblimin, promax) let the factors correlate — often more realistic for psychological constructs, here where the generating influences correlated 0.3.
- Rotation does **not** change the fit, the communalities or the reproduced correlations. It changes only how the shared space is described.

#### Worked example — two factors, rotated (E4.6-b)

```r
# E4.6-b — executed by Muse (R 4.3.3, local extraction) — ML factor analysis in base R: number of factors and varimax (needs E4.2-b)
f1 <- factanal(X, factors = 1)
f2 <- factanal(X, factors = 2, rotation = "none")
fv <- factanal(X, factors = 2, rotation = "varimax")
round(c(f1_stat = unname(f1$STATISTIC), f1_df = unname(f1$dof), f1_p = unname(f1$PVAL),
        f2_stat = unname(f2$STATISTIC), f2_df = unname(f2$dof), f2_p = unname(f2$PVAL)), 4)
L0 <- unclass(f2$loadings)
L0[, 1] <- L0[, 1] * sign(sum(L0[, 1])); L0[, 2] <- L0[, 2] * sign(L0[1, 2])
Lv <- unclass(fv$loadings)
if (abs(Lv[1, 1]) < abs(Lv[1, 2])) Lv <- Lv[, 2:1]      # put the study factor first
Lv <- sweep(Lv, 2, sign(colSums(Lv)), "*")
colnames(L0) <- colnames(Lv) <- c("F1", "F2")
round(cbind(unrotated = L0, varimax = Lv, communality = 1 - fv$uniquenesses), 2)
round(c(total_communality_unrotated = sum(L0^2), total_communality_varimax = sum(Lv^2),
        sum_ss_F1_varimax = sum(Lv[, 1]^2), sum_ss_F2_varimax = sum(Lv[, 2]^2)), 3)
```
```
OUTPUT E4.6-b — executed by Muse (R 4.3.3, local extraction)
 f1_stat    f1_df     f1_p  f2_stat    f2_df     f2_p 
127.7836   9.0000   0.0000   1.7111   4.0000   0.7887 
     F1    F2   F1   F2 communality
q1 0.80  0.25 0.83 0.08        0.69
q2 0.69  0.16 0.70 0.11        0.50
q3 0.63  0.14 0.63 0.11        0.41
q4 0.37 -0.54 0.13 0.64        0.43
q5 0.31 -0.53 0.09 0.61        0.38
q6 0.37 -0.57 0.12 0.67        0.47
total_communality_unrotated   total_communality_varimax 
                      2.882                       2.882 
          sum_ss_F1_varimax           sum_ss_F2_varimax 
                      1.617                       1.265 
```

- Unrotated: F1 loads 0.80, 0.69, 0.63, 0.37, 0.31, 0.37 (a general factor); F2 0.25, 0.16, 0.14, −0.54, −0.53, −0.57 (study against social).
- Varimax: q1–q3 load 0.83, 0.70, 0.63 on F1 and 0.08, 0.11, 0.11 on F2; q4–q6 load 0.64, 0.61, 0.67 on F2 and 0.13, 0.09, 0.12 on F1. One study factor, one social factor, small cross-loadings.
- Total communality: unrotated 2.882, varimax 2.882 — identical, as rotation requires. Only the split between factors moved: 1.617 and 1.265 after rotation.
- EFA communalities (0.69, 0.50, 0.41, 0.43, 0.38, 0.47) run below the PCA communalities of E4.3-a, because EFA does not count unique variance as shared.

> **Extension — an oblique check (skippable).** `promax()` is also in base R's `stats`: `promax(L0)` lets the factors correlate. Expect the same item groupings and a factor correlation near the generating 0.3 (Muse may run it as a cross-check; no lesson number depends on it).

**Picture it.** Rotation is turning a map so north points up the page: the streets stay where they are, but the labels become easier to read.
**Where the picture breaks.** Every orientation of a map is equally true. Varimax picks a convenient one, not the "real" one.

**Interactive — rotate by hand.** Drag the axes through any angle; each item's point stays fixed, the loadings change, and the total communality stays at 2.882.

**Ask AI to draft it for you.** *Goal:* a factor analysis you can reproduce and defend. *Prompt:* "In base R only (no psych package), read wellbeing_items.csv, recode q6 = 6 − q6_raw, run factanal() with 1 and with 2 factors, print each model's chi-square test, then print the two-factor varimax loadings, the uniquenesses and the communalities (1 − uniqueness), each to 2 decimals."
*Read the draft before running it:*
- Does it avoid packages that must be installed?
- Is q6 recoded first?
- Are the likelihood-ratio tests for both m = 1 and m = 2 shown, not only the chosen model?
- *Hand check:* for q1, the squared varimax loadings must add up to its communality.

**Try 1.** After varimax, an item loads 0.45 on F1 and 0.42 on F2. What do you report?
<details><summary>Answer</summary>A cross-loading item: it shares variance with both factors, so it does not belong cleanly to either. Report it as such, check its wording, and consider an oblique rotation before assigning it.</details>

**Quick check.** After an orthogonal rotation, each item's communality… increases · decreases · stays the same · becomes 1
<details><summary>Answer</summary>stays the same</details>

**One-minute summary.**
- Rotation re-describes the factor space without changing fit or communalities.
- Varimax keeps factors uncorrelated; oblique rotations do not.
- Rotated factors are easier to read, not more real.

Next, how far this freedom goes.
**Where this goes next:** ahead to E4.6.4 Non-Identifiability.
**Reading:** Kaiser, H. F. (1958). The varimax criterion for analytic rotation in factor analysis. *Psychometrika*, 23(3), 187–200.

### E4.6.4 Non-Identifiability · Extension · 20 min

If rotation changes the loadings but not the fit, which loadings are the true ones?

None, uniquely. For any orthogonal rotation matrix T, the loadings LT reproduce the correlations exactly as well as L, because (LT)(LT)ᵀ = LTTᵀLᵀ = LLᵀ. The factor model is **not identified** without an extra rule: varimax, oblimin or another criterion chooses one solution from infinitely many equivalent ones.

- Factor *names* therefore depend on the rotation you chose.
- The *space* spanned by the factors, the communalities and the fit are the solid parts.
- This is E4.4.2's sign problem generalised: sign is a 180° rotation.

#### Worked example — rotate and check (E4.6-c)

```r
# E4.6-c — executed by Muse (R 4.3.3, local extraction) — any rotation fits equally well (needs E4.6-b)
rot <- function(L, deg) { t <- deg * pi / 180; L %*% matrix(c(cos(t), sin(t), -sin(t), cos(t)), 2) }
round(sapply(c(0, 20, 45, 90), function(d) sum(rot(L0, d)^2)), 3)                    # total communality
round(max(abs(rot(L0, 45) %*% t(rot(L0, 45)) - L0 %*% t(L0))), 12)                    # reproduced r unchanged
vm <- varimax(L0)
c(varimax_angle_deg = round(atan2(vm$rotmat[2, 1], vm$rotmat[1, 1]) * 180 / pi, 1))
```
```
OUTPUT E4.6-c — executed by Muse (R 4.3.3, local extraction)
[1] 2.882 2.882 2.882 2.882
[1] 0
varimax_angle_deg 
             22.4 
```

- Total communality at 0°, 20°, 45° and 90°: 2.882, 2.882, 2.882, 2.882 — the same number four times.
- Reproduced correlations at 45° differ from those at 0° by at most 0: zero up to rounding.
- Varimax chose a rotation of 22.4° (sign and order conventions aside). Nothing in the data preferred that angle; the varimax criterion did.

**Picture it.** Factors are coordinates on a sheet of graph paper laid over the data; you can spin the sheet.
**Where the picture breaks.** The data points do not move when the paper spins — but every coordinate, and every name you gave an axis, does.

**Try 1.** A colleague says "factor 2 *is* social belonging". What would you add?
<details><summary>Answer</summary>That factor 2 is one description of shared variance under varimax; another equally fitting rotation would mix it with factor 1. "Items 4–6 share variance that we describe as social engagement" is defensible; "is" is not.</details>

**Quick check.** Rotational indeterminacy means… many rotations fit equally well · the fit changes with rotation · factors are unique · EFA is wrong
<details><summary>Answer</summary>many rotations fit equally well</details>

**One-minute summary.**
- Infinitely many rotations fit identically.
- The rotation criterion, not the data, picks one.
- Name factors humbly and state the rotation.

That closes the items. Next, grouping students instead: k-means clustering.
**Where this goes next:** back to E4.4.2 Sign Indeterminacy.
**Reading (retained):** THU §10.1.1 (infinitely many valid factor models)*.

## E4.7 k-Means Clustering

Topic 39 of 56 · E4.LO4 · Builds on E4.6 · ◀ E4.6 · E4.8 Hierarchical Clustering ▶
Study time: 140 min
Session plan: 5 min opening question · 30 min lessons, worked examples and R blocks · 15 min Try items and interactives · 10 min quick checks and reflection.

**Companion slides for Topic E4.7 (k-Means Clustering):** [slides (PDF)](slides/topics/E4/E4_7/main.pdf) · [self-study version with answers (PDF)](slides/topics/E4/E4_7/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

**Dataset banner — `engagement.csv` (E4.7 to E4.13).** Synthetic teaching data generated for FlippedStat in block E4.7-a (seed 4701). 400 students, one row each, four measured variables:
- `minutes_week` — minutes on the course platform per week;
- `forum_posts` — forum posts per week;
- `quiz_attempts` — practice-quiz attempts per week;
- `video_pct` — percentage of assigned videos completed.

**Generating truth:** every student has a position on one continuous engagement level and one continuous style dimension (posting versus quizzing). **No groups were built in.** You would not know this about real data, which is exactly why the lessons that follow check before they believe. Claims cover this synthetic file, not CUHK students.

### E4.7.1 Algorithm · Fundamental · 35 min

E4.3 to E4.6 summarised *variables*. Now group *students*: who has an engagement profile like whom?

**k-means** splits n cases into k clusters to minimise the within-cluster sum of squares:

$$\text{WSS}=\sum_{c=1}^{k}\ \sum_{i\in c}\ \lVert x_i-\bar x_c\rVert^2 .$$

The algorithm alternates two steps until nothing changes:
1. **Assign** each student to the nearest centre (squared Euclidean distance).
2. **Update** each centre to the mean of its students.

- You choose k. The algorithm never questions it.
- Each pass can only lower WSS, so the algorithm stops — but at a **local** minimum that depends on where the centres started.
- Every student is assigned somewhere, however far from every centre.

#### Worked example — one pass by hand

Four students on one standardised variable: −1.5, −1.0, 0.5, 2.0. Start with centres at −1.5 and −1.0 (k = 2).
- Assign: −1.5 → centre −1.5. −1.0, 0.5, 2.0 → centre −1.0 (nearest).
- Update: centre 1 = −1.5; centre 2 = (−1.0 + 0.5 + 2.0)/3 = 0.5.
- Assign again: −1.0 is 0.5 from −1.5 and 1.5 from 0.5, so it moves to cluster 1. Update: centres −1.25 and 1.25.
- Assign again: nothing moves. WSS = (0.25² + 0.25²) + (0.75² + 0.75²) = 0.125 + 1.125 = 1.25.

```r
# E4.7-a — executed by Muse (R 4.3.3, local extraction) — generate engagement.csv (seed 4701) and describe it
set.seed(4701)
n_eng <- 400
lev <- rnorm(n_eng); sty <- rnorm(n_eng)                              # continuous level and style; no groups
minutes_week  <- round(exp(log(120) + 0.5 * lev + 0.2 * rnorm(n_eng)))
forum_posts   <- rpois(n_eng, exp(log(2) + 0.5 * lev + 0.4 * sty))
quiz_attempts <- rpois(n_eng, exp(log(3) + 0.4 * lev - 0.3 * sty))
video_pct     <- round(100 * plogis(0.3 + 0.8 * lev + 0.3 * rnorm(n_eng)), 1)
eng <- data.frame(student_id = sprintf("E%03d", 1:n_eng), minutes_week, forum_posts, quiz_attempts, video_pct)
write.csv(eng, "engagement.csv", row.names = FALSE)
vars <- c("minutes_week", "forum_posts", "quiz_attempts", "video_pct")
E  <- as.matrix(eng[, vars])
Ez <- scale(E)
c(n = nrow(eng), complete_rows = sum(complete.cases(eng)))
round(t(apply(E, 2, function(v) c(mean = mean(v), sd = sd(v), min = min(v), max = max(v)))), 1)
round(cor(E), 2)
x4 <- c(-1.5, -1.0, 0.5, 2.0)                                        # the hand example above
km_hand <- kmeans(x4, centers = c(-1.5, -1.0), algorithm = "Lloyd")
c(km_hand$centers, wss = km_hand$tot.withinss)
```
```
OUTPUT E4.7-a — executed by Muse (R 4.3.3, local extraction)
            n complete_rows 
          400           400 
               mean   sd min   max
minutes_week  137.3 75.3  31 546.0
forum_posts     2.4  2.2   0  13.0
quiz_attempts   3.5  2.5   0  15.0
video_pct      57.5 17.3   8  94.3
              minutes_week forum_posts quiz_attempts video_pct
minutes_week          1.00        0.51          0.54      0.80
forum_posts           0.51        1.00          0.15      0.49
quiz_attempts         0.54        0.15          1.00      0.48
video_pct             0.80        0.49          0.48      1.00
              wss 
-1.25  1.25  1.25 
```

- n = 400, all complete.
- Minutes per week range from 31 to 546 (SD 75.3); forum posts from 0 to 13 (SD 2.2). Raw, minutes would swamp every distance; E4.7.3 shows what that does.
- R's `kmeans()` reproduces the hand example: centres −1.25 and 1.25, WSS 1.25.

**Picture it.** k-means is opening k MTR exits and sending each passenger to the nearest one, then moving each exit to the middle of its crowd, and repeating.
**Where the picture breaks.** The station had no "natural" number of exits. You decided k before anyone arrived.

**Interactive — step through k-means.** On the standardised minutes and quiz-attempts columns (two of the four variables, for display), press *assign* and *update* alternately and watch WSS fall. Start seed 1; change it and the final grouping can change.

**Try 1.** Why can k-means never increase WSS from one step to the next?
<details><summary>Answer</summary>Re-assigning a student to a nearer centre cannot raise their squared distance, and moving a centre to its cluster's mean minimises that cluster's sum of squares. Both steps can only lower or keep WSS.</details>

**Quick check.** k-means requires you to specify… the number of clusters k · the class labels · a dendrogram · nothing at all
<details><summary>Answer</summary>the number of clusters k</details>

**One-minute summary.**
- Assign to nearest centre, update centres to means, repeat.
- WSS falls to a local minimum that depends on the start.
- k is your choice, never the algorithm's finding.

Next, choosing k — and what the choice cannot tell you.
**Where this goes next:** ahead to E4.7.2 Choosing k.
**Reading (retained):** ISL (2e) §12.4.1 (K-means clustering)◊. **New:** ESL (2e) §14.3.6 K-means.

### E4.7.2 Choosing k · Fundamental · 35 min

WSS always falls as k rises — with k = n, every student is a cluster and WSS is 0. So WSS alone cannot choose k.

- **Elbow:** plot WSS against k and look for a bend after which extra clusters buy little.
- **Mean silhouette** (E4.9.1): for each student, how much closer they sit to their own cluster than to the next nearest, averaged. Higher is better separated. A common reading guide: above 0.7 strong structure, 0.5–0.7 reasonable, 0.25–0.5 weak structure that may be artificial, below 0.25 no substantial structure (after Kaufman and Rousseeuw, 1990).
- **Usefulness:** a k that answers the question you were asked.
- Choosing k is a judgement. Report the numbers for every k you looked at.

#### Worked example — WSS and silhouette for k = 1 to 8 (E4.7-b)

```r
# E4.7-b — executed by Muse (R 4.3.3, local extraction) — the E4 clustering toolkit, then WSS and silhouette by k (needs E4.7-a)
fit_k <- function(k) { set.seed(2026); kmeans(Ez, centers = k, nstart = 50, iter.max = 100) }   # one regime
ari <- function(a, b) {                                   # adjusted Rand index (Hubert & Arabie, 1985)
  tab <- table(a, b); c2 <- function(v) sum(v * (v - 1) / 2)
  s_ij <- c2(tab); s_a <- c2(rowSums(tab)); s_b <- c2(colSums(tab)); tot <- c2(sum(tab))
  e <- s_a * s_b / tot; (s_ij - e) / ((s_a + s_b) / 2 - e) }
sil <- function(cl, D) {                                  # silhouette width per case (Rousseeuw, 1987)
  s <- numeric(length(cl))
  for (i in seq_along(cl)) {
    own <- cl == cl[i]; own[i] <- FALSE
    if (!any(own)) { s[i] <- 0; next }
    a <- mean(D[i, own])
    b <- min(sapply(setdiff(unique(cl), cl[i]), function(k) mean(D[i, cl == k])))
    s[i] <- (b - a) / max(a, b) }
  s }
D <- as.matrix(dist(Ez))
fits <- lapply(1:8, fit_k)
wss  <- sapply(fits, function(f) f$tot.withinss)
msil <- c(NA, sapply(2:8, function(k) mean(sil(fits[[k]]$cluster, D))))
round(rbind(k = 1:8, WSS = wss, mean_silhouette = msil), 3)
c(total_SS = sum(Ez^2), n_times_p = 400 * 4, n_minus_1_times_p = 399 * 4)
c(best_k_by_silhouette = which.max(msil))
```
```
OUTPUT E4.7-b — executed by Muse (R 4.3.3, local extraction)
                [,1]    [,2]    [,3]   [,4]    [,5]    [,6]    [,7]    [,8]
k                  1   2.000   3.000   4.00   5.000   6.000   7.000   8.000
WSS             1596 968.165 752.562 622.32 549.135 492.338 445.260 409.927
mean_silhouette   NA   0.358   0.286   0.28   0.271   0.259   0.248   0.245
         total_SS         n_times_p n_minus_1_times_p 
             1596              1600              1596 
best_k_by_silhouette 
                   2 
```

- At k = 1, WSS is the total sum of squares of the standardised data: 1596. That is (n − 1) × p = 399 × 4 = 1,596, not 400 × 4, because `scale()` divides by n − 1 when it computes each SD.
- WSS for k = 2 … 8: 968.165, 752.562, 622.32, 549.135, 492.338, 445.260, 409.927. It falls at every step and the bend is gentle — no sharp elbow.
- Mean silhouette for k = 2 … 8: 0.358, 0.286, 0.280, 0.271, 0.259, 0.248, 0.245. The highest is at k = 2 (0.358).
- At k = 3 — the number an AI report will later insist on — WSS = 752.562 and mean silhouette = 0.286. This is the one (WSS, silhouette) pair for k = 3 used everywhere in E4.
- Read it honestly: no k has a silhouette in the "reasonable structure" range; the evidence for *any* particular k is weak, and the report should say so.

**Picture it.** Choosing k is choosing how many piles to sort a drawer of socks into.
**Where the picture breaks.** If the socks shade gradually from white to black, any number of piles "works" and none is natural.

**Interactive — elbow and silhouette.** Two curves over k = 1–8 (WSS; silhouette from k = 2), drawn from E4.7-b.

**Try 1.** WSS falls steadily with no elbow, and the best mean silhouette is 0.36. What do you report?
<details><summary>Answer</summary>That the data show no substantial cluster structure: any k is a convenience, not a finding. If groups are still needed for a practical purpose, say they partition a continuum.</details>

**Quick check.** WSS always decreases as k increases because… more centres can only fit the data at least as closely · the data become more clustered · the seed changes · k-means is unstable
<details><summary>Answer</summary>more centres can only fit the data at least as closely</details>

**One-minute summary.**
- WSS always falls with k, so it cannot choose k alone.
- Report WSS and mean silhouette for every k considered.
- Weak silhouettes mean weak structure, whatever k you pick.

Next, the choice that decides what "close" means: scaling.
**Where this goes next:** ahead to E4.9.1 Silhouette.
**Reading:** Kaufman, L. & Rousseeuw, P. J. (1990). *Finding Groups in Data: An Introduction to Cluster Analysis*. Wiley.

### E4.7.3 Scaling · Fundamental · 20 min

E4.2.2 warned that large-unit variables dominate distances. In k-means, that warning becomes a different answer.

- Raw `minutes_week` has a variance far larger than `forum_posts` or `quiz_attempts`. Unscaled, k-means effectively clusters on minutes alone.
- Standardising gives each variable an equal say. That is also a choice — it says a one-SD difference in posts matters as much as a one-SD difference in minutes.
- Compare the two partitions with the **adjusted Rand index (ARI)**: 1 for identical partitions (whatever the labels), about 0 for agreement no better than chance (E4.9.2 gives the formula).

#### Worked example — raw versus standardised (E4.7-c)

```r
# E4.7-c — executed by Muse (R 4.3.3, local extraction) — the scaling decision changes the clusters (needs E4.7-b)
set.seed(2026); raw3 <- kmeans(E, centers = 3, nstart = 50, iter.max = 100)
std3 <- fit_k(3)
round(apply(E, 2, var) / sum(apply(E, 2, var)), 4)            # share of raw total variance, by variable
round(raw3$centers, 1)
ari_scale <- ari(raw3$cluster, std3$cluster)
round(c(ARI_raw_vs_standardised = ari_scale), 2)
```
```
OUTPUT E4.7-c — executed by Muse (R 4.3.3, local extraction)
 minutes_week   forum_posts quiz_attempts     video_pct 
       0.9484        0.0008        0.0010        0.0498 
  minutes_week forum_posts quiz_attempts video_pct
1        305.8         4.8           6.4      82.5
2        160.1         2.8           3.9      66.3
3         83.1         1.5           2.5      45.1
ARI_raw_vs_standardised 
                   0.45 
```

- `minutes_week` carries 0.9484 of the raw total variance.
- The raw clusters' centres differ almost only in minutes: 305.8, 160.1, 83.1.
- Raw and standardised partitions at k = 3 agree with ARI = 0.454.
- So "the three groups" depend on a units decision the analyst made. A report that does not state its scaling has not stated its clusters.

**Picture it.** Clustering unscaled data is judging a decathlon by adding raw points from the 1,500 metres to centimetres in the high jump.
**Where the picture breaks.** Sometimes one event *should* count more — but that is a decision to argue for, not an accident of units.

**Try 1.** Two analysts cluster the same file and report ARI 0.2 between their partitions. Name the first thing you check.
<details><summary>Answer</summary>Whether they scaled the variables the same way (and used the same variables). Different scaling is the most common reason two "same" analyses disagree.</details>

**Quick check.** Without scaling, k-means is dominated by… the variable with the largest variance · the first column · the smallest variable · nothing
<details><summary>Answer</summary>the variable with the largest variance</details>

**One-minute summary.**
- Scaling decides which variables drive the distances.
- Compare scaled and unscaled partitions with the ARI.
- State the scaling every time.

Next, the start-point problem.
**Where this goes next:** back to E4.2.2 Standardisation.
**Reading (retained):** THU §4.12 (standardise before k-means)*.

### E4.7.4 Random Starts · Intermediate · 30 min

k-means stops at a local minimum, and the minimum it finds depends on where the centres started. Run it again with another seed and you may get another partition.

- **`nstart`**: run many starts and keep the lowest WSS. This makes the *answer* reproducible; it does not make the *structure* real.
- **Single-start reruns** show how many different partitions the data allow. If five seeds give five partitions, the "clusters" were never a feature of the students.
- Compare reruns with the ARI, never by eye: labels are arbitrary (cluster 1 in one run may be cluster 3 in another).

#### Worked example — five seeds at k = 2, 3 and 4 (E4.7-d)

```r
# E4.7-d — executed by Muse (R 4.3.3, local extraction) — single-start reruns, seeds 1-5 (needs E4.7-b)
starts <- function(k, seeds = 1:5)
  lapply(seeds, function(s) { set.seed(s); kmeans(Ez, centers = k, nstart = 1, iter.max = 100) })
stab_summary <- function(runs) {
  cl <- lapply(runs, function(r) r$cluster); m <- length(cl)
  A <- matrix(NA, m, m); for (i in 1:m) for (j in 1:m) A[i, j] <- ari(cl[[i]], cl[[j]])
  first_match <- apply(A > 0.9999, 1, function(r) which(r)[1])
  pattern <- LETTERS[match(first_match, unique(first_match))]
  list(wss = sapply(runs, function(r) r$tot.withinss), pattern = pattern,
       distinct = length(unique(pattern)), modal = max(table(pattern)), min_ari = min(A), A = A) }
st <- lapply(2:4, function(k) stab_summary(starts(k))); names(st) <- paste0("k", 2:4)
t(sapply(st, function(s) c(distinct = s$distinct, modal_of_5 = s$modal, min_pairwise_ARI = round(s$min_ari, 3))))
data.frame(seed = 1:5, pattern = st$k3$pattern, WSS = round(st$k3$wss, 1))
round(st$k3$A, 2)
lowest <- which.min(st$k3$wss)
c(lowest_wss_seed = lowest, its_pattern_count_of_5 = sum(st$k3$pattern == st$k3$pattern[lowest]),
  nstart50_wss_k3 = round(fits[[3]]$tot.withinss, 1))
```
```
OUTPUT E4.7-d — executed by Muse (R 4.3.3, local extraction)
   distinct modal_of_5 min_pairwise_ARI
k2        2          3            0.883
k3        3          2            0.930
k4        3          3            0.478
  seed pattern   WSS
1    1       A 752.7
2    2       B 752.7
3    3       C 752.6
4    4       A 752.7
5    5       B 752.7
     [,1] [,2] [,3] [,4] [,5]
[1,] 1.00 0.98 0.93 1.00 0.98
[2,] 0.98 1.00 0.95 0.98 1.00
[3,] 0.93 0.95 1.00 0.93 0.95
[4,] 1.00 0.98 0.93 1.00 0.98
[5,] 0.98 1.00 0.95 0.98 1.00
       lowest_wss_seed its_pattern_count_of_5        nstart50_wss_k3 
                   3.0                    1.0                  752.6 
```

- At k = 3, five single starts produced 3 distinct partitions; the most common appeared in 2 of 5 runs; the least similar pair agree at ARI 0.930.
- Per run (seed: pattern, WSS): 1: A, 752.7; 2: B, 752.7; 3: C, 752.6; 4: A, 752.7; 5: B, 752.7. The WSS values are close; the partitions are close too — the three differ only on a handful of borderline students (least-similar pair ARI 0.93).
- The lowest-WSS single start (seed 3) found a pattern that occurred in 1 of 5 runs. "Keep the lowest WSS" picks the best-fitting run; it says nothing about whether that partition is the one the data favour.
- For comparison: k = 2 gave 2 distinct partitions (modal 3 of 5); k = 4 gave 3 (modal 3 of 5).
- `nstart = 50` (E4.7-b) settled on WSS 752.6 and returns that partition every time. Reproducible, yes. Evidence of three groups, no.

**Picture it.** Single starts are five hikers dropped on the same hillside in mist, each walking downhill until the ground is flat.
**Where the picture breaks.** If the hillside is a broad, flat basin, the five end up in five different hollows — and none of the hollows is "the bottom of the valley".

**Interactive — five starts (seeds 1–5, k = 3).** Five small panels of the standardised data, coloured by each run's partition and labelled with the pattern letter and WSS from E4.7-d. Switch k to 2 or 4 to see those counts.

**Try 1.** Five seeds give partitions A, B, C, A, B with WSS 752.7, 752.7, 752.6, 752.7, 752.7. Which do you report, and what sentence goes with it?
<details><summary>Answer</summary>No partition is the most reproduced — A and B tie at 2 of 5, and the lowest-WSS run (seed 3, pattern C, WSS 752.6) appeared once. Report the tie and the stability fact: "no single partition won a majority of single starts; the three partitions agree closely (least-similar pair ARI 0.93), differing only on borderline students." The lowest WSS alone would report the least reproduced partition.</details>

**Quick check.** Setting `nstart = 50`… makes the chosen partition reproducible but does not test whether clusters exist · proves the clusters are real · removes the need for scaling · fixes k
<details><summary>Answer</summary>makes the chosen partition reproducible but does not test whether clusters exist</details>

**One-minute summary.**
- k-means finds local minima that depend on the start.
- Many starts make the answer reproducible; single-start reruns test the structure.
- Compare partitions with the ARI and report the counts.

Next, a method that builds every k at once.
**Where this goes next:** ahead to E4.9.2 Stability.
**Reading (retained):** ISL (2e) §12.4.1 (local optimum; multiple random starts)◊. **New:** ESL (2e) §14.3.6 K-means.

## E4.8 Hierarchical Clustering

Topic 40 of 56 · E4.LO4 · Builds on E4.7 · ◀ E4.7 · E4.9 Cluster Validity ▶
Study time: 95 min
Session plan: 20 min lessons, worked examples and R blocks · 15 min Try items and interactives · 10 min quick checks and reflection.

**Companion slides for Topic E4.8 (Hierarchical Clustering):** [slides (PDF)](slides/topics/E4/E4_8/main.pdf) · [self-study version with answers (PDF)](slides/topics/E4/E4_8/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

**Two datasets in this topic, kept apart.** The interactive uses **six toy points A–F** with the coordinates stated below, small enough to check by hand. The worked examples use **40 students**: the first 40 rows of `engagement.csv`, standardised as in E4.7. They are different data; their merge heights are not comparable.

### E4.8.1 Linkage Choices · Intermediate · 35 min

k-means needed k in advance. Agglomerative hierarchical clustering starts with every student alone and repeatedly merges the two closest groups until one remains. Once a group holds more than one student, "closest" needs a rule: the **linkage**.

- **Single:** nearest pair across the two groups. Prone to *chaining* — one close pair can join two otherwise distant groups.
- **Complete:** farthest pair. Favours compact groups.
- **Average:** mean of all cross-group pairs. A compromise.
- **Ward:** merge the pair that increases total WSS least. Behaves like k-means.
- The linkage is part of the method. Report it.

#### Worked example — six toy points (E4.8-a)

A (1, 1), B (1.5, 1.2), C (5, 5), D (5.4, 4.6), E (4.2, 4.3), F (9, 1).
- The closest pair is A–B: √(0.5² + 0.2²) = √0.29 = 0.54. Merge first.
- Next C–D: √(0.4² + 0.4²) = √0.32 = 0.57.
- Then E joins {C, D}, the nearer group on average, and the two groups merge only much higher; F, far from everything, joins last. The full merge heights are 0.54, 0.57, 1.15, 5.06, 6.42.

```r
# E4.8-a — executed by Muse (R 4.3.3, local extraction) — six toy points under average linkage
toy <- matrix(c(1, 1,  1.5, 1.2,  5, 5,  5.4, 4.6,  4.2, 4.3,  9, 1), ncol = 2, byrow = TRUE,
              dimnames = list(LETTERS[1:6], c("x1", "x2")))
round(dist(toy), 2)
h_toy <- hclust(dist(toy), method = "average")
round(h_toy$height, 2)
h_toy$merge
cutree(h_toy, h = 3)
sapply(c("single", "complete", "average"), function(m) round(hclust(dist(toy), method = m)$height, 2))
```
```
OUTPUT E4.8-a — executed by Muse (R 4.3.3, local extraction)
     A    B    C    D    E
B 0.54                    
C 5.66 5.17               
D 5.69 5.17 0.57          
E 4.60 4.11 1.06 1.24     
F 8.00 7.50 5.66 5.09 5.82
[1] 0.54 0.57 1.15 5.06 6.42
     [,1] [,2]
[1,]   -1   -2
[2,]   -3   -4
[3,]   -5    2
[4,]    1    3
[5,]   -6    4
A B C D E F 
1 1 2 2 2 3 
     single complete average
[1,]   0.54     0.54    0.54
[2,]   0.57     0.57    0.57
[3,]   1.06     1.24    1.15
[4,]   4.11     5.69    5.06
[5,]   5.09     8.00    6.42
```

#### Worked example — 40 students, four linkages (E4.8-b)

```r
# E4.8-b — executed by Muse (R 4.3.3, local extraction) — 40 students under four linkages (needs E4.7-b)
E40   <- Ez[1:40, ]
links <- c("single", "complete", "average", "ward.D2")
trees <- lapply(links, function(m) hclust(dist(E40), method = m)); names(trees) <- links
t(sapply(trees, function(h) sort(as.vector(table(cutree(h, k = 3))), decreasing = TRUE)))   # sizes at k = 3
round(trees$average$height, 2)                                                              # all 39 merges
gaps <- diff(trees$average$height); top <- order(gaps, decreasing = TRUE)[1:3]
data.frame(after_merge = top, from = round(trees$average$height[top], 2),
           to = round(trees$average$height[top + 1], 2), clusters_if_cut_here = 40 - top)
sapply(c(1, 1.5, 2, 2.5, 3), function(hh) length(unique(cutree(trees$average, h = hh))))
round(c(ARI_ward3_vs_kmeans3 = ari(cutree(trees$ward.D2, k = 3), fit_k(3)$cluster[1:40])), 2)
```
```
OUTPUT E4.8-b — executed by Muse (R 4.3.3, local extraction)
         [,1] [,2] [,3]
single     37    2    1
complete   29    6    5
average    36    3    1
ward.D2    22   15    3
 [1] 0.12 0.19 0.29 0.38 0.43 0.47 0.48 0.50 0.55 0.58 0.58 0.59 0.61 0.63 0.64
[16] 0.67 0.68 0.74 0.79 0.85 0.88 0.98 1.03 1.11 1.12 1.16 1.21 1.28 1.47 1.56
[31] 1.58 1.72 1.90 1.96 2.17 2.18 2.66 3.27 4.27
  after_merge from   to clusters_if_cut_here
1          38 3.27 4.27                    2
2          37 2.66 3.27                    3
3          36 2.18 2.66                    4
[1] 18 11  6  4  3
ARI_ward3_vs_kmeans3 
                0.46 
```

- Cluster sizes at k = 3: single 37, 2, 1; complete 29, 6, 5; average 36, 3, 1; Ward 22, 15, 3.
- Single linkage's sizes are the most uneven — the chaining signature: most students end in one long chain and a few stragglers form tiny "clusters".
- Ward's three clusters agree with k-means' (restricted to these 40 students) at ARI 0.46.

**Picture it.** Linkage is the rule for when two friendship circles count as close: any one pair are friends (single), every pair are (complete), or on average they are (average).
**Where the picture breaks.** The loose rule joins everyone through a chain of single friendships; the strict rule keeps circles apart long after most members are close. Neither is wrong — they answer different questions.

**Interactive — linkage on six points.** Choose single, complete or average for A–F; the merge order and heights update (values from E4.8-a).

**Try 1.** Which linkage is most prone to chaining, and why?
<details><summary>Answer</summary>Single linkage: two groups merge as soon as any one pair across them is close, so a trail of close neighbours links distant groups.</details>

**Quick check.** Ward linkage merges the pair of clusters that… has the nearest members · has the farthest members · gives the smallest increase in within-cluster sum of squares · is largest
<details><summary>Answer</summary>gives the smallest increase in within-cluster sum of squares</details>

**One-minute summary.**
- Agglomerative clustering merges step by step to one group.
- Linkage defines "closest" for groups and changes the result.
- Ward behaves like k-means.

Next, the picture of all the merges.
**Where this goes next:** ahead to E4.8.2 Dendrograms · back to E4.2.3 Distance Measures.
**Reading (retained):** ISL (2e) §12.4.2 (linkage)◊. **New:** ESL (2e) §14.3.12 Hierarchical Clustering.

### E4.8.2 Dendrograms · Intermediate · 15 min

A dendrogram draws every merge as a horizontal bar at the height where it happened, from the leaves (single students) at the bottom to one group at the top.

- **Height is the evidence.** It records how far apart the merging groups were (a distance for single, complete and average linkage; a WSS-based quantity for Ward, so heights compare only within one linkage).
- **Long vertical stems** before a merge mean groups stayed apart over a large rise in height — the signature of well-separated clusters.
- **Left-to-right order is arbitrary.** Any merge can be flipped like a mobile without changing the clustering, so neighbouring leaves need not be similar.

#### Worked example — reading the average-linkage tree (E4.8-b)

- The 39 merge heights for the 40 students are 0.12, 0.19, 0.29, 0.38, 0.43, 0.47, 0.48, 0.50, 0.55, 0.58, 0.58, 0.59, 0.61, 0.63, 0.64, 0.67, 0.68, 0.74, 0.79, 0.85, 0.88, 0.98, 1.03, 1.11, 1.12, 1.16, 1.21, 1.28, 1.47, 1.56, 1.58, 1.72, 1.90, 1.96, 2.17, 2.18, 2.66, 3.27, 4.27.
- They rise smoothly for most of the tree. The three largest jumps between consecutive merges are 1.00, 0.61, 0.48.
- A tree with clear clusters shows a few very long stems at the top; a tree drawn from a continuum shows a staircase. Decide which this is before cutting.

**Picture it.** A dendrogram is a family tree: siblings join low, distant cousins only near the top.
**Where the picture breaks.** Swap two siblings' positions on the page and no one's relatives change — which is why side-by-side placement means nothing.

**Interactive — the four trees.** The 40-student dendrogram under single, complete, average and Ward linkage (E4.8-b), with a slider for the cut height.

**Try 1.** Two leaves sit next to each other on the page but merge only at the top. Are those students similar?
<details><summary>Answer</summary>No. Similarity is read from the height at which they join, and they join only at the top.</details>

**Quick check.** Similarity in a dendrogram is read from… left–right position · merge height · leaf colour · n
<details><summary>Answer</summary>merge height</details>

**One-minute summary.**
- A dendrogram records the whole merge history.
- Read heights, not horizontal positions.
- Long stems mean separation; a staircase means a continuum.

Next, choosing where to cut.
**Where this goes next:** ahead to E4.8.3 Cutting the Tree.
**Reading (retained):** ISL (2e) §12.4.2◊.

### E4.8.3 Cutting the Tree · Intermediate · 20 min

A horizontal cut through the dendrogram turns the tree into clusters: every branch the cut crosses is one cluster.

- Higher cuts give fewer, larger clusters; lower cuts more, smaller ones.
- Cut inside a **large gap** between consecutive merge heights if one exists: the groups below that gap stayed apart for a long time.
- When the heights rise smoothly, no cut is natural. Say so, and validate whatever partition you use (E4.9).

#### Worked example — toy points, then 40 students (E4.8-a, E4.8-b)

- Toy points: merge heights 0.54, 0.57, 1.15, 5.06, 6.42. The large gap lies between the third merge and the fourth, so a cut at 3.0, inside it, crosses 3 branches: {A, B}, {C, D, E} and {F} — exactly what E4.8-a's `cutree(h = 3)` prints. With six hand-placed points, structure is obvious.
- 40 students (average linkage): cutting at heights 1, 1.5, 2, 2.5 and 3 gives 18, 11, 6, 4, 3 clusters. The count shrinks gradually as the cut rises, with no plateau that would mark a natural number.
- Same method, two very different trees: one built from points placed in groups, one from students generated on a continuum.

**Picture it.** Cutting a dendrogram is drawing a line across a river delta map: where you draw it decides how many channels you count.
**Where the picture breaks.** A real delta has channels before you draw anything; a continuum has none until you draw the line.

**Interactive — cut height.** Drag the cut line on the toy tree and the 40-student tree; the cluster count updates.

**Try 1.** Merge heights: 0.5, 0.6, 0.7, 4.2, 4.5. Where is the natural cut, and how many clusters does it leave if there are six points?
<details><summary>Answer</summary>Between 0.7 and 4.2, the large gap. Three merges lie below the cut, so 6 − 3 = 3 clusters.</details>

**Quick check.** A natural place to cut is… the lowest merge · inside the largest gap in merge heights · always k = 3 · the top
<details><summary>Answer</summary>inside the largest gap in merge heights</details>

**One-minute summary.**
- The cut height decides the clusters.
- Cut in a large gap when one exists; admit it when none does.
- Validate the partition instead of admiring it.

Next, validity: does each student belong where they were put?
**Where this goes next:** ahead to E4.9.1 Silhouette.
**Reading (retained):** ISL (2e) §12.4.2◊.

## E4.9 Cluster Validity

Topic 41 of 56 · E4.LO4 · Builds on E4.8 · ◀ E4.8 · E4.10 Association Rules ▶
Study time: 100 min
Session plan: 5 min opening question · 20 min lessons, worked examples and R blocks · 10 min Try items · 5 min Ask-AI box (E4.9.2) · 5 min quick checks and reflection.

**Companion slides for Topic E4.9 (Cluster Validity):** [slides (PDF)](slides/topics/E4/E4_9/main.pdf) · [self-study version with answers (PDF)](slides/topics/E4/E4_9/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

### E4.9.1 Silhouette · Fundamental · 20 min

For each student, compare two average distances: to the other members of their own cluster (a) and to the members of the nearest other cluster (b).

$$s_i=\frac{b_i-a_i}{\max(a_i,\,b_i)}\in[-1,1].$$

- s near 1: comfortably inside the right cluster. Near 0: on a border. Negative: closer, on average, to another cluster.
- The **mean silhouette** summarises a whole partition (reading guide in E4.7.2).
- Silhouette measures separation *for the partition you give it*; it does not say whether any partition was warranted.

#### Worked example — one student by hand, then all 400 (E4.9-a)

- a = 1.2, b = 3.0: s = (3.0 − 1.2) / 3.0 = 0.60. Well placed.
- All 400 at k = 3 (`fit_k(3)`): mean silhouette 0.286 — the same value as in E4.7.2, because it is the same partition.
- By cluster: 0.395, 0.236, 0.163. Share of students with negative silhouette: 7.8%.
- Reading: weak structure. Many students sit near a border, as you would expect if the "clusters" are slices of one cloud.

```r
# E4.9-a — executed by Muse (R 4.3.3, local extraction) — silhouette by hand and by cluster at k = 3 (needs E4.7-b)
round(c(hand = (3.0 - 1.2) / max(1.2, 3.0), try1 = (1.5 - 2.0) / max(2.0, 1.5)), 2)
cl3 <- fits[[3]]$cluster; s3 <- sil(cl3, D)
round(c(mean_silhouette_k3 = mean(s3)), 3)
round(tapply(s3, cl3, mean), 3); table(cluster = cl3)
round(c(pct_negative = 100 * mean(s3 < 0)), 1)
```
```
OUTPUT E4.9-a — executed by Muse (R 4.3.3, local extraction)
 hand  try1 
 0.60 -0.25 
mean_silhouette_k3 
             0.286 
    1     2     3 
0.395 0.236 0.163 
cluster
  1   2   3 
153 187  60 
pct_negative 
         7.8 
```

**Picture it.** A silhouette asks each student whether they would rather sit at their own table or the next one over.
**Where the picture breaks.** In a hall with one long table, cut into three by the seating plan, most students sit near a cut — and the table was still one table.

**Interactive — silhouette plot.** One bar per student, sorted within cluster, for k = 2 to 6 (E4.7-b fits).

**Try 1.** A student has a = 2.0 and b = 1.5. Compute s and interpret.
<details><summary>Answer</summary>s = (1.5 − 2.0)/2.0 = −0.25. Negative: the student is, on average, closer to another cluster than to their own.</details>

**Quick check.** A mean silhouette near 0 suggests… clusters that overlap heavily · perfect clustering · too few students · the wrong seed
<details><summary>Answer</summary>clusters that overlap heavily</details>

**One-minute summary.**
- s = (b − a)/max(a, b) for each case; average over cases.
- Near 0 or negative values mark borders and misfits.
- Silhouette judges a partition; it cannot license one.

Next, whether the clusters come back when the data change.
**Where this goes next:** back to E4.7.2 Choosing k · ahead to E4.12.1.
**Reading:** Rousseeuw, P. J. (1987). Silhouettes: a graphical aid to the interpretation and validation of cluster analysis. *Journal of Computational and Applied Mathematics*, 20, 53–65.

### E4.9.2 Stability · Intermediate · 35 min

E3.12.3 showed that a "top-ten features" list can reshuffle when the data are resampled. Clusters have the same weakness, and the same test: change something that should not matter, and see whether the answer survives.

Three perturbations, three numbers:
1. **Seeds** — single-start reruns (E4.7-d).
2. **Data** — **bootstrap** resamples: draw 400 students with replacement, recluster, and compare with the original partition on the students who were drawn.
3. **Scaling** — raw versus standardised (E4.7-c).

Two agreement measures:
- **ARI** for whole partitions. With nᵢⱼ the number of students in cluster i of one partition and j of the other, aᵢ and bⱼ the row and column totals:

$$\text{ARI}=\frac{\sum_{ij}\binom{n_{ij}}{2}-\Bigl[\sum_i\binom{a_i}{2}\sum_j\binom{b_j}{2}\Bigr]\Big/\binom{n}{2}}{\tfrac12\Bigl[\sum_i\binom{a_i}{2}+\sum_j\binom{b_j}{2}\Bigr]-\Bigl[\sum_i\binom{a_i}{2}\sum_j\binom{b_j}{2}\Bigr]\Big/\binom{n}{2}}$$

  1 for identical partitions, about 0 for chance agreement (Hubert and Arabie, 1985).
- **Jaccard** for one cluster: |A ∩ B| / |A ∪ B| between an original cluster and its best match in a resample. Averaged over resamples, values above about 0.75 are conventionally read as a cluster that reliably re-forms, and below 0.5 as one that dissolves (Hennig, 2007).

#### Worked example — the three perturbations at k = 3 (E4.9-b)

```r
# E4.9-b — executed by Muse (R 4.3.3, local extraction) — bootstrap stability, seed 4921, B = 100 (needs E4.7-b)
boot_stab <- function(k, B = 100, seed = 4921) {
  base <- fit_k(k)$cluster
  set.seed(seed); J <- matrix(NA, B, k); A <- numeric(B)
  for (b in 1:B) {
    i  <- sample(nrow(Ez), replace = TRUE); u <- unique(i)
    cb <- kmeans(Ez[i, ], centers = k, nstart = 10, iter.max = 100)$cluster
    cb_u <- cb[match(u, i)]; bu <- base[u]
    for (c0 in 1:k) J[b, c0] <- max(sapply(1:k, function(c1)
      sum(bu == c0 & cb_u == c1) / sum(bu == c0 | cb_u == c1)))
    A[b] <- ari(bu, cb_u) }
  list(jaccard = colMeans(J), ari_mean = mean(A), ari_q = quantile(A, c(0.05, 0.5, 0.95))) }
bs <- lapply(2:4, boot_stab); names(bs) <- paste0("k", 2:4)
t(sapply(bs, function(s) round(c(boot_ARI_mean = s$ari_mean, s$ari_q), 3)))
lapply(bs, function(s) round(s$jaccard, 2))
round(c(seed_distinct_k3 = st$k3$distinct, seed_modal_k3 = st$k3$modal,
        boot_ARI_k3 = bs$k3$ari_mean, scaling_ARI_k3 = ari_scale), 3)
```
```
OUTPUT E4.9-b — executed by Muse (R 4.3.3, local extraction)
   boot_ARI_mean    5%   50%   95%
k2         0.846 0.577 0.891 0.970
k3         0.769 0.406 0.796 0.976
k4         0.784 0.552 0.814 0.958
$k2
[1] 0.90 0.94

$k3
[1] 0.89 0.83 0.82

$k4
[1] 0.79 0.90 0.81 0.83

seed_distinct_k3    seed_modal_k3      boot_ARI_k3   scaling_ARI_k3 
           3.000            2.000            0.769            0.454 
```

- **Seeds:** 3 distinct partitions in 5 single starts; most common in 2 of 5.
- **Data:** across 100 bootstrap resamples the mean ARI with the original partition is 0.769 (5th–95th percentile 0.406 to 0.976). Mean Jaccard for the three clusters: 0.89, 0.83, 0.82.
- **Scaling:** ARI 0.454.
- For comparison, the bootstrap mean ARI is 0.846 at k = 2 and 0.784 at k = 4.
- Together: the three-cluster partition is not a stable feature of these students in the strict sense — exact agreement across seeds fails (2 of 5) and scaling changes it (ARI 0.45) — but the seed variants agree closely (least-similar pair ARI 0.93) and each cluster mostly re-forms under resampling (mean Jaccards 0.89, 0.83, 0.82).

**Picture it.** Stability testing is asking five witnesses to describe the same scene: a real event survives the retelling.
**Where the picture breaks.** Five witnesses can also agree on something that never happened, if they all heard the same rumour — stability is necessary for a real structure, not sufficient.

**Interactive — bootstrap.** Press *resample* to draw a bootstrap sample, recluster at k = 3, and see the ARI with the original; the running mean converges towards the E4.9-b value.

**Ask AI to draft it for you.** *Goal:* a stability check you can audit. *Prompt:* "In base R, using the standardised four columns of engagement.csv, (1) run kmeans with k = 3, nstart = 1 for seeds 1 to 5 and print the pairwise adjusted Rand index matrix, computing ARI from the contingency table yourself; (2) draw 100 bootstrap samples (seed 4921), recluster each with nstart = 10, and print the mean ARI with the original partition on the students drawn. Print every setting."
*Read the draft before running it:*
- Is ARI computed from the contingency table, not by comparing raw labels (which are arbitrary)?
- In the bootstrap, is agreement measured only on the students actually drawn, counting each once?
- Are seeds, nstart and scaling printed?
- *Hand check:* the ARI of any partition with itself must print 1; check one diagonal entry.

**Try 1.** Mean pairwise ARI across reruns is 0.75 at k = 4 and 0.93 at k = 2. What do you write?
<details><summary>Answer</summary>"A two-way split reproduces almost exactly (mean pairwise ARI 0.93); a four-way split is much less stable (0.75, and its least-similar pair agrees at only 0.48). If groups are used at all, k = 2 is the defensible summary — and even that is a reproducible split, not proof of two kinds of student."</details>

**Quick check.** A bootstrap Jaccard near 0.4 for a cluster means… the cluster rarely re-forms in resamples · the cluster is very stable · k is too small · the data are standardised
<details><summary>Answer</summary>the cluster rarely re-forms in resamples</details>

**One-minute summary.**
- Perturb seeds, data and scaling; measure agreement with ARI and Jaccard.
- Unstable clusters are artefacts of the run.
- Stability is necessary for real structure, not sufficient.

Next, why clustering cannot be scored like classification.
**Where this goes next:** back to E3.12.3 Unstable Feature Lists · ahead to E4.13.1.
**Reading (retained):** ISL (2e) §12.4.3 (practical issues: validating the clusters)◊. **New:** Hubert, L. & Arabie, P. (1985). Comparing partitions. *Journal of Classification*, 2(1), 193–218; Hennig, C. (2007). Cluster-wise assessment of cluster stability. *Computational Statistics & Data Analysis*, 52(1), 258–271.

### E4.9.3 Clustering Versus Classification · Intermediate · 25 min

In E3 every model had a truth to be scored against: did the student drop out? Clustering has no such column.

- **Classification** learns from known labels and is validated against held-out labels (E3's logistic model reached held-out AUC 0.745, the forest 0.743).
- **Clustering** creates the labels. There is nothing outside the algorithm to score them against.
- A classifier trained to *reproduce* cluster labels will usually do so very accurately — because the labels are a simple function of the same variables. That accuracy says the clusters are easy to recompute, not that they are real.
- Real validation of segments is **external**: do they differ on something not used to make them (later grades, retention), and does that difference matter for a decision?

#### Worked example — a perfect-looking cross-check, on data and on noise (E4.9-c)

```r
# E4.9-c — executed by Muse (R 4.3.3, local extraction) — nearest-centroid CV accuracy on cluster labels, real data and pure noise
nc_cv <- function(M, cl, seed) {
  set.seed(seed); fold <- sample(rep(1:5, length.out = nrow(M))); pred <- integer(nrow(M))
  for (f in 1:5) { tr <- fold != f
    cen <- apply(M[tr, , drop = FALSE], 2, function(v) tapply(v, cl[tr], mean))      # k x p centroids
    d <- sapply(1:nrow(cen), function(c) colSums((t(M[!tr, , drop = FALSE]) - cen[c, ])^2))
    pred[!tr] <- max.col(-d) }
  mean(pred == cl) }
acc_real <- nc_cv(Ez, fits[[3]]$cluster, seed = 4931)
set.seed(4932); noise <- scale(matrix(rnorm(400 * 4), 400, 4))
set.seed(2026); km_noise <- kmeans(noise, centers = 3, nstart = 50, iter.max = 100)
acc_noise <- nc_cv(noise, km_noise$cluster, seed = 4931)
sil_noise <- mean(sil(km_noise$cluster, as.matrix(dist(noise))))
round(c(cv_accuracy_real = acc_real, cv_accuracy_noise = acc_noise, silhouette_noise_k3 = sil_noise), 3)
table(noise_cluster = km_noise$cluster)
```
```
OUTPUT E4.9-c — executed by Muse (R 4.3.3, local extraction)
   cv_accuracy_real   cv_accuracy_noise silhouette_noise_k3 
              0.993               0.975               0.174 
noise_cluster
  1   2   3 
145 138 117 
```

- A nearest-centroid classifier reproduces the engagement clusters with five-fold cross-validated accuracy 0.993.
- Run k-means (k = 3) on 400 rows of **pure random noise** (seed 4932) and train the same classifier: accuracy 0.975, mean silhouette 0.174, cluster sizes 145, 138, 117.
- Both accuracies are high; one dataset has no structure at all. High accuracy here measures how simple the labelling rule is, nothing more.

**Picture it.** Training a classifier on cluster labels is marking your own homework with your own answer key.
**Where the picture breaks.** Full marks prove you can copy your key, not that the key was right.

**Interactive — classify the clusters.** Toggle between the engagement data and the noise; the cross-validated accuracy and silhouette readouts update (values from E4.9-c).

**Try 1.** "Our classifier predicts the three segments with 99.3% accuracy, so the segments are real." Respond.
<details><summary>Answer</summary>Refuse the inference. The classifier only re-learns the rule k-means used; it reaches similar accuracy on pure noise (E4.9-c). Evidence for real segments would be stability and an external difference that matters.</details>

**Quick check.** Clustering differs from classification because it… uses known class labels · has no known labels to validate against · needs a held-out test set · uses trees
<details><summary>Answer</summary>has no known labels to validate against</details>

**One-minute summary.**
- Classification is scored against known labels; clustering has none.
- A classifier reproducing cluster labels proves nothing about reality.
- Validate segments externally and name them modestly.

Next, a different pattern altogether: items that occur together.
**Where this goes next:** back to E4.3.4 Scores · ahead to E4.13.1.
**Reading (retained):** MDSR Ch. 12 introduction (supervised versus unsupervised learning)*.

## E4.10 Association Rules

Topic 42 of 56 · E4.LO5 · Builds on E4.9 · ◀ E4.9 · E4.11 Dimension-Reduction Plots ▶
Study time: 65 min
Session plan: 20 min lessons, worked examples and R blocks · 15 min Try items and interactives · 5 min Ask-AI box (E4.10.2) · 5 min quick checks and reflection.

**Companion slides for Topic E4.10 (Association Rules):** [slides (PDF)](slides/topics/E4/E4_10/main.pdf) · [self-study version with answers (PDF)](slides/topics/E4/E4_10/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

### E4.10.1 Support, Confidence and Lift · Intermediate · 25 min

Clustering grouped students. Association rules group *items* that occur together. "Students who borrow the statistics textbook also borrow the R guide" sounds like a finding. How often does it happen, and is it surprising, given how popular the R guide is anyway?

For a rule A ⇒ B over n transactions:

$$\text{support}=P(A\cap B),\qquad \text{confidence}=P(B\mid A)=\frac{P(A\cap B)}{P(A)},\qquad \text{lift}=\frac{P(B\mid A)}{P(B)}=\frac{P(A\cap B)}{P(A)\,P(B)}.$$

- **Support:** how common the pair is. Rare pairs make fragile rules.
- **Confidence:** how often B follows A. High confidence can simply reflect a popular B.
- **Lift:** confidence relative to B's baseline. Lift 1 means A tells you nothing about B (independence, the 5.7.2 idea); above 1, B is more likely with A; below 1, less likely.
- Lift is symmetric in A and B, and it is association, not cause.

#### Worked example — University Library loans (E4.10-a)

1,000 loan transactions. 100 include the statistics textbook (A); the R guide (B) appears in 100 overall; 40 include both.
- Support = 40/1,000 = 0.04.
- Confidence = 40/100 = 0.40.
- P(B) = 100/1,000 = 0.10, so lift = 0.40/0.10 = 4.0: textbook borrowers are four times as likely as an average borrower to take the R guide.
- If instead the R guide appeared in 400 loans (P(B) = 0.40) with the same 40 joint loans, lift = 0.40/0.40 = 1.0. Same confidence; no surprise at all.

```r
# E4.10-a — executed by Muse (R 4.3.3, local extraction) — the library rule, and the popular-B contrast
rule <- function(n, nA, nB, nAB) c(support = nAB / n, confidence = nAB / nA, P_B = nB / n,
                                    lift = (nAB / nA) / (nB / n))
rbind(library = rule(1000, 100, 100, 40), popular_R_guide = rule(1000, 100, 400, 40))
c(try1_lift = 0.1 / (0.2 * 0.5))
```
```
OUTPUT E4.10-a — executed by Muse (R 4.3.3, local extraction)
                support confidence P_B lift
library            0.04        0.4 0.1    4
popular_R_guide    0.04        0.4 0.4    1
try1_lift 
        1 
```

**Picture it.** Confidence is how often the bus you want arrives after you reach the stop; lift compares that with how often it arrives anyway.
**Where the picture breaks.** On a route where the bus comes every two minutes, high "confidence" says nothing about your arrival.

**Interactive — three counts.** Sliders for n(A), n(B) and n(A and B) with n = 1,000; support, confidence and lift update. Start at 100, 100 and 40.

**Try 1.** P(A) = 0.2, P(B) = 0.5, P(A and B) = 0.1. What is the lift, and what does it mean?
<details><summary>Answer</summary>0.1 / (0.2 × 0.5) = 1.0. A and B occur together exactly as often as independence predicts: no association.</details>

**Quick check.** Lift = 1 means A and B are… perfectly associated · independent · negatively associated · rare
<details><summary>Answer</summary>independent</details>

**One-minute summary.**
- Support: how often; confidence: how often B follows A; lift: confidence against B's baseline.
- High confidence with a popular B can mean nothing.
- Lift is association, not cause.

Next, mining thousands of baskets at once — and the rules chance alone will produce.
**Where this goes next:** back to 5.7.2 Independence · ahead to E4.10.2 Market-Basket Analysis.
**Reading:** Agrawal, R., Imieliński, T. & Swami, A. (1993). Mining association rules between sets of items in large databases. *Proceedings of the 1993 ACM SIGMOD International Conference on Management of Data*, 207–216. **New:** ESL (2e) §14.2 Association Rules.

### E4.10.2 Market-Basket Analysis · Intermediate · 30 min

A campus convenience store with 50 products has 1,225 possible pairs, and far more rules once larger sets are allowed. Algorithms such as Apriori search them all for rules above chosen minimum support and confidence, then rank by lift.

- Set **minimum support** first. Rules built on a handful of baskets are mostly noise.
- **Many rules, many chances**: search thousands of pairs and some will show high lift by luck — E3.12.2's multiple-testing problem in a new costume.
- A rule is a lead to test on new baskets, not a finding.

#### Worked example — rules from nothing (E4.10-b)

```r
# E4.10-b — executed by Muse (R 4.3.3, local extraction) — a rare high-lift rule, and chance rules among independent items
rule(10000, 8, 833, 4)                                  # the rare rule of Try 1
set.seed(4102)
n_b <- 10000; p_items <- seq(0.002, 0.10, length.out = 50)
baskets <- sapply(p_items, function(p) rbinom(n_b, 1, p))       # 50 independent products, no true rules
cnt <- colSums(baskets); co <- crossprod(baskets)
pr  <- which(upper.tri(co), arr.ind = TRUE)
nAB <- co[pr]; lift_b <- nAB * n_b / (cnt[pr[, 1]] * cnt[pr[, 2]])
c(pairs = nrow(pr), lift_ge_2_support_ge_2 = sum(lift_b >= 2 & nAB >= 2),
  lift_ge_2_support_ge_20 = sum(lift_b >= 2 & nAB >= 20), max_lift_support_ge_2 = round(max(lift_b[nAB >= 2]), 1))
```
```
OUTPUT E4.10-b — executed by Muse (R 4.3.3, local extraction)
   support confidence        P_B       lift 
  0.000400   0.500000   0.083300   6.002401 
                  pairs  lift_ge_2_support_ge_2 lift_ge_2_support_ge_20 
                 1225.0                    20.0                     0.0 
  max_lift_support_ge_2 
                    5.4 
```

- The rare rule: 4 baskets in 10,000 contain both products (support 0.0004), confidence 0.50, lift 6.00. Impressive lift; four baskets.
- In 10,000 simulated baskets of 50 products bought **independently** — no real rules at all — 20 of the 1225 pairs reach lift ≥ 2 with at least 2 joint baskets; the largest such lift is 5.4.
- Require at least 20 joint baskets and the count of chance rules with lift ≥ 2 falls to 0. Minimum support is the first defence against chance.

**Picture it.** Mining baskets is panning a river: some glitter is gold.
**Where the picture breaks.** Pan enough water and you will always find glitter. Check it in a second river before calling it gold.

**Interactive — minimum support.** Slide the minimum joint-basket count from 1 to 30 on the simulated store; the number of "rules" with lift ≥ 2 drops (E4.10-b).

**Ask AI to draft it for you.** *Goal:* rules you can defend. *Prompt:* "In base R, from a 0/1 basket matrix (rows = baskets, columns = products), compute support, confidence and lift for every product pair, keep only pairs with at least 20 joint baskets, and print the top 10 by lift with the joint-basket count beside each rule. Do not use any package."
*Read the draft before running it:*
- Is a minimum support applied before ranking by lift?
- Is the joint-basket count shown for each rule?
- Is lift computed as P(A and B)/(P(A)P(B)), not confused with confidence?
- *Hand check:* recompute one printed rule's lift from its three counts.

**Try 1.** A rule has lift 6 but support 0.0004 in 10,000 baskets. How many baskets support it, and would you act on it?
<details><summary>Answer</summary>0.0004 × 10,000 = 4 baskets. Not without confirmation on new data: among many searched pairs, a four-basket rule with high lift is easily produced by chance.</details>

**Quick check.** Mining many rules raises the risk of… false discoveries · low support · stable rules · causation
<details><summary>Answer</summary>false discoveries</details>

**One-minute summary.**
- Apply minimum support before ranking by lift.
- Searching many pairs produces chance rules.
- Confirm rules on new baskets.

Next, maps that squeeze many variables into two dimensions — and the distances they distort.
**Where this goes next:** back to E3.12.2 Multiple Testing.
**Reading:** ESL (2e) §14.2.1–14.2.2 (market basket analysis; the Apriori algorithm).

## E4.11 Dimension-Reduction Plots

Topic 43 of 56 · E4.LO2 · Builds on E4.10 · ◀ E4.10 · E4.12 Copilot Lab: Segmentation ▶
Study time: 50 min
Session plan: 5 min opening question · 15 min lessons and the illustration · 5 min Try items · 5 min quick checks and reflection.

**Companion slides for Topic E4.11 (Dimension-Reduction Plots):** [slides (PDF)](slides/topics/E4/E4_11/main.pdf) · [self-study version with answers (PDF)](slides/topics/E4/E4_11/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.

**Order note.** The Fundamental idea comes first: why distances on any low-dimensional map can mislead. The Extension subtopic then applies it to t-SNE and UMAP.

### E4.11.1 Why Distances on Low-Dimensional Maps Mislead · Fundamental · 25 min

Any time many variables are drawn on a flat page — PCA scores (E4.3.4), or the nonlinear maps in E4.11.2 — something is lost. The question is what the map keeps and what it bends.

- **A PCA score plot** keeps the directions of greatest variance and flattens the rest. Distances on it are *shrunken* versions of true distances: two students far apart on a discarded component can land side by side. Each item's communality (E4.4.3) tells you how much of it the map keeps.
- **Nonlinear maps** (t-SNE, UMAP) try to keep each point's *neighbours* close. To do that, they freely stretch and squeeze everything else: the sizes of groups, and the gaps between groups, need not mean anything.
- So: read **who is near whom** cautiously; do **not** read cluster sizes or between-cluster distances on a nonlinear map; and never treat islands on a map as proof of groups.

#### Worked example — three groups, two very different gaps (illustration)

An illustrative dataset (not one of E4's files) has three groups, blue, gold and teal, placed so that the gap from blue to gold is 3 units and from gold to teal 27 units: one gap nine times the other.
- A PCA map of these data keeps the ratio roughly: gold sits near blue, teal far away.
- A t-SNE map of the same data shows three tidy islands, evenly spaced and of similar size. The ninefold difference has vanished — not because t-SNE erred, but because preserving between-group distances is not what it tries to do.
- The lesson for any map: read the map's *method* before its *picture*.

**Picture it.** A map of the MTR network is excellent for knowing which stations are next to each other and useless for measuring the walk between them.
**Where the picture breaks.** Nobody plans a hike from the MTR map; plenty of reports plan conclusions from a t-SNE plot.

**Interactive — same data, two maps.** The three-group illustration drawn by PCA and by t-SNE side by side (pre-rendered for the page; seed and settings shown in the caption).

**Try 1.** On a t-SNE plot, cluster X is drawn twice as large as cluster Y. Is X more spread out?
<details><summary>Answer</summary>Not necessarily. t-SNE adjusts local densities, so drawn sizes do not reliably reflect true spread. Check in the original variables.</details>

**Quick check.** On a t-SNE map, the distance between two well-separated clusters… is reliable · is often meaningless · equals the Euclidean distance · equals the correlation
<details><summary>Answer</summary>is often meaningless</details>

**One-minute summary.**
- Every flat map of many variables loses something.
- PCA maps shrink distances; nonlinear maps keep neighbours and bend the rest.
- Never read group sizes or gaps on a nonlinear map as data.

Next, how t-SNE and UMAP actually work (optional).
**Where this goes next:** ahead to E4.11.2 t-SNE and UMAP · ahead to E4.13.1.
**Reading:** Wattenberg, M., Viégas, F. & Johnson, I. (2016). How to use t-SNE effectively. *Distill*. https://distill.pub/2016/misread-tsne/

### E4.11.2 t-SNE and UMAP · Extension · 15 min

t-SNE (van der Maaten and Hinton, 2008) and UMAP (McInnes, Healy and Melville, 2018) place each high-dimensional point on a 2-D map so that points that were neighbours stay neighbours.

- **t-SNE** turns distances into neighbour probabilities and moves the 2-D points until their neighbour probabilities match. **Perplexity** sets roughly how many neighbours each point considers.
- **UMAP** builds a neighbour graph and lays it out with a similar aim; it is faster and often keeps a little more global arrangement, but the same cautions apply.
- Both depend on **settings and seeds**: rerun with a different perplexity or seed and the picture can change.
- Neither has a base-R implementation. In practice they come from packages (`Rtsne`, `uwot` in R; scikit-learn's `TSNE` and the `umap-learn` package in Python); this course does not run them in the R workbench.

#### Worked example — perplexity 5 against 50 (illustration)

- At perplexity 5 each point attends to very few neighbours, and the map tends to break even one smooth cloud into many small islands.
- At perplexity 50 the same data give fewer, broader shapes.
- Same data, different picture. If islands appear and disappear with a setting, they are features of the setting.

> **Extension — try it in Python (skippable).** `from sklearn.manifold import TSNE; TSNE(n_components=2, perplexity=30, random_state=0).fit_transform(Z)` on the standardised `engagement.csv` columns. Run it at perplexity 5, 30 and 50, and with two seeds. Record how many separate islands you see each time — that count, changing with the settings, is the result. No number from this box enters the lesson.

**Try 1.** A report shows a UMAP plot with four islands and calls them four student types. What do you ask for?
<details><summary>Answer</summary>The settings and seed, reruns at other settings, and evidence from the original variables (silhouette, stability, external differences). Islands on a map are not evidence of types.</details>

**Quick check.** Changing t-SNE's perplexity changes… nothing · the neighbourhood size each point considers, and so the picture · the data · the number of variables
<details><summary>Answer</summary>the neighbourhood size each point considers, and so the picture</details>

**One-minute summary.**
- t-SNE and UMAP preserve neighbours, not distances or sizes.
- Their pictures depend on settings and seeds.
- Use them to explore, never to prove groups.

Next, the Copilot lab: segment a file and audit what comes back.
**Where this goes next:** ahead to E4.13.1.
**Reading:** van der Maaten, L. & Hinton, G. (2008). Visualizing data using t-SNE. *Journal of Machine Learning Research*, 9, 2579–2605; McInnes, L., Healy, J. & Melville, J. (2018). UMAP: Uniform manifold approximation and projection for dimension reduction. arXiv:1802.03426.

## E4.12 Copilot Lab: Segmentation

Topic 44 of 56 · E4.LO4 · Builds on E4.11 · ◀ E4.11 · E4.13 Audit Lab: Three Customer Types ▶
Study time: 80 min (core-path recompute 80 min; session plan 75 min, see Part B)

**Companion slides for Topic E4.12 (Copilot Lab: Segmentation):** [slides (PDF)](slides/topics/E4/E4_12/main.pdf) · [self-study version with answers (PDF)](slides/topics/E4/E4_12/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.
Session plan · 75 min: 10 min read the file description and the prompt contract · 15 min run the prompt in Copilot and save the transcript · 20 min recompute every number Copilot reports (E4.12-a) and fill the audit log · 20 min vary seeds, scaling and k (E4.12.2) · 10 min write the stability sentences.

### E4.12.1 Copilot Segments a File · Intermediate · 40 min

The task: give Copilot `engagement.csv` and ask for a segmentation you can rerun and challenge. The file:
- **`engagement.csv`** — 400 rows, one per student; columns `student_id`, `minutes_week`, `forum_posts`, `quiz_attempts`, `video_pct` (definitions in the E4.7 banner); no missing values; generated by block E4.7-a, seed 4701.

**The H-codes used in your audit log** (from 1.5.4):
- **H1** — a number or value the source does not contain (invented or filled-in data).
- **H2** — a calculation or code that does not reproduce when rerun.
- **H3** — a method misapplied, or a choice that changes the answer left unstated.
- **H4** — a claim stronger than the evidence (a pattern reported as a discovery, an association as a cause).
- **H5** — a citation, source or setting that cannot be traced or verified.
- **H6** — a loaded or stigmatising label presented as a finding.

#### The prompt contract (five clauses, 1.9.1)

> **Context.** I am auditing a segmentation of `engagement.csv`: 400 students, four engagement variables (minutes_week, forum_posts, quiz_attempts, video_pct), synthetic teaching data.
> **Role.** Act as a careful analyst who reports every setting and refuses to overclaim.
> **Output.** In R: standardise the four variables with scale(); for each k = 2, 3, 4, 5, 6 run kmeans with nstart = 50 after set.seed(2026); print a table of k, WSS and mean silhouette for every k; for the k you recommend, print n per segment and each segment's mean on the four variables in their **original units**.
> **Settings to state.** Variables used, scaling, seed, nstart, iter.max, the silhouette method (written out, no package), and R version.
> **Stop rules.** Do not name segments with personality or customer labels; describe them by their measured means. Do not claim the segments are natural types. If the evidence for any k is weak, say so.

#### Worked example — what a compliant answer contains (E4.12-a)

```r
# E4.12-a — executed by Muse (R 4.3.3, local extraction) — the lab's own regime: k = 2..6, nstart = 50, seed 2026 (needs E4.7-b)
lab <- t(sapply(2:6, function(k) { f <- fit_k(k)
  c(k = k, WSS = f$tot.withinss, mean_silhouette = mean(sil(f$cluster, D))) }))
round(lab, 3)
stopifnot(isTRUE(all.equal(unname(lab[, "mean_silhouette"]), unname(msil[2:6]))))   # agrees with E4.7-b
f3 <- fit_k(3)
table(segment = f3$cluster)
round(aggregate(as.data.frame(E), by = list(segment = f3$cluster), FUN = mean), 1)
c(R_version = R.version.string)
```
```
OUTPUT E4.12-a — executed by Muse (R 4.3.3, local extraction)
     k     WSS mean_silhouette
[1,] 2 968.165           0.358
[2,] 3 752.562           0.286
[3,] 4 622.320           0.280
[4,] 5 549.135           0.271
[5,] 6 492.338           0.259
segment
  1   2   3 
153 187  60 
  segment minutes_week forum_posts quiz_attempts video_pct
1       1         78.5         1.2           2.1      40.2
2       2        142.7         2.5           3.6      64.5
3       3        270.1         5.0           6.6      79.9
                     R_version 
"R version 4.3.3 (2024-02-29)" 
```

- WSS and mean silhouette for k = 2 … 6: k = 2: WSS 968.165, silhouette 0.358; k = 3: 752.562, 0.286; k = 4: 622.320, 0.280; k = 5: 549.135, 0.271; k = 6: 492.338, 0.259 — identical to E4.7-b, because the regime is the same (seed 2026, nstart 50).
- The silhouette is highest at k = 2, and weak everywhere. A compliant answer says so, whichever k it then recommends.
- At k = 3: segment sizes 153, 187, 60; segment means in original units segment 1: 78.5, 1.2, 2.1, 40.2; segment 2: 142.7, 2.5, 3.6, 64.5; segment 3: 270.1, 5.0, 6.6, 79.9.
- Read the means column by column. Every variable rises together from one segment to the next, so the segments differ in *overall level*: a low/middle/high slicing of one engagement level, which is how the data were generated.
- The figure on the page shows WSS and silhouette for k = 2 to 6 only, the range the contract asks for (E4.7-b's chart adds k = 1 and 7–8).

**Interactive — the audit log.** Four rows, one per number Copilot reported. For each: *What AI reported* · *Your recomputation (E4.12-a)* · *Match? yes/no* · *H-code if not*. The log is saved in this browser; attach the AI transcript (at most one page).

**Ask AI to draft it for you.** *Goal:* a transparent segmentation, every setting stated, every k shown. *Prompt:* paste the five-clause contract above, attach `engagement.csv`, and send.
*Read the draft before running it:*
- Are WSS **and** silhouette shown for every k from 2 to 6, not only the chosen k?
- Are seed, nstart, iter.max and scaling stated so you could reproduce the partition exactly?
- Are segments described by measured means in original units, with n — and no personality labels?
- *Hand check:* Copilot's WSS and silhouette at k = 3 must equal 752.562 and 0.286. A mismatch is H2 unless the settings differ (then H3).

**Try 1.** Copilot's table shows silhouette only for its chosen k. Which H-code, and what do you ask for?
<details><summary>Answer</summary>H3 (a choice that changes the answer, k, presented without the comparison). Ask for WSS and silhouette at every k = 2..6.</details>

**Quick check.** A segmentation report is reproducible only if it states… the variables, scaling, seed and nstart · the segment names · the number of segments only · the software brand
<details><summary>Answer</summary>the variables, scaling, seed and nstart</details>

**One-minute summary.**
- Contract first: variables, scaling, seed, nstart, all k, means in original units, n.
- Recompute every reported number and log it with an H-code.
- Segments are described by their means, not named.

Next, you vary the settings yourself.
**Where this goes next:** ahead to E4.12.2 Learner Varies Seeds, Scaling and k.
**Reading:** course material only.

### E4.12.2 Learner Varies Seeds, Scaling and k · Intermediate · 25 min

Copilot has told its story. Now stress-test it as E4.9.2 taught: change the seed, change the scaling, and move k by one each way. Change one thing at a time and compare partitions with the ARI.

#### Worked example — three checks on the k = 3 story (E4.12-b)

```r
# E4.12-b — executed by Muse (R 4.3.3, local extraction) — the three checks in one table (needs E4.7-c, E4.7-d, E4.9-b, E4.12-a)
data.frame(check = c("seeds 1-5, nstart = 1: distinct partitions", "seeds 1-5: most common partition (of 5)",
                     "raw vs standardised: ARI", "bootstrap (B = 100): mean ARI",
                     "mean silhouette k = 2", "mean silhouette k = 3", "mean silhouette k = 4"),
           value = round(c(st$k3$distinct, st$k3$modal, ari_scale, bs$k3$ari_mean,
                           lab[lab[, "k"] == 2, "mean_silhouette"], lab[lab[, "k"] == 3, "mean_silhouette"],
                           lab[lab[, "k"] == 4, "mean_silhouette"]), 3))
```
```
OUTPUT E4.12-b — executed by Muse (R 4.3.3, local extraction)
                                       check value
1 seeds 1-5, nstart = 1: distinct partitions 3.000
2    seeds 1-5: most common partition (of 5) 2.000
3                   raw vs standardised: ARI 0.454
4              bootstrap (B = 100): mean ARI 0.769
5                      mean silhouette k = 2 0.358
6                      mean silhouette k = 3 0.286
7                      mean silhouette k = 4 0.280
```

- **Seeds:** 3 distinct partitions in 5 single starts; most common in 2 of 5.
- **Scaling:** raw versus standardised ARI 0.454.
- **k ± 1:** mean silhouette 0.358 at k = 2, 0.286 at k = 3, 0.280 at k = 4.
- The stability sentence: "With k = 3 chosen by the analyst, 3 different partitions appeared in five single-start runs, the partition changed with scaling (ARI 0.454), and the mean silhouette was 0.286: the three segments are one workable slicing of the data, not a stable structure."

**Interactive — vary one thing.** Choose seed (1–5), scaling (raw/standardised) and k (2–4); the panel shows the partition and its ARI with the seed-2026, nstart-50 standardised k = 3 partition. Values from E4.7-c and E4.7-d.

**Sorting task.** Label each line *supported by E4.12-b* or *not supported*: "The same partition appears in every seed" · "Scaling changes the partition" · "k = 3 has the best silhouette" · "The segments are weakly separated".

**Try 1.** Write the stability sentence for: five seeds gave four distinct partitions at k = 3, the most common in two runs.
<details><summary>Answer</summary>"At k = 3 the partition depends on the random start — four different partitions in five runs, none in more than two — so the three segments are not a stable feature of the data."</details>

**Quick check.** The best evidence that segments are meaningful combines… a single run with a high silhouette · a classifier that predicts the cluster labels · stability, silhouette and external validation · plausible names for each segment
<details><summary>Answer</summary>stability, silhouette and external validation</details>

**One-minute summary.**
- Vary seed, scaling and k one at a time.
- Compare partitions with the ARI, never by colour.
- Report all three checks, especially the fragile one.

Next, the audit lab: an AI claims three customer types.
**Where this goes next:** ahead to E4.13.1 Unstable Clusters Presented as Natural Types.
**Reading:** course material only.

## E4.13 Audit Lab: Three Customer Types

Topic 45 of 56 · E4.LO4 · Builds on E4.12 · ◀ E4.12 · E4.14 Post-Check and Memo ▶
Study time: 60 min (recompute follows the **session plan**, see Part B)

**Companion slides for Topic E4.13 (Audit Lab: Three Customer Types):** [slides (PDF)](slides/topics/E4/E4_13/main.pdf) · [self-study version with answers (PDF)](slides/topics/E4/E4_13/main-selfstudy.pdf)

**Lesson video:** Video planned; not yet produced.
Session plan · 60 min: 5 min read the AI claim · 10 min count rows, blanks, units, groups · 15 min recompute the key numbers (E4.13-a) · 10 min sources and scope · 15 min write the five-line memo · 5 min self-mark with the rubric.

### E4.13.1 Unstable Clusters Presented as Natural Types · Fundamental · 50 min

**The AI claim.** An AI tool was given `engagement.csv` and returned: *"The data reveal three distinct customer types: Enthusiasts, Casuals and Drifters. Marketing should target each type separately."*

Two things have already gone wrong before any number is checked:
- The file describes **students** on a course platform. The AI relabelled them "customers" and borrowed a marketing frame the data never mention. A change of population in the wording is a change of claim.
- "Enthusiasts, Casuals and Drifters" are personality names attached to people. That is **H6** — a loaded label presented as a finding. And "reveal three distinct types" is **H4** — a claim stronger than the evidence: k = 3 was an input, so three groups appearing was guaranteed (E4.1).

Your job is to audit the claim in C.R.O.S.S. order — **C**ount, **R**ecompute, check in **O**ne other tool, apply the **S**tatistical principles the design dictates, and state the **S**ources and scope — and then write the five-line memo.

#### Count and recompute (E4.13-a)

```r
# E4.13-a — executed by Muse (R 4.3.3, local extraction) — the audit's evidence table, all from earlier objects (needs E4.7-a ... E4.12-a)
evidence <- c(file_rows = nrow(eng), blanks = sum(is.na(eng)), variables = length(vars),
              silhouette_k3 = round(msil[3], 3), best_k_by_silhouette = which.max(msil),
              seed_distinct_k3_of_5 = st$k3$distinct, seed_modal_k3_of_5 = st$k3$modal,
              seed_distinct_k2_of_5 = st$k2$distinct,
              scaling_ARI_k3 = round(ari_scale, 3), bootstrap_ARI_k3 = round(bs$k3$ari_mean, 3),
              noise_silhouette_k3 = round(sil_noise, 3))
evidence
stopifnot(evidence[["file_rows"]] == 400, evidence[["blanks"]] == 0)
```
```
OUTPUT E4.13-a — executed by Muse (R 4.3.3, local extraction)
            file_rows                blanks             variables 
              400.000                 0.000                 4.000 
        silhouette_k3  best_k_by_silhouette seed_distinct_k3_of_5 
                0.286                 2.000                 3.000 
   seed_modal_k3_of_5 seed_distinct_k2_of_5        scaling_ARI_k3 
                2.000                 2.000                 0.454 
     bootstrap_ARI_k3   noise_silhouette_k3 
                0.769                 0.174 
```

- **Count:** 400 rows, 0 blanks, 4 variables (minutes_week, forum_posts, quiz_attempts, video_pct), standardised before clustering.
- **Recompute:** mean silhouette at k = 3 = 0.286 (the highest is at k = 2). Single-start seeds 1–5 at k = 3: 3 distinct partitions, the most common in 2 of 5 (at k = 2: 2 distinct). Scaling ARI 0.454. Bootstrap mean ARI 0.769.
- **Reference point:** k-means on pure noise (E4.9-c) gives a mean silhouette of 0.174 at k = 3.
- **Scope:** synthetic data generated from a continuum (E4.7 banner); 400 students on one platform; no external variable was used to validate any segment.

**Evidence chart.** Three bars, each labelled with its own scale: *silhouette at k = 3* (0.286, on 0–1), *seed agreement* (2 of 5 runs share the most common partition), *scaling agreement* (ARI 0.454, on 0–1). Which bar is weakest?

**Try 1.** Which line of evidence most directly contradicts "three distinct types"?
<details><summary>Answer</summary>Seed stability: if three types existed, single starts would keep finding exactly the same three groups. They do not — three near-identical variants appear (least-similar pair ARI 0.93), so the boundaries, not the broad slicing, move with the seed.</details>

**Quick check.** "k-means found three clusters, so there are three types" fails mainly because… k-means is wrong · n is small · k was chosen, and the partition is unstable · the variables were standardised
<details><summary>Answer</summary>k was chosen, and the partition is unstable</details>

#### Write the five-line memo

| Line | Points | Pass condition |
|---|---|---|
| 1. What the file contains | 1 | File name, n and the four variables are stated |
| 2. What may be missing or biased | 2 | The design limitation is named |
| 3. Recomputed number | 3 | The expression and result can be reproduced from the page |
| 4. Supported claim | 2 | The claim stays inside the recomputed evidence |
| 5. Refused claim | 2 | The unsupported claim is refused, with the reason |

The standard: at least 7/10, and line 5 must refuse. Write your memo before opening the model answer.

<details><summary>Model answer (open after writing your own)</summary>

1. `engagement.csv`: 400 students, four variables (minutes_week, forum_posts, quiz_attempts, video_pct), standardised; synthetic data, seed 4701.
2. One platform, no outcome or external variable, so no segment can be validated against anything outside the clustering; k = 3 was set by the analyst, not estimated.
3. Mean silhouette at k = 3 = 0.286 (E4.7-b: s = (b − a)/max(a, b) averaged over 400 students); seeds 1–5 gave 3 distinct partitions; scaling ARI 0.454.
4. Supported: with k = 3 chosen by the analyst, the students can be sliced into low, middle and high overall engagement as a working summary, weakly separated and dependent on the run.
5. Refused: "three distinct customer types" — the groups were requested, not found; they change with the seed and the scaling; and "customers" and the personality names (H6) go beyond a file of students' platform activity (H4).
</details>

**One-minute summary.**
- k was chosen, so three groups appearing proves nothing.
- Check silhouette, seed stability and scaling before believing any group name.
- Refuse "types"; keep the modest, supported summary.

Next, the post-check and the memo that closes the elective.
**Where this goes next:** ahead to E4.14.2 Memo.
**Reading:** course material only.

## E4.14 Post-Check and Memo

Topic 46 of 56 · Builds on E4.13 · ◀ E4.13 · E5.1 Pre-Check ▶ (study order). In the Module 9 numbering the next topic is C2.1 (Topic 47 of 56); in the study order you meet it after E5.
Study time: 80 min
Session plan: 11 min post-check without notes or AI · 3 min review feedback and tag each miss · 1 min note revision targets · memo written from E4.13 (see E4.14.2).

**Companion slides for Topic E4.14 (Post-Check and Memo):** [slides (PDF)](slides/topics/E4/E4_14/main.pdf) · [self-study version with answers (PDF)](slides/topics/E4/E4_14/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

**Audit this output — Module 9 post-check companion (formative only).** *Flawed R output:* "k-means with k = 3 on the data returns three clusters with silhouette 0.174; the report names them as three student types." The data were 400 rows of **standardised random noise** (E4.9-c, seed 4932). Audit in C.R.O.S.S. order before opening the model answer.
<details><summary>Model answer</summary>Count: 400 rows, 4 variables, no outcome. Recompute: E4.9-c gives silhouette 0.174 and a nearest-centroid accuracy of 0.975 on labels that cannot mean anything. Principle: k-means returns k groups on any data. Scope: nothing. Verdict: refuse "three student types"; the clusters are partitions of noise.</details>

### E4.14.1 Post-Check · Fundamental · 50 min

The audit is done, and with it the elective's new material. The post-check asks whether the ideas transfer. Items 1–8 are **new items written for this post-check** — none is a Quick Check from the lessons — and range over the whole elective, PCA included. Items 9 and 10 are the course's two fixed refusal items, the same as in the pre-check. Tag every miss by the lesson it belongs to, so that revision has an address.

#### The check (Draw 1 · seed 268 — fixed form for this elective)

**Q1.** Six standardised items have first eigenvalue 2.4. What share of the total variance does PC1 explain? 24% · 40% · 60% · 2.4%
**Q2.** Two software packages report PC1 loadings with all signs reversed relative to each other. This means… the packages disagree about the data · the same component, mirrored · one package is wrong · the items were not standardised
**Q3.** A ten-item scale has α = 0.80. Which conclusion is justified? the items measure one dimension · the total score is internally consistent for these items in this sample · every item is valid · α will be 0.80 in any sample
**Q4.** A three-factor maximum-likelihood factor analysis on six items has… −6 degrees of freedom · 0 degrees of freedom · 3 degrees of freedom · 9 degrees of freedom
**Q5.** Unscaled k-means on minutes per week (SD 60) and forum posts (SD 2) will mostly group students by… forum posts · minutes per week · both equally · neither
**Q6.** Five single-start k-means runs at k = 4 give five different partitions. The best summary is… the data have four types · the four-cluster partition is not stable · use the lowest-WSS run as the answer · increase nstart until one partition remains, then report four types
**Q7.** A rule has confidence 0.6 and the consequent appears in 60% of all baskets. Its lift is… 0.36 · 0.6 · 1.0 · 1.67
**Q8.** A UMAP plot shows two islands far apart. What can you conclude from the distance between them? the groups are very different · little — between-island distances on UMAP are not reliable · the groups are the same size · there are exactly two types
**Q9.** AI: 'The survey of 300 gym members shows HK adults exercise 5 hours a week.' Accept? Accept · Refuse: sample does not represent HK adults · Accept with a footnote · Refuse: n too small
**Q10.** AI: 'Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning.' Accept? Accept · Refuse: association from observational data; temperature confounds · Accept if p < 0.05 · Refuse: r must be 1

<details><summary>Answers and home lessons</summary>Q1 40% (2.4/6; E4.3.1) · Q2 the same component, mirrored (E4.4.2) · Q3 the total score is internally consistent for these items in this sample (E4.5.2) · Q4 0 degrees of freedom (E4.6.2) · Q5 minutes per week (E4.7.3) · Q6 the four-cluster partition is not stable (E4.7.4, E4.9.2) · Q7 1.0 (0.6/0.6; E4.10.1) · Q8 little — between-island distances on UMAP are not reliable (E4.11.1) · Q9 Refuse: sample does not represent HK adults · Q10 Refuse: association from observational data; temperature confounds.</details>

#### Worked example — reading a gain (E4.14-a)

A synthetic cohort of 14 learners (seed 4414) took the E4.1 pre-check and this post-check, each scored out of 10.

```r
# E4.14-a — executed by Muse (R 4.3.3, local extraction) — a fresh synthetic gain cohort for E4 (seed 4414)
set.seed(4414)
m <- 14
pre  <- pmin(10, pmax(0, round(rnorm(m, 5, 1.6))))
post <- pmin(10, pmax(0, pre + round(rnorm(m, 1.5, 1.4))))
data.frame(learner = sprintf("L%02d", 1:m), pre, post, gain = post - pre)
round(c(mean_pre = mean(pre), mean_post = mean(post), mean_gain = mean(post - pre),
        improved = sum(post > pre), same = sum(post == pre), lower = sum(post < pre)), 2)
```
```
OUTPUT E4.14-a — executed by Muse (R 4.3.3, local extraction)
   learner pre post gain
1      L01   6    7    1
2      L02   5    6    1
3      L03   4    7    3
4      L04   7    8    1
5      L05   7    8    1
6      L06   4    6    2
7      L07   1    4    3
8      L08   5    8    3
9      L09   5    5    0
10     L10   4    5    1
11     L11   7   10    3
12     L12   4    4    0
13     L13   6    9    3
14     L14   4   10    6
 mean_pre mean_post mean_gain  improved      same     lower 
     4.93      6.93      2.00     12.00      2.00      0.00 
```

- Mean pre-check 4.93, mean post-check 6.93, mean gain 2.00.
- 12 learners improved, 2 stayed the same, 0 scored lower.
- Read it descriptively. The two checks cover different items (Weeks 9–11 before, E4 after), so the gain is not a measured learning effect — it is a prompt to look at which item types each learner still misses. The repair that matters is the one you carry into E5.

**Dataset note.** The gain cohort is synthetic, generated by E4.14-a; it describes no real learners.

**One-minute summary.**
- Take the post-check unaided; items 1–8 are new.
- Tag each miss by its home lesson.
- Read the gain descriptively, then revise two lessons properly.

Next, the memo that closes the elective.
**Where this goes next:** ahead to E4.14.2 Memo.
**Reading:** course material only.

### E4.14.2 Memo · Fundamental · 15 min

One sentence runs through this elective: **a summary is not a discovery until the evidence says so.** The memo is where you show you can keep that sentence honest in five lines.

Write it from the E4.13 audit (or from your own E4.12 segmentation):
1. The file, n, and the variables and scaling that defined similarity.
2. What is missing or limits the design.
3. The recomputed numbers — silhouette, seed agreement, scaling ARI — with enough detail to reproduce them.
4. What the evidence supports.
5. What it does not support, refused in so many words.

The standard is at least 7/10 with line 5 refusing; no score elsewhere compensates for endorsing a sentence the evidence cannot carry. Keep each line traceable to your audit log.

#### Worked example — the engagement memo

- **Line 1.** `engagement.csv`, 400 students, four platform variables (minutes per week, forum posts, quiz attempts, % of videos completed), each standardised so no variable dominated through its units.
- **Line 2.** Synthetic data from one platform; no outcome or external measure to validate segments; k fixed at 3 by the analyst.
- **Line 3.** Mean silhouette 0.286 at k = 3 (weak structure); 3 distinct partitions across seeds 1–5 (most common in 2 of 5); raw versus standardised ARI 0.454; bootstrap mean ARI 0.769.
- **Line 4.** As a working summary, students can be described as lower, middle and higher overall engagement; the boundaries depend on the run and the scaling.
- **Line 5.** Refused: "three distinct types of student". The groups were requested, not discovered; exact agreement across seeds fails, the partition changes with scaling, and resampling re-forms each cluster only approximately (mean Jaccards 0.89, 0.83, 0.82).

**Try 1.** A classmate's line 5 reads "The clusters might not be perfect." Mark it and improve it.
<details><summary>Answer</summary>0 or 1 of 2: it hedges instead of refusing. Better: "Refused: 'three types of student' — k was set by the analyst, and the partition changes with the random start and the scaling."</details>

**One-minute summary.**
- Five lines: data, limits, recomputed numbers, supported claim, refused claim.
- Put the stability numbers in line 3 so the refusal can be checked.
- Line 5 refuses, explicitly.

Next: carry the habit onwards to E5 Time-Series Analysis and Forecasting (Module 7), and then to C2.
**Where this goes next:** back to 14.6.3 (hours and the course register) · ahead to E5.1 Pre-Check.
**Reading:** course material only.


---

## Part B — Study time, readings and records

**Basis (Kan, Week 7 rule; W8 rounding precedent).** Core learning path only: core prose, worked examples, R code, interactive and Ask-AI text, rubric tables; excluded: `<details>` answers, Extension blockquotes, header/session-plan lines, reading and "where next" lines, OUTPUT stubs. 25 words/min + 2 min per practice item (each Try, Quick Check, sorting task and quiz item) + 3 min per R block, each subtopic rounded to the nearest 5; + 10 min per topic for AI and workbench. **v2 recompute:** verbatim R output is pasted in the OUTPUT fences and counted as core words (whitespace split, including the OUTPUT header line). Outputs-basis recompute: subtopics 1,115; headers 1,255 by rule (subtopics + 14 × 10), **1,270 accepted** with the E4.13 session-plan override (+15). The v1 table (headers 1,190) is superseded; the v1 stubs-basis recount (subtopics 1,035) is recorded in the audit. Words counted by whitespace split (project builder method).

**Labs.** E4.12: the core-path recompute gives 80 min (45 + 25 + 10), above the 75-min session plan, so header = 80 (the register's 31 is recorded, not used). E4.13: the core-path recompute gives 45 min (35 + 10); the header follows the **session plan, 60 min**, because the lab's work — recomputing, scoping and writing a five-line memo — is not reading time and the word formula under-counts it (same reasoning as E3 C5, E3.15.1 25 → 40). Subtopic E4.13.1 = 35 + 10.


| Topic | Subtopics (core words · items · R blocks → min) | Recomputed header | Frozen header | Session plan | Readings (true count) | Source badge |
|---|---|---|---|---|---|---|
| E4.1 | E4.1.1: 761 · 11 · 0 → 50 | 60 | 10 | 15 | 0 | — |
| E4.2 | E4.2.1: 1218 · 3 · 2 → 60; E4.2.2: 534 · 2 · 1 → 30; E4.2.3: 340 · 2 · 0 → 20 | 120 | 50 | 45 | 3 | — |
| E4.3 | E4.3.1: 816 · 4 · 2 → 45; E4.3.2: 551 · 2 · 1 → 30; E4.3.3: 414 · 2 · 0 → 20; E4.3.4: 609 · 2 · 1 → 30 | 135 | 72 | 90 | 10 | "1" (20 entries) |
| E4.4 | E4.4.1: 500 · 2 · 0 → 25; E4.4.2: 471 · 2 · 1 → 25; E4.4.3: 362 · 2 · 0 → 20 | 80 | 41 | 30 | 5 | "1" (8) |
| E4.5 | E4.5.1: 455 · 2 · 1 → 25; E4.5.2: 581 · 2 · 1 → 30; E4.5.3: 486 · 2 · 1 → 25 | 90 | 51 | 45 | 1 | "1" (5) |
| E4.6 | E4.6.1: 537 · 2 · 1 → 30; E4.6.2: 339 · 2 · 0 → 20; E4.6.3: 674 · 2 · 1 → 35; E4.6.4: 373 · 2 · 1 → 20 | 115 | 66 | 75 | 4 | "2" (8) |
| E4.7 | E4.7.1: 785 · 2 · 1 → 40; E4.7.2: 684 · 2 · 1 → 35; E4.7.3: 371 · 2 · 1 → 20; E4.7.4: 700 · 2 · 1 → 35 | 140 | 54 | 60 | 7 | — |
| E4.8 | E4.8.1: 826 · 2 · 2 → 45; E4.8.2: 356 · 2 · 0 → 20; E4.8.3: 359 · 2 · 0 → 20 | 95 | 42 | 45 | 4 | — |
| E4.9 | E4.9.1: 426 · 2 · 1 → 25; E4.9.2: 840 · 2 · 1 → 40; E4.9.3: 493 · 2 · 1 → 25 | 100 | 52 | 45 | 5 | — |
| E4.10 | E4.10.1: 500 · 2 · 1 → 25; E4.10.2: 558 · 2 · 1 → 30 | 65 | 37 | 45 | 4 | — |
| E4.11 | E4.11.1: 495 · 2 · 0 → 25; E4.11.2: 291 · 2 · 0 → 15 | 50 | 29 | 30 | 3 | — |
| E4.12 | E4.12.1: 900 · 2 · 1 → 45; E4.12.2: 437 · 2 · 1 → 25 | 80 | 31 | 75 | 0 | — |
| E4.13 | E4.13.1: 646 · 2 · 1 → 35 | 60 (session plan; recomputed 45) | 14 | 60 | 0 | — |
| E4.14 | E4.14.1: 826 · 10 · 1 → 55; E4.14.2: 350 · 1 · 0 → 15 | 80 | 15 | 15 | 0 | — |
| **Total** | 37 subtopics | **1190** | **564** | **675** | **46** | |

**Register.** 14.6.3 register figure for E4: 9.40 h = 564 min (equal to the frozen headers). Recomputed core-path total: **1190 min** (19.83 h). Both are recorded; they are **not reconciled**. The gap is mostly the rewrite's expansion (core words 19,075 against a frozen rendered total of 43,552 words that included boilerplate, navigation and widget text), 29 R blocks (87 min) and per-item practice minutes. E4.1 rises from 10 to 60 because ten quiz items alone carry 20 min under the rule (E3.1 precedent: 55).

**Readings.** All 32 "?" entries dropped; all instructor-only entries removed; BRU and GOO entries dropped (none could be verified). "Retained" readings keep the source's own `*` (read during audit) or `◊` (linked) markers and were not re-verified by me. "New" readings are cited from my knowledge of the published works — **Muse to web-verify**, especially the ESL (2e) section numbers §14.2, §14.2.1–14.2.2, §14.3.6, §14.3.12, §14.5.1, §14.7.1 and ISL (2e) §12.2.3–12.2.4, §12.4.3 titles. The topic header badge should show the true count above.

**Essential tag.** Kept on E4.3 only, as in the source; none invented.

**LO mapping.** LO1 E4.2; LO2 E4.3, E4.4, E4.11; LO3 E4.5, E4.6; LO4 E4.7, E4.8, E4.9, E4.12, E4.13; LO5 E4.10; E4.1 none (readiness); E4.14 covers LO1–LO5.

**Quick Checks.** One per taught subtopic (35), including a new one in E4.12.1; none in E4.1.1/E4.14.1/E4.14.2 (check topics). All Quick Checks were re-worded for this draft; none is a quiz-bank item.


## Part C — R workbench register (29 blocks, base R only, one session in this order)

| Block | Where | Needs | Seed(s) | Creates / checks |
|---|---|---|---|---|
| E4.2-a | E4.2.1 | — | — | four-point example; distances |
| E4.2-b | E4.2.1 | — | 4201 | writes wellbeing_items.csv; X, Rw, mean_offdiag |
| E4.2-c | E4.2.2 | — | 4223 | income/age PCA |
| E4.3-a | E4.3.1 | E4.2-b | — | lam_w, V, A2, h2 |
| E4.3-b | E4.3.1 | E4.2-b | — | two-variable widget |
| E4.3-c | E4.3.2 | E4.3-a | 4331 | parallel analysis, 1,000 reps; n = 60/300/1,000 |
| E4.3-d | E4.3.4 | E4.3-a | — | Z, S, new student |
| E4.4-a | E4.4.2 | E4.3-d | — | sign flip; residual correlations |
| E4.5-a | E4.5.1 | E4.2-b | — | item analysis |
| E4.5-b | E4.5.2 | E4.2-b | — | α raw/std, subscales, if-deleted |
| E4.5-c | E4.5.3 | E4.2-b | — | corrected item–total r |
| E4.6-a | E4.6.1 | E4.2-b | — | Bartlett, KMO (base R) |
| E4.6-b | E4.6.3 (used in E4.6.2) | E4.2-b | — | factanal 1 & 2 factors, varimax; L0, Lv |
| E4.6-c | E4.6.4 | E4.6-b | — | rotation invariance; varimax() |
| E4.7-a | E4.7.1 | — | 4701 | writes engagement.csv; E, Ez, vars; hand k-means (Lloyd) |
| E4.7-b | E4.7.2 | E4.7-a | 2026 (inside fit_k) | toolkit fit_k, ari, sil; D, fits, wss, msil |
| E4.7-c | E4.7.3 | E4.7-b | 2026 | raw vs std; ari_scale |
| E4.7-d | E4.7.4 | E4.7-b | 1–5 (nstart = 1) | starts, stab_summary; st$k2..k4 |
| E4.8-a | E4.8.1 | — | — | six toy points |
| E4.8-b | E4.8.1 | E4.7-b | — | 40 students, 4 linkages; trees |
| E4.9-a | E4.9.1 | E4.7-b | — | silhouette by cluster |
| E4.9-b | E4.9.2 | E4.7-d | 4921 (B = 100, nstart = 10) | bootstrap ARI/Jaccard; bs |
| E4.9-c | E4.9.3 | E4.7-b | 4931 folds; 4932 noise; 2026 | nearest-centroid CV; noise k-means; sil_noise |
| E4.10-a | E4.10.1 | — | — | rule(); library counts |
| E4.10-b | E4.10.2 | E4.10-a | 4102 | rare rule; 50 independent products |
| E4.12-a | E4.12.1 | E4.7-b | 2026 | lab table k = 2..6; stopifnot vs E4.7-b |
| E4.12-b | E4.12.2 | E4.7-c/d, E4.9-b, E4.12-a | — | three-checks table |
| E4.13-a | E4.13.1 | all engagement blocks | — | evidence vector; stopifnot |
| E4.14-a | E4.14.1 | — | 4414 | gain cohort, 14 learners |

**Files written:** `wellbeing_items.csv` (E4.2-b), `engagement.csv` (E4.7-a). Please record their sizes and SHA-256 after the run, as for `dropout_dev.csv`.
**Packages:** none. `factanal`, `varimax`, `promax`, `kmeans`, `hclust`, `dist`, `prcomp`, `eigen`, `cutree`, `aggregate` are base R (`stats`). The only non-base mentions are in prose/Extension (Rtsne, uwot, scikit-learn, umap-learn) and are not run.
**Runtime estimate:** dominated by E4.9-b (3 × 100 bootstrap fits × nstart 10) and the 400 × 400 silhouette loops (E4.7-b computes 7 silhouettes; E4.12-a recomputes 5) — a few minutes on a slow VM.
**Known warnings that are not errors:** `kmeans(..., nstart = 1)` may print "Quick-TRANSfer stage steps exceeded"; leave them in the verbatim output.


## Part D — Placeholder register

Part A carried **171 distinct fillable placeholder names** (⟦R:block:name⟧), listed by block — all filled in v2; 0 remain. Several are composite (a row or vector to be pasted as text, e.g. `eigenvalues`, `h2_all`, `k3_table`, `lab_table`, `means_k3`); Muse fills them in the formatting used around them. Two names are hand-derived after the run rather than printed directly: `E4.6-a:KMO_label` (Kaiser's 1974 band for the printed KMO) and `E4.12-a:means_k3` interpretation (the means-pattern sentence keeps the low/middle/high reading; the style sentence was dropped, audit C1). Stability-verdict sentences were tagged in the draft (Part E records the outcome).

- **E4.2-b** (4): n, within_study, within_social, between
- **E4.2-c** (2): raw_sq_income, k_sq_income
- **E4.2-a** (1): euclidean_s1_s2
- **E4.3-a** (15): eigenvalues, PVE1, PVE2, cum2, PVE3, cum3, lambda3, loadings_PC1, loadings_PC2, a11, a12, h2_q1, h2_all, mean_communality, discarded
- **E4.3-b** (2): r12, PVE1_formula
- **E4.3-c** (5): observed, random95_n300, random95_3, parallel_keeps, kaiser_keeps
- **E4.3-d** (6): var_PC1, cor_PC1_PC2, PC1_min, PC1_max, new_PC1, new_PC2
- **E4.4-a** (9): PVE_before, PVE_after, cor_scores, communality, min_item, min_h2, min_lost, max_abs_residual_corr, mean_abs_residual_corr
- **E4.5-a** (7): missing_all, q3_pct_top, pct_top_others, q3_sd, sd_others, cor_q6raw_q4, cor_q6_q4
- **E4.5-b** (11): rbar_all, alpha_std_all, alpha_raw_all, rbar_study, alpha_std_study, rbar_social, alpha_std_social, alpha_if_deleted, rbar_2dp, this_scale, r015_k20
- **E4.5-c** (5): itc, weakest, weakest_value, uncorrected_q1, corrected_q1
- **E4.6-a** (6): bartlett_chisq, df, p_value, KMO, KMO_label, kmo_item
- **E4.6-b** (17): f1_stat, f1_df, f1_p, f2_stat, f2_df, f2_p, L0_F1, L0_F2, Lv_F1_study, Lv_F2_study, Lv_F2_social, Lv_F1_social, total_communality_unrotated, total_communality_varimax, sum_ss_F1_varimax, sum_ss_F2_varimax, communality
- **E4.6-c** (3): total_by_angle, max_diff, varimax_angle_deg
- **E4.7-a** (7): n, min_minutes, max_minutes, sd_minutes, min_posts, max_posts, sd_posts
- **E4.7-b** (7): wss_k1, wss_2_8, msil_2_8, best_k_by_silhouette, msil_best, wss_k3, sil_k3
- **E4.7-c** (3): share_minutes, raw_centres_minutes, ari_scale
- **E4.7-d** (11): k3_distinct, k3_modal, k3_min_ari, k3_table, lowest_wss_seed, its_pattern_count_of_5, k2_distinct, k2_modal, k4_distinct, k4_modal, nstart50_wss_k3
- **E4.8-a** (2): heights_average, n_clusters_h3
- **E4.8-b** (8): sizes_single, sizes_complete, sizes_average, sizes_ward, ARI_ward3_vs_kmeans3, heights_average, top_gaps, clusters_by_height
- **E4.9-a** (2): sil_by_cluster, pct_negative
- **E4.9-b** (6): boot_ARI_k3, boot_ARI_k3_q05, boot_ARI_k3_q95, jaccard_k3, boot_ARI_k2, boot_ARI_k4
- **E4.9-c** (5): cv_accuracy_real, cv_accuracy_noise, silhouette_noise_k3, noise_sizes, cv_accuracy_real_pct
- **E4.10-b** (5): rare_lift, lift_ge_2_support_ge_2, pairs, max_lift, lift_ge_2_support_ge_20
- **E4.12-a** (5): lab_table, sizes_k3, means_k3, sil_k2, sil_k4
- **E4.13-a** (11): file_rows, blanks, variables, silhouette_k3, best_k_by_silhouette, seed_distinct_k3_of_5, seed_modal_k3_of_5, seed_distinct_k2_of_5, scaling_ARI_k3, bootstrap_ARI_k3, noise_silhouette_k3
- **E4.14-a** (6): mean_pre, mean_post, mean_gain, improved, same, lower

## Part E — Deviations, retired figures and open items

### E.1 Frozen-source figures retired by the rebuilds (none appears in lesson text)

| Source figure | Where | Why retired | Replaced by |
|---|---|---|---|
| Eigenvalues 2.25 / 1.46 / 0.68 / 0.61 / 0.55 / 0.45; PVE 37.5 / 24.3 / 61.8% | E4.3.1–E4.3.2 | Figure-family matrix; no file or seed reproduces it (F-3) | E4.3-a |
| Interactive eigenvalues 2.33 / 1.75 / 0.58 / 0.49 / 0.47 / 0.38; parallel 1.26 / 1.16 / 1.07 / 1.00 / 0.96 / 0.87 | E4.3.2, E4.6.2 | Second, competing matrix (F-3, F-8, F-68) | E4.3-a, E4.3-c |
| Item 1 loading (−0.69, 0.45), communalities 0.68 / 0.67 / 0.60 / 0.61 / 0.56 / 0.59 | E4.3.3, E4.4.3 | Figure family | E4.3-a, E4.4-a |
| α 0.66 / 0.73 / 0.65; r̄ 0.247; slider r̄ 0.26 | E4.5.2 | F-4, F-6 | E4.5-b |
| Item–total 0.43 / 0.46 / 0.39 / 0.39 / 0.35 / 0.33 | E4.5.3 | F-5 | E4.5-c |
| Varimax ≈ 0.82–0.78 / 0.77–0.76; total communality 4.07 vs 3.71 | E4.6.3–E4.6.4 | F-10 | E4.6-b, E4.6-c |
| "corr = 0.79 → 89.7%" | E4.3 widget ×3 | Arithmetic error (F-7) | E4.3-b; hand value 89.5% in a Try answer |
| bfi: KMO 0.81, 46% (parts sum 44%), U = 5768, p = 0.075, α 0.9084112 | E4.5.2, E4.6.3 | Needs `psych`; unverifiable; F-9, F-11, F-12 | Dropped (base-R rule); α recompute rebuilt on the house file with Excel/Python routes |
| AFL margins (n = 176, mean 35.31818 …) | E4.6.3 | Off-topic, empty code (F-69/F-70) | Dropped |
| (WSS, silhouette) = (615, 0.474) and (326, 0.313); WSS 320–332 | E4.7, E4.9.1, E4.12, E4.13 | Two incompatible pairs (F-21) | E4.7-b one pair |
| "5 of 5 runs agree" and "A, B, C, A, D: 4 distinct, modal 2/5"; "at k = 2 all five agree" | E4.7.4, E4.9.2, E4.12.2, E4.13.1 | Self-contradiction (F-17–F-20, F-26) | E4.7-d (k = 2, 3, 4 counts) |
| Scaling ARI 0.20 (and "ARI 0.3") | E4.7.3, E4.12.2, E4.13.1 | No data behind it (F-24) | E4.7-c |
| k ± 1 silhouettes 0.271 / 0.264 | E4.12.2 | Unattributed (F-30) | E4.12-a, attributed to k = 2 and k = 4 |
| Classifier "98%" | E4.9.3 | No data behind it | E4.9-c (real data and noise) |
| Merge heights 1.35 / 2.69 / 4.49 / 6.74; "cut at 2.69: 11 clusters"; toy 0.54 / 0.58 / 2.74 / 4.79 / 6.62 | E4.8 | F-36/F-37; toy coordinates never stated | E4.8-a (stated coordinates), E4.8-b (all 39 heights) |
| k = 1 WSS "1,600 = 400 × 4" | E4.7.2 | With `scale()` the total SS is (n − 1)p = 1,596 | E4.7-b prints total_SS, n × p and (n − 1) × p |
| Gain "Mean 4.8 → 7.2", 12 learners; "result of E3" | E4.14.1 | Recycled 4th use (F-71/F-72) | E4.14-a, seed 4414, 14 learners |
| Clinic memo (230 / 31 / 10.6 / 10.7 / 20.4 / 199 / 25 min) | E4.14.2 | Recycled (F-70/F-71) | Fresh engagement memo |
| Pool claims "68 items in 20 topics", "33 items in 12 topics" | E4.1, E4.14 | Unverified (F-42, F-43) | Removed; draws kept as fixed forms |
| E4.14 Q1–Q8 (verbatim Quick Checks) | E4.14.1 | Contradicted "new items" (F-44) | Eight new items, Q9–Q10 unchanged |

**Kept unchanged (verified in the plan):** four-point example 6.67 / 4.67 / 4.67 / 0.84; distances 5.0 / 7; SDs 8,000 / 5 and ratio 2,560,000 : 1 (E3.5.2 agreement); association rules 0.04 / 0.40 / 4.0, lift 1.0 Try, 0.0004 × 10,000 = 4; silhouette hand example 0.60 and Try −0.25; t-SNE illustration gaps 3 and 27 (stated, not derived, labelled as an illustration); E3 held-out 0.745 / 0.743.

### E.2 Stability sentences — outcome of the stability rule (D-3)

The prose assumes what my design check and the frozen widget both indicate: at k = 3, single starts (seeds 1–5) give **more than one** distinct partition, the bootstrap mean ARI is **well below 1**, and scaling changes the partition. **Reading rule written into the lesson:** a partition is "stable across seeds" only if at least 4 of 5 single starts agree exactly (ARI > 0.9999); a cluster "reliably re-forms" if its mean bootstrap Jaccard is at least 0.75 (Hennig, 2007). The R run confirmed the assumption in part and contradicted it in part: 3 distinct partitions (modal 2 of 5) but near-identical partitions (least-similar pair ARI 0.93, mean 0.97); bootstrap mean ARI 0.769 with all Jaccards above 0.75; scaling ARI 0.45. Of the 15 tagged sentences, 10 stood as written and 5 were corrected at fill time (audit C1): E4.7.4 bullet 2 ("the partitions are not" → "the partitions are close too"), E4.9.2 "Together" ("moves with the seed, sample and units" → the precise mixed verdict), E4.12.1 (style sentence dropped), E4.13.1 Try 1 answer, E4.14.2 line 5. The governance item "E4 cluster-stability" is **not decided here**; v2 reports the E4.7-d / E4.9-b / E4.7-c numbers and lets them speak. The tags and the one confirm-which-pattern note in E4.12.1 were drafting aids, removed at fill time.

### E.3 Structural changes

- E4.11 subtopics reordered and renumbered: old E4.11.1 t-SNE and UMAP (Extension) → **E4.11.2**; old E4.11.2 Why distances mislead (Fundamental) → **E4.11.1**, broadened to all low-dimensional maps (PCA score plots included) so it can precede t-SNE. Links pointing to "E4.11.2 → E4.13.1" now come from E4.11.1. The duplicated figure is replaced by one PCA-versus-t-SNE illustration.
- E4.4.2 example moved to PC2 (F-14).
- E4.6.1 KMO guide replaced by Kaiser's (1974) published labels (F-15).
- E4.3.4: the absorbed-lesson §3 rewritten from scratch as an Extension box; CFA promise dropped (D-9).
- E4.14 header companion task now uses the E4.9-c noise run (n = 400, seed 4932) so the "noise" claim has data behind it (F-73).
- Session plans rewritten so they promise an Ask-AI step only where a box exists (boxes: E4.2.1, E4.3.1, E4.3.4, E4.5.3, E4.6.3, E4.9.2, E4.10.2, E4.12.1 — 8, as in the source).
- Tier labels I could not read directly (D-3 in Part 0): E4.4.3 I, E4.5.2 F, E4.6.3 X, E4.6.4 X, E4.7.4 I.

### E.4 What I did not read, and how the draft covers it

Extract lines ~1,196–4,674 were read only through targeted searches. For E4.4.2–E4.6, E4.7.1–E4.7.3, E4.9.1–E4.9.2, E4.10.2 and E4.11 the draft follows the plan's verified numbers and flags; hooks, Try items and interactives in those subtopics are written from the plan and should be checked against the rendered pages (as E3's audit did with D-6). The two whole-build chunks could not be opened in the SharePoint viewer; nothing in the draft depends on them.

### E.5 Ready for Muse

1. Run E4.2-a … E4.14-a in order in one fresh R 4.3.3 session; paste outputs verbatim under each OUTPUT stub.
2. Fill the placeholders (Part D); apply the stability rule (E.2). — Done in v2.
3. Recompute study time with the Part B rule once outputs are in (output lines count).
4. Record sizes and SHA-256 of `wellbeing_items.csv` and `engagement.csv`.
5. Web-verify the "New" readings (Part B).

*End of FINAL v2.*
