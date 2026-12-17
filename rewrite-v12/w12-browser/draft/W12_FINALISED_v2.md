# FlippedStat v12.x — Week 12 FINAL v2: Prediction, Validation and Fairness

**Prepared for:** Muse (Architect, task organiser and auditor). **Drafted by:** Copilot (Brain and content writer). **Date:** 16 December 2026 (HKT).
**Status:** FINAL v2. Not for publication. The live site (v11.33) stays frozen and untouched. Kan is Director; publishing and release decisions are his alone.
**Governing documents:**
- `W12_CHAPTER_PLAN.txt` (Muse, 2026-12-16; 33,430 bytes, SHA-256 967ed867…f97b).
- `W12_FROZEN_SOURCE_EXTRACT.txt` (176,406 bytes, SHA-256 b154e33e…2de4).
- The whole frozen build, rejoined from two chunks (23,883,588 bytes, SHA-256 cc9072a1…0e18).
- `W11_FINALISED_v2.md` (139,227 bytes, SHA-256 8577833e…b2f8) and `W11_FINALISED_R_OUTPUTS.txt` (36,467 bytes, SHA-256 664ded0f…69ca), the authority for the polynomial and sleep-diary figures.

The source is raw material only. No source sentence is carried over.
**Study order = numbering order:** 11.8 → 12.1 → 12.2 → 12.3 → 12.4 → 12.5 → 12.6 → 12.7 → 12.8 → 13.1. The frozen footers' jumps (12.4 → 12.8; 12.5 ◀ 9.3) are a module-split artefact and are not followed.

---

## Part 0 — Pre-drafting checks

### 0.A The plan, confirmed back in my own words

- **Arc.** A model is only as good as its next prediction, judged on data it has not seen, against a baseline, and group by group.
  - 12.1 changes the question from explaining to predicting, fixes the loss from the decision's costs, and separates a predictor from a cause.
  - 12.2 builds an honest error estimate: holdout, cross-validation, grouped and time-aware splits, then leakage in the columns.
  - 12.3 supplies the yardsticks: baselines, the confusion matrix, precision and recall, RMSE in outcome units.
  - 12.4 audits "98% accurate, so it works".
  - 12.5 shows that fairness needs a named definition, and that the definitions conflict when base rates differ.
  - 12.6 traces the gaps to the data: sampling, labels, proxies and feedback loops.
  - 12.7 audits "equally accurate, therefore fair".
  - 12.8 closes Block D with the post-check, parallel to the Week 9 pre-check.
- **Thread.** *"One number, three questions: compared with what, measured how, and fair for whom?"*
- **Recurring examples (no single shared dataset).**
  - **Dropout lab (12.2.4, 12.3, 12.4):** 5,000 students, 100 dropouts, base rate 2%. Leaky model (with `withdrawal_form_date`): TP 97, FP 3, FN 3, TN 4,897, accuracy 99.9%, recall 0.97. Honest model: TP 25, FP 25, FN 75, TN 4,875, accuracy 98.0%, recall 0.25, precision 0.50, F1 0.33. Majority baseline: accuracy 98.0%, recall 0.
  - **Fairness design table (12.5, 12.7), per 1,000 per group:** A (base rate 20%) TP 170, FP 80, FN 30, TN 720, so sensitivity 0.85, FPR 0.10, PPV 0.68, selection 25.0%, accuracy 0.890. B (5.3%) TP 45, FP 95, FN 8, TN 852, so sensitivity 0.85, FPR 0.10, PPV 0.32, selection 14.0%, accuracy 0.897. Accuracy gap 0.007; PPV gap 0.36; selection ratio 0.56, failing the four-fifths screen.
  - **Week 10 lab file `revision_quiz.csv` (n = 120)** returns for holdout and 5-fold CV (12.2), never merged with anything.
- **Handovers.**
  - The 11.5 polynomial simulation is reused in 12.1.2 with the Week 11 finalised numbers, not re-taught (but see flag F-1).
  - 11.3 (confounding) feeds 12.1.3 and 12.6.3, and 11.4 (collinearity) feeds 12.6.3, with VIF (separability) kept distinct from the proxy check (recoverability).
  - 11.6's audit pattern and five-line memo (10 points, 1/2/3/2/2, line 5 compulsory) carry into 12.4 and 12.7. The refused claims are "98% accurate, so it works" and "equally accurate, therefore fair" (H4).
  - 11.8 hands on to 12.8, which is parallel to 9.6.
  - The district file returns in 12.6.2 (ecological fallacy, r = −0.38) and 12.6.3 (district as a proxy), with districts never read as households or causes.
  - No quiz bank for Weeks 10–12, and no items invented.
- **Replacements.**
  - **12.8's parenthood output → replaced** by the accepted sleep diary (seed 1012; W11 E-2), using the R-verified simple fit tired = 112.83 − 8.71 × sleep (W11 block 11.4-a). The parenthood figures listed in the plan do not appear in the lesson text (Part A).
  - **Non-Hong Kong studies → kept, with full citations.** COMPAS/ProPublica, Bertrand & Mullainathan's résumé experiment, Obermeyer et al.'s health algorithm, Buolamwini & Gebru, and Ensign et al. are the original studies, which teach best as themselves. The résumé study keeps a Hong Kong translation of the mechanism with no invented local numbers.
  - **Hong Kong spine kept:** dropout lab, district file, MTR-exit sampling, and HK$ property and transport illustrations.

### 0.B Source inconsistencies (plan Flags 3, 4, 5, 11): one run each, recorded seed

| Flag | Source problem | Draft resolution |
|---|---|---|
| 3 (12.2.2) | The table (Python KFold, mean 7.32) and the chart (mean 7.42) are different runs | **One R run** (block 12.2-b, `set.seed(1)`, `sample(rep(1:5, length.out = 120))`) supplies the table and the chart; all values filled from block 12.2-b (see 12.2.2). The Python KFold numbers (9.64 … 6.40, mean 7.32; baseline 7.64) appear **only** in an optional Python Route Extension box, explicitly as a different split. I re-ran that Python split on the build's own lab rows and it reproduces exactly. |
| 4 (12.2.3) | The worked example gives 89.8% / 48.8%; the interactive shows 95% | **One simulation** (block 12.2-c, seed 1223) supplies both (random rows 0.755, whole students 0.570). No source percentage is carried over. |
| 5 (12.6.4) | The worked example starts at 60% / 55%; the interactive at 50% / 45% | **One simulation** (block 12.6-c, seed 1264) starting at 60% / 55%; the round-10 values are 68.7% vs 46.3% (gap 22.3 points). Muse's R fixed run gives those values, so the design does what the lesson says. Muse's R governs. |
| 11 (12.3.3) | The task asks for recall ≥ 0.7, but the chart shows 0.66 at threshold 0.3 | **One simulation** (block 12.3-b, seed 1233). The task is reworded to "the highest threshold at which recall is at least 0.70", answered from the same run (highest threshold 0.05, recall 0.932, precision 0.098). |

### 0.C Hand and Python checks

| Item | Check | Result |
|---|---|---|
| Five scores | errors −3, +4, −5, +6, −2; MAE 4.0; RMSE √18 = 4.243; mean 67.2; baseline RMSE 8.658 | MATCH |
| Dropout | leaky accuracy 4,994/5,000 = 0.9988 → 99.9%, recall 0.97; honest 0.980 / 0.25 / 0.50 / F1 0.333 | MATCH |
| Fairness | A 0.85 / 0.10 / 0.68 / 0.25 / 0.890; B 0.849 / 0.1003 / 0.321 / 0.14 / 0.897; ratio 0.56; SE(sens B) = 0.049 | MATCH |
| Seed-71 interactive | (84 + 767)/1,000 = 0.851; 84/221 = 0.380; 84/96 = 0.875 → 0.88 | MATCH (draw, labelled) |
| Python CV split | KFold(5, shuffle, random_state = 1) on the extracted 120 rows: 9.64, 7.25, 6.68, 6.63, 6.40 (mean 7.32); baseline 9.82, 8.41, 6.99, 6.55, 6.41 (mean 7.64) | MATCH (Extension only) |
| Promotion arithmetic | (1 − 0.2)/0.2 = 4 | MATCH |
| Four-fifths pass | 0.8 × 25% = 20% | MATCH |
| Diary fit | 112.832 − 8.710 × sleep (W11 block 11.4-a, R-verified); 1/8.71 = 0.115 | from W11 R outputs |

### 0.D Flags for Muse

- **F-1 (polynomial numbers; plan vs Week 11 finalised).** The plan lists degree 1 train 3.53 / test 4.01 and degree 12 train 2.73, and says these "must match the Week 11 finalised text exactly". **They do not.** W11 FINALISED v2 (11.5.4, block 11.5-d, seed 1154) states training RMSE 4.48 → 1.92, test smallest at degree 5 (3.24), and 24.66 at degree 12; R gives degree-1 test 4.379. The 3.53 / 4.01 / 2.73 figures are the frozen source's own, different simulation. I followed the instruction's intent (match W11 finalised), so 12.1.2 uses 4.48 / 4.38 / 3.24 / 1.92 / 24.66 and the seed-61 widget draw (0.433 / 0.373). The "test smallest at degree 5" point is the same in both. **Confirmed by Muse (audit §4.1): W11 finalised figures used; the plan's 3.53 / 4.01 / 2.73 are the frozen source's different simulation (plan error).**
- **F-2 (12.8 check).** As in 9.5/9.6/11.8, 12.8 uses the **fixed sourced 10-item check** (the source's Draw 1, seed 208, verbatim). The "79 items in 22 topics" claim is not used, and no items are invented.
- **F-3 (12.7 file).** The source's lab file is not in the extract, so block 12.7-a **generates** `fairness_screen.csv` from the README design (seed 1271). The file figures are therefore filled from block 12.7-a (see 12.7.1). The AI's "0.89 vs 0.90" matches the design figures, not the file (audit C2).
- **F-4 (12.6.3 proxy simulation).** Block 12.6-b anchors synthetic residents on the **official** district medians from `hk_district_profile_2016_2025.csv` (column `median_monthly_hh_income_hkd_2025`, confirmed in W11). It replaces the source's unlabelled "r = 0.99" figure; the new r is 0.330 and is labelled as simulated.
- **F-5 (12.6.1 composition).** Only the source's app-user figures (78% vs 45%) are used, labelled illustrative. The other groups' bar values in the source chart are not quoted.

**Conventions.**
- Every R output line cites Muse's execution (R 4.3.3, 16 Dec 2026) and gives the verified values; the full verbatim record is `W12_R_OUTPUTS.txt`.
- Prose numbers are plan, design or W11-verified values (checked in 0.C) or R-verified values filled in v2.
- Widget draws are labelled with their seeds (61, 71, 11).
- Widgets are `[WIDGET … — Muse fix pass]`.
- Extensions sit between `<!-- EXT START -->` and `<!-- EXT END -->`.

---

# Part A — Lesson text, in study order

<!-- TOPIC 12.1 START -->
## 12.1 Prediction Versus Explanation

*Module 5: Correlation, Regression and Prediction · Topic 19 of 23 · Essential · Concept · 3 Fundamental*
◀ 11.8 Block D Practice Check (Formative) · 12.2 Validation and Leakage ▶
**Study time: about 120 minutes** (12.1.1 50 · 12.1.2 30 · 12.1.3 30 · AI/workbench 10)

**Companion slides for Topic 12.1 (Prediction Versus Explanation):** [slides (PDF)](slides/topics/W12/T12_1/main.pdf) · [self-study version with answers (PDF)](slides/topics/W12/T12_1/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/jOTaUtaynJY)

For two weeks every model has been asked to *explain*: how does the mean of y move with x, what does adjustment change, which verb does the design earn? This week asks a different question of the same tools. **How well can we guess the outcome for someone we have not yet met?** A department wants to know, in week 3, which students are likely to drop out, so that support reaches them in time. Nobody needs the coefficients to mean anything causal. Everybody needs the guesses to be good.

The week's thread is three questions to ask of every performance number: **compared with what, measured how, and fair for whom?** This topic sets up the second, *measured how*, by fixing what "good" means before any model is built.

### 12.1.1 Loss

**The idea.** A prediction task judges a model by its accuracy on **new** units, not by how well it fits the rows it was built from. To judge accuracy you need a **loss function**: a rule that turns each error into a cost. The error is always written the same way:

$$
e_i=y_i-\hat{y}_i\qquad(\text{actual minus predicted}).
$$

Two losses dominate for numerical outcomes.

$$
\text{MAE}=\frac{1}{n}\sum_{i=1}^{n}\lvert e_i\rvert,\qquad
\text{RMSE}=\sqrt{\frac{1}{n}\sum_{i=1}^{n}e_i^{2}} .
$$

- **MAE** (mean absolute error) averages the sizes of the errors, ignoring sign. Every point of error costs the same.
- **RMSE** (root mean squared error) squares the errors, averages them, then takes the square root to return to the outcome's units. Squaring makes big misses count disproportionately: an error of 6 contributes 36, four times the 9 of an error of 3, not merely twice.

So **RMSE is always at least as large as MAE** on the same errors. The two are equal only when every error has the same size, and the gap widens when a few errors are large. Least-squares regression (10.2) minimises the squared loss, which is why RMSE is its natural yardstick.

**Worked example: five predictions.** Five students' actual quiz scores are 62, 70, 55, 81 and 68. A model predicted 65, 66, 60, 75 and 70.
1. *Write the pairs down first.* Every metric that follows is a summary of these five comparisons.
2. *Errors (actual − predicted):* −3, +4, −5, +6, −2.
3. *MAE:* (3 + 4 + 5 + 6 + 2)/5 = 20/5 = **4.0 points**.
4. *RMSE:* the squares are 9, 16, 25, 36 and 4, summing to 90. 90/5 = 18, and √18 = **4.24 points**.
5. *Read the gap.* RMSE exceeds MAE because the +6 miss is squared to 36, two-fifths of the total squared error on its own.
6. *Baseline.* Predicting the mean score (67.2) for everyone gives RMSE **8.66 points**. The model roughly halves the typical miss. 12.3.4 returns to this comparison.

[WIDGET: five gold predictions, draggable; bars for error, |error| and error²; readout MAE 4.00, RMSE 4.24, mean-baseline RMSE 8.66 — Muse fix pass]
*Predict first:* drag one prediction 20 points away. Which number jumps more, MAE or RMSE?

```r
# 12.1-a  MAE, RMSE and the mean baseline for the five predictions
actual <- c(62, 70, 55, 81, 68); predicted <- c(65, 66, 60, 75, 70)
e <- actual - predicted
c(MAE = mean(abs(e)), RMSE = sqrt(mean(e^2)),
  RMSE_mean_baseline = sqrt(mean((actual - mean(actual))^2)), mean_actual = mean(actual))
```
`OUTPUT 12.1-a — executed by Muse (R 4.3.3): MAE 4.0, RMSE 4.2426, mean baseline 8.6579, mean 67.2`

**Choose the loss from the decision, before comparing models.** The loss is a statement about which mistakes hurt.
- Big misses are much worse than small ones: **squared error**.
- Every minute or mark of error matters equally: **absolute error**.
- Over- and under-prediction cost different amounts, as when ordering canteen stock where running out is worse than surplus: an **asymmetric** loss that charges one direction more.
- Fix it **before** any model is compared. Choosing the metric your favourite model happens to win on is the forking-paths problem of 8.9 in a new place.

> **Picture it.** A loss function is the scoring rule of a darts game. One rule counts distance from the centre, another counts distance squared so that wild throws hurt badly, a third counts only bullseye or not. The same throws can crown different winners. *Where the picture breaks:* in darts the rules are printed before the game. In modelling you must print them yourself, from the costs of the decision, and refuse to change them once you have seen who is winning.

**Where you meet it.** Hong Kong Observatory temperature forecasts are naturally judged by RMSE in °C, while rainstorm warnings are judged by hits and false alarms (12.3). In health, missing a high-risk patient usually costs far more than an extra follow-up appointment: an asymmetric loss.

**Sort the losses.** Which loss fits? (a) Big misses must be punished heavily. (b) Every minute of error matters equally. (c) Under-ordering stock is worse than over-ordering. (d) The quantity least-squares regression minimises.
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) squared error; (b) absolute error; (c) asymmetric cost; (d) squared error.

**Ask AI to draft it for you.**
> Draft Python code that computes MAE and RMSE for actual = [62, 70, 55, 81, 68] and predicted = [65, 66, 60, 75, 70], printing each error, then both metrics with units ('points').

Check three things. Are the errors computed as actual − predicted, with a consistent sign? Do the results match 4.0 and 4.24? Are the units stated?

**Try 1.** Errors 0, 0, 0, 0, 10. Find MAE and RMSE.
*Hint:* one large miss.
*Answer:* MAE = 10/5 = 2. RMSE = √(100/5) = √20 ≈ 4.47. One big miss more than doubles RMSE relative to MAE.

**Check yourself.** Which metric punishes large errors more? (a) MAE; (b) accuracy; (c) RMSE; (d) R².
*Answer:* (c).

**In one minute.** Prediction is judged on new data, by a loss chosen from the decision's costs. RMSE squares errors and so punishes big misses; MAE counts every point equally; RMSE ≥ MAE. Fix the loss before any model is compared. Next: why the error on the data you fitted flatters every model.

### 12.1.2 Training and Test Error

A model fits last term's students with RMSE 2. This term, on new students, it misses by 9. Same model, same coefficients. What went wrong?

**The idea.** **Training error** is the error on the data used to fit the model. It is usually optimistic, because the model is graded on rows it has already seen, and has partly memorised, noise included. "Usually" matters: optimism is the expectation, not a guarantee for every sample. **Test error** is the error on new data the model has never seen, and that is what prediction is about.

You met the mechanism in 11.5.4. As a model becomes more flexible, training error keeps falling, because a more flexible curve can always hug the training points closer. Test error falls at first, then rises once the model starts fitting noise as if it were pattern.

| Region | Training error | Test error | Diagnosis |
|---|---|---|---|
| Too simple | High | High | **Underfit**: missing signal |
| Just right | Moderate | Lowest | **Sweet spot** |
| Too flexible | Very low | High | **Overfit**: memorising noise |

**Worked example: the 11.5 polynomial simulation, read as a prediction problem.** This is the same simulation as 11.5.4 (block 11.5-d, seed 1154: 30 training points from a smooth curve, 1,000 fresh test points), with the same numbers.
1. *Degree 1, a straight line:* training RMSE **4.48**, test RMSE **4.38**. Both are high, the signature of underfitting a curved pattern.
2. *Degree 5:* test RMSE reaches its minimum, **3.24**. This is the sweet spot in this simulation.
3. *Degree 12:* training RMSE has fallen to **1.92**, the closest fit of all, while test RMSE has exploded to **24.66**. Closeness to the training points was bought by memorising their noise.
4. *The lesson for prediction.* Low training error, on its own, proves nothing about new data. Every method from here on is judged on data it has not seen.

The live interactive runs the same experiment (*a draw, seed 61, the course default*: at degree 3, training RMSE 0.433 and test RMSE 0.373). Its numbers move with the seed; the shape of the two curves is the lesson.

[WIDGET: polynomial degree slider; training RMSE (falls) and test RMSE (U-shaped); "a draw, seed 61" — Muse fix pass]

*No new R block:* the numbers above are block 11.5-d of Week 11, executed by Muse, and are not re-run here.

> **Picture it.** Training error is your score on practice questions whose answers you have already seen. Test error is your score in the real exam, on questions written to be new to you. *Where the picture breaks:* a student who memorised the practice answers can look brilliant in revision and still fail the exam. A model cannot tell you it memorised; only held-out data reveal it.

**Where you meet it.** In finance, trading rules tuned on past prices often fail on future prices. In football, a model that "predicted" every past season perfectly is usually overfitted.

**Try 1.** Training RMSE 1.5, test RMSE 7.8. Diagnosis?
*Hint:* compare the two.
*Answer:* Overfitting. The model fits its own rows far better than new ones, so it has learned noise. Simplify it, or choose its flexibility by held-out error.

**Check yourself.** Training error is usually: (a) higher than test error; (b) equal to it; (c) lower than test error; (d) unrelated to it.
*Answer:* (c).

**In one minute.** Training error is usually optimistic, because the model is graded on data it has seen. Test error is U-shaped in flexibility: underfit, sweet spot, overfit. Choose complexity on held-out or cross-validated error, never on training error. One more distinction first: a variable that predicts well may still be useless, or harmful, to intervene on.

### 12.1.3 Why a Good Predictor Is Not a Cause

Suppose that, in last year's data, students with few library visits fail far more often. Should the university require every student to visit the library?

**The idea.** A good predictor carries **information** about the outcome. It need not **cause** it. The two questions are different, and a model built for one does not answer the other.
- **Prediction** asks: *who is likely to fail, so that support can be offered early?* Any stable signal will do, including symptoms and proxies.
- **Explanation, or intervention,** asks: *what would change if we acted?* That needs a causal design.

Few library visits may be a **symptom** of low engagement, a part-time job or a long commute. Requiring visits changes the recorded symptom without necessarily changing the engagement, workload or journey behind it. This is 11.3's lesson in prediction form: an adjusted association was not a causal effect, and a predictive association is not one either, however accurate the model. **Never read a prediction model's coefficients or importance scores as the effects of interventions.**

**Worked example: two questions, two designs.**
1. *Prediction use:* flag students with few library visits for an **offer** of support. Visits are a useful feature; no causal claim is needed, and the offer helps whoever is flagged, whatever the cause.
2. *Causal claim:* "requiring visits will reduce failure". That needs evidence that visits themselves change outcomes, for example a randomised trial of a visit requirement.
3. *The diagram:* engagement → library visits, and engagement → failure. Visits predict failure through engagement. An intervention on visits needs an arrow from visits to failure, which the prediction model never tested.
4. *Say which question you are answering,* and keep the verbs inside it: "flags", "is associated with", "predicts", never "reduces" or "causes".

[WIDGET: diagram engagement → visits, engagement → failure; dashed "predicts, but no arrow" between visits and failure — Muse fix pass]

> **Picture it.** A predictor is a smoke detector: excellent at telling you there is a fire and where to look, useless as a fire extinguisher. *Where the picture breaks:* removing the battery does not put out the fire either. Silencing or forcing the signal leaves the underlying process untouched, and may destroy a useful warning.

**Where you meet it.** Grey hair predicts heart disease, through age; dyeing it does nothing. Umbrella sales predict rain; selling more umbrellas does not cause rain. Attendance-tracking apps can raise recorded "attendance" without raising learning.

**Sort the uses.** Prediction use, or a causal claim that needs more evidence? (a) Contact students with few library visits to offer support. (b) Require library visits to reduce failure. (c) Flag insurance claims with unusual patterns for review. (d) Ban late-night app use because it predicts lower GPA.
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) prediction; (b) causal; (c) prediction; (d) causal.

**Try 1.** A model shows that the number of tutoring sessions attended predicts failure positively: more sessions, more failure. Should tutoring be cut?
*Hint:* who goes to tutoring?
*Answer:* No. Struggling students are sent to tutoring, so sessions are a symptom of difficulty. The predictive association says nothing about whether tutoring helps; cutting it on this evidence could harm exactly the students it serves.

**Check yourself.** A strong predictor shows: (a) that the predictor causes the outcome; (b) that changing the predictor will change the outcome; (c) that it carries information about the outcome; (d) nothing about the outcome.
*Answer:* (c).

**In one minute.** A predictor is not thereby a cause, however strong or stable the signal. Prediction asks who is at risk; intervention asks what would change if we acted. Say which question you answer and keep the verbs inside it. Next: the machinery for an honest prediction error.

**Where this goes next.** 12.2.1 (holdout), 12.3.4 (RMSE in outcome units), 12.6.3 (proxy variables), and back to 11.3.3 (what adjustment cannot fix) and 11.5.4 (overfitting).
*Reading:* OIS §8.2.2 (the squared-residual criterion, partial); IMS §25.3 and §26.3 (cross-validated prediction error); ISL §2.1.1 (prediction versus inference). Reference only, not reproduced: THU §11.1; MDSR §10.3.4; instructors only: CASI Ch. 12 and §12.2.
<!-- TOPIC 12.1 END -->

<!-- TOPIC 12.2 START -->
## 12.2 Validation and Leakage

*Module 5: Correlation, Regression and Prediction · Topic 20 of 23 · Essential · Practice · 2 Fundamental, 2 Intermediate*
◀ 12.1 Prediction Versus Explanation · 12.3 Baselines and Metrics ▶
**Study time: about 155 minutes** (12.2.1 35 · 12.2.2 35 · 12.2.3 40 · 12.2.4 35 · AI/workbench 10)

**Companion slides for Topic 12.2 (Validation and Leakage):** [slides (PDF)](slides/topics/W12/T12_2/main.pdf) · [self-study version with answers (PDF)](slides/topics/W12/T12_2/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/wYKoG0tiLf4)

12.1 showed that training error flatters. This topic builds an honest alternative in four steps. Lock some data away (holdout). Rotate the lock so every row takes a turn (cross-validation). Respect structure the shuffle would destroy (grouped and time-aware splits). Then check the columns, because the most convincing cheat of all hides in a variable that should never have been there (leakage).

### 12.2.1 Holdout

**The idea.** **Holdout validation** splits the data at random, with a recorded seed, into a **training set**, used to build and tune the model, and a **test set**, held back to evaluate the final model **once**.
- Typical splits are **80/20** or **70/30**. More training data usually builds a better model; a larger test set measures it more precisely. That is the trade.
- **No peeking, no tuning, no choosing variables on the test set.** Every look lets its information leak into your choices, and the test set quietly becomes training data.
- **Report the test error with the test-set size.** A small test set gives a noisy estimate.
- Holdout only works if test rows are **independent** of training rows. Repeated rows from the same student, patient or shop must stay on one side of the split, and time-ordered data must be split in time order (12.2.3).

**Worked example: an 80/20 split of the Week 10 lab file.** `revision_quiz.csv` holds 120 students (revision hours and quiz scores; 10.2).
1. *Shuffle with a recorded seed* (block 12.2-a, seed 1221), so the split is random yet exactly reproducible by anyone checking your work.
2. *Lock 24 rows away* before building anything. Fit quiz ~ hours on the other 96.
3. *Open the test set once* and compute the test RMSE: 7.61 points, against a training RMSE of 7.27.
4. *Compare with a baseline on the same 24 rows:* predicting the training mean for everyone gives 7.68.
5. *Report:* "Test RMSE 7.61 points on 24 held-out students (training mean baseline 7.68)." The size goes in the sentence.

```r
# 12.2-a  One 80/20 holdout on the Week 10 lab file (seed 1221)
d <- read.csv("revision_quiz.csv"); nrow(d)                         # expect 120
set.seed(1221); test <- sample(nrow(d), 24)
fit <- lm(quiz_score ~ revision_hours, data = d[-test, ])
rmse <- function(y, p) sqrt(mean((y - p)^2))
c(n_train = nrow(d) - 24, n_test = 24,
  train_RMSE = rmse(d$quiz_score[-test], fitted(fit)),
  test_RMSE = rmse(d$quiz_score[test], predict(fit, d[test, ])),
  baseline_test_RMSE = rmse(d$quiz_score[test], mean(d$quiz_score[-test])))
```
`OUTPUT 12.2-a — executed by Muse (R 4.3.3): n_train 96, n_test 24; train RMSE 7.2697, test 7.6098, baseline 7.6772`

[WIDGET: 120 squares, 96 blue (train) and 24 red (locked test) — Muse fix pass]

> **Picture it.** The test set is the sealed examination paper. It measures real ability only if nobody saw it during revision. *Where the picture breaks:* peek once and it becomes another practice paper, still useful for learning, but its score no longer estimates performance on unseen questions, and no amount of careful arithmetic restores that meaning.

**Where you meet it.** Data-science competitions keep a private test set scored only at the end. Coursework with a sealed test set asks you to open it exactly once.

**Ask AI to draft it for you.**
> Draft Python code (scikit-learn train_test_split) that splits a DataFrame into 80% train and 20% test with a fixed random_state, prints the row counts and the outcome's base rate in each part, and saves the test set to a separate file not to be used until the end.

Check three things. Is `random_state` fixed? Are the base rates similar in both parts (for rare outcomes, ask for `stratify`)? Is the test set kept separate?

**Try 1.** You tried 15 models and picked the one with the best test-set score. Is that score an honest estimate?
*Hint:* what did the test set just do?
*Answer:* No. The test set helped choose the model, so it has become part of training, and the winning score is optimistically biased. Choose among models with cross-validation on the training data, then open a fresh test set once.

**Check yourself.** The test set should be used: (a) throughout tuning; (b) to choose variables; (c) once, at the end; (d) never.
*Answer:* (c).

**In one minute.** Lock a test set first, before building or tuning anything. Never tune, choose variables or peek on it. Evaluate the frozen final model once and report the error with the test-set size. When data are too scarce to spare a fifth of them, cross-validation lets every row take a turn.

### 12.2.2 K-Fold Cross-Validation

With only 120 students, locking away 24 for a single noisy estimate is expensive. Different seeds give different 24s, and different answers.

**The idea.** **k-fold cross-validation**:
1. split the data into k folds of roughly equal size;
2. train on k − 1 folds and test on the remaining one;
3. rotate, so each fold is the test fold exactly once;
4. average the k test errors.

Every row is tested once and used for training k − 1 times, so no row is wasted. **Report the spread of the fold errors as well as their mean**: the spread shows how stable the estimate is. And **always compare with a baseline on the same folds**, such as predicting the training-fold mean. An RMSE means little until you know what guessing the average would have scored.

**Worked example: 5-fold CV on the lab regression.** quiz ~ hours on all 120 students, 5 folds of 24, each round training on 96 and testing on 24. One run, one recorded split: R, `set.seed(1)`, folds assigned by `sample(rep(1:5, length.out = 120))` (block 12.2-b).

| Fold | 1 | 2 | 3 | 4 | 5 | Mean |
|---|---|---|---|---|---|---|
| quiz ~ hours, RMSE | 8.48 | 7.23 | 7.38 | 7.11 | 6.70 | 7.38 |
| Mean-only baseline, RMSE | 9.31 | 6.90 | 8.08 | 7.16 | 6.87 | 7.66 |

1. *Read the mean.* The cross-validated RMSE is 7.38 points, against 7.66 for the mean-only baseline on the same folds.
2. *Read the gain.* Revision hours cut the typical miss by only about 0.28 points. That fits Week 10's R² of 0.094: a real association that predicts individuals loosely.
3. *Read the spread.* Fold RMSEs range from 6.70 to 8.48. A fold that contains the 30-hour student, or a cluster of unusual scores, can stand out.
4. *Name the split.* A classmate who reruns with a different seed will get different fold errors. Without the seed and the fold rule in the report, neither of you can check the other.

The chart and the table on this page come from this single run.

[WIDGET: five fold bars with CV-mean line and baseline line, from block 12.2-b (R, seed 1) — Muse fix pass]

```r
# 12.2-b  5-fold CV on the lab regression: model vs mean-only baseline, same folds (R, seed 1)
d <- read.csv("revision_quiz.csv")
set.seed(1); fold <- sample(rep(1:5, length.out = nrow(d)))
rmse <- function(y, p) sqrt(mean((y - p)^2))
cv <- t(sapply(1:5, function(k) {
  tr <- d[fold != k, ]; te <- d[fold == k, ]
  f <- lm(quiz_score ~ revision_hours, data = tr)
  c(fold = k, n_test = nrow(te), model = rmse(te$quiz_score, predict(f, te)),
    baseline = rmse(te$quiz_score, mean(tr$quiz_score))) }))
round(cv, 2); round(colMeans(cv[, c("model", "baseline")]), 2)
```
`OUTPUT 12.2-b — executed by Muse (R 4.3.3): model folds 8.48 / 7.23 / 7.38 / 7.11 / 6.70, mean 7.38; baseline 9.31 / 6.90 / 8.08 / 7.16 / 6.87, mean 7.66`

*Excel counterpart:* there is no single command. Recompute one fold by fitting `=SLOPE()` and `=INTERCEPT()` on the other four folds, forming the 24 predictions, and taking `=SQRT(SUMXMY2(actual_range, predicted_range)/24)`. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

<!-- EXT START -->
> **Extension — Python Route (Optional Cross-Check): A Different Split, the Same Conclusion**
>
> *Optional, not counted in core hours. A Python cross-check only. It never supplies a lesson number and never replaces an R block.*
>
> Python's `KFold(n_splits=5, shuffle=True, random_state=1)` uses a different random generator from R's `set.seed(1)`, so it produces **different folds** and different fold errors. That is the point of this box: the split is part of the result.
>
> ```python
> # Python Route 12.2 — 5-fold CV with scikit-learn's own split (a different split from R's)
> import numpy as np, pandas as pd
> from sklearn.model_selection import KFold
> d = pd.read_csv("revision_quiz_extracted.csv"); x, y = d.revision_hours.values, d.quiz_score.values
> rm, rb = [], []
> for tr, te in KFold(n_splits=5, shuffle=True, random_state=1).split(x):
>     p = np.polyfit(x[tr], y[tr], 1)
>     rm.append(np.sqrt(np.mean((y[te] - np.polyval(p, x[te]))**2)))
>     rb.append(np.sqrt(np.mean((y[te] - y[tr].mean())**2)))
> print("model   :", np.round(rm, 2), "mean", round(np.mean(rm), 2))
> print("baseline:", np.round(rb, 2), "mean", round(np.mean(rb), 2))
> ```
>
> ```text
> ## Python output (cross-check), Python 3.12.16, NumPy 1.26.4, scikit-learn; 16 Dec 2026, run by Copilot
> model   : [9.64 7.25 6.68 6.63 6.4 ] mean 7.32
> baseline: [9.82 8.41 6.99 6.55 6.41] mean 7.64
> ```
>
> **Check against the lesson.** These fold errors differ from block 12.2-b's, because the folds differ. The conclusion should not: the model's cross-validated RMSE sits a little below the mean-only baseline, a modest gain. If the two runs disagreed on *that*, one of them would deserve suspicion. Compare each run only with its own baseline; never mix fold numbers across splits.
<!-- EXT END -->

> **Picture it.** k-fold cross-validation is a round-robin tournament. Every fold plays the test role once and the training role k − 1 times, so the average is less luck-dependent than one holdout match. *Where the picture breaks:* a round-robin among the wrong teams is still the wrong league. Cross-validation cannot repair unrepresentative data, because every fold inherits the same bias (12.6.1).

**Where you meet it.** Clinical risk scores are developed with cross-validation, then validated externally in a different hospital before anyone trusts them.

**Ask AI to draft it for you.**
> Draft scikit-learn code that evaluates a linear regression with 5-fold cross-validation using a Pipeline (StandardScaler + LinearRegression), prints each fold's RMSE and the mean, with shuffle=True and a fixed random_state.

Check three things. Is the scaling inside the Pipeline, rather than done once on all the data (that would leak, 12.2.4)? Is the score converted to RMSE (scikit-learn reports *negative* errors)? Is `random_state` fixed?

**Try 1.** Fold errors are 5, 5, 5, 5 and 20. What does the outlier fold suggest?
*Hint:* what might be in that fold?
*Answer:* That fold contains rows unlike the rest: an outlier, a subgroup or a data problem. Investigate it, and report the spread, not just the mean of 8.

**Check yourself.** In 10-fold CV, each observation is used for testing: (a) 10 times; (b) once; (c) never; (d) 9 times.
*Answer:* (b).

**In one minute.** Split into k folds, rotate the held-out fold and average the k test errors. Every row is tested once. Report the spread with the mean, compare with the mean-only baseline on the same folds, and name the split. Rotation assumes rows can be shuffled freely; next, what to do when they cannot.

### 12.2.3 Grouped and Time-Aware Splits

An AI reports high accuracy for a model of daily records from the same 50 students it trained on. Is that an estimate of how the model will do on next year's students?

**The idea.** Random splitting assumes rows are **independent**: one row tells you nothing extra about another beyond the pattern being modelled. Daily records from the same student break that assumption, because Monday's record tells you a great deal about Tuesday's.
- **Grouped data** (repeated measures on the same students, patients or schools): split by **whole group**, so a student is entirely in training or entirely in test. Otherwise the model can learn to *recognise* a student, their habits and level, rather than the general pattern.
- **Time-ordered data:** train on the **past**, test on the **future**. A random split lets the model peek at tomorrow.
- **Match the split to how the model will be used.** A model for next year's students must be tested on students it has never seen.

**Worked example: the same model, two splits (simulation).** Block 12.2-c (seed 1223) simulates 50 students with 20 daily records each. The outcome depends on the student, not on any general pattern in the features, but each student's features act like a fingerprint.
1. *Random rows:* accuracy 0.755. The model recognised students whose other days were in training.
2. *Whole students held out:* accuracy 0.570, close to coin-flipping (the outcome is roughly 50/50).
3. *The split, not the model, created the difference.* Report the grouped figure for any use on new students.

The interactive and the worked example use this one simulation.

[WIDGET: split toggle random rows / grouped by student / rolling time; accuracy bars from block 12.2-c (seed 1223) — Muse fix pass]

```r
# 12.2-c  Random-row split vs whole-student split on repeated records (simulation, seed 1223)
set.seed(1223)
n_s <- 50; days <- 20
sid <- rep(1:n_s, each = days)
f1 <- rep(rnorm(n_s), each = days) + rnorm(n_s * days, sd = 0.15)    # student "fingerprint" features
f2 <- rep(rnorm(n_s), each = days) + rnorm(n_s * days, sd = 0.15)
y  <- rep(rbinom(n_s, 1, 0.5), each = days)                          # outcome is student-specific
dat <- data.frame(sid, f1, f2, y)
knn1 <- function(tr, te) {                                           # 1-nearest-neighbour classifier, base R
  sapply(seq_len(nrow(te)), function(i) tr$y[which.min((tr$f1 - te$f1[i])^2 + (tr$f2 - te$f2[i])^2)]) }
acc_rows <- { te <- sample(nrow(dat), 200); mean(knn1(dat[-te, ], dat[te, ]) == dat$y[te]) }
acc_grp  <- { held <- sample(n_s, 10); te <- dat$sid %in% held; mean(knn1(dat[!te, ], dat[te, ]) == dat$y[te]) }
c(random_rows = acc_rows, whole_students = acc_grp, base_rate = mean(y))
```
`OUTPUT 12.2-c — executed by Muse (R 4.3.3): random rows 0.755, whole students 0.570, base rate 0.52`

> **Picture it.** A random split of a student's diary pages is like testing someone on pages from a diary they have already read: familiarity with the author masquerades as understanding of diaries. *Where the picture breaks:* a grouped split gives them a stranger's diary, and a time split gives them tomorrow's page. Both are harder, both are honest, and each answers a different deployment question, so choose by the use, not by which score flatters.

**Where you meet it.** Health models built on many visits per patient need patient-level splits. Financial models are backtested with rolling windows, not random days.

**AI skill: forbid leakage, demand a baseline.** With 2% of students dropping out, "98% accurate" is what predicting "nobody drops out" achieves.
1. *Prompt:* "Predict dropout from the attached file. Do not use columns recorded after the outcome (list them). Report accuracy alongside the majority-class baseline and the recall for dropouts."
2. *Model, named before the AI runs:* outcome dropout; unit one student; grouped split by student; predictors fixed before fitting; leakage columns named and excluded.
3. *Independent cross-check:* compute the baseline yourself, `max(prop.table(table(d$dropout)))` in R or `=MAX(COUNTIF(C:C,0),COUNTIF(C:C,1))/COUNT(C:C)` in Excel. Agreement between two AI tools is not a check. Record both numbers, the AI's and yours.

**Sort the designs.** Random split OK, grouped split or time-aware split? (a) One row per independent survey respondent. (b) Many daily records per student. (c) Forecasting next month's canteen demand. (d) Several visits per patient.
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) random; (b) grouped; (c) time-aware; (d) grouped.

**Try 1.** You are predicting next week's attendance from past weeks. Which split?
*Answer:* Time-aware: train on earlier weeks and test on later ones, as the model will be used.

**Check yourself.** Repeated measurements of the same students need: (a) grouped splits; (b) random rows; (c) no validation; (d) more features.
*Answer:* (a).

**In one minute.** Repeated measures and time order break the shuffle assumption. Split by whole group, or by time with the past training and the future testing. Mimic deployment in the split, or the estimate flatters. Grouped and time splits guard the rows; next, the columns.

### 12.2.4 Leakage Variables

A dropout model is 99.9% accurate. Then you notice a column: `withdrawal_form_date`.

**The idea.** **Leakage** means the model uses information that would not be available at prediction time, or a disguised version of the outcome itself. Common sources:
- variables recorded **after** the outcome;
- variables **derived from** the outcome or from later records;
- **preprocessing fitted on the full dataset before splitting**: scaling, imputation or variable selection using means or choices computed on all rows, test rows included.

The symptoms are suspiciously high accuracy, one variable carrying almost all the importance, and collapse in real use. The test is one question per feature: **would I know this at the moment of prediction?**

**Worked example: the dropout lab (5,000 students, 100 drop out).**

| | TP | FP | FN | TN | Accuracy | Recall |
|---|---|---|---|---|---|---|
| With `withdrawal_form_date` | 97 | 3 | 3 | 4,897 | **99.9%** | **0.97** |
| Without it (honest) | 25 | 25 | 75 | 4,875 | **98.0%** | **0.25** |

1. *With the leaky column*, recall, the share of actual dropouts flagged, is 97/100 = 0.97. It is near-perfect because the column nearly *is* the outcome: a withdrawal form exists only once a student is already leaving.
2. *Is it known at the start of term?* No. A model that needs it cannot make the prediction it was built for.
3. *Without it*, accuracy is (25 + 4,875)/5,000 = 98.0% and recall 25/100 = 0.25. Less impressive, and the only model usable at the start of term.
4. *Log the exclusion* as error code **H1** (wrong data in the model), and report the honest model.

[WIDGET: feature toggle honest / add withdrawal_form_date; confusion matrices and accuracy/recall bars — Muse fix pass]

```r
# 12.2-d  Leaky vs honest confusion tables: accuracy and recall from the four counts
tab <- rbind(leaky  = c(TP = 97, FP = 3,  FN = 3,  TN = 4897),
             honest = c(TP = 25, FP = 25, FN = 75, TN = 4875))
n <- rowSums(tab)
cbind(tab, n = n, accuracy = (tab[, "TP"] + tab[, "TN"]) / n, recall = tab[, "TP"] / (tab[, "TP"] + tab[, "FN"]))
```
`OUTPUT 12.2-d — executed by Muse (R 4.3.3): leaky accuracy 0.9988, recall 0.97; honest accuracy 0.98, recall 0.25`

> **Picture it.** Leakage is a student smuggling the answer sheet into the examination. The score is near-perfect and means nothing about ability, because the answer sheet will not be there when it counts. *Where the picture breaks:* sometimes the "answer sheet" is subtle: a field filled in after the event, a code assigned at discharge, a figure revised later. Leakage hunting is mostly careful reading of *when* each column comes into existence.

**Where you meet it.** Hospital models have learned from codes entered after a patient's severity was already known. Finance models have "predicted" a quarter using figures revised at quarter-end.

**Ask AI to draft it for you.**
*Goal:* use the AI to screen predictors for leakage, then judge each one yourself.
> Here are the predictors in my dropout dataset with a description of when each is recorded: [paste]. For each, state whether it would be known at the start of term (when predictions are made), and flag any that could leak the outcome. Do not fit any model.

Check two things. Is each variable judged by its **recording time**, not by how strongly it predicts? Are the after-the-fact fields flagged?

**Try 1.** A hospital readmission model includes "number of follow-up appointments booked after discharge". Leakage?
*Answer:* Yes, if predictions are made at discharge. Those bookings happen afterwards and may reflect staff already judging the patient high-risk.

**Check yourself.** A variable recorded after the outcome is: (a) a strong feature; (b) a confounder; (c) noise; (d) leakage.
*Answer:* (d).

**In one minute.** Leakage means the future, or the outcome itself, has slipped into the features. Too-good accuracy is a warning to audit columns and splits, not a result to report. Check every feature's timing against the moment of prediction, and log exclusions as H1. Next: compared with what baseline, and measured how?

**Where this goes next.** 12.3 (baselines and metrics), 12.4.2 (the leakage column in the audit), 13.1.1 (error codes H1 to H6), and back to 8.9.2 (hypothesising after results are known).
*Reading:* IMS §25.3 and §26.3; scikit-learn documentation, "Cross-validation" (GroupKFold, TimeSeriesSplit) and "Common pitfalls" (data leakage); Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*, §5.10 "Time series cross-validation"; Kaufman, Rosset, Perlich & Stitelman (2012), "Leakage in Data Mining: Formulation, Detection, and Avoidance", *ACM Transactions on Knowledge Discovery from Data* 6(4), Article 15, pp. 1–21 (15:1–15:21), DOI 10.1145/2382577.2382579. Reference only, not reproduced: THU §11.1.2, §11.1.5; MDSR §10.1; instructors only: CASI §12.2.
<!-- TOPIC 12.2 END -->

<!-- TOPIC 12.3 START -->
## 12.3 Baselines and Metrics

*Module 5: Correlation, Regression and Prediction · Topic 21 of 23 · Practice · 2 Fundamental, 2 Intermediate*
◀ 12.2 Validation and Leakage · 12.4 Audit Lab: 98% Accurate ▶
**Study time: about 135 minutes** (12.3.1 30 · 12.3.2 25 · 12.3.3 40 · 12.3.4 30 · AI/workbench 10)

**Companion slides for Topic 12.3 (Baselines and Metrics):** [slides (PDF)](slides/topics/W12/T12_3/main.pdf) · [self-study version with answers (PDF)](slides/topics/W12/T12_3/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/8V-c7sGq-P4)

The error is now honest. This topic answers the thread's first question, **compared with what?**, and sharpens the second, **measured how?** A number means something only beside a baseline, and accuracy hides four different kinds of outcome that a decision may weigh very differently.

### 12.3.1 Majority-Class and Mean Baselines

Only 2% of students drop out. Predicting "stays" for everyone is already 98% accurate. Before praising a model, make it beat that do-nothing prediction.

**The idea.** A **baseline** is the simplest sensible prediction that uses none of the model's predictors.
- For a **classification** outcome, predict the **majority class** for everyone. Its accuracy is simply the share of the commonest class.
- For a **numerical** outcome, predict the **mean** for everyone. Its RMSE is approximately the SD of y, exactly so up to the n versus n − 1 denominator, because predicting the mean leaves errors whose root-mean-square size is the outcome's own spread.

A model earns its keep only if it beats the baseline **on the measure that matters for the decision**, not merely on accuracy.

**Worked example: the dropout lab.** 5,000 students, of whom 100 drop out: a base rate of 2%.
1. *Majority baseline:* predict "stays" for all 5,000. Accuracy = 4,900/5,000 = **98.0%**. Recall, the share of actual dropouts it finds, is **0**: it flags nobody.
2. *Honest model (12.2.4):* accuracy **98.0%**, recall **0.25**.
3. *On accuracy they tie.* Only recall shows that the model finds anyone at all: 25 dropouts against none.
4. *Which measure matters?* The support team's question is how many students at risk it can reach. That is recall, not accuracy.

[WIDGET: base-rate, recall and precision sliders; table baseline vs model (accuracy, recall, precision, dropouts found of 100) — Muse fix pass]

```r
# 12.3-a  Majority baseline vs the honest model, from the counts
n <- 5000; dropouts <- 100
baseline <- c(accuracy = (n - dropouts) / n, recall = 0)
honest   <- c(accuracy = (25 + 4875) / n, recall = 25 / 100)
rbind(baseline, honest)
```
`OUTPUT 12.3-a — executed by Muse (R 4.3.3): baseline accuracy 0.98, recall 0; honest accuracy 0.98, recall 0.25`

> **Picture it.** The baseline is the "do nothing clever" runner in a race. It sets the time to beat, and a model must beat it, on the agreed measure, to deserve a medal. *Where the picture breaks:* beating a deliberately weak baseline is not impressive either. Choose a sensible, honest one: for weather, "same as yesterday" is much harder to beat than "the yearly average".

**Where you meet it.** In forecasting, persistence ("same as yesterday") is a tough baseline for temperature, because weather persists. In fraud, with 0.1% of transactions fraudulent, "never fraud" is 99.9% accurate and catches nothing: the dropout trap in a bank's clothing.

**Try 1.** 90% of emails are not spam. What is the baseline accuracy?
*Answer:* 90%, by labelling every email "not spam".

**Check yourself.** A model's accuracy should first be compared with: (a) the majority-class baseline; (b) 100%; (c) 50%; (d) R².
*Answer:* (a).

**In one minute.** Report a baseline beside every model score: the majority class for categories, the mean for numbers. Beat it on the measure that matters. Next: open accuracy up into its four kinds of outcome.

### 12.3.2 Confusion Matrix

**The idea.** Every yes/no prediction falls in one of four cells.

| | Actually yes | Actually no |
|---|---|---|
| **Predicted yes** | True positive (TP) | False positive (FP) |
| **Predicted no** | False negative (FN) | True negative (TN) |

Accuracy adds the two correct cells:

$$
\text{accuracy}=\frac{TP+TN}{n}.
$$

So the bigger class, here the stayers, dominates it. This is the screening table of 5.9 with a model's flag in place of a positive test, and the algebra is identical. Two habits keep it honest:
- **label the rows and columns** (predicted versus actual), because swapping them swaps false positives with false negatives;
- **compute every rate from the four counts**, and keep the counts visible.

**Worked example: the honest dropout model.**
1. The four counts are TP 25, FP 25, FN 75 and TN 4,875, totalling n = 5,000.
2. *Predicted dropout:* 25 + 25 = 50 students flagged. *Actually dropped out:* 25 + 75 = 100.
3. Accuracy = (25 + 4,875)/5,000 = 98.0%.
4. *The cell the support team never hears about:* FN, 75 students who drop out without being flagged. Accuracy averages them away.

[WIDGET: labelled 2 × 2 matrix for the honest model, row and column totals shown — Muse fix pass]

**A simulated classifier to explore.** The interactive generates 1,000 cases with a 10% base rate and a risk score. *Its default draw, seed 71 (course default):* at threshold 0.50, TP 84, FP 137, FN 12, TN 767, so accuracy 0.851 against the always-"no" baseline of 0.90, precision 0.38 and recall 0.88. These are one draw's numbers, not a dataset; they move with the seed.

[WIDGET: threshold slider with live 2 × 2 matrix and ROC curve; "a draw, seed 71" — Muse fix pass]

> **Picture it.** The confusion matrix is a 2 × 2 scoreboard: hits, false alarms, misses and correct all-clears. *Where the picture breaks:* accuracy is like reporting only total points. You cannot tell whether the team defends or attacks.

**Where you meet it.** In spam filtering, a false positive sends real email to the spam folder and a false negative lets spam into the inbox. In screening, a false positive calls a healthy person back for more tests and a false negative misses disease.

**Sort the cells.** (a) Flagged and did drop out. (b) Flagged but stayed. (c) Not flagged but dropped out. (d) Not flagged and stayed.
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) TP; (b) FP; (c) FN; (d) TN.

**Try 1.** TP 40, FP 60, FN 10, TN 890. Find accuracy.
*Answer:* (40 + 890)/1,000 = 0.93.

**Check yourself.** A false negative is: (a) predicted yes, actually no; (b) predicted no, actually yes; (c) correct; (d) a threshold.
*Answer:* (b).

**In one minute.** Four cells: hits, false alarms, misses and correct all-clears. Accuracy hides them inside one average. Label predicted versus actual and keep the counts visible. Next: two rates that read the matrix from opposite sides.

### 12.3.3 Precision and Recall

The model flags 50 students, 25 of whom really drop out, and it misses 75 others. Good or bad? It depends which question you ask.

**The idea.**

$$
\text{precision}=\frac{TP}{TP+FP},\qquad \text{recall}=\frac{TP}{TP+FN}.
$$

- **Precision** reads across the *flagged* row: of the students flagged, how many truly drop out? It answers "can I trust a flag?" It is the PPV of screening.
- **Recall** reads down the *actual-dropout* column: of the students who truly drop out, how many did we catch? It is sensitivity.

A model outputs a risk score; the **threshold** is the score at or above which we flag. **Lowering the threshold** flags more students. Recall cannot fall, while precision usually falls as weaker cases join the flagged group, though not at every single step.

**F1** compresses the pair into one number, the harmonic mean:

$$
F_1=\frac{2\cdot\text{precision}\cdot\text{recall}}{\text{precision}+\text{recall}} .
$$

It punishes imbalance between the two, but it hides the trade-off and ignores true negatives entirely. **Pick the threshold from the costs**: what a missed dropout costs the student, against what a false alarm costs in staff time and needless worry.

**Worked example: the honest model.**
1. *Precision:* 25/50 = **0.50**. Half of the support offers go to students who would have stayed.
2. *Recall:* 25/100 = **0.25**. Three-quarters of dropouts are missed.
3. *F1:* 2 × 0.50 × 0.25/(0.50 + 0.25) = 0.25/0.75 = **0.33**.

**Worked example: moving the threshold (simulation, seed 1233).** Block 12.3-b simulates risk scores for 5,000 students at a 2% base rate and sweeps the threshold from 0.05 to 0.80.
1. *Task:* find the **highest** threshold at which recall is **at least 0.70**. It is 0.05.
2. *At that threshold,* precision is 0.098 and the model raises 753 false alarms to catch 82 dropouts.
3. *Read the cost.* Compared with the default threshold, the extra recall was bought with 752 more false alarms. Whether that is worth it is the support team's decision, made from costs, not from a metric.

The chart and the task both use this run.

[WIDGET: precision and recall against threshold from block 12.3-b (seed 1233), with the recall ≥ 0.70 line marked — Muse fix pass]

```r
# 12.3-b  Precision–recall trade-off as the threshold moves (simulated scores, 2% base rate, seed 1233)
set.seed(1233)
n <- 5000; y <- rbinom(n, 1, 0.02)
score <- plogis(-4 + 2.2 * y + rnorm(n))                  # dropouts score higher on average
th <- seq(0.05, 0.80, by = 0.05)
pr <- t(sapply(th, function(t) { f <- score >= t
  c(threshold = t, flagged = sum(f), TP = sum(f & y == 1), FP = sum(f & y == 0),
    precision = if (sum(f) > 0) sum(f & y == 1) / sum(f) else NA, recall = sum(f & y == 1) / sum(y)) }))
round(pr, 3)
pr[max(which(pr[, "recall"] >= 0.70)), ]                  # highest threshold with recall >= 0.70
```
`OUTPUT 12.3-b — executed by Muse (R 4.3.3): highest threshold with recall ≥ 0.70 is 0.05 (recall 0.932, precision 0.098, TP 82, FP 753); default 0.50 has FP 1`

> **Picture it.** Precision is how much of your fishing net's catch is actually fish; recall is how many of the lake's fish you caught at all. *Where the picture breaks:* a huge net raises recall and fills with weeds, while a tiny net is precise and catches little. The size of net is a choice, made from what each kind of mistake costs.

**Where you meet it.** Search engines: precision asks whether the results shown are relevant, recall whether all relevant pages were found. Banks may accept low precision, many false alarms for staff to clear, to achieve high recall on large frauds.

**Ask AI to draft it for you.**
*Goal:* a metrics report with the baseline, the four counts, and precision and recall with their denominators, not accuracy alone.
> Draft scikit-learn code that prints the confusion matrix (labelled), accuracy, precision, recall and F1 for a classifier on a test set, plus the accuracy of predicting the majority class for everyone, and the base rate of the positive class.

Check three things. Is the positive class specified (`pos_label`), so precision and recall describe dropouts rather than stayers? Is the majority baseline shown next to accuracy? Are the matrix rows and columns labelled, with counts you can recompute by hand?

**Try 1.** TP 80, FP 120, FN 20. Find precision and recall.
*Answer:* Precision = 80/200 = 0.40. Recall = 80/100 = 0.80.

**Check yourself.** Recall answers: (a) of flagged cases, how many are real; (b) overall accuracy; (c) the false-positive rate; (d) of real cases, how many were flagged.
*Answer:* (d).

**In one minute.** Precision is how far to trust a flag; recall is the catch rate among true cases. The threshold trades one against the other, and it is chosen from costs. F1 summarises the pair but hides the trade. So far the outcome was yes/no; next, numerical predictions.

### 12.3.4 RMSE in Outcome Units

A model predicting quiz scores reports RMSE 4.24 points. Good or bad? Only a baseline and a decision can say.

**The idea.** For numerical predictions, RMSE is in **y's units**: square each error, average, take the square root. Judge it two ways.
1. **Against the mean baseline**, on the same held-out rows.
2. **Against the precision the decision needs.** The same RMSE of 4 points may be fine for flagging students for support, where a rough ranking suffices, yet far too coarse for awarding grades.

Report **test or cross-validated** RMSE, never training RMSE (12.1.2). For one individual's decision, add a **prediction interval** (10.4.4).

**Worked example: the five scores of 12.1.1.**
1. Model RMSE: **4.24** points.
2. Mean baseline: predict 67.2 for everyone, giving RMSE **8.66** points.
3. Ratio: 4.24/8.66 = 0.49. The root-mean-square error is roughly halved, in the outcome's own units.
4. *What it does not promise:* five students are far too few to estimate an RMSE reliably, and these were not held-out students. The arithmetic is right; the evidence is thin.

**Worked example: the lab file, honestly.** The cross-validated RMSE of quiz ~ hours (12.2.2) is 7.38 points against 7.66 for the mean. A typical prediction for a student is off by about 7 marks. That is useful for a rough "who might need a nudge" list and useless for predicting anyone's grade.

[WIDGET: RMSE bars, model 4.24 vs mean baseline 8.66 (five scores) — Muse fix pass]

```r
# 12.3-c  RMSE in outcome units: model vs mean baseline (five scores), and the ratio
actual <- c(62, 70, 55, 81, 68); predicted <- c(65, 66, 60, 75, 70)
r_model <- sqrt(mean((actual - predicted)^2)); r_base <- sqrt(mean((actual - mean(actual))^2))
c(model = r_model, mean_baseline = r_base, ratio = r_model / r_base)
```
`OUTPUT 12.3-c — executed by Muse (R 4.3.3): model RMSE 4.2426, mean baseline 8.6579, ratio 0.49`

> **Picture it.** RMSE is measured with the outcome's own ruler: it summarises the size of the errors in points, not in percent or SD units. *Where the picture breaks:* a ruler in the wrong units, such as errors computed on a log scale, must be converted back to points or dollars before anyone can judge it.

**Where you meet it.** A Hong Kong automated property valuation with RMSE HK$600,000 may be fine for district-level planning but not for one family's mortgage. Bus arrival predictions with RMSE 2 minutes are useful for deciding when to leave home.

**Try 1.** Test RMSE is 12 minutes for predicting a commute that averages 40 minutes; the SD of commutes is 13 minutes. Is the model useful?
*Hint:* compare with the mean baseline.
*Answer:* Barely. Predicting the mean would give RMSE about 13 minutes, so the model improves the typical miss by only about a minute.

**Check yourself.** RMSE is measured in: (a) percent of the mean; (b) SD units of y; (c) the units of y; (d) no units.
*Answer:* (c).

**In one minute.** RMSE is read in y's units. Compare it with the mean baseline, on held-out data, and match the error you tolerate to the decision. The toolkit is complete; next, an audit lab puts an AI claim through it.

**Where this goes next.** 12.4 (the audit lab), 12.5.2 (predictive parity, which is precision by group), and back to 5.9.1 (sensitivity, specificity and predictive values) and 10.3.3 (residual standard deviation).
*Reading:* IMS Table 26.6 (spam confusion counts, partial) and §25.3; ISL §4.4.2 (confusion matrix, ROC). Reference only, not reproduced: MDSR §10.2.1.1 (the null model) and §10.3.3–10.3.4; THU §11.1.
<!-- TOPIC 12.3 END -->

<!-- TOPIC 12.4 START -->
## 12.4 Audit Lab: 98% Accurate

*Module 5: Correlation, Regression and Prediction · Topic 22 of 23 · Audit lab · 3 Fundamental*
◀ 12.3 Baselines and Metrics · 12.5 Fairness Definitions ▶
**Study time: about 70 minutes** (12.4.1 15 · 12.4.2 10 · 12.4.3 35 · AI/workbench 10)

**Companion slides for Topic 12.4 (Audit Lab: 98% Accurate):** [slides (PDF)](slides/topics/W12/T12_4/main.pdf) · [self-study version with answers (PDF)](slides/topics/W12/T12_4/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/ib-GggJwclE)

An AI draft arrives:

> *"The dropout model is 98% accurate, so it works."*

This is the week's first audit, in the 11.6 mould. Count, recompute, check scope and design, then write a **five-line memo** and self-mark it. Line 5 must refuse the claim.

The session takes 60 minutes:
- **5** reading the AI claim;
- **10** counting rows, blanks, units and groups;
- **15** recomputing the key numbers;
- **10** on sources and scope (what does the design allow?);
- **15** writing the memo;
- **5** self-marking with the rubric.

> **Dataset banner — course lab file (synthetic teaching data).** The dropout lab: 5,000 students, 100 of whom dropped out, with predictors recorded at the start of term and one column, `withdrawal_form_date`, recorded only when a student leaves. Generated for FlippedStat. Claims describe this file, not CUHK or any real university's students.

### 12.4.1 Class Imbalance

**The idea.** Count first. How rare is the outcome, and what does doing nothing achieve?
1. *Count:* 5,000 students, 100 dropouts. The **base rate**, the share with the outcome, is 100/5,000 = **2%**.
2. *Baseline:* with such **class imbalance**, predicting "stays" for everyone, the majority baseline, is already **98% accurate**.
3. *So "98% accurate" carries almost no information here.* The same score is available to a model that finds nobody.
4. *Then look in two more places:* at the features, for leakage that inflates the score (12.4.2), and at the metrics that matter, precision and recall rather than accuracy (12.4.3).

Memo line 1 records the counts and the base rate.

[WIDGET: base-rate slider; table baseline vs model; "If the base rate were 30%, what would the baseline score?" — Muse fix pass]

**Try 1.** If the base rate were 30% instead of 2%, what would the majority baseline's accuracy be, and would 98% then impress you?
*Answer:* 70%. Yes: 98% would then be far above the do-nothing figure, though you would still check recall and leakage.

**In one minute.** Base rate 2%, so the do-nothing baseline already scores 98% by flagging nobody. Accuracy is uninformative here. Next: were the model's features even available in time?

### 12.4.2 A Leakage Column

**The idea.** The first version of the model reported 99.9% accuracy. On a problem this hard, a score that good usually means the answer leaked in.
1. *List every feature with when it becomes known,* relative to the moment the prediction must be made (start of term).
2. *Find the leak:* `withdrawal_form_date` exists only once a student is already leaving, after the outcome it supposedly predicts. That is **leakage, error code H1** (wrong data in the model).
3. *With the leaky column:* TP 97, FP 3, FN 3, TN 4,897, so accuracy 99.9% and recall 0.97.
4. *Without it:* TP 25, FP 25, FN 75, TN 4,875, so accuracy 98.0%, recall 0.25 and precision 0.50.
5. *Report the honest model as the result.* Quote the leaky figures only as audit evidence that the leak existed and inflated the score.

[WIDGET: leaky vs honest accuracy and recall bars — Muse fix pass]

**Try 1.** Which model would you deploy for next term's students, and what recall would you honestly promise the support team?
*Answer:* The honest model, which is the only one usable at the start of term, with recall 0.25: about a quarter of dropouts found.

**In one minute.** Check every feature's timing against the moment of prediction. Remove leaks whatever they do to accuracy, log them as H1, and report the honest model. Now the final question: does that model actually help?

### 12.4.3 Baseline Comparison

**The idea.** Answer "does it work?" the way the toolkit taught you: compare with the baseline, on the measure that matters, and say only what the numbers support.

| | Accuracy | Precision | Recall | F1 | Dropouts found |
|---|---|---|---|---|---|
| Baseline ("everyone stays") | 0.980 | undefined (flags nobody) | 0 | — | 0 of 100 |
| Honest model | 0.980 | 0.50 | 0.25 | 0.33 | 25 of 100 |
| Leaky model (unusable) | 0.999 | 0.97 | 0.97 | 0.97 | — |

1. *Accuracy:* 0.980 against 0.980, a dead tie, exactly as the base rate predicted.
2. *Recall:* 0.25 against 0. The model finds a quarter of dropouts, and half of its flags are correct.
3. *Is recall 0.25 useful?* That is a practical judgement, not a statistical one. It depends on the cost of offering support to 50 students, half of them unnecessarily, against the cost of missing the other 75 dropouts.

```r
# 12.4-a  The audit in one block: base rate, baseline, leaky and honest models
m <- rbind(baseline = c(TP = 0,  FP = 0,  FN = 100, TN = 4900),
           leaky    = c(TP = 97, FP = 3,  FN = 3,   TN = 4897),
           honest   = c(TP = 25, FP = 25, FN = 75,  TN = 4875))
n <- rowSums(m); TP <- m[, "TP"]; FP <- m[, "FP"]; FN <- m[, "FN"]; TN <- m[, "TN"]
prec <- ifelse(TP + FP > 0, TP / (TP + FP), NA); rec <- TP / (TP + FN)
cbind(m, base_rate = (TP + FN) / n, accuracy = (TP + TN) / n, precision = prec, recall = rec,
      F1 = ifelse(is.na(prec) | prec + rec == 0, NA, 2 * prec * rec / (prec + rec)))
```
`OUTPUT 12.4-a — executed by Muse (R 4.3.3): baseline 0.98 / 0; leaky 0.9988 / 0.97, F1 0.97; honest 0.98, precision 0.50, recall 0.25, F1 0.333`

*Excel route:* enter the four counts in four cells, then `=(TP+TN)/SUM(...)`, `=TP/(TP+FP)` and `=TP/(TP+FN)`. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

**Check yourself.** The honest model's main value lies in: (a) accuracy above the baseline; (b) perfect prediction; (c) leakage; (d) recall above 0 with 50% precision.
*Answer:* (d).

### The Five-Line Memo (the Deliverable for 12.4)

Marked out of 10. **Line 5 is compulsory**: a memo without a refused claim is incomplete, however good its numbers.

| Line | Points | Pass condition |
|---|---|---|
| 1. What the file contains | 1 | File name, n and the variables are stated |
| 2. What may be missing or biased | 2 | The design limitation is named |
| 3. Recomputed number | 3 | The expression and result can be reproduced |
| 4. Supported claim | 2 | The claim stays inside the recomputed evidence |
| 5. Refused claim | 2 | The unsupported claim is refused, with the reason |

**Model memo.**
1. The dropout lab file holds start-of-term predictors and a dropout outcome for 5,000 students; 100 dropped out (base rate 2%).
2. One column, `withdrawal_form_date`, is recorded only after a student leaves, so it leaks the outcome (H1). It was removed. Class imbalance means accuracy is uninformative.
3. Honest model: accuracy (25 + 4,875)/5,000 = 0.980, the same as the "everyone stays" baseline; recall 25/100 = 0.25 against 0; precision 25/50 = 0.50 (the baseline's is undefined); F1 0.33.
4. Accuracy is 98%, the same as predicting "stays" for everyone; the model identifies about a quarter of dropouts, and half of its flags are correct.
5. Refused: "98% accurate, so it works". The 98% is the do-nothing baseline's score. Whether recall 0.25 at precision 0.50 is worth acting on depends on the costs of missed dropouts against unnecessary support, which the accuracy figure cannot settle.

[WIDGET: memo self-mark rubric — Muse fix pass]
[WIDGET: count-and-recompute panel, features honest / include withdrawal_form_date — Muse fix pass]

**In one minute.** Count first: a 2% base rate makes 98% the do-nothing score. Find and remove the leak. Compare with the baseline on recall and precision. Refuse "so it works" until costs are weighed. Next: a harder question. Does the tool treat every group fairly?

**Where this goes next.** 12.5.1 (equal sensitivity), 13.2.1 (three tools audit the same analysis), and back to 11.6 (the verb and the missing rows).
*Reading:* reference only, not reproduced: MDSR §10.1, §10.2.1.1 (the null model), §10.3.3 (base rate and threshold choice) and Table 10.1; instructors only: BRU Ch. 5 (imbalanced data).
<!-- TOPIC 12.4 END -->

<!-- TOPIC 12.5 START -->
## 12.5 Fairness Definitions

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 3 of 18 · Concept · 4 Intermediate*
◀ 12.4 Audit Lab: 98% Accurate · 12.6 Bias in Data and Models ▶
**Study time: about 130 minutes** (12.5.1 40 · 12.5.2 30 · 12.5.3 20 · 12.5.4 30 · AI/workbench 10)

**Companion slides for Topic 12.5 (Fairness Definitions):** [slides (PDF)](slides/topics/W12/T12_5/main.pdf) · [self-study version with answers (PDF)](slides/topics/W12/T12_5/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/OjfMLn2fslk)

A model can pass every audit so far, with an honest split, no leakage and a fair baseline, and still treat groups unequally. This topic answers the thread's last question, **fair for whom?**, and its first lesson is uncomfortable: "fair" is not one property. There are several definitions, they measure different things, and when groups differ in how common the outcome is, they cannot all hold at once.

One table runs through the whole topic. A screening tool flags students at risk of failing a course. For every 1,000 students in each of two groups:

| | TP | FP | FN | TN | Base rate | Sensitivity | False-positive rate | PPV | Selection rate | Accuracy |
|---|---|---|---|---|---|---|---|---|---|---|
| **Group A** | 170 | 80 | 30 | 720 | 20.0% | 0.85 | 0.10 | 0.68 | 25.0% | 0.890 |
| **Group B** | 45 | 95 | 8 | 852 | 5.3% | 0.85 | 0.10 | 0.32 | 14.0% | 0.897 |

These are **design figures**: the tool's intended behaviour, written per 1,000 so that the arithmetic is visible. 12.7 audits a finite data file drawn under this design. Each subtopic below reads a different column.

```r
# 12.5-a  The fairness table by group, from the four counts
g <- rbind(A = c(TP = 170, FP = 80, FN = 30, TN = 720),
           B = c(TP = 45,  FP = 95, FN = 8,  TN = 852))
TP <- g[, "TP"]; FP <- g[, "FP"]; FN <- g[, "FN"]; TN <- g[, "TN"]; n <- rowSums(g)
tab <- cbind(n = n, base_rate = (TP + FN) / n, sensitivity = TP / (TP + FN), FPR = FP / (FP + TN),
             PPV = TP / (TP + FP), selection = (TP + FP) / n, accuracy = (TP + TN) / n)
round(tab, 3)
c(accuracy_gap = unname(diff(tab[, "accuracy"])), PPV_gap = unname(-diff(tab[, "PPV"])),
  selection_ratio = unname(min(tab[, "selection"]) / max(tab[, "selection"])))
```
`OUTPUT 12.5-a — executed by Muse (R 4.3.3): A sensitivity 0.85, FPR 0.10, PPV 0.68, selection 0.25, accuracy 0.890; B sensitivity 0.849, FPR 0.10, PPV 0.321, selection 0.14, accuracy 0.897; accuracy gap 0.007, PPV gap 0.359, selection ratio 0.56`

### 12.5.1 Equal Sensitivity

**The idea.** Among students **truly at risk**, does the tool catch the same share in every group?
- **Equal sensitivity**, also called **equal opportunity**, requires the true-positive rate, sensitivity or recall among those truly at risk, to be the same in each group.
- **Equalised odds** is stronger: it adds an equal **false-positive rate** among those truly not at risk.

Both condition on each student's **true status**. People in the same true situation, at risk or not, face the same chance of being flagged, whatever their group. Check it with a **separate confusion matrix for each group**, built from that group's own counts, and report **group sizes and uncertainty**: a sensitivity from 53 true cases is far noisier than one from 200.

**Worked example.**
1. *Group A:* sensitivity 170/200 = **0.85** among the 200 truly at risk; false-positive rate 80/800 = **0.10** among the 800 not at risk.
2. *Group B:* sensitivity 45/53 = **0.85** (0.849); false-positive rate 95/947 = **0.10**.
3. *Verdict on this definition:* equalised odds holds. The tool's error rates are the same in both groups, conditional on true status.
4. *Uncertainty:* Group B's sensitivity rests on only 53 at-risk students, so in a real file it would carry a standard error of about √(0.85 × 0.15/53) ≈ 0.05.

[WIDGET: sensitivity and false-positive-rate bars by group (0.85/0.10 both) — Muse fix pass]

> **Picture it.** Equal sensitivity asks whether the smoke alarm goes off equally reliably in every room that is actually on fire. *Where the picture breaks:* it does not ask how often the alarm goes off for burnt toast. That is the false-positive rate, which equalised odds adds.

**Where you meet it.** A cancer screen that misses a larger share of true cases in one ethnic group than another fails equal sensitivity. In hiring, equal sensitivity would mean qualified applicants from each group are shortlisted at the same rate: conditioning on being qualified, not on applying.

**Try 1.** Group A's sensitivity is 0.90 and Group B's is 0.70. Whose true cases are missed more often?
*Answer:* Group B's: 30% of its at-risk students are missed, against 10% in A.

**Check yourself.** Equal sensitivity compares groups on: (a) P(at risk | flagged); (b) P(flagged); (c) accuracy; (d) P(flagged | truly at risk).
*Answer:* (d).

**In one minute.** Equal sensitivity: the same true-positive rate in every group. Equalised odds adds the same false-positive rate. Check with per-group matrices, sizes and uncertainty shown. Next: what a flag *means* in each group.

### 12.5.2 Predictive Parity

Same tool, equal error rates. Yet a flagged Group A student is truly at risk 68% of the time, and a flagged Group B student only 32%. Is a flag "worth" the same in both groups?

**The idea.** **Predictive parity** requires **PPV**, the positive predictive value, which is precision (12.3.3), to be equal across groups, so that a flag means the same probability of the outcome. A stronger relative is **calibration within groups**: every score level, not just flagged or not, means the same outcome rate in each group.

PPV obeys the screening formula of 5.9:

$$
\text{PPV}=\frac{\text{sens}\times p}{\text{sens}\times p+(1-\text{spec})(1-p)},
$$

where p is the base rate. With sensitivity and specificity fixed, **PPV rises with the base rate**.

**Worked example.**
1. *Group A:* TP 170 and FP 80 make 250 flags, so PPV = 170/250 = **0.68**.
2. *Group B:* TP 45 and FP 95 make 140 flags, so PPV = 45/140 = **0.32**.
3. *Why:* base rates differ, 20% against 5.3%. With p = 0.053, most flags in Group B land on the much larger not-at-risk group.
4. *Put plainly:* about 68% of Group B's flags are false alarms, against 32% of Group A's. A flagged Group B student is more than twice as likely to have been flagged wrongly.

```r
# 12.5-b  PPV from sensitivity, specificity and base rate: the same tool across a range of base rates
ppv <- function(p, sens = 0.85, spec = 0.90) sens * p / (sens * p + (1 - spec) * (1 - p))
p <- c(0.053, 0.10, 0.20, 0.30)
cbind(base_rate = p, PPV = round(ppv(p), 3), selection = round(0.85 * p + 0.10 * (1 - p), 3))
```
`OUTPUT 12.5-b — executed by Muse (R 4.3.3): PPV 0.322 / 0.486 / 0.680 / 0.785 at base rates 0.053 / 0.10 / 0.20 / 0.30`

[WIDGET: PPV bars by group (0.68 vs 0.32); base-rate sliders for A and B — Muse fix pass]

> **Picture it.** Predictive parity asks whether a red light means "stop, danger" equally often on every street. *Where the picture breaks:* on quiet streets, where true danger is rare, the same sensor produces proportionally more false red lights. The sensor has not changed; the street has.

**Where you meet it.** The US recidivism-score debate over the COMPAS tool turned on exactly this. ProPublica's analysis (Angwin, Larson, Mattu & Kirchner, 2016) showed different false-positive rates for Black and White defendants. The tool's developers replied that its predictive values were similar across groups. Both were true at once, because they were measuring different definitions, and Chouldechova (2017) showed why they had to conflict. A loan score is calibrated within groups if a given score means the same default risk in every group.

**Try 1.** Base rates are equal and sensitivity and specificity are equal. Do the PPVs differ?
*Answer:* No. With the same sensitivity, specificity and base rate, the formula gives the same PPV.

**Check yourself.** Predictive parity compares groups on: (a) PPV; (b) sensitivity; (c) selection rate; (d) specificity.
*Answer:* (a).

**In one minute.** Predictive parity means equal PPV: a flag worth the same in each group. It fails here because the base rates differ, 20% against 5.3%, through the same formula as screening. Next, a third question: who gets flagged at all?

### 12.5.3 Selection-Rate Parity

25% of Group A are flagged, but only 14% of Group B. Some would call that unfair on its face, before asking who truly needed flagging.

**The idea.** **Selection-rate parity**, or **demographic parity**, requires the **share flagged** to be equal across groups, regardless of true status. A common screening heuristic is the **four-fifths rule**: divide the smaller selection rate by the larger, and treat a ratio below **0.8** as a warning to investigate, not a verdict.

**Worked example.**
1. *Group A:* 170 + 80 = 250 flagged of 1,000, a selection rate of **25.0%**.
2. *Group B:* 45 + 95 = 140 flagged of 1,000, a selection rate of **14.0%**.
3. *Ratio:* 14.0/25.0 = **0.56**, well below 0.8. The screen says investigate.
4. *Investigate:* the base rates differ, so an accurate tool *should* flag more of Group A, where more students truly are at risk. Unequal selection is what equal error rates produce here.
5. *Forcing equality:* making the selection rates equal would require different thresholds in the two groups, which would change their error rates. Group B would need a selection rate of at least 0.8 × 25% = 20% to pass the screen.

[WIDGET: selection-rate bars 25.0% vs 14.0%, four-fifths line — Muse fix pass]

> **Picture it.** Selection-rate parity is giving every classroom the same number of prize tickets, whatever happened in each classroom. *Where the picture breaks:* equal shares feel fair for some purposes and odd for others. Support offered by need is not a prize, so the purpose must decide which criterion applies.

**Where you meet it.** In hiring, the selection rate is the proportion of applicants from each group who are shortlisted; the four-fifths rule originated in US employment-discrimination guidance. For scholarships, it is the proportion awarded in each group.

**Try 1.** Selection rates are 30% and 27%. Does the pair pass the four-fifths screen?
*Answer:* Yes: 27/30 = 0.90, above 0.8.

**Check yourself.** Selection-rate parity requires equal: (a) sensitivity in each group; (b) proportions flagged; (c) PPV; (d) overall accuracy.
*Answer:* (b).

**In one minute.** Selection-rate parity: an equal share flagged in each group. The four-fifths ratio screens for large gaps: a warning to investigate, not a verdict. Three criteria, three answers; next, why they cannot all hold at once.

### 12.5.4 Why They Conflict

Can one tool satisfy equal sensitivity, equal false-positive rates, predictive parity and equal selection rates? When base rates differ, mathematics says no, and the choice becomes yours.

**The idea.** When base rates differ, you **cannot in general have equal error rates and equal PPV at once**. These are **impossibility results** (Chouldechova, 2017; Kleinberg, Mullainathan & Raghavan, 2017), not engineering failures. The only exceptions are degenerate: a perfect tool, or one with no false positives at all. The arithmetic is the PPV formula of 12.5.2. Fix sensitivity and specificity, change p, and PPV must change. To force PPV back into line, sensitivity or specificity must move instead.

So **choosing which fairness definition to honour is a value judgement.**
- Ask **which errors matter most, and for whom**: a missed at-risk student, or a false alarm that stigmatises?
- Decide **with the stakeholders who bear those errors**, not by a default in the software.
- **Report several metrics by group**, with group sizes: base rates, error rates, PPV and selection rates. Never one headline fairness number.

**Worked example: all the columns at once.**
1. *Accuracy:* 0.890 against 0.897. Nearly equal, and nearly useless as a fairness summary.
2. *Sensitivity and false-positive rate:* 0.85 and 0.10 in both groups. Equalised odds holds.
3. *PPV:* 0.68 against 0.32. Predictive parity fails.
4. *Selection rate:* 25% against 14%, ratio 0.56. The four-fifths screen fails.
5. *One sentence:* with base rates of 20% and 5.3%, equal error rates **force** unequal PPV and unequal selection, so this tool is fair by one definition and unfair by two others at the same moment.

[WIDGET: all five metrics by group, grouped bars — Muse fix pass]

> **Picture it.** Fairness criteria are like map projections. No flat map of a curved Earth preserves both areas and angles, so the map-maker must choose which to distort. *Where the picture breaks:* a map-maker can at least print the projection's name on the map. Choosing openly, and saying which distortion you accepted, is better than claiming the map has none.

**Where you meet it.** School-admission algorithms, child-welfare risk scores and recidivism tools have all faced this trade-off in public.

**Ask AI to draft it for you.**
*Goal:* a by-group metric table with counts and base rates, explicitly **not** a verdict on fairness.
> Using only the attached predictions file (columns group, actual, flagged), print by group: n, base rate, accuracy, sensitivity, false-positive rate, PPV and selection rate, and the selection-rate ratio. Do not state whether the tool is fair.

Check three things. Are all metrics shown by group, with each group's n, so noisy small-group rates are visible? Are base rates shown beside PPV, so a PPV gap is not misread as proof of biased error rates? Is there no verdict sentence smuggling in one definition as if it were the only one?

**Try 1.** Why can you not equalise PPV here without changing sensitivity or specificity?
*Answer:* Because PPV is fixed by sensitivity, specificity and the base rate. The base rates differ and cannot be chosen, so equal PPV requires different sensitivity or specificity in the two groups.

**Check yourself.** With unequal base rates and an imperfect tool, which is generally impossible? (a) Equal sensitivity, false-positive rate and PPV together; (b) equal sensitivity alone; (c) equal PPV alone; (d) reporting the metrics for each group.
*Answer:* (a).

**In one minute.** With unequal base rates, no imperfect tool satisfies every definition at once. Choosing which to honour is a value judgement, made with the stakeholders who bear the errors. Report all the metrics by group. Next: where these gaps come from in the data itself.

**Where this goes next.** 12.6 (bias in data and models), 12.7.2 (base rates in the audit), 14.3.1 (the capstone report), and back to 5.9.2 (the effect of prevalence).
*Reading:* Barocas, Hardt & Narayanan, *Fairness and Machine Learning*, Ch. 3 "Classification" (independence, separation, sufficiency); Chouldechova, A. (2017), "Fair Prediction with Disparate Impact: A Study of Bias in Recidivism Prediction Instruments", *Big Data* 5(2):153–163; Kleinberg, J., Mullainathan, S. & Raghavan, M. (2017), "Inherent Trade-Offs in the Fair Determination of Risk Scores", *Proc. ITCS 2017*, LIPIcs 67, pp. 43:1–43:23; Angwin, J., Larson, J., Mattu, S. & Kirchner, L. (2016), "Machine bias", ProPublica. Course note FS-M8.
<!-- TOPIC 12.5 END -->

<!-- TOPIC 12.6 START -->
## 12.6 Bias in Data and Models

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 4 of 18 · Essential · Concept · 2 Fundamental, 2 Intermediate*
◀ 12.5 Fairness Definitions · 12.7 Audit Lab: Equally Accurate, Therefore Fair? ▶
**Study time: about 175 minutes** (12.6.1 30 · 12.6.2 45 · 12.6.3 45 · 12.6.4 45 · AI/workbench 10)

**Companion slides for Topic 12.6 (Bias in Data and Models):** [slides (PDF)](slides/topics/W12/T12_6/main.pdf) · [self-study version with answers (PDF)](slides/topics/W12/T12_6/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/wqMecG21aW8)

12.5 told us which rates to compare. This topic asks **where unequal rates come from**, and the answer is usually not the algorithm. It is the data the algorithm was given. Four routes recur: who was sampled, what the outcome column really records, which ordinary-looking fields stand in for sensitive ones, and how a model's own decisions manufacture tomorrow's data.

### 12.6.1 Sampling Bias

A model trained on learning-app users is deployed to all students, including those who never opened the app. Who was missing from the training data, and what did the model therefore never learn?

**The idea.** **Sampling bias** is a training sample that does not represent the people the model will serve. It carries into models: **under-represented groups are at risk of less accurate predictions**, because the model saw few examples of their patterns, and its errors on them barely counted during fitting.

Two checks cost almost nothing and often explain later accuracy gaps before any modelling choice is blamed.
1. **Compare compositions.** Set the training mix beside the deployment population, group by group, and flag every group whose share shrinks sharply between the two.
2. **Report performance by group, with n beside every rate.** A percentage built on twelve students and one built on twelve thousand deserve very different confidence. An overall accuracy averages the well-served majority with the poorly served minority, and can hide exactly the harm you are auditing for.

**Worked example: training versus deployment (illustrative figures).**

1. App users make up 78% of training rows but only 45% of the students the model will serve.
2. So the other 55% of the deployment population, non-users and others such as part-time and exchange students, supplied only 22% of the training rows. They are the groups to check first.
3. The illustration's only claim is the mechanism. Its figures come from no real deployment.

[WIDGET: training vs deployment composition bars (illustrative) — Muse fix pass]

**A sampling trap you can see: the MTR-exit survey.** The interactive samples commute times two ways: at random from a full student register, or by stopping students at one MTR exit. *Its default draw (seed 11, course default):* the full-register sample mean is 36.6 minutes against a true mean of 37.5. The MTR-exit sample, which misses everyone who walks, cycles or takes the bus, lands well away from the truth. One draw's numbers; the bias, not the figure, is the lesson.

[WIDGET: random register vs MTR-exit sampling; "a draw, seed 11" — Muse fix pass]

> **Picture it.** A model trained on a biased sample is a tailor who measured only tall customers: the suits fit them perfectly. *Where the picture breaks:* shorter customers get the same cut, and it does not fit. The tailor's own records will never show the problem, because the shorter customers were never measured.

**Where you meet it.** Face-recognition systems were markedly less accurate on darker-skinned women, whose faces were under-represented in benchmark training photographs (Buolamwini & Gebru, 2018). Health models trained in one hospital can fail in another whose patients, equipment and routines differ. A dropout model trained on full-time students may misjudge part-time students.

**Try 1.** A speech-recognition app is trained mostly on adult voices. Who might it serve poorly?
*Answer:* Children and older adults, and speakers of accents rare in the training set. Check accuracy by group, with n.

**Check yourself.** The first check for sampling bias in a model is: (a) overall accuracy on training and test data; (b) more features; (c) a seed; (d) comparing training-data composition with the target population.
*Answer:* (d).

**In one minute.** Compare the training mix with the deployment mix, group by group. Suspect worse accuracy first where groups were under-represented. Report performance by group, with n. Next: the rows may be representative while the outcome recorded for them is not.

### 12.6.2 Label Bias

A model predicts "crime" from arrest records. But arrests depend on where police patrol, so the label mixes offending with enforcement. Which will the model learn?

**The idea.** **Label bias**: the recorded outcome, the label the model is trained to predict, is an imperfect and sometimes biased measure of the true outcome you care about. A model faithfully reproduces that bias, and is then scored against labels from the **same** recording process, so the flaw is invisible to its own accuracy figure.

Keep the pairs apart:
- **arrests ≠ crime**, because patrol decides who is recorded;
- **diagnoses ≠ disease**, because access decides who is seen;
- **ratings ≠ performance**, because the rater is part of the measurement.

A held-out test set from the same process validates the model against the same distorted target. A high score certifies agreement with the process, not closeness to the truth. **So audit the label before the model:** ask what the label measures, who decides it, and whether that decision could differ by group for reasons unrelated to the true outcome. If it could, no amount of tuning repairs the target.

**Worked example: two areas (illustrative).**
1. True offending is the same in both areas: 5%.
2. Area 2 is patrolled far more heavily, so far more of its offending is recorded as arrests.
3. A model trained on arrests learns that Area 2 is "riskier". It has learned **patrol patterns**, not behaviour.

[WIDGET: true offending vs recorded arrests by area (illustrative) — Muse fix pass]

**Equal prejudice, unequal harm: how group size tilts human labels.** Imagine a large company whose staff are 20% women and 80% men. Each promotion case is reviewed by five colleagues chosen at random. Suppose prejudice is **symmetric**: 10% of men are prejudiced against women, and 10% of women against men.
1. A woman's reviewers are mostly men, so she meets about 0.8 × 10% = 8% prejudiced reviewers per seat.
2. A man's reviewers are mostly men too, so he meets prejudiced reviewers only among the 20% who are women: 0.2 × 10% = 2% per seat.
3. In general, if a proportion p of staff are women, the ratio of biased-reviewer shares for women against men is (1 − p)/p. At p = 0.2 that is 0.8/0.2 = **4**.
4. Symmetric prejudice therefore produces **four times** the exposure for the smaller group, purely from group size. Feed those reviews into a model as "performance" and the bias enters the labels, to be reproduced with statistical confidence.

Treat the formula as a **mechanism**, not a complete sociology: members of a group can discriminate within it, and a majority can be oppressed.

```r
# 12.6-a  Exposure to biased reviewers by group size, under symmetric 10% prejudice
p_women <- c(0.1, 0.2, 0.3, 0.5)
exp_w <- (1 - p_women) * 0.10; exp_m <- p_women * 0.10
cbind(p_women, share_biased_for_women = exp_w, share_biased_for_men = exp_m, ratio = exp_w / exp_m)
```
`OUTPUT 12.6-a — executed by Muse (R 4.3.3): exposure ratios 9 / 4 / 2.33 / 1`

**Hong Kong illustration: an ecological association is easily misread.** Earlier (9.7.3), Pearson r = −0.38 linked the 18 official 2025 district median monthly household incomes with the official 2025 population densities (`hk_district_profile_2016_2025.csv`). That is an **ecological** association among district aggregates: each point summarises a whole district, not any household.
- Reading it as "households in denser neighbourhoods earn less" makes the leap from areas to people, the **ecological fallacy**. Within-district patterns can differ from between-district ones.
- Reading it as a causal effect of density goes further still. Density travels with housing type, age structure and land use, and the 18 points cannot separate them.
- The same file remains a fair teaching scatterplot for correlation, R² and leverage. The bias to guard against is the leap from summaries of areas to statements about people or causes.

Human labels can tilt by group size; area summaries can mislead about people. Both are measurement warnings, which is why they sit inside label bias.

> **Picture it.** Label bias is learning to grade essays from a teacher who always marked one handwriting style down: the model copies the teacher, not the quality. *Where the picture breaks:* checking the model against the same teacher's marks will never reveal it. Only an independent measure of quality can.

**Where you meet it.** A widely used US health algorithm predicted future healthcare **spending** as a stand-in for health **need**. Because less had been spent on Black patients with the same level of need, the algorithm under-referred them for extra care (Obermeyer, Powers, Vogeli & Mullainathan, 2019). Promotion history used as the label for "good employee" inherits past promotion bias.

**Sort the labels.** Likely label bias, or a reasonably direct label? (a) Arrest records as "crime". (b) Healthcare spending as "health need". (c) Measured blood glucose as "glucose level". (d) Supervisor ratings as "job performance".
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) bias; (b) bias; (c) direct; (d) bias.

**Try 1.** Name the label and the true outcome in "predicting which students cheat, using past misconduct records".
*Answer:* The label is *being caught and recorded*; the true outcome is *cheating*. Detection may differ by course, invigilation or group.

**Check yourself.** Label bias means: (a) missing values; (b) the outcome has too many categories; (c) the recorded outcome systematically differs from the true outcome; (d) overfitting.
*Answer:* (c).

**In one minute.** The recorded label can be a biased measure of the true outcome. Models copy it, and same-process test labels cannot reveal it. Ask what the label measures and who decides it. Area summaries describe areas, not people. Next: even a clean label can be reached through a stand-in variable.

### 12.6.3 Proxy Variables

The label is clean and the sample representative. The team proudly removed ethnicity and income from the model. It still uses district of residence. Has the sensitive information left the model, or only changed its name?

**The idea.** A **proxy** is a variable associated with a sensitive attribute strongly enough to stand in for it when the attribute itself is absent. Removing the attribute, "**fairness through unawareness**", does not stop indirect use.

This builds on two Week 11 ideas without re-teaching them.
- **Confounding in a new costume (11.3).** District stands in for income the way an omitted confounder stood in for a cause: its association leaks the absent variable's information into the model.
- **"Too alike to separate" (11.4).** A proxy is a predictor so closely tied to the sensitive attribute that the model cannot tell them apart. But keep the two checks distinct. **VIF** measures *separability* of predictors already in a model. The **proxy check** measures *recoverability*: how well the sensitive attribute can be predicted from the features, alone or combined.

Three consequences follow.
1. Proxies look ordinary: district of residence (Hong Kong addresses are organised by district) for income or ethnicity; school attended for socioeconomic status; first name for gender or ethnicity. None announces itself as sensitive, so each must be checked rather than trusted.
2. **The proxy check is itself a prediction problem.** If a quick model recovers the sensitive attribute accurately from the features, the main model had access to the same information, whatever the feature list says.
3. **Measure outcomes by group even when the attribute is not a feature**, indeed especially then. Hold the attribute for checking only. By-group rates are the only evidence that can show whether proxies are carrying it into decisions.

**Worked example: district as a proxy for income (simulation anchored on official medians, seed 1263).** Block 12.6-b simulates 3,600 residents, 200 in each of the 18 districts. Each resident's income is drawn around their district's **official 2025 median** from `hk_district_profile_2016_2025.csv`. The district medians are real; the individual residents are synthetic.
1. *The proxy feature:* each resident's district median, the only thing a model learns from "district".
2. *Recoverability:* that single feature correlates with residents' log income at r = 0.330.
3. *A quick proxy check:* classify residents as above or below the overall median income using district alone. Accuracy is 0.618, against 0.50 for guessing.
4. *Read it:* dropping income from a model does not stop it using income information that arrives through district. The model is "unaware" of income only on paper.

```r
# 12.6-b  Proxy check: how much income information does district carry? (synthetic residents, official medians, seed 1263)
d <- read.csv("hk_district_profile_2016_2025.csv"); nrow(d)                    # 18 districts
set.seed(1263)
res <- data.frame(district = rep(d$district_en, each = 200),
                  dmed = rep(d$median_monthly_hh_income_hkd_2025, each = 200))
res$income <- round(exp(log(res$dmed) + rnorm(nrow(res), sd = 0.55)))            # residents vary around their district median
res$high <- as.integer(res$income > median(res$income))
dist_rate <- tapply(res$high, res$district, mean)                                # proxy model: district's share of high earners
pred <- as.integer(dist_rate[res$district] > 0.5)
c(n = nrow(res), r_proxy_logincome = cor(log(res$dmed), log(res$income)),
  proxy_accuracy = mean(pred == res$high), guess = 0.5)
```
`OUTPUT 12.6-b — executed by Muse (R 4.3.3): n = 3,600, r = 0.330, proxy accuracy 0.618 (guess 0.50)`
*(Synthetic teaching data anchored on the 18 official district medians. Claims describe the simulation, not Hong Kong households.)*

**Where you meet it: a name acting as a proxy.** In a field experiment, researchers sent fictitious résumés to real job advertisements in Boston and Chicago (Bertrand & Mullainathan, 2004). Experience, education and other attributes were assigned at random. Each résumé was then randomly given a first name that a survey had confirmed would be read as signalling race and sex, such as Lakisha or Greg. Because everything else was randomised, the name was the only systematic difference.
- *The design licenses a causal reading:* the name was **assigned**, so a difference in callback rates estimates the effect of the name signal on employers' responses.
- *The result:* résumés with names read as White received callbacks at a rate roughly **50% higher** than those with names read as Black. That is a **relative** comparison: if one rate is r, the other is about 1.5r. It is not 50 percentage points.
- *The proxy lesson:* race was never written on the résumé, yet a first name let it in. A model trained on past hiring decisions could learn the same proxy from names alone.

*Translating the mechanism, not the numbers.* The same logic applies to hiring in Hong Kong: a name, a district of residence or any field correlated with a protected characteristic can act as a proxy in a model trained on past decisions. No callback rates are quoted for Hong Kong here. A local figure would need its own field study, design and cited result.

> **Picture it.** Removing the sensitive attribute while keeping its proxies is removing a name badge but keeping the uniform: everyone can still tell. *Where the picture breaks:* some uniforms also carry useful, legitimate information. The question is not only whether the information is there, but what the model does with it, which only by-group outcomes reveal.

**Where you meet it.** Car insurance priced by district can reproduce income differences. CV screeners have learned from words associated with one gender, such as the name of a women's sports club.

**Try 1.** A model excludes age but includes "years since graduation". Proxy?
*Answer:* Almost certainly. Years since graduation tracks age closely, so age can be recovered. Run the proxy check and audit outcomes by age group.

**Check yourself.** Fairness through unawareness fails because of: (a) target leakage; (b) a small sample; (c) random seeds; (d) proxy variables.
*Answer:* (d).

**In one minute.** Proxies stand in for the sensitive attributes you removed, so unawareness does not work while they remain. Check recoverability as a prediction problem, keep it distinct from VIF, and audit outcomes by group with the attribute held for checking only. Next: when today's decisions manufacture tomorrow's data.

### 12.6.4 Feedback Loops

A district gets fewer loans because a model rates it risky. Fewer loans mean fewer repayments recorded, and the model is "confirmed", although it manufactured the evidence itself.

**The idea.** In a **feedback loop**, the model's decisions change the data used to retrain it, amplifying initial differences.
- **The engine is selective observation.** You only observe repayment for people given loans, so rejected applicants never get to prove the model wrong. You only record crime where you patrol, so unpatrolled areas look artificially quiet. Missing outcomes are not neutral: they are missing *because of* the decision.
- **Small initial bias can grow**, and the model looks ever more confirmed, because each round's data were filtered by the previous round's beliefs. Rising confidence here is a warning sign, not reassurance.
- **Breaks must inject evidence the loop cannot generate itself:** random exploration (deliberately approving some uncertain cases), outcome tracking for rejected cases where possible, and periodic independent audits using data collected outside the model's own decisions.

**Worked example: ten retraining rounds (simulation, seed 1264).** Two districts, A and B, have **identical true repayment rates** (85%). The lender starts by approving 60% of applicants from A and 55% from B. Each round, the model sees repayment only for approved applicants, and its estimate for a district is shrunk towards a cautious prior in proportion to how little it has observed there. Next round's approval rate follows the estimate.
1. *Round 0:* approval 60% (A) against 55% (B), a gap of 5 points.
2. *Round 10:* approval 68.7% (A) against 46.3% (B), a gap of 22.3 points.
3. *Nothing about the borrowers differed.* The gap grew because the model learned least about the district it already approved least.
4. *Exploration damps it:* rerunning with 10% of decisions made at random, so that some evidence arrives regardless of the model's beliefs, gives a round-10 gap of 16.5 points.

The interactive and this worked example run the same simulation.

[WIDGET: approval rates by district over 10 rounds; "Next round" and "Reset"; exploration toggle — from block 12.6-c (seed 1264) — Muse fix pass]

```r
# 12.6-c  Feedback loop: equal true repayment, unequal approval that grows (simulation, seed 1264)
set.seed(1264)
loop <- function(explore = 0, rounds = 10, n = 1000, true = 0.85, prior = 0.60, k = 200) {
  appr <- c(A = 0.60, B = 0.55); out <- matrix(NA, rounds + 1, 2, dimnames = list(0:rounds, c("A", "B")))
  out[1, ] <- appr
  for (r in 1:rounds) {
    est <- sapply(seq_along(appr), function(i) {
      seen <- rbinom(1, n, appr[i]); repaid <- rbinom(1, seen, true)
      (repaid + k * prior) / (seen + k) })                                   # shrunk towards a cautious prior
    appr <- pmin(0.95, pmax(0.05, (1 - explore) * (appr + 2 * (est - mean(est)) ) + explore * 0.5))
    out[r + 1, ] <- appr }
  out }
no_exp <- loop(); with_exp <- loop(explore = 0.10)
round(no_exp, 3)
round(with_exp, 3)
c(gap_round0 = 100 * diff(rev(no_exp[1, ])), gap_round10 = 100 * diff(rev(no_exp[11, ])),
  gap_round10_explore = 100 * diff(rev(with_exp[11, ])))
```
`OUTPUT 12.6-c — executed by Muse (R 4.3.3): round 10 A 0.687, B 0.463, gap 22.31; with 10% exploration gap 16.49 (code corrected — position indexing, see Part D)`
*(Illustrative simulation with a documented mechanism. It shows how a loop can amplify a gap; it does not measure any real lender.)*

> **Picture it.** A feedback loop is a microphone too close to its own speaker: a tiny sound is amplified into a howl. *Where the picture breaks:* moving the microphone, with independent data, breaks the loop. Turning up the volume, with more of the same data, makes it worse.

**Where you meet it.** Predictive patrol tools that send officers back to the same neighbourhoods, which then generate more recorded incidents (Ensign, Friedler, Neville, Scheidegger & Venkatasubramanian, 2018). Recommender systems: videos shown more get more clicks, so they are shown even more.

**Try 1.** How could a lender collect unbiased repayment data without a feedback loop?
*Answer:* Approve a small random share of applicants it would otherwise reject, within a responsible limit, and track their outcomes. Then commission independent audits on data the model did not filter.

**Check yourself.** A feedback loop arises when: (a) model decisions change the data used for future training; (b) data are missing completely at random; (c) n is large; (d) features are scaled.
*Answer:* (a).

**In one minute.** Model decisions shape the data used to retrain the model. Small gaps can grow while the model looks ever more confirmed. Explore deliberately and audit independently. Four routes to unfairness are now named; next, the audit lab judges a fairness claim with numbers in hand.

**Where this goes next.** 12.7 (the fairness audit), 14.3.1 (the capstone report), and back to 2.5.1 (selection, undercoverage, non-response, response and measurement bias), 2.7.3 (re-identification and small cells), 9.7.3 (the district correlation) and 11.3–11.4.
*Reading:* Buolamwini, J. & Gebru, T. (2018), "Gender Shades: Intersectional Accuracy Disparities in Commercial Gender Classification", *Proc. FAT\* 2018*, PMLR 81:77–91; Obermeyer, Z., Powers, B., Vogeli, C. & Mullainathan, S. (2019), "Dissecting racial bias in an algorithm used to manage the health of populations", *Science* 366(6464):447–453; Bertrand, M. & Mullainathan, S. (2004), "Are Emily and Greg More Employable Than Lakisha and Jamal? A Field Experiment on Labor Market Discrimination", *American Economic Review* 94(4):991–1013; Ensign, D. et al. (2018), "Runaway feedback loops in predictive policing", *Proc. FAT\* 2018*, PMLR 81:160–171; Barocas, Hardt & Narayanan, *Fairness and Machine Learning*, Ch. 1 (feedback loops). Reference only, not reproduced: GUJ §8.4; MDSR §8.6. Course note FS-M8.
*Credits:* the promotion-feedback arithmetic and the résumé-experiment framing are adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (Diez, Çetinkaya-Rundel & Barr; CC BY-SA 3.0) §9.5 (introduction, §9.5.1 and §9.5.5, Example 9.17). This adaptation: CC BY-SA 4.0.
<!-- TOPIC 12.6 END -->

<!-- TOPIC 12.7 START -->
## 12.7 Audit Lab: Equally Accurate, Therefore Fair?

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 5 of 18 · Audit lab · 2 Intermediate*
◀ 12.6 Bias in Data and Models · 12.8 Block D Post-Check (Formative) ▶
**Study time: about 80 minutes** (12.7.1 40 · 12.7.2 30 · AI/workbench 10)

**Companion slides for Topic 12.7 (Audit Lab: Equally Accurate, Therefore Fair?):** [slides (PDF)](slides/topics/W12/T12_7/main.pdf) · [self-study version with answers (PDF)](slides/topics/W12/T12_7/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/hKq_TUqaU0g)

An AI assistant drafts:

> *"The tool is equally accurate in both groups (0.89 vs 0.90), therefore fair."*

Your job is to audit that sentence, not admire it. The session takes 75 minutes:
- **5** reading the AI claim;
- **15** counting rows, blanks, units and groups;
- **20** recomputing the key numbers;
- **10** on sources and scope (what does the design allow?);
- **20** writing the five-line memo;
- **5** self-marking with the rubric.

> **Dataset banner — synthetic teaching data (known parameter).** `fairness_screen.csv`: 1,000 students in each of two groups, with columns `group`, `at_risk` (true status) and `flagged` (the tool's output). Generated for FlippedStat by block 12.7-a (seed 1271) from the design in the README: sensitivity 0.85 and specificity 0.90 in both groups, base rates 20% (A) and 5.3% (B). Because the design is known, you can check whether the file recovers it. Claims describe this file, not any real tool or group.

### 12.7.1 Design Figures Versus File Figures

**The idea.** The first step, as in every lab, is to separate **what was designed** from **what the data file happened to produce**.
- The **README gives the design**, the intended truth the simulation was built from: sensitivity 0.85 and specificity 0.90 in both groups, base rates 20% and 5.3%. Per 1,000, that is the table of 12.5.
- The **data file is one finite sample** drawn under that design, so its counts differ slightly by chance, exactly as a sample proportion differs from the population value it estimates.

Three habits follow.
1. **Say whether you report design or file figures.** They answer different questions: the tool as specified, or what this dataset shows, sampling wobble included. A memo that mixes them without labelling either cannot be checked.
2. **Recompute file figures from the four counts yourself**, in R, Python or Excel, not from the AI's rounded summary. The assistant is a drafting companion; the arithmetic in your memo must be arithmetic you have verified.
3. **Do not treat small sample differences as design differences.** With only about 54 at-risk students in Group B, its observed sensitivity carries a standard error of about √(0.85 × 0.15/54) ≈ **0.05**. A file value a few points from 0.85 is ordinary sampling variation, not evidence that the tool behaves differently.

**Worked example: design, then file.**
1. *Design, per 1,000:* A has TP 170, FP 80, FN 30, TN 720; B has TP 45, FP 95, FN 8, TN 852.
2. *File, from block 12.7-a:* A has TP 167, FP 74, FN 41, TN 718; B has TP 45, FP 102, FN 9, TN 844.
3. *File sensitivities:* A 0.803, B 0.833, against 0.85 by design. Group B's differs by 0.017, which is within about two standard errors (≈ 0.10) of the design value.
4. *File accuracies:* A 0.885 and B 0.889 — 0.89 vs 0.89, not "0.89 vs 0.90". The AI's "0.90" is the **design** figure for B (0.897), quoted as if it were the file's: the AI mixed design and file numbers without labelling either, which is exactly habit 1's failure.

```r
# 12.7-a  Generate the audit file from the README design (seed 1271), then recompute everything from the counts
set.seed(1271)
gen <- function(g, n, p, sens = 0.85, spec = 0.90) {
  at_risk <- rbinom(n, 1, p)
  flagged <- ifelse(at_risk == 1, rbinom(n, 1, sens), rbinom(n, 1, 1 - spec))
  data.frame(group = g, at_risk, flagged) }
f <- rbind(gen("A", 1000, 0.20), gen("B", 1000, 0.053))
write.csv(f, "fairness_screen.csv", row.names = FALSE)
by_g <- t(sapply(split(f, f$group), function(d) {
  TP <- sum(d$flagged & d$at_risk); FP <- sum(d$flagged & !d$at_risk)
  FN <- sum(!d$flagged & d$at_risk); TN <- sum(!d$flagged & !d$at_risk); n <- nrow(d)
  c(n = n, TP = TP, FP = FP, FN = FN, TN = TN, base_rate = (TP + FN) / n,
    sensitivity = TP / (TP + FN), SE_sens = sqrt((TP / (TP + FN)) * (1 - TP / (TP + FN)) / (TP + FN)),
    FPR = FP / (FP + TN), PPV = TP / (TP + FP), selection = (TP + FP) / n, accuracy = (TP + TN) / n) }))
round(by_g, 3)
c(selection_ratio = unname(min(by_g[, "selection"]) / max(by_g[, "selection"])))
```
`OUTPUT 12.7-a — executed by Muse (R 4.3.3): file generated (seed 1271); A TP 167, FP 74, FN 41, TN 718, sensitivity 0.803, accuracy 0.885; B TP 45, FP 102, FN 9, TN 844, sensitivity 0.833, accuracy 0.889; selection ratio 0.610`

*Excel route:* a pivot table of `group` × `at_risk` × `flagged` gives the eight counts, and the rates follow from them. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

[WIDGET: two labelled 2 × 2 matrices, design vs file, toggle — Muse fix pass]

**Try 1.** Group B has about 54 at-risk students in a file of 1,000. If the true sensitivity is 0.85, how much could its observed sensitivity vary?
*Hint:* the standard error of a proportion.
*Answer:* SE ≈ √(0.85 × 0.15/54) ≈ 0.05, so values from about 0.75 to 0.95 would not be surprising.

**In one minute.** Label every figure as design or file before comparing groups. Recompute each metric from the four counts yourself. Small differences may be chance, especially where the at-risk count is small. Next: the metrics that accuracy was hiding.

### 12.7.2 Base Rates

**The idea.** By accuracy, sensitivity and specificity, the tool treats the groups almost identically. So why does a flag mean such different things? The answer is already in the counts: **the base rates differ**, 20% against 5.3%.
- PPV is 170/250 = **0.68** in A against 45/140 = **0.32** in B (design).
- Selection rates are 250/1,000 = **25%** against 140/1,000 = **14%**, a ratio of **0.56**.
- These differ **even under identical sensitivity and specificity**, by the screening formula of 12.5.2.

"Equally accurate, therefore fair" is error code **H4**: over-reach, a conclusion beyond what the evidence supports. Equal accuracy is one number out of several, and the impossibility results of 12.5.4 say it cannot settle fairness when base rates differ.

**Worked example: all the metrics, file figures.** From block 12.7-a: accuracy 0.885 against 0.889; sensitivity 0.803 against 0.833; false-positive rate 0.093 against 0.108; PPV 0.693 against 0.306; selection 0.241 against 0.147 (ratio 0.610). The file reproduces the design's pattern: near-equal accuracy and error rates, sharply unequal PPV and selection.

[WIDGET: all metrics by group, grouped bars, design and file toggle — Muse fix pass]

**Check yourself.** The PPV gap here is driven by: (a) different base rates; (b) different sensitivity; (c) different specificity; (d) sample size.
*Answer:* (a).

### The Five-Line Memo (the Deliverable for 12.7)

Marked out of 10. **Line 5 is compulsory**: a memo without a refused claim is incomplete, however good its numbers.

| Line | Points | Pass condition |
|---|---|---|
| 1. What the file contains | 1 | File name, n and the variables are stated |
| 2. What may be missing or biased | 2 | The design limitation is named |
| 3. Recomputed number | 3 | The expression and result can be reproduced |
| 4. Supported claim | 2 | The claim stays inside the recomputed evidence |
| 5. Refused claim | 2 | The unsupported claim is refused, with the reason |

**Model memo** (design figures; the file figures from 12.7-a go in brackets in a student's memo).
1. `fairness_screen.csv` holds true at-risk status and the tool's flag for 1,000 students in each of two groups, A and B.
2. Synthetic file drawn from a stated design, so its counts differ from the design by chance; Group B has only about 53 at-risk students, so its sensitivity carries an SE of about 0.05. Base rates differ sharply, 20% against 5.3%.
3. Sensitivity 170/200 = 0.85 and 45/53 = 0.85; false-positive rate 80/800 = 0.10 and 95/947 = 0.10; PPV 170/250 = 0.68 and 45/140 = 0.32; selection 25% and 14% (ratio 0.56); accuracy 0.890 and 0.897.
4. Sensitivity and false-positive rate are equal (0.85, 0.10); PPV is 0.68 vs 0.32 and selection 25% vs 14%.
5. Refused: "equally accurate, therefore fair" (H4). Equal accuracy does not show the tool is fair. Fairness depends on which errors matter, and with unequal base rates it cannot in general be satisfied on all metrics at once. The choice of criterion is for the stakeholders who bear the errors.

Line 4 reports the equal metrics and the unequal ones in the same breath, so no reader can mistake a partial equality for overall fairness. Line 5's refusal is not evasiveness: it is the accurate statement, and it tells decision-makers exactly which judgement remains theirs.

[WIDGET: memo self-mark rubric — Muse fix pass]
[WIDGET: count-and-recompute panel, base-rate sliders A and B — Muse fix pass]

**In one minute.** Separate design figures from file figures and recompute from the counts. Equal accuracy, and even equalised odds, coexist with unequal PPV and selection whenever base rates differ. Refuse "equally accurate, therefore fair" (H4), report every metric by group, and leave the values decision to stakeholders. Next: a short post-check measures what the whole block has changed.

**Where this goes next.** 12.8 (the Block D post-check), 13.2.1 (three tools audit the same analysis), 14.3.1 (the capstone report).
*Reading:* course material only.
<!-- TOPIC 12.7 END -->

<!-- TOPIC 12.8 START -->
## 12.8 Block D Post-Check (Formative)

*Module 5: Correlation, Regression and Prediction · Topic 23 of 23 · Assessment (formative) · 1 Fundamental*
◀ 12.7 Audit Lab: Equally Accurate, Therefore Fair? · 13.1 How Generative AI Fails at Statistics ▶
**Study time: about 75 minutes** (12.8.1 50 · AI/workbench 10 · fixed 10-item check 15)

**Companion slides for Topic 12.8 (Block D Post-Check (Formative)):** [slides (PDF)](slides/topics/W12/T12_8/main.pdf) · [self-study version with answers (PDF)](slides/topics/W12/T12_8/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

Block D ends where it began, with a check. In Week 9 (9.6) you took a pre-check before any regression was taught. This post-check uses the same item types with fresh surface details, so that **change, not test difficulty**, is what you measure. Work it **without notes or AI**.

The session takes 15 minutes: **11** attempting the items, **3** reviewing the feedback for each item, and **1** noting your revision targets.

### 12.8.1 Post-Check

**The idea.** Compare item types, not only totals. Each pair below names a confusion this block set out to repair:
- **slope versus R²** (10.3.5);
- **adjusted versus simple associations** (11.1, 11.3);
- **accuracy versus its baseline** (12.3, 12.4);
- **fairness metrics by group** (12.5, 12.7).

Then **tag every miss by the lesson it came from**, and revisit your two most-tagged lessons, actively, before the capstone weeks.

**Worked example: read your gain.**
1. *Gain = post − pre,* for the total and for each item type.
2. *Tag misses by lesson,* so that revision targets ideas rather than scores.
3. *Revisit two lessons* before the capstone weeks (14.1).

[WIDGET: pre → post slope chart, synthetic cohort, mean 4.8 → 7.2 — Muse fix pass]
*Dataset banner:* synthetic teaching data, generated for FlippedStat with a fixed seed. Each line is one invented learner, joining pre-check to post-check. A steep climb from a low start shows ideas repaired, and that matters more than where the line began. The cohort is a mirror, not a league table.

### Audit This Output (Formative Companion)

*This structured task is paired with the Module 5 post-check. It is formative practice: not graded, not counted, and its model answer is on this page. Never reuse it as a secure test.*

> **Dataset banner — synthetic teaching data (known parameter).** `sleep_diary.csv`: one student's 100-day diary of hours slept and next-day tiredness rating (0–100), generated for FlippedStat with seed 1012 (10.2, 11.1). By construction, tiredness falls with sleep. Claims describe this file.

**Flawed output.** A Python fit of tiredness on sleep reports

$$
\widehat{\text{tired}}=112.83-8.71\times\text{sleep},
$$

and the AI report concludes: *"each extra tiredness point buys 8.71 hours of sleep"*, and *"after zero sleep, tiredness would be 112.83"*. (The coefficients are R-verified in Week 11, block 11.4-a: 112.832 and −8.710.)

**Your audit, in C.R.O.S.S. order.** Write it before you open the model answer.
- **C**ount the rows, groups and missing codes.
- **R**ecompute the headline number yourself.
- Check it in an **O**ther tool (R, Python and Excel are equal routes; none is primary).
- Apply the **S**tatistical principles the design dictates.
- State the **S**ources and scope that the corrected conclusion can honestly cover.

**Model answer.**
- *Count.* 100 days, one row per day, no missing values (block 12.8-a confirms). Sleep runs from 4.5 to 9.4 hours.
- *Recompute.* `lm(tired ~ sleep)` gives intercept 112.83 and slope −8.71 tiredness points per hour of sleep. The numbers are right.
- *Other tool.* Excel `=SLOPE()` and `=INTERCEPT()` on the same columns should agree.
- *Statistical principles: the slope was read backwards.* −8.71 is tiredness points **per hour of sleep**: each extra hour of sleep is associated with tiredness about 8.7 points lower. It is not hours of sleep per tiredness point. Running the regression the other way is a different line (10.8.3): sleep on tiredness gives a slope of −0.088 hours per point, not 1/8.71 = 0.115, and the two slopes multiply to r² = 0.768.
- *Statistical principles: the intercept was extrapolated.* 112.83 is the fitted value at zero sleep, far outside the observed range and **above the 100-point ceiling of the scale**. It positions the line and describes no real night (10.2.3, 10.2.4).
- *Sources and scope.* One student's diary over 100 consecutive days, observational and synthetic. The corrected statement: "In this diary, each extra hour of sleep was associated with next-day tiredness about 8.7 points lower, within the observed range of 4.5 to 9.4 hours." It describes this one student, not students in general, and makes no claim about zero sleep.

```r
# 12.8-a  Verification: count, recompute, reverse the regression, check the range (sleep diary, seed 1012)
diary <- read.csv("sleep_diary.csv")
c(n = nrow(diary), missing = sum(!complete.cases(diary)), min_sleep = min(diary$sleep), max_sleep = max(diary$sleep))
m  <- lm(tired ~ sleep, data = diary); coef(m)                         # expect 112.83, -8.71
mr <- lm(sleep ~ tired, data = diary)
c(reverse_slope = unname(coef(mr)[2]), reciprocal = unname(1 / coef(m)[2]),
  product = unname(coef(m)[2] * coef(mr)[2]), r2 = cor(diary$sleep, diary$tired)^2,
  fitted_at_zero = unname(coef(m)[1]), scale_max = 100)
```
`OUTPUT 12.8-a — executed by Muse (R 4.3.3): n = 100, no missing, sleep 4.5–9.4; fit 112.832 − 8.710 × sleep; reverse slope −0.0882, r² 0.7679`

### The 10-Item Check (Formative)

Your score is feedback for you, not assessment evidence. The check is a **fixed set of 10 items**, the same for every learner: **8** on Block D topics from Weeks 10, 11 and 12, and **2** fixed items on refusing an unsupported claim. A second attempt therefore measures your progress on identical items. *(Fixed sourced check: the source's displayed ten items, reproduced with answers.)*

[WIDGET: fixed 10-item check — Muse fix pass]

| # | Item | Answer |
|---|---|---|
| Q1 | Label bias means… | The recorded outcome systematically differs from the true outcome |
| Q2 | Which design balances unmeasured confounders? | Random assignment |
| Q3 | A plan should be written… | Before analysis |
| Q4 | With 5 faculties you need… dummies | 4 |
| Q5 | Recall answers… | Of real cases, how many were flagged? |
| Q6 | A strong predictor shows… | That it carries information about the outcome |
| Q7 | The slopes of y-on-x and x-on-y multiply to… | r² |
| Q8 | In simple regression, F equals… | t² |
| Q9 *(fixed)* | AI: "The survey of 300 gym members shows HK adults exercise 5 hours a week." Accept? | Refuse: the sample does not represent HK adults |
| Q10 *(fixed)* | AI: "Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning." Accept? | Refuse: an association from observational data; temperature confounds |

**In one minute.** The post-check uses the same item types as Week 9's pre-check, so gains can be read as learning. Tag misses by lesson, and revisit your two most-tagged lessons before the capstone. Block D closes here. You can now fit a line, adjust it, validate it, compare it with a baseline and ask whom it serves. Next week, the auditor's target becomes the AI assistant itself.

**Where this goes next.** 13.1 (how generative AI fails at statistics), 13.1.1 (error codes H1 to H6 consolidated), 14.1.1 (inference or modelling from at least two blocks).
*Reading:* course material only, no textbook reading.
<!-- TOPIC 12.8 END -->


---

# Part B — Word Counts and Study Time

**Word-count method (as in W9–W11):** a Python whitespace split on each topic's text. Code, tables, output lines and widget placeholders are included; HTML comment markers are excluded. Extension = text between the EXT markers.

| Topic | Core | Extension | Total | Source words | Source header (min) | Draft header (min) |
|---|---|---|---|---|---|---|
| 12.1 Prediction Versus Explanation | 2,360 | 0 | 2,360 | 3,701 | 53 | 120 |
| 12.2 Validation and Leakage | 3,139 | 265 | 3,404 | 5,094 | 85 | 155 |
| 12.3 Baselines and Metrics | 2,466 | 0 | 2,466 | 4,481 | 65 | 135 |
| 12.4 Audit Lab: 98% Accurate | 1,374 | 0 | 1,374 | 2,643 | 25 | 70 |
| 12.5 Fairness Definitions | 2,406 | 0 | 2,406 | 4,279 | 65 | 130 |
| 12.6 Bias in Data and Models | 3,556 | 0 | 3,556 | 5,236 | 58 | 175 |
| 12.7 Audit Lab: Equally Accurate, Therefore Fair? | 1,540 | 0 | 1,540 | 2,094 | 22 | 80 |
| 12.8 Block D Post-Check (Formative) | 1,157 | 0 | 1,157 | 1,436 | 7 | 75 |
| **Week 12** | **17,998** | **265** | **18,263** | **28,964** | **380** | **940** |

## Study-time basis (chapter note)

The confirmed W7–W11 core-path basis is applied per subtopic:
- core-path words are read at **25 words per minute**;
- excluded are **only** practice answers and hints, and Extension boxes;
- code, output lines, equations, tables and counterpart lines **stay** in the count;
- **+2 minutes** per core practice item (Try, Check yourself and Sort tasks);
- **+3 minutes** per core R block;
- **+10 minutes** per topic for AI and workbench work;
- each subtopic is rounded to the nearest 5 minutes.

Two conventions, as in W11:
- Topic-intro prose and any intro R block (12.5-a) are assigned to the first subtopic.
- Non-numbered sections after the last subtopic (the memos, the 12.8 audit companion and the 10-item check) are counted in the last subtopic.

Counting convention (as in W11 C8): header lines are included in the subtopic word counts. 12.2.2 sits exactly on the 37.5 rounding boundary (exact 37.68 by Muse's recount vs 37.4 implied by Part B — a 7-word counting difference), so its header is retained at 35 as stated; the week total is 940.

The fixed 10-item check in 12.8 gets **+15 minutes**, as in 9.5/9.6/11.8.

| Subtopic | Basis words | Core items | Core R blocks | Minutes |
|---|---|---|---|---|
| 12.1.1 | 1,002 | 3 | 1 | 50 |
| 12.1.2 | 596 | 2 | 0 | 30 |
| 12.1.3 | 635 | 3 | 0 | 30 |
| 12.2.1 | 729 | 2 | 1 | 35 |
| 12.2.2 | 760 | 2 | 1 | 35 |
| 12.2.3 | 774 | 3 | 1 | 40 |
| 12.2.4 | 739 | 2 | 1 | 35 |
| 12.3.1 | 561 | 2 | 1 | 30 |
| 12.3.2 | 485 | 3 | 0 | 25 |
| 12.3.3 | 793 | 2 | 1 | 40 |
| 12.3.4 | 556 | 2 | 1 | 30 |
| 12.4.1 | 370 | 1 | 0 | 15 |
| 12.4.2 | 214 | 1 | 0 | 10 |
| 12.4.3 | 744 | 1 | 1 | 35 |
| 12.5.1 | 779 | 2 | 1 | 40 |
| 12.5.2 | 515 | 2 | 1 | 30 |
| 12.5.3 | 372 | 2 | 0 | 20 |
| 12.5.4 | 663 | 2 | 0 | 30 |
| 12.6.1 | 660 | 2 | 0 | 30 |
| 12.6.2 | 913 | 3 | 1 | 45 |
| 12.6.3 | 969 | 2 | 1 | 45 |
| 12.6.4 | 901 | 2 | 1 | 45 |
| 12.7.1 | 843 | 1 | 1 | 40 |
| 12.7.2 | 669 | 1 | 0 | 30 |
| 12.8.1 | 1,157 | 0 | 1 | 50 |

**Result: 120 / 155 / 135 / 70 / 130 / 175 / 80 / 75 = 940 minutes**, against the source's 380. The rise has the same causes as in W9–W11:
- the source headers were designed allocations;
- 16 core R blocks are now written where the source had two (both 12.2).

The session plans (12.4: 60 min; 12.7: 75 min) describe the lab session and sit alongside the headers, as in W11.

**Length flags (core above ~2,500 words; recorded, not trimmed):**
- **12.2: 3,139.** Four subtopics, four R blocks; the Python split already sits in an Extension.
- **12.6: 3,556.** Four subtopics, three R blocks, and five cited studies.

No duplication or filler was moved into Extensions.

---

# Part C — Verification Record

| Item | Status | Basis |
|---|---|---|
| Five scores (MAE 4.0, RMSE 4.24, baseline 8.66) | Hand-checked (0.C); R block written | 12.1-a, 12.3-c |
| Polynomial (4.48 / 4.38 / 3.24 / 1.92 / 24.66; seed-61 draw 0.433 / 0.373) | **W11 R-verified** (block 11.5-d); see F-1 | W11 R outputs |
| Dropout lab counts and metrics | Hand-checked (0.C) | 12.2-d, 12.3-a, 12.4-a |
| Fairness design table | Hand-checked (0.C) | 12.5-a, 12.5-b |
| Seed-71 confusion interactive; seed-11 MTR draw | Source widget draws, labelled; arithmetic checked | — |
| Holdout, CV, grouped split, threshold sweep, proxy, feedback loop, fairness file | **Filled from Muse's R outputs** (`W12_R_OUTPUTS.txt`); seeds 1221, 1, 1223, 1233, 1263, 1264, 1271 | 12.2-a/b/c, 12.3-b, 12.6-b/c, 12.7-a |
| Python CV split (Extension) | Copilot's run on the build's lab rows; matches the source table exactly | Python Route 12.2 |
| Diary fit 112.83 − 8.71 × sleep | **W11 R-verified** (block 11.4-a); reverse slope −0.088, range 4.5–9.4, r² 0.768 | 12.8-a |
| Promotion arithmetic (ratio 4) | Hand-checked | 12.6-a |
| Citations | COMPAS (Angwin et al., ProPublica 2016); Chouldechova 2017 "Fair Prediction with Disparate Impact: A Study of Bias in Recidivism Prediction Instruments", *Big Data* 5(2):153–163; Kleinberg et al. 2017 ITCS 2017, LIPIcs 67, pp. 43:1–43:23; Buolamwini & Gebru 2018 "Gender Shades: Intersectional Accuracy Disparities in Commercial Gender Classification", PMLR 81:77–91; Obermeyer et al. 2019 *Science* 366(6464):447–453; Bertrand & Mullainathan 2004 "Are Emily and Greg More Employable Than Lakisha and Jamal? A Field Experiment on Labor Market Discrimination", *AER* 94(4):991–1013; Ensign et al. 2018 PMLR 81:160–171; Kaufman et al. 2012 "Leakage in Data Mining: Formulation, Detection, and Avoidance", *ACM TKDD* 6(4), Article 15, pp. 1–21. **Bibliographic details web-verified by Muse, 2026-12-16 (audit §9).** | — |
| Placeholder count | **68 ⟦R…⟧ marks in Part A — all filled in v2; 0 remain** | — |

# Part D — Execution Record (all executed by Muse, R 4.3.3, 16 Dec 2026)

**16 R blocks, all core:** 12.1-a; 12.2-a, b, c, d; 12.3-a, b, c; 12.4-a; 12.5-a, b; 12.6-a, b, c; 12.7-a; 12.8-a.

**12.6-c code corrected in v2** (audit C1): `sapply(names(appr), ...)` → `sapply(seq_along(appr), ...)` — `pmin`/`pmax` drop the names, so the loop broke from round 2; re-run exit 0 (full verbatim record in `W12_R_OUTPUTS.txt`, appendix).

| Needs | Blocks |
|---|---|
| `revision_quiz.csv` (W10 course file) | 12.2-a, 12.2-b |
| `hk_district_profile_2016_2025.csv` (columns `district_en`, `median_monthly_hh_income_hkd_2025`, as confirmed in W11) | 12.6-b |
| `sleep_diary.csv` (W10 seed-1012 file; regenerate with W10 block 10.2-d if absent) | 12.8-a |
| Self-contained (counts or seeded simulation) | 12.1-a, 12.2-c, 12.2-d, 12.3-a, 12.3-b, 12.3-c, 12.4-a, 12.5-a, 12.5-b, 12.6-a, 12.6-c, 12.7-a (writes `fairness_screen.csv`) |

All blocks are independent. 12.2-c is the slowest (a base-R 1-nearest-neighbour loop over 1,000 rows), but it should finish in seconds.

---

# Part E — Open Items and Change Notes

| # | Item | Owner |
|---|---|---|
| E-1 | **DONE in v2:** all 68 ⟦R⟧ placeholders filled from Muse's R output (audit §8); 0 remain. The three descriptive ones read: 12.7.1 "within" (0.017 < two SEs ≈ 0.10); 12.3.3 "752 extra false alarms" (753 − 1 at default 0.50); 12.2.2 "gain 0.28" (7.66 − 7.38). | Muse |
| E-2 | **DONE in v2 — F-1 confirmed:** W11 finalised figures used (4.48 / 4.38 / 3.24 / 1.92 / 24.66); the plan's 3.53 / 4.01 / 2.73 are the frozen source's different simulation (plan error, audit §4.1). No change. | Muse |
| E-3 | **DONE in v2 — confirmed:** the accepted W11 E-2 sleep diary (seed 1012), simple fit 112.83 − 8.71 × sleep from W11 block 11.4-a, is the replacement for the source's one-predictor parenthood fit; no parenthood number survives in the lesson text. | Muse |
| E-4 | **DONE in v2 — accepted:** one-run resolutions for Flags 3, 4, 5 and 11 (Part 0.B), seeds 1, 1223, 1264, 1233; all four reproduce in R (audit §1.2). The 12.3.3 task is reworded to "highest threshold with recall ≥ 0.70". | Muse |
| E-5 | **DONE in v2 — accepted:** 12.8 fixed check is source Draw 1 (seed 208) verbatim; the "79 items in 22 topics" claim is not used (countable pool is 63, audit §4.2); no items invented. The draw-pool decision for Weeks 10–12 remains Muse's / Kan's (plan Flag 10). | Kan / Muse |
| E-6 | **DONE in v2 — approved:** 12.7 generated file `fairness_screen.csv` (seed 1271) and 12.6.3 proxy simulation (seed 1263) — synthetic files with documented seeds, figures R-verified (audit §1.2–§1.3). | Muse |
| E-7 | **DONE in v2 — kept:** one optional Python Route box (12.2.2), a different-split cross-check that reproduces the source table; numbers independently verified (audit §1.2). No further boxes. | Muse |
| E-8 | **Tiers:** every source subtopic stays core; no Extension subtopics. 12.5.1–12.5.4 and 12.7.1–12.7.2 are Intermediate in the source and stay so. | Record |
| E-9 | **Navigation (Flag 1):** headers follow study order (12.4 ▶ 12.5; 12.5 ◀ 12.4; 12.7 ▶ 12.8; 12.8 ◀ 12.7 ▶ 13.1). The frozen site's module-split jumps are not reproduced. | Record |
| E-10 | **Title (Flag 13):** rendered title "Block D Post-Check (Formative)" used; INVENTORY says "Block D post-check". | Record |
| E-11 | **DONE in v2:** all eight citations web-verified by Muse, 2026-12-16 (audit §9); six title completions applied (C3). | Muse |
| E-12 | **No Week 12 quiz bank,** and no items invented (Flag 14). | Record |
| E-13 | **Length:** 12.2 and 12.6 cores exceed ~2,500 words (Part B). Recorded, not trimmed. | Record |
| E-14 | **v2 fix pass (Muse, 16 Dec 2026):** audit C1–C6 applied; all 68 placeholders filled; 12.6-c code corrected (position indexing) and re-run (exit 0); OUTPUT lines carry executed summaries (R 4.3.3); full verbatim record in `W12_R_OUTPUTS.txt`. No Copilot round. | Muse |

**Finalised v2: all eight topics, 12.1 to 12.8, in study order. 0 placeholders remain.**
