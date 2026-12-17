# FlippedStat v12.x — Elective E1 FINAL v2: Research Design: Experiments, Surveys and Robust Comparisons

**Prepared for:** Muse (Architect, task organiser and auditor). **Drafted by:** Copilot (Brain and content writer). **Date:** 16 December 2026 (HKT).
**Status:** FINAL v2. Not for publication. The live site (v11.33) stays frozen and untouched. Kan is Director; publishing and release decisions are his alone.
**Governing documents:**
- Muse's E1 instruction message (16 Dec 2026), which stands in for the chapter plan. **`E1_CHAPTER_PLAN.txt` did not arrive** (see 0.A).
- `E1_FROZEN_SOURCE_EXTRACT.txt` (376,748 bytes, SHA-256 aa4bdde2…9006).
- The whole frozen build, rejoined from two chunks (23,883,588 bytes, SHA-256 cc9072a1…0e18).
- `W14_FINALISED_v2.md` and the W9–W14 finalised texts, the authority for returning figures and conventions.

The source is raw material only. No source sentence is carried over.
**Study order = numbering order:** Module 8 post-check → E1.1 → E1.2 → … → E1.16 → E2.1.

---

## Part 0 — Pre-drafting checks

### 0.A Files

Seven attachments arrived and verified (Part 0 table in the reply). **`E1_CHAPTER_PLAN.txt` was not among them**, so "Flags 1–23" are known only as your message restates them. Please resend it and I will reconcile anything the message does not cover.

### 0.B The plan, confirmed back in my own words

- **Arc.** How do you design a study so its answer means something, and how do you tell when it does not?
  - **Experiments (E1.2–E1.7):** the elements of a design, randomisation, replication and blocking, ANOVA for designed experiments, factorial designs, repeated measures and online tests, then power.
  - **Measurement (E1.8–E1.12):** questionnaire wording and Likert data, reliability and validity, sampling designs, non-response and weighting, rank-based tests.
  - **Discipline (E1.13–E1.16):** protocols and deviations, a Copilot design lab, the four-classroom audit, the post-check and memo.
- **Thread.** *"The check is the work: name the error, log the run, show the rows"*, applied before the data exist.
- **Recurring examples.**
  - **Four classrooms:** student-level t 5.60 against class-level Welch t 2.53, p 0.20; ICC ≈ 0.62, DEFF 6.58, effective n 6.1.
  - **Blocked fertiliser:** F 14.06, p 0.0054 from the raw data (not 14.02 from rounded bench means); contrast t(6) = 4.59, p 0.0037.
  - **Reaction times:** Mann–Whitney U = 1, exact p 0.00031 and normal approximation 0.00136, both reported with their method; rank-biserial 0.97.
  - **Reliability and surveys:** α = 0.795; DEFF 1.95 → effective n 205; weighting 3.72 → 3.60; sizing 601 → 1,082 → 1,804.
  - **One-run resolutions:** power, peeking and Likert means each come from one recorded run or one fixed table.
- **Handovers.** Honoured, as built on rather than re-taught:
  - 14.6 → E1.1 (the post-check pattern opens the electives);
  - the 693-minute register figure (recorded in Part B);
  - 13.5 / 14.1 → E1.15 (audit pattern, unit of analysis), with the 12.6.2 ecological thread;
  - 11.7.1 → E1.13 (deviation log at the design stage);
  - no quiz items invented, and neither draw-pool claim used.
- **Excluded-textbook position.** Decision C applied in full: no excluded-textbook material anywhere, and the workbench rebuilt in R (see 0.C for what that meant for the datasets).

### 0.C Decision C: what was replaced, and one point to confirm (E-2)

The source's workbench datasets that come from the excluded textbook are **Dr Chico's two tests** (`chico.csv`), **Broca's aphasia tasks** (`broca.csv`), the **clinical trial** (`clinicaltrial.csv`, Anxifree/Joyzepam/CBT), the "**awesome**" scores, the **happiness** before/after data, the **AFL margins** and the **parenthood** panel. Following the W10/W11 precedent (excluded-textbook examples replaced, not credited), all are replaced or removed:

| Source panel | Draft | Seed |
|---|---|---|
| Chico paired t (E1.6.1) | `two_quizzes.csv`, 20 students, true gain 1.5 | 1601 |
| Broca RM-ANOVA and Friedman (E1.6.1) | `three_tasks.csv`, 12 students × 3 tasks | 1602 |
| Clinical-trial factorial (E1.5) | `revision_factorial.csv`, format × setting, 5 per cell, known interaction | 1501 |
| Awesome Mann–Whitney (E1.12.2) | Dropped: the reaction-time example (FlippedStat's own) already carries U | — |
| Happiness signed-rank (E1.12.2) | `stress_before_after.csv`, 10 students | 1222 |
| Clinical-trial Kruskal–Wallis (E1.12.2) | `tutorial_ratings.csv`, 3 formats × 12, ordinal | 1223 |
| AFL descriptive panels (×3) and duplicated clinical one-way panels | **Removed as orphans** | — |
| Parenthood recompute panel (E1.4.2) | **Restored in v2** as a short Extension panel on the W11 E-2 diary fit (112.83 − 8.71 × sleep); the original parenthood numbers stay deleted. | — |

**E-2, decided.** Your message lists "Chico paired t = 6.43" among the recurring numbers to use. Decision C, as applied in W10/W11, replaces the excluded textbook's data, so 6.43 and the Chico panel do not appear; the paired-t point is taught by the synthetic `two_quizzes.csv` (seed 1601) and the student-vs-classroom contrast by E1.15. The parenthood panel is restored in v2 as a short Extension panel in E1.4.2 on the W11 E-2 diary fit (112.83 − 8.71 × sleep); the original parenthood numbers stay deleted.

### 0.D Python cross-checks (R governs)

| Item | Python | Status |
|---|---|---|
| Four classrooms (rebuilt from the build's own z-vector: class mean + 4z) | student Welch t 5.599, df 36.45, p 2.30e-6; class Welch t 2.530, df 1.22, p 0.202 | MATCH |
| ICC from the 40 rows | 0.6227, so DEFF 6.605 and effective n 6.06 (rounded ICC 0.62 gives 6.58 / 6.08) | F-1 |
| Fertiliser one-way / blocked | F 1.178, p 0.351; F 14.0625, p 0.00544; bench SS 180.33 (rounded means give 181.68) | MATCH |
| Contrast | L 3.75, SE 0.8165, t 4.593, p 0.00372 | MATCH |
| Reaction times (A from the build: 310, 295, 330, 342, 301, 318, 325, 290) | Welch p 0.1187; U = 1; exact p 0.000311; normal (continuity) p 0.001359; B mean 412.75, median 359, trimmed 360.33 | MATCH |
| Power, d = 0.4 | formula 98.1 → 99; t-based n 99.08 → 100; analytic power 0.7997 (n 99), 0.8036 (n 100), 0.508 (n 50) | one R run (E1.7-a) |
| Blood-pressure trial | SE 1.697 / 0.759; power at n = 100 0.424; n for 80% = 251 | MATCH |
| α; sizing; weighting | 0.795; 600.25 → 601 → 1,082 → 1,804; 3.72 → 3.60 | MATCH |

### 0.E Source inconsistencies (as given in your message): one version each

| Issue | Resolution |
|---|---|
| Stale "90 items in 23 topics" (E1.1); unverified "39 items in 14 topics" (E1.16) | Neither used. Both checks are **fixed sourced 10-item checks** (Draw 1, seeds 213 and 267, verbatim), as in 11.8–13.6. |
| Chico 6.48 vs 6.43 | Chico replaced (E-2); neither number used. |
| E1.6.1's two datasets (3.1/3.0 simulated vs Chico) | One file, `two_quizzes.csv` (seed 1601), supplies the worked example; the widget is rebuilt on it. |
| Broca F and Friedman χ² unstated | Replaced file; both computed by block E1.6-b. |
| Peeking 4,000 vs 2,000 | One R run: 2,000 studies, seed 1603 (E1.6-c). The widget is labelled as a draw. |
| Power 79.2% vs 81.8% | One R run (E1.7-a, seed 1701, 2,000 reps at n = 50, 99, 100) plus analytic power; the widget is a draw (seed 7). |
| Likert 3.6/3.8 vs 3.70/3.35 | One illustrative count table (A 3.60, B 3.85), recomputed by E1.8-a. |
| Mann–Whitney exact vs normal | Both reported, each **labelled with its method**; exact preferred at n = 8 with no ties. |
| Blocked 14.06 vs 14.02 | Unrounded raw-data figures (14.06, 0.0054, bench SS 180.3); the rounding trap is explained in the lesson. |
| Effective n "≈ 6" vs "about 6.1" | 6.1 (from ICC 0.62); see F-1. |
| "Where the picture breaks: Where the picture breaks:" | Not reproduced. |
| "IMS Ch.2?" (×3 in E1.2) | Dropped from the reading lines; OIS §1.4 kept. |
| .eq.json (10) vs blackboard (43) | Not used as a count anywhere. |
| E1.11 Think Stats header, no content | No box added: weighting has a one-line hand check, so a Python box would add no new check (the W10–W13 rule). |
| E1.16 nav (C4.1 header / E2.1 footer); "real result of E3" | E1.16 ▶ E2.1; the E3 slip is not reproduced. |
| WHO 2023 64% (E1.14.2) | Kept inside the coding task, **labelled as an invented figure to catch**. |
| Group A reaction times unstated | Stated, from the build's own interactive data, in the dataset banner. |
| VIF boilerplate "1/(1 − r²)" in Ask-AI checklists | Not reproduced. |
| Backward "returns" links | Written as "back to …" links in "Where this goes next". |

### 0.F Flags for Muse

- **F-1 (effective n).** The unrounded ICC on the 40 rows is 0.6227: DEFF 6.60, effective n 6.06. The lesson uses ICC ≈ 0.62, giving 6.58 and **6.1**, as you asked. Block E1.15-a prints the unrounded values, and a one-line note in E1.15.1 says both round to 6.1. Confirmed: 6.1.
- **F-2 (orphans removed).** These are removed rather than moved into Extensions:
  - the AFL panels;
  - the duplicated clinical-trial one-way panels;
  - the parenthood panel — restored in v2 as a short Extension panel in E1.4.2 (see E-2);
  - the "quiet floor / social floor" Kruskal illustration (U = 36, H ≈ 13.56; no data in the extract);
  - the "Go deeper: research design summary" stub.
- **F-3 (illustrative data constructed).** Two tables are **constructed and labelled illustrative**, as the source's were: the Likert counts (E1.8.4) and the week-2 test–retest scores (E1.9.1). Their numbers are recomputed by R, not quoted from the source charts.
- **F-4 (citations).** All seven external citations were **verified online** in this dialogue:
  - Hurlbert (1984), *Ecological Monographs* 54(2): 187–211;
  - Kohavi et al. (2009), *Data Mining and Knowledge Discovery* 18: 140–181;
  - Sullivan & Artino (2013), *JGME* 5(4): 541–542;
  - Kerby (2014), *Comprehensive Psychology* 3: 1, doi 10.2466/11.IT.3.1;
  - Nosek et al. (2018), *PNAS* 115(11): 2600–2606;
  - Chan et al. (2013), SPIRIT 2013, *Annals of Internal Medicine* 158(3): 200–207;
  - OIS 4e (CC BY-SA 3.0).

  Web guides (Pew, PSU STAT 503/506, UN 2008, Price et al., BMJ Statistics Notes, OSE Ch. 18) are cited by title only, with no invented URLs or page numbers.
- **F-5 (study time).** The headers total 1,395 minutes against the register's 693. See Part B.

**Conventions.**
- Every R output line reads `OUTPUT … — executed by Muse (R 4.3.3)`, with the executed summary. Excel lines stay as instruction lines.
- Prose numbers are source-verified (0.D), hand-checked, or R-executed values.
- Widget draws are labelled with their seeds (1, 3, 7, 12).
- Widgets are `[WIDGET … — Muse fix pass]`.
- Extensions sit between `<!-- EXT START -->` and `<!-- EXT END -->`.

---

# Part A — Lesson text, in study order

<!-- TOPIC E1.1 START -->
## E1.1 Pre-Check: Readiness from the Core (Formative)

*Module 6: Research Design and Non-parametric Methods · Topic 1 of 25 · Essential · Assessment (formative) · Fundamental*
◀ Module 8 Post-Check (after 14.6) · E1.2 Elements of an Experiment ▶
**Study time: about 60 minutes** (E1.1.1 35 · AI/workbench 10 · fixed 10-item check 15)

**Companion slides for Topic E1.1 (Pre-Check: Readiness from the Core (Formative)):** [slides (PDF)](slides/topics/E1/E1_1/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_1/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

The core course trained you to judge evidence that somebody else had already collected: where did the rows come from, is the comparison fair, how far can the conclusion travel? This elective turns that question round. It teaches you to **design** studies whose evidence deserves the trust you learned to test for. The thread stays the one you carried through Weeks 13 and 14, now applied *before any data exist*: **the check is the work: name the error, log the run, show the rows.**

The session takes 15 minutes: **11** attempting the items without notes or AI, **3** reviewing the feedback for each item, and **1** noting your revision targets.

### E1.1.1 Ten Items

**The idea.** The pre-check is a short **baseline**. It records where you start on the four strands this elective develops: experiments, surveys, measurement and robust comparisons. Your later progress then becomes something you can see rather than guess at. It is not marked.

Two kinds of item appear. Most ask you to judge a method. Two ask you to **refuse** a claim, because sometimes the honest answer is that the design cannot support the conclusion, however small the p-value. Answer without notes or AI, exactly as you would have before this elective, so the baseline is truly yours. The post-check in E1.16 revisits the same skills with fresh items.

**Worked example: a preview of the elective's central trap.**
1. A new teaching method was assigned to **2 of 4 classrooms**; **40 students** were measured.
2. The number assigned and the number measured are different numbers. The coin was flipped four times, once per classroom, not forty times.
3. Treating the 40 students as independent gives a student-level t = 5.60. Comparing the four classroom means, the level at which the coin was flipped, gives t = 2.53 and p = 0.20.
4. Same data, same 8-point difference, very different evidence. E1.3 and E1.15 explain why the second reading is the honest one.

[WIDGET: four classrooms (A1, A2 new; B1, B2 old), 10 students each; "count the units that were randomised" — Muse fix pass]

**Try 1.** A teaching method is given to 2 classes and the old method to 2 others, with 10 students in each class. How many independent units are there for comparing the methods?
*Hint:* what did the allocation decide about?
*Answer:* Four: the classes. The 40 students are measurements within those four units.

### The 10-Item Check (Formative)

Your score is feedback for you, not assessment evidence. The check is a **fixed set of 10 items**, the same for every learner: **8** on core-course ideas this elective builds on, and **2** fixed items on refusing an unsupported claim. A second attempt therefore measures your progress on identical items. *(Fixed sourced check: the source's displayed ten items, reproduced with answers.)*

[WIDGET: fixed 10-item pre-check — Muse fix pass]

| # | Item | Answer |
|---|---|---|
| Q1 | Spearman is preferred when… | The relationship is monotone, with outliers |
| Q2 | For skewed data, the sampling distribution of x̄ at moderate n is… | Slightly skewed in the same direction |
| Q3 | How many verified sources are required for the capstone question? | Two or three |
| Q4 | Which is a correctly written null hypothesis? | μ = 70 |
| Q5 | If removing one value changes p from 0.03 to 0.11, you should… | Report both and call the evidence fragile |
| Q6 | Bonferroni for 10 tests at α = 0.05 uses the threshold… | 0.005 |
| Q7 | Same students measured twice → | Paired t |
| Q8 | MSE equals… | Bias² + variance |
| Q9 *(fixed)* | AI: "The survey of 300 gym members shows HK adults exercise 5 hours a week." Accept? | Refuse: the sample does not represent HK adults |
| Q10 *(fixed)* | AI: "Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning." Accept? | Refuse: an association from observational data; temperature confounds |

**In one minute.** This is a baseline only: it records where you start, before any teaching. Watch the unit of assignment, not just the number measured. Refuse a claim when the design cannot support it. Next: the building blocks of a design, starting with the unit itself.

**Where this goes next.** E1.3.2 (replication versus pseudo-replication), E1.15.1 (the four-classroom audit), E1.16.1 (the post-check).
*Reading:* course material only, no textbook reading.
<!-- TOPIC E1.1 END -->

<!-- TOPIC E1.2 START -->
## E1.2 Elements of an Experiment

*Module 6: Research Design and Non-parametric Methods · Topic 2 of 25 · Concept · 5 Fundamental, 1 Intermediate*
◀ E1.1 Pre-Check: Readiness from the Core (Formative) · E1.3 Randomisation, Replication and Blocking ▶
**Study time: about 140 minutes** (E1.2.1 30 · E1.2.2 20 · E1.2.3 20 · E1.2.4 15 · E1.2.5 20 · E1.2.6 25 · AI/workbench 10)

**Companion slides for Topic E1.2 (Elements of an Experiment):** [slides (PDF)](slides/topics/E1/E1_2/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_2/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

A CUHK course team wants to know whether a revision app helps students. Before anyone downloads anything, six decisions have to be written down: what receives the app (the unit), what exactly "the app" is (the treatment), what will count as helping (the response), compared with what (the control), how expectations are kept equal (the placebo), and who is kept unaware of the assignment (blinding). This topic takes them one at a time. Each is a place where a study can go wrong before a single number is collected.

The session takes 45 minutes: **5** previewing the opening question, **25** on the lessons and worked examples, **10** on try-it items and Ask-AI drafting, and **5** on quick checks and reflection.

### E1.2.1 Units

Is the unit a student, a tutorial or a whole course? It sounds like a question with an obvious answer. It decides what n means for everything that follows.

**The idea.** The **experimental unit** is the smallest entity to which a treatment is *independently assigned*: the thing the coin, the random number generator or the allocation list actually decided about. It can differ from the **observational unit**, which is simply what is measured.
- Assign a method to a whole tutorial and measure individual students, and the unit is the **tutorial**, however many students sit in it.
- The n that inference can use is the **number of experimental units**, because only those were independently assigned.
- Getting the unit wrong is the root of **pseudo-replication**: counting clustered measurements as if they were independent replicates. It quietly inflates almost every claim it touches, which is why this elective returns to it (E1.3.2, E1.15).

**Worked example: three studies, three units.**

| Study | Treatment assigned to | Measured on | n for inference |
|---|---|---|---|
| Revision app, student by student | student | student | number of students |
| Teaching method, by tutorial (8 tutorials, 200 students) | tutorial | student | **8** |
| Fertiliser, by pot | pot | each plant in the pot | number of pots |

1. In the first study each student is an independent replicate.
2. In the second, 200 students are measured but only 8 coins were flipped. Before analysing, average the students within each tutorial: each tutorial mean is one replicate of its method.
3. In the third, plants in one pot share the pot's fertiliser, soil and light, so the pot is the unit.

> **Picture it.** The experimental unit is whatever the coin was flipped for: find the coin and you have found the unit. *Where the picture breaks:* if one coin flip decided for a whole classroom, the classroom is one unit, however many students sit in it and however precisely each is measured.

**Where you meet it.** In agriculture, fertiliser is applied to whole plots, so each plot is a unit even if 20 plants are weighed. On the web, each visitor is randomly shown version A or B, so the visitor is the unit. In education, a method given to whole tutorials makes the tutorial the unit, though the marks belong to students.

**Try 1.** A hospital ward is randomised to a new hygiene protocol, and infections are counted per patient. What is the unit?
*Hint:* what did the randomisation decide about?
*Answer:* The ward. Patients are observational units within it.

**Check yourself.** The experimental unit is: (a) the quantity recorded at follow-up; (b) the entity independently assigned a treatment; (c) always a person; (d) the population the results describe.
*Answer:* (b).

**In one minute.** The unit is what the treatment is assigned to, and n for inference counts units, not measurements. The unit may differ from what is measured. With the unit fixed, the next question is what exactly is being assigned.

### E1.2.2 Treatments

"Use the app" is not yet a treatment. It becomes one only when you say how much, how often, for how long, and compared with what.

**The idea.** A **treatment** is the condition deliberately applied to a unit. A **factor** is the treatment variable you vary on purpose, and its **levels** are the specific values it takes. Three habits follow.
- **Specify dose, frequency, duration and delivery**, precisely enough that another team could repeat the treatment without guessing.
- **Record fidelity**: was the treatment actually delivered as intended, to every unit, for the whole study? Record adherence honestly.
- **Analyse by assignment** (the **intention-to-treat** principle), whatever the adherence, so the balance that randomisation created is not thrown away. Dropping the students who stopped using the app compares the keen with everyone, which is self-selection again.

**Worked example: specify the app factor.**

| Level | Dose | Frequency | Duration | Delivery |
|---|---|---|---|---|
| 0 | — | — | 6 weeks | usual study, no app |
| 1 | 10 min | daily | 6 weeks | app, reminders on |
| 2 | 30 min | daily | 6 weeks | app, reminders on |

Could another department, given only this table, run exactly this treatment on its own students? Yes: nothing important is left to guess.

> **Picture it.** A treatment specification is a recipe precise enough that another kitchen could cook the same dish. *Where the picture breaks:* "add some salt" cannot be replicated, because every cook adds a different amount, and every student given a vague treatment receives a different one.

**Where you meet it.** Medicine specifies 50 mg twice daily for 8 weeks. A course might specify three 20-minute flipped videos a week plus a 10-item quiz.

**Try 1.** Make "students get feedback" specific enough to be a treatment.
*Answer:* For example: "Written comments of 50–100 words on each weekly problem set, returned within 48 hours, for weeks 2–7, by the course tutor." Content, dose, timing, duration and deliverer are all fixed.

**Check yourself.** The levels of a factor are: (a) the units receiving each treatment; (b) the responses; (c) the specific values of the treatment variable; (d) the controls.
*Answer:* (c).

**In one minute.** Specify treatments so another team could repeat them. A factor has levels, each a definite condition. Record adherence, but analyse as assigned. Next: what will you measure to judge the treatment?

### E1.2.3 Responses

Did the app "work"? That could mean a higher quiz score, a better exam grade, more study minutes, greater satisfaction or fewer dropouts. A study that has not chosen among these has not yet asked a definite question.

**The idea.** The **response** (outcome) is what you measure to judge the treatment. Name **one primary outcome in advance**, with its measurement method, timing and units, so that success is defined before any data arrive.
- Good responses are **relevant** to the question, **valid** (they measure what they claim) and **reliable** (they measure it consistently), and they are measured identically in every group (E1.9).
- **Secondary outcomes** are allowed and often useful, but they are labelled secondary, so readers know which result the study was designed around.
- **Switching the primary outcome after seeing the data is a forking path** (8.9): with enough outcomes to choose from, one will look favourable by chance.

**Worked example: choose the primary outcome.**
1. Candidates: weekly quiz score, final exam, minutes of study, satisfaction.
2. Minutes of study measure use of the app, not learning: an app can be used a lot and teach little. Satisfaction is subjective and open to expectation effects (E1.2.5).
3. Choose **the week-6 quiz score, marked blind, on a common paper** as primary. Keep satisfaction as a labelled secondary outcome.
4. Write it into the protocol (E1.13) before recruitment, so the choice cannot be influenced by which outcome later shows a difference.

> **Picture it.** The primary outcome is the finish line, painted before the race starts so everyone knows what winning means. *Where the picture breaks:* moving the finish line after seeing who is ahead is outcome switching, and it can turn any race into a victory.

**Where you meet it.** In medicine, blood pressure is a **surrogate** outcome, easier to measure than strokes, which are what matter to patients. Choosing between them is a real design decision.

**Try 1.** Why is "time spent in the app" a weak primary outcome for an app meant to improve learning?
*Answer:* It measures engagement, not learning, and it is partly the treatment itself: the app group is bound to spend more time in the app. It cannot show whether students learned more.

**Check yourself.** The primary outcome should be chosen: (a) after seeing which outcome differs; (b) by the AI; (c) by whoever funds the study; (d) before data collection.
*Answer:* (d).

**In one minute.** Choose one primary outcome in advance, with its method, timing and units. Make it valid, reliable and measured identically in every group. Label secondary outcomes as secondary. Next: compared with what?

### E1.2.4 Controls

Scores rose by 6 points after students started using the app. Would they have risen anyway, simply because the term went on?

**The idea.** A **control group** answers the essential question: *compared with what?* Without a **concurrent** control group, a before–after change mixes the treatment with time trends, practice effects and regression to the mean, and nothing afterwards can separate them.
- Types include **no treatment**, an **active control** (current practice), a **placebo** (E1.2.5) and a **waiting list** that receives the treatment later.
- Concurrent controls, randomised at the same time, are strongest: both groups live through the same term, the same assessments and the same deadlines.
- Estimate the effect as **change in the treated group minus change in the control group**, so shared improvement cancels.

**Worked example: before–after against controlled.**
1. The app group rose from 60 to 66: **+6 points**.
2. The control group, living through the same term, rose by **+4 points** without the app.
3. The controlled estimate is 6 − 4 = **2 points**.
4. A before–after study with no control group would have credited all 6 points to the app, two-thirds of them wrongly.

[WIDGET: before–after lines, app +6 and control +4 — Muse fix pass]

> **Picture it.** A control group is a twin who did not take the medicine: the difference between the twins is the medicine's share of the change. *Where the picture breaks:* twins who chose their own treatment are not comparable twins, which is why assignment is randomised, not volunteered (E1.3.1).

<!-- EXT START -->
> **Extension — Four Principles of Experimental Design**
>
> When researchers assign the treatments themselves, a study is an **experiment**. When a chance device makes the assignment, it is a **randomised experiment**, the strongest design for showing that one variable causes a change in another. Four principles organise its design.
>
> - **Control.** Hold steady any differences you can. If some patients swallow a pill with a sip of water and others with a full glass, ask everyone to drink the same glass. (This sense of "control" is not the same as having a control group.)
> - **Randomisation.** Assigning units at random evens out, on average, the variables that cannot be controlled, and stops bias creeping in through the way groups happen to be formed.
> - **Replication.** Apply each treatment to several **independent** units. Measuring more cases inside the same unit is not replication (E1.3.2).
> - **Blocking.** If a variable is known to affect the response, group similar units into blocks first and randomise within each block, so the variable cannot masquerade as a treatment effect (E1.4.1).
>
> Control, randomisation and replication belong in every experiment. Blocking is used when a nuisance variable is known in advance, and it must then be included in the analysis.
>
> *Credits:* adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (Diez, Çetinkaya-Rundel & Barr; CC BY-SA 3.0) §1.4 introduction and §1.4.1. This adaptation: CC BY-SA 4.0.
<!-- EXT END -->

**Try 1.** Name three reasons scores might rise over a term with no treatment at all.
*Answer:* Time and teaching (students learn the material anyway), practice with the test format, and regression to the mean if students were chosen because they scored low at the start.

**Check yourself.** A control group answers: (a) how many units there are; (b) which outcome; (c) compared with what; (d) which seed was used.
*Answer:* (c).

**In one minute.** Always ask "compared with what?" before believing a gain. Use a concurrent control group, and estimate the effect as the difference in changes. A subtler problem remains: what if merely being treated changes people?

### E1.2.5 Placebo

Students told they are getting a "cutting-edge AI tutor" may try harder whatever the tutor actually does. That extra effort would be credited to the tutor.

**The idea.** A **placebo** looks like the treatment but is inactive, so both groups share the same expectation of being treated. Expectation effects are strongest for **subjective** outcomes that people report about themselves.
- True placebos are hard to build in education, so use an **attention-matched control**: the same time and attention, but different, neutral content.
- **Objective outcomes**, such as blind-marked exam scores, are far less affected by expectation than self-ratings of confidence or satisfaction.
- Without such a control, part of any measured effect may be expectation and attention rather than the treatment you meant to test.

Genuine placebo effects are probably rarer than once believed: much of what was credited to them is natural recovery, regression to the mean or quirks of design. The evidence is strongest for self-reported outcomes such as pain, exactly where expectation has the most room to act. The design lesson holds either way: a placebo or attention control separates "the treatment works" from "being treated, being observed and changing over time".

**Worked example: expectation effects (illustrative numbers).**

| Group | Quiz gain | Self-rated confidence gain |
|---|---|---|
| Real treatment | 5.0 | 7.0 |
| Attention-matched control | 1.5 | 4.5 |
| No contact | 1.0 | 1.0 |

1. Against no contact, the treatment seems to raise confidence by 6 points.
2. Against the attention control, only 2.5 points of that remain: most of the confidence gain was attention and expectation.
3. The quiz gain barely moves between the two controls (1.5 against 1.0): the objective outcome is far less inflated.

> **Picture it.** A placebo is an empty gift box in identical wrapping: any excitement produced by the wrapping is felt by both groups, so it cannot explain a difference. *Where the picture breaks:* wrapping that is obviously different spoils the comparison, because the groups no longer share the same expectations.

**Try 1.** Design an attention-matched control for a six-week revision-app study.
*Answer:* For example: a "study-tips" app used for the same daily minutes, with the same reminders and look, but offering general advice on time management instead of the revision content.

**Check yourself.** A placebo controls for: (a) expectations of being treated; (b) differences in sample size; (c) randomisation; (d) dropouts.
*Answer:* (a).

**In one minute.** A placebo equalises expectations. Subjective outcomes are the most affected. Use attention-matched controls where a true placebo is impossible. The natural next step is to hide assignment altogether.

### E1.2.6 Blinding

The tutor marking the essays knows who used the app. Could that knowledge, however honestly held, nudge the marks?

**The idea.** **Blinding** keeps people unaware of group assignment, so their expectations cannot bias the results. Four groups can be blinded, and each layer removes a different route for bias.

| Person | Feasible? | Prevents |
|---|---|---|
| Students | sometimes (with an attention control) | expectation effects |
| Tutors delivering | rarely | differential effort |
| Markers | yes: remove names and group codes | biased marking |
| Analyst | yes: code the groups | analysis choices that favour a group |

- **Assessor blinding** is usually feasible and cheap: remove names and group codes before marking.
- "**Double-blind**" means different things in different fields, so **say exactly who was blinded** and who was not.
- **Unblinded assessment of a subjective outcome is a red flag**: expectation then has a direct route into the recorded data.

**Worked example: who can be blinded in the app study?** Students: only partly, since the app is visible, but an attention control makes the two experiences feel alike. Tutors: hardly. Markers: fully, by marking scripts with names and group removed, ideally by someone who taught neither group. Analyst: fully, by analysing groups coded "X" and "Y" until the pre-specified analysis is complete. The cheapest and most valuable layer is the markers'.

<!-- EXT START -->
> **Extension — Why Perfect Blinding Is Hard**
>
> - **Experimenter bias.** However well-meaning, an experimenter can hint at the "right answer" through tone, timing or encouragement. A famous early-twentieth-century horse appeared to count, but was reading the reactions of people around him. People also tend to rise, or fall, to the expectations others hold of them.
> - **Demand effects and reactivity.** People who know they are being studied behave differently. Some try to confirm the hypothesis, some to break it, some follow instructions unnaturally exactly, and some become anxious to look acceptable. Each role bends the data away from ordinary behaviour, which is why unobtrusive, objective outcomes are valuable.
> - **Ethics.** A sham procedure adds real risk to a patient, while withholding a treatment leaves existing risk unchanged. Without such controls, an expensive treatment with no real effect may spread. Honest design faces that tension openly rather than hiding it.
>
> *Credits:* adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (CC BY-SA 3.0) §1.4.2 (reducing bias in human experiments). This adaptation: CC BY-SA 4.0.
<!-- EXT END -->

> **Picture it.** Blinding is a blind taste test: the brand cannot sway you if you cannot see the label. *Where the picture breaks:* if one drink is obviously fizzier, the label is effectively visible anyway and the blinding has failed in practice.

**Sort the roles.** Can usually be blinded, or hard to blind? (a) An outcome assessor marking essays. (b) A student using a visible new app. (c) An analyst running the pre-specified model. (d) A surgeon performing a new operation.
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) can; (b) hard; (c) can; (d) hard.

**Try 1.** Participants cannot be blinded. Name two steps that still reduce bias.
*Answer:* Blind the outcome assessors, and choose an objective primary outcome. An attention-matched control and a blinded analyst help further.

**Check yourself.** Assessors unaware of group assignment is: (a) randomisation; (b) blinding; (c) blocking; (d) replication.
*Answer:* (b).

**Check yourself.** Was the stent study of Week 1 an experiment? Was it blind?
*Answer:* Yes on both counts — a randomised trial, and double-blind: neither the patients nor the doctors dealing with them knew who received a stent and who received the sham procedure.

**In one minute.** Blind whoever you can: participants, deliverers, assessors and analysts. Assessors can almost always be blinded cheaply. State exactly who was blinded. With the elements in place, the next topic supplies the engine that makes comparisons fair.

**Where this goes next.** E1.3 (randomisation, replication and blocking), E1.13.1 (pre-specified outcomes), and back to 2.1.2 (one row per unit) and 8.8.3 (pre-specifying the analysis).
*Reading:* OIS §1.4 (experiments). Reference only, not reproduced: LOF Ch. 3.
<!-- TOPIC E1.2 END -->

<!-- TOPIC E1.3 START -->
## E1.3 Randomisation, Replication and Blocking

*Module 6: Research Design and Non-parametric Methods · Topic 3 of 25 · Essential · Concept · 3 Fundamental*
◀ E1.2 Elements of an Experiment · E1.4 ANOVA for Designed Experiments ▶
**Study time: about 100 minutes** (E1.3.1 40 · E1.3.2 20 · E1.3.3 30 · AI/workbench 10)

**Companion slides for Topic E1.3 (Randomisation, Replication and Blocking):** [slides (PDF)](slides/topics/E1/E1_3/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_3/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

The elements are in place. This topic supplies what makes a comparison fair (randomisation), what makes it informative (replication), and the rule that keeps the analysis honest to the design (the unit of analysis).

The session takes 60 minutes: **5** previewing the opening question, **35** on the lessons and worked examples, **10** on try-it items and Ask-AI drafting, and **10** on quick checks and reflection.

### E1.3.1 Why Randomise

If students choose whether to use the app, keen students will choose it, and keen students score higher anyway, app or no app.

**The idea.** **Random assignment** gives every unit the same chance of each treatment, decided by a chance device rather than anyone's judgement. The groups then become alike **on average in every respect, measured or unmeasured**, so a systematic difference in outcome can be attributed to the treatment.
- It removes **selection bias**, the systematic differences that arise when researchers or participants choose who gets what.
- It justifies the **randomisation test**: the chance mechanism that produced the groups is known and can be replayed under H₀.
- Use a **seeded** random number generator, **permute** the labels so the groups come out the right size, and **record the allocation before any outcomes are seen**, so it is reproducible and cannot be quietly redone.

**Internal validity** is the extent to which correct causal conclusions can be drawn within the study itself, before any question of generalising. Randomisation is its main protector. Some questions cannot be randomised: nobody can be randomly assigned to three years of university. Comparing first-year and third-year essays mixes the effect of university with age, maturity and selection, so such questions need weaker designs and more cautious conclusions.

**Worked example: self-selection against randomisation (simulation, seed 1301).** Block E1.3-a simulates 400 students whose motivation varies, then forms groups two ways.
1. *Self-selected:* more motivated students are more likely to choose the app. Mean motivation is **55.64** in the app group against **43.92** without it.
2. *Randomised:* a seeded coin decides. Mean motivation is **48.73** against **50.71**, close by chance alone.
3. Under self-selection, any score difference mixes the app with motivation. Under randomisation, motivation is balanced on average, and so is every variable nobody measured.

```r
# E1.3-a  Self-selection vs randomisation: baseline motivation by group (simulation, seed 1301)
set.seed(1301)
n <- 400; motivation <- rnorm(n, mean = 50, sd = 10)
chose_app <- rbinom(n, 1, plogis((motivation - 50) / 5)) == 1          # keener students opt in
random_app <- sample(rep(c(TRUE, FALSE), each = n / 2))                 # permuted labels: exactly 200 / 200
rbind(self_selected = tapply(motivation, chose_app, mean),
      randomised   = tapply(motivation, random_app, mean))
table(self_selected = chose_app); table(randomised = random_app)
```
`OUTPUT E1.3-a — executed by Muse (R 4.3.3): self-selected no app 43.92, app 55.64; randomised no app 50.71, app 48.73; counts 202/198 vs 200/200`

**How balanced is "balanced on average"?** The course interactive randomises 40 students into two groups of 20, 500 times, and records the difference in mean prior score. *Its default draw (seed 1, the course default):* the differences centre on 0 with SD ≈ 3.42 points, and 211 of the 500 randomisations differ by more than 3 points. One draw's numbers, which move with the seed. The lesson is the shape: centred on zero, no bias, but chance imbalances are real at small n. Larger n tightens the balance; blocking (E1.4.1) forces it on known variables.

[WIDGET: imbalance histogram over 500 randomisations; n slider; "a draw, seed 1" — Muse fix pass]

> **Picture it.** Randomisation is shuffling a deck thoroughly before dealing: neither player can arrange the good cards for themselves. *Where the picture breaks:* a shuffled deck can still deal one player all the aces, but rarely, and more rarely as the number of cards (units) grows.

**Where you meet it.** Clinical trials hold computer-generated allocation lists centrally, so recruiters cannot foresee or influence the next assignment. Websites assign each visitor by a random hash.

**Ask AI to draft it for you.**
> Draft R code that randomly assigns 40 student IDs to 'app' and 'control' (20 each) by permuting the labels with a fixed seed, saves the allocation to a CSV file, and prints a baseline table comparing mean prior score by group.

Check three things. Are the labels permuted, giving exactly 20 per group, rather than flipped one by one (which could give 26 against 14)? Is the seed printed and saved with the allocation? Is the baseline table printed before any outcome is opened?

**Try 1.** Why not let tutors choose who gets the app?
*Answer:* Tutors may, consciously or not, give it to keener or struggling students. Then any difference mixes the app with the tutors' choices: selection bias.

**Check yourself.** Randomisation balances: (a) only recorded variables; (b) measured and unmeasured variables on average; (c) the order of measurement; (d) outcomes.
*Answer:* (b).

**In one minute.** Randomise with a seeded generator, permute labels, and record the allocation before outcomes exist. Randomisation balances everything on average, which is what licenses a causal claim. It must be applied to enough independent units, which comes next.

### E1.3.2 Replication Versus Pseudo-Replication

One classroom uses the new method and one does not, with 30 students in each. Is that 60 replicates, or one classroom per method?

**The idea.** **Replication** means applying each treatment to **several independent units**, so unit-to-unit variation can be estimated. **Pseudo-replication** is its counterfeit: treating repeated or clustered measurements that share a unit as if they were independent units.
- Students in one classroom share a teacher, a timetable and each other, so their outcomes are **correlated**, not independent.
- With **one class per arm**, the method is completely confounded with the class: any difference could be the teacher, the room or the peer group.
- You need **several classes per arm** before the method can be separated from the particular classes that received it.

**Worked example: four classrooms.** The method was assigned to 2 of 4 classes, with 10 students measured in each.
1. Class means: A1 76 and A2 70 (new); B1 66 and B2 64 (old). The difference in arm means is **8 points**.
2. Within each class, students spread with SD about 4 points. Between the class means *within an arm*, the spread is 6 points (new) and 2 points (old).
3. *Which spread matters?* The method was assigned to classes, so the relevant noise is how much **class means** vary under the same method, not how much students vary within a class.
4. Treating 40 students as independent gives **t = 5.60** (Welch, df ≈ 36.4, p = 2.3 × 10⁻⁶). Comparing the 4 class means gives **t = 2.53, p = 0.20**. Same data, same 8 points, read at the level where the coin was flipped (E1.15).

[WIDGET: four classrooms dot plot; toggle "student (pseudo-replication)" / "classroom (unit of randomisation)" — rebuilt on the four-classroom file, block E1.15-a — Muse fix pass]

> **Picture it.** Pseudo-replication is photocopying one completed survey 30 times and calling the copies 30 responses. *Where the picture breaks:* students in a class are not identical copies, since they do differ, but they are far from independent, and independence is what the analysis assumes.

**Where you meet it.** Measuring 50 fish in one tank per treatment gives n = 1 tank per treatment. Many blood tests from one patient describe that patient very precisely and nobody else.

**Try 1.** Two hospitals each use one protocol, with 500 patients each. Is that replication?
*Answer:* No. There is one hospital per protocol, so protocol is confounded with hospital: staff, case mix and local practice. 1,000 patients do not add replicates of the protocol.

**Check yourself.** Pseudo-replication treats as independent: (a) units randomly assigned to treatments; (b) control groups; (c) blocks; (d) measurements that share an experimental unit.
*Answer:* (d).

**In one minute.** Replicates are independent units, not repeated measurements. Clustered measurements are not replicates, however many there are. Design for several clusters per arm from the start. Counting units honestly leads to the matching rule for analysis.

### E1.3.3 The Unit of Analysis

Analyse at the level where you randomised. That rule is worth keeping for a whole career.

**The idea.** The **unit of analysis** should match the **unit of randomisation**, unless the model explicitly accounts for clustering.
- The simplest correct approach: **summarise each unit first** (a class mean), then compare those summaries.
- Clustering inflates variance by the **design effect**:

$$
\text{DEFF}=1+(m-1)\times\text{ICC},\qquad \text{effective } n=\frac{n}{\text{DEFF}},
$$

where m is the cluster size and the **intraclass correlation** (ICC) measures how alike members of a cluster are, from 0 (no more alike than strangers) to 1 (identical).
- **Multilevel models** or **cluster-robust standard errors** use the student-level data correctly by modelling the within-cluster correlation. The naive student-level test does not.
- Even a small ICC matters when clusters are large, because it is multiplied by m − 1.

**Worked example: the four-classroom numbers.**
1. Classes of m = 10, with ICC ≈ 0.62: students in a class resemble each other strongly.
2. DEFF = 1 + 9 × 0.62 = **6.58**.
3. Effective n = 40/6.58 ≈ **6.1**. Forty measured students carry about as much independent information as six independent students, close to the four classrooms the design actually provides.
4. A more typical case: ICC 0.05, classes of 30. DEFF = 1 + 29 × 0.05 = **2.45**, so a sample of 300 students in 10 classes is worth about 122 independent students.

```r
# E1.3-b  Design effect and effective n across ICC and cluster size
deff <- function(m, icc) 1 + (m - 1) * icc
outer(c(5, 10, 20, 30, 50), c(0.01, 0.05, 0.20, 0.62), deff)   # rows: m; columns: ICC
c(four_class = deff(10, 0.62), eff_n = 40 / deff(10, 0.62), typical = deff(30, 0.05), eff_n_300 = 300 / deff(30, 0.05))
```
`OUTPUT E1.3-b — executed by Muse (R 4.3.3): four-class DEFF 6.58, eff n 6.08; typical (m = 30, ICC 0.05) DEFF 2.45, eff n 122.4`

[WIDGET: DEFF against cluster size, one line per ICC (0.01, 0.05, 0.2, 0.62) — Muse fix pass]

> **Picture it.** The unit of analysis is the voter, not the machine's tally of each voter's ten identical ballots: one voter, one independent voice, however many times it is counted. *Where the picture breaks:* clever models can count those ballots correctly by modelling the correlation, but the naive count, which assumes independence, cannot.

**Where you meet it.** Community trials randomise whole villages, and their analyses must use village-level variation, however many residents are measured.

**Try 1.** ICC 0.05, 30 students per class. What is the DEFF?
*Answer:* 1 + 29 × 0.05 = 2.45. Standard errors are inflated by √2.45 ≈ 1.57.

**Check yourself.** If classes were randomised, the simplest valid analysis compares: (a) all students; (b) the best class; (c) only one class; (d) class means.
*Answer:* (d).

**In one minute.** Analyse at the level where you randomised. DEFF = 1 + (m − 1) × ICC, and effective n = n/DEFF. More clusters beat bigger clusters. With units and randomisation settled, the next topic sharpens the comparison itself.

**Where this goes next.** E1.4.1 (randomised block designs), E1.10.2 (design effect in surveys), E1.15 (the audit lab), and back to 2.3.2 (what each design can claim).
*Reading:* OIS §1.4; IMS §2.2.1 (replication, partial); Hurlbert, S. H. (1984), "Pseudoreplication and the design of ecological field experiments", *Ecological Monographs* 54(2): 187–211; BMJ Statistics Notes, "Units of analysis" (1997), "Trials randomised in clusters" (1997), "Analysis of a trial randomised in clusters" (1998). Instructors only: NUS Ch. 10 p. 332 (partial).
<!-- TOPIC E1.3 END -->

<!-- TOPIC E1.4 START -->
## E1.4 ANOVA for Designed Experiments

*Module 6: Research Design and Non-parametric Methods · Topic 4 of 25 · Practice · 1 Intermediate, 1 Extension*
◀ E1.3 Randomisation, Replication and Blocking · E1.5 Factorial Designs ▶
**Study time: about 55 minutes** (E1.4.1 45 · AI/workbench 10)

**Companion slides for Topic E1.4 (ANOVA for Designed Experiments):** [slides (PDF)](slides/topics/E1/E1_4/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_4/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

Good design does not stop at randomising. It also removes nuisance variation before that variation can drown the signal, and it asks the specific question you actually care about instead of "is anything different anywhere?". This topic does both with the one-way ANOVA you met in 8.6.

The session takes 60 minutes: **5** previewing the opening question, **25** on lessons and worked examples, **20** practising, **5** on Ask-AI drafting and checklist reading, and **5** on quick checks and reflection.

### E1.4.1 Completely Randomised and Randomised Block Designs

Three fertilisers are tested on 12 pots spread over four greenhouse benches with different light. Left alone, bench differences could swamp everything the fertilisers do.

**The idea.**
- In a **completely randomised design**, every unit is randomised freely, with no restriction.
- In a **randomised block design**, similar units are first grouped into **blocks**, and treatments are randomised **within each block**. Block-to-block variation is then removed from the error term against which treatments are judged.

Three habits follow.
1. **Block on what you cannot control but expect to matter**: bench, class, day of the week. Nuisance variation is designed out rather than argued about later.
2. **Include the blocks in the model**, because the design and the analysis must match.
3. Blocking **costs a few degrees of freedom**, spent estimating block effects, and can gain a great deal of precision in return. Blocking on something irrelevant wastes them.

**Worked example: 3 fertilisers × 4 benches.** One pot per fertiliser per bench, randomised within each bench.

| Bench | Fert. 1 (old) | Fert. 2 (old) | Fert. 3 (new) | Bench mean |
|---|---|---|---|---|
| 1 | 20 | 24 | 24 | 22.67 |
| 2 | 24 | 25 | 30 | 26.33 |
| 3 | 18 | 19 | 21 | 19.33 |
| 4 | 26 | 30 | 33 | 29.67 |
| **Mean** | **22.0** | **24.5** | **27.0** | **24.5** |

1. *Read across the rows.* Bench 4 is highest for all three fertilisers and bench 3 lowest: benches differ in a consistent way.
2. *Ignore the benches (one-way ANOVA).* Treatment SS = 50.0 on 2 df; error SS = 191.0 on 9 df. F(2, 9) = **1.18**, p = **0.351**. The bench differences sit inside the error and drown the fertilisers.
3. *Include benches as blocks.* Bench SS = **180.3** on 3 df moves out of the error, leaving error SS = 10.7 on 6 df. F(2, 6) = **14.06**, p = **0.0054**.
4. *Same data, same treatment SS (50.0).* Only the error term changed.
5. *Compute from the raw data, not rounded means.* Bench means rounded to one decimal (22.7, 26.3, 19.3, 29.7) give a bench SS of 181.7 and F = 14.02, p = 0.0055. The unrounded figures, 180.3 and 14.06, are the correct ones; block E1.4-a computes them.

```r
# E1.4-a  The blocked experiment: one-way (benches ignored) vs randomised block ANOVA
fert <- data.frame(bench = factor(rep(1:4, each = 3)), fertiliser = factor(rep(c("F1", "F2", "F3"), 4)),
                   yield = c(20, 24, 24,  24, 25, 30,  18, 19, 21,  26, 30, 33))
summary(aov(yield ~ fertiliser, data = fert))                   # benches left in the error
summary(aov(yield ~ fertiliser + bench, data = fert))           # benches as blocks
tapply(fert$yield, fert$fertiliser, mean); tapply(fert$yield, fert$bench, mean)
```
`OUTPUT E1.4-a — executed by Muse (R 4.3.3): one-way F 1.18, p 0.351; blocked F 14.06, p 0.0054; bench SS 180.33; bench means 22.67/26.33/19.33/29.67; fertiliser means 22.0/24.5/27.0`

[WIDGET: bench × fertiliser table; toggle "one-way" / "randomised block"; readouts from block E1.4-a — Muse fix pass]

*Excel counterpart:* Data Analysis → Anova: Two-Factor Without Replication on the 4 × 3 table gives the randomised block ANOVA directly (one pot per cell). `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

> **Picture it.** Blocking is racing runners in pairs under the same lane conditions, rather than comparing a time from a windy lane with one from a calm lane. *Where the picture breaks:* pairing on something irrelevant, such as shoe colour, buys nothing and costs degrees of freedom.

**Where you meet it.** In teaching studies, block by tutorial: randomise students to two worksheets within each tutorial, so tutorial differences cancel. Multi-centre trials block by hospital.

**Ask AI to draft it for you.**
> Draft R code for yield ~ fertiliser and yield ~ fertiliser + bench on my data, printing both ANOVA tables and the treatment means, with bench entered as a factor.

Check two things. Is bench a **factor**, not a number (a numeric bench would fit a straight-line trend across benches 1 to 4)? Is the treatment SS the same in both tables, with the residual SS dropping sharply when benches are added?

**Try 1.** Why randomise within blocks rather than just record the bench and adjust afterwards?
*Answer:* Randomising within blocks guarantees every bench receives every fertiliser, so the treatment comparison is balanced across benches by design. Recording without randomising leaves possible imbalance, and confounding, that adjustment may not fully repair.

**Check yourself.** Blocking mainly reduces: (a) bias from randomisation; (b) the number of treatments; (c) the effect size; (d) error variance.
*Answer:* (d).

**In one minute.** Block on known nuisance variation you cannot control, randomise within blocks, and include the blocks in the model. Compute from the raw data. Blocking sharpened the overall test; next, the one specific question you care about.

<!-- EXT START -->
> ### E1.4.2 Planned Contrasts *(Extension)*
>
> The blocked ANOVA says the fertilisers differ somewhere. Your real question was never "somewhere": it was whether the **new** fertiliser beats the old ones.
>
> **The idea.** A **contrast** is a weighted combination of group means whose weights **sum to 0**, chosen to answer one specific question. **Planned contrasts**, written down before the data are seen, need little or no multiplicity adjustment, because only a few definite questions are asked. Comparisons chosen *because the data looked interesting* need a correction such as Tukey's (8.6.4).
> - New against the average of the two old fertilisers: weights (−½, −½, 1).
> - Old fertiliser 1 against old fertiliser 2: weights (1, −1, 0).
>
> **Worked example: new against old, in the block design.**
> 1. L = 27.0 − (22.0 + 24.5)/2 = **3.75** yield units.
> 2. The block model's error mean square is 10.67/6 = 1.78, and each mean rests on 4 pots, so SE(L) = √(1.78 × (¼ + ¼ + 1)/4) = **0.82**.
> 3. t(6) = 3.75/0.82 = **4.59**, p = **0.0037**. The new fertiliser beats the old average, by about 3.75 units.
>
> ```r
> # E1.4-b  The planned contrast, by hand and with a contrast matrix (block design)
> fert <- data.frame(bench = factor(rep(1:4, each = 3)), fertiliser = factor(rep(c("F1", "F2", "F3"), 4)),
>                    yield = c(20, 24, 24,  24, 25, 30,  18, 19, 21,  26, 30, 33))
> m <- aov(yield ~ fertiliser + bench, data = fert); mse <- deviance(m) / df.residual(m)
> w <- c(-0.5, -0.5, 1); means <- tapply(fert$yield, fert$fertiliser, mean)
> L <- sum(w * means); se <- sqrt(mse * sum(w^2) / 4); t <- L / se
> c(L = L, SE = se, t = t, df = df.residual(m), p = 2 * pt(-abs(t), df.residual(m)))
> contr.treatment(3); contr.sum(3); contr.helmert(3)                 # three codings of a 3-level factor
> ```
> `OUTPUT E1.4-b — executed by Muse (R 4.3.3): L 3.75, SE 0.82, t 4.59, df 6, p 0.0037`
>
> **Contrast codings in software.** A factor with k levels enters a model as k − 1 numerical contrast variables, the indicator columns of 11.2. **Treatment** coding compares each level with a baseline, so the intercept is the baseline's mean; state the baseline explicitly. **Sum-to-zero** coding compares each of the first k − 1 levels with the grand mean, which becomes the intercept. **Helmert** coding compares each level with the mean of the levels before it. The fitted ANOVA table is the same whichever coding is used; only the coefficients and their meaning change. In unbalanced designs the coding matters more, so say which you used.
>
> **Planned comparisons, and their condition.** Multiplicity corrections (Bonferroni, Holm, Tukey) assume genuinely post hoc comparisons. If a small set of comparisons was specified **before** the data were seen, and no others are examined however tempting the data look, correcting for every possible comparison is unnecessary. That condition is exactly what a written protocol (E1.13) makes checkable.
>
> **Recompute: a contrast from a fitted line.** The Week 10 sleep diary (one student, 100 consecutive days; seed 1012) fits tiredness on hours of sleep as ŷ = 112.83 − 8.71 × sleep (r = −0.876, R² = 0.768; slope SE 0.484, 95% CI −9.67 to −7.75). A contrast is the same idea applied to a fitted line: the fitted difference between an 8-hour night and a 6-hour night is 2 × 8.71 = **17.4 tiredness points** — one specific, pre-stated comparison, not a hunt across the data. Week 11 extended the same diary with two more columns (late-night screen minutes and hours in bed, seed 1111): screen time's slope is 0.188 alone (p = 1.7e-06) and 0.010 once sleep is in the model (p = 0.66) — it appears, then fades, the same pattern a planned contrast can test directly.
>
> > **Picture it.** A contrast asks the ANOVA one precise question instead of "is anything different anywhere?". *Where the picture breaks:* asking many precise questions only after seeing the data is fishing again, however precise each sounds.
>
> *Practise.* Weights for "treatment A against treatment C" among A, B, C? *Answer:* (1, 0, −1). *Check:* contrast weights must (a) be positive; (b) equal the group sizes; (c) sum to zero; (d) sum to one? *Answer:* (c).
>
> **In one minute.** Contrasts answer specific, pre-stated questions about group means; their weights sum to 0. Plan them in advance, or pay the multiplicity price.
<!-- EXT END -->

**Where this goes next.** E1.5 (factorial designs), E1.6.1 (within-subject designs, blocking by person), E1.13.1 (pre-specifying analyses), and back to 8.6 (one-way ANOVA) and 8.6.4 (Tukey follow-up).
*Reading:* OIS §1.4 (blocking) and §7.5 (ANOVA). Reference only: PSU STAT 503 Ch. 2 (contrasts).
<!-- TOPIC E1.4 END -->

<!-- TOPIC E1.5 START -->
## E1.5 Factorial Designs

*Module 6: Research Design and Non-parametric Methods · Topic 5 of 25 · Practice · 2 Fundamental, 1 Intermediate*
◀ E1.4 ANOVA for Designed Experiments · E1.6 Repeated Measures, Crossover and A/B/n Tests ▶
**Study time: about 120 minutes** (E1.5.1 40 · E1.5.2 40 · E1.5.3 30 · AI/workbench 10)

**Companion slides for Topic E1.5 (Factorial Designs):** [slides (PDF)](slides/topics/E1/E1_5/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_5/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

So far each experiment has varied one factor at a time. Real questions often come in pairs. Does the app help? Does studying at night help? And does the app help night-studiers more than day-studiers? One well-designed experiment can answer all three at once.

The session takes 60 minutes: **5** previewing the opening question, **25** on lessons and worked examples, **20** practising, **5** on Ask-AI drafting and checklist reading, and **5** on quick checks and reflection.

> **Dataset banner — synthetic teaching data (known parameter).** `revision_factorial.csv`: 30 students randomised to one of six cells formed by **revision format** (rereading, flashcards, practice tests) × **study setting** (alone, peer group), 5 per cell; outcome is a quiz score. Generated for FlippedStat with seed 1501 (block E1.5-a), with a known interaction built in. Claims describe this file, not CUHK students.

### E1.5.1 Two-Factor ANOVA

**The idea.** A **factorial design** crosses two or more factors so that **every combination of levels is tested**. Two-factor ANOVA then splits the variation into the effect of factor A, the effect of factor B, their **A × B interaction**, and residual error.
- **Efficiency.** Every unit informs both factors at once, instead of half the study being spent on each.
- **Interaction.** Only a factorial design can show whether one factor's effect depends on the level of the other. One-factor-at-a-time designs cannot see it at all.
- A 2 × 2 design has four cells; a 3 × 2 design has six. Units are randomised to cells.

**Why analysing the factors together matters.** Fit format alone and every bit of variation due to setting stays in the residual, making the data look noisier than they are. Fitting both factors in one model moves the setting variation out of the residual, so each factor is judged against a smaller error. A factor that looked non-significant on its own can become clearly visible, not because its sum of squares changed but because the noise it is judged against shrank.

**Worked example: the revision factorial (3 × 2).**
1. *Cell means* (block E1.5-a): **58.80 / 62.74, 63.46 / 64.12, 66.00 / 72.70** (reread, flashcards, practice × alone, peer).
2. *Main-effects model* `score ~ format + setting`: format F = **24.32** on (2, 26) df, setting F = **13.66** on (1, 26) df.
3. *Format alone* `score ~ format`: setting's variation stays in the residual, and format's F is **16.56**, **smaller** than in the two-factor model.
4. *Full model with interaction* `score ~ format * setting`: the interaction F is **3.50** on (2, 24) df, p = **0.046**.
5. *The known truth:* the file was built with a practice-test advantage that is larger in peer groups, so an interaction is genuinely present. Whether the test detects it with 5 per cell is what the output shows.

```r
# E1.5-a  Build the synthetic factorial file (seed 1501) and fit the two-factor models
set.seed(1501)
cells <- expand.grid(format = c("reread", "flashcards", "practice"), setting = c("alone", "peer"))
truth <- with(cells, 60 + 3 * (format == "flashcards") + 6 * (format == "practice") +
                     2 * (setting == "peer") + 4 * (format == "practice" & setting == "peer"))
rf <- cells[rep(1:6, each = 5), ]; rf$score <- round(rep(truth, each = 5) + rnorm(30, sd = 3), 1)
rf$format <- factor(rf$format, levels = c("reread", "flashcards", "practice"))
write.csv(rf, "revision_factorial.csv", row.names = FALSE)
round(tapply(rf$score, list(rf$format, rf$setting), mean), 2)        # cell means
summary(aov(score ~ format, data = rf))                              # one factor only
summary(aov(score ~ format + setting, data = rf))                    # main effects
summary(aov(score ~ format * setting, data = rf))                    # with interaction
```
`OUTPUT E1.5-a — executed by Muse (R 4.3.3): cell means 58.80/62.74, 63.46/64.12, 66.00/72.70; format-alone F 16.56 (p 2.03e-05); main effects format F 24.32 (p 1.11e-06), setting F 13.66 (p 0.00103); interaction F 3.50 (p 0.046)`

*Excel counterpart:* Data Analysis → Anova: Two-Factor With Replication, with 5 rows per cell. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

> **Picture it.** A factorial design is a two-way grid of taste tests, sugar across and lemon down. You learn about sugar and lemon separately, and whether sugar works differently when lemon is present. *Where the picture breaks:* cells multiply quickly. Four two-level factors already need 2 × 2 × 2 × 2 = 16 cells, each of which must be filled.

**Where you meet it.** Agriculture crosses fertiliser with irrigation. Marketing crosses price with advertisement wording, so wording effects can be separated from price effects.

**Try 1.** How many cells does a 3 × 2 × 2 factorial have?
*Answer:* 3 × 2 × 2 = 12.

**Check yourself.** A factorial design can estimate: (a) only each main effect separately; (b) main effects and interactions; (c) only the interaction; (d) nothing new.
*Answer:* (b).

**In one minute.** Cross the factors so every combination is tested. One factorial model estimates main effects and the interaction together, and judges each factor against an error with the other factor's variation removed. Next: reading a main effect, and seeing when the average misleads.

### E1.5.2 Main Effects

Averaged over day and night, how much does the app help? That average is a main effect, and it can mislead when the effect is not the same everywhere.

**The idea.** A **main effect** is one factor's effect **averaged over the levels of the other**. When an interaction is present, the average hides the fact that the effect genuinely differs from level to level.
- Report the **simple effects**, the effect at each level of the other factor, whenever the interaction is worth taking seriously.
- Main effects tell the story fairly when the lines in an interaction plot are **parallel**, because the effect is then the same everywhere.

**Worked example: a 2 × 2 (illustrative cell means).**

| | No app | App | App effect |
|---|---|---|---|
| Day | 60 | 62 | **+2** |
| Night | 55 | 65 | **+10** |

1. The simple effects are +2 by day and +10 at night.
2. The app main effect is their average: (2 + 10)/2 = **+6**.
3. A day-studier told "the app adds 6 points" is misled by 4 points. The main effect describes nobody's situation exactly.

[WIDGET: bars for day +2, night +10, main effect +6 — Muse fix pass]

**Sums of squares, briefly.** With N units per cell, R rows and C columns, factor A's sum of squares measures how far each row's marginal mean lies from the grand mean, squared and counted once for each of the N × C units at that level:

$$
\text{SS}_A=(N\times C)\sum_{r=1}^{R}(\bar Y_{r\cdot}-\bar Y_{\cdot\cdot})^2,\qquad
\text{SS}_B=(N\times R)\sum_{c=1}^{C}(\bar Y_{\cdot c}-\bar Y_{\cdot\cdot})^2 .
$$

A factor's degrees of freedom are its number of levels minus 1. The residual is what the terms in the model leave unexplained.

**Effect sizes: η² and partial η².** η²_A = SS_A/SS_T is A's share of **all** the variation, and the η² values of the terms add to the model's R². Partial η²_A = SS_A/(SS_A + SS_R) is A's share once the other terms are set aside. It is always at least as large as η², and values are not comparable across terms. Report which one you use. For the revision file, block E1.5-b prints both: format η² = **0.551**, partial η² = **0.707**.

**Estimated marginal means and assumptions.** In the full model with the interaction, the estimated mean of each cell equals its sample mean, and every cell's interval uses the pooled residual variance, so it assumes equal variances across cells. The assumptions are those of one-way ANOVA (8.6): roughly equal spread (compare the cell SDs, or run Levene's test), roughly normal residuals (QQ-plot), and independence, which is a judgement about the design.

```r
# E1.5-b  Effect sizes and assumption checks for the revision factorial
rf <- read.csv("revision_factorial.csv", stringsAsFactors = TRUE)
rf$format <- factor(rf$format, levels = c("reread", "flashcards", "practice"))
a <- anova(lm(score ~ format * setting, data = rf)); ss <- a$`Sum Sq`; names(ss) <- rownames(a)
round(c(eta2_format = ss[1] / sum(ss), partial_eta2_format = ss[1] / (ss[1] + ss["Residuals"]),
        eta2_setting = ss[2] / sum(ss), eta2_interaction = ss[3] / sum(ss)), 3)
round(tapply(rf$score, list(rf$format, rf$setting), sd), 2)           # cell SDs
qqnorm(resid(lm(score ~ format * setting, data = rf))); qqline(resid(lm(score ~ format * setting, data = rf)))
```
`OUTPUT E1.5-b — executed by Muse (R 4.3.3): format η² 0.551, partial η² 0.707, setting 0.155, interaction 0.066; cell SDs 4.45/1.75, 1.99/2.28, 2.07/1.70`

**Main effects in the presence of an interaction.** When the interaction is strong, main effects seldom answer an interesting question. If one revision method helps only alone and another only in groups, "averaged over settings they are equal" is beside the point: nobody studies in an average of two settings. With a large main effect and only a small interaction, a statement such as "practice tests generally score higher" can still be made, with that qualification attached.

> **Picture it.** A main effect is the average weather across two cities: accurate on average, useless for packing if one city is sunny and the other stormy. *Where the picture breaks:* when the cities differ, report both forecasts, just as you report both simple effects.

**Try 1.** App effect +4 by day and +4 at night. What is the main effect, and do you need the simple effects?
*Answer:* +4. The simple effects are equal, so there is no interaction and the main effect tells the whole story.

**Check yourself.** A main effect is: (a) the effect within one level of the other factor; (b) the interaction; (c) the overall mean of all observations; (d) the effect averaged over the other factor's levels.
*Answer:* (d).

**In one minute.** A main effect averages over the other factor. When an interaction is present, report the simple effects at each level. Do not let an average hide a difference that matters. The interaction itself is best seen in a plot.

### E1.5.3 Interaction Plots

**The idea.** An **interaction plot** puts one factor on the horizontal axis and draws one line per level of the other factor, joining its cell means.
- **Parallel lines:** no interaction; the effect is the same at every level.
- **Non-parallel lines:** the effect differs across levels.
- **Crossing lines:** the effect **reverses** direction.

Three habits make the plot honest.
1. **Add error bars or 95% intervals to the cell means**: sample lines are never exactly parallel even when there is no interaction.
2. **Test the interaction formally** with the A × B term, rather than trusting your eye.
3. **Describe the pattern in words**: which simple effect is larger, and by how much.

**Formalising the interaction.** Write each main effect as a deviation from the grand mean, αᵣ = μᵣ. − μ.. and β_c = μ.c − μ... With no interaction, every cell mean is μ.. + αᵣ + β_c. The interaction for a cell is what remains:

$$
\widehat{(\alpha\beta)}_{rc}=\bar Y_{rc}-\bar Y_{r\cdot}-\bar Y_{\cdot c}+\bar Y_{\cdot\cdot},\qquad
\text{df}_{A:B}=(R-1)(C-1),\qquad \text{df}_R=N_{\text{total}}-RC .
$$

**Worked example: the 2 × 2 again.** The day line rises by 2 points with the app and the night line by 10. The lines diverge: the app helps night-studiers far more. Each cell's remainder is ±2 (for example, night with app: 65 − 63.5 − 60 + 60.5 = +2), so the interaction is real in these illustrative means. Whether it is real in data depends on the uncertainty around each cell mean, which an interaction test assesses.

**Worked example: the revision factorial.** Block E1.5-c draws the plot with 95% intervals. Practice's advantage over reread is larger in peer groups than alone — 9.96 points against 7.20, a difference of about 2.8 points. The interaction test from E1.5-a gave p = **0.046**.

```r
# E1.5-c  Interaction plot with 95% intervals for each cell mean
rf <- read.csv("revision_factorial.csv", stringsAsFactors = TRUE)
rf$format <- factor(rf$format, levels = c("reread", "flashcards", "practice"))
mse <- deviance(lm(score ~ format * setting, data = rf)) / 24; hw <- qt(0.975, 24) * sqrt(mse / 5)
cm <- tapply(rf$score, list(rf$format, rf$setting), mean)
matplot(1:3, cm, type = "b", pch = 19, lty = 1, xaxt = "n", xlab = "format", ylab = "mean quiz score")
axis(1, at = 1:3, labels = rownames(cm)); legend("topleft", colnames(cm), lty = 1, col = 1:2)
arrows(rep(1:3, 2), cm - hw, rep(1:3, 2), cm + hw, angle = 90, code = 3, length = 0.04, col = rep(1:2, each = 3))
round(cm, 2); c(half_width_95 = hw)
```
`OUTPUT E1.5-c — executed by Muse (R 4.3.3): cell means as printed; 95% half-width 2.359`

[WIDGET: interaction plot for the revision factorial with 95% bars, from block E1.5-c — Muse fix pass]

> **Picture it.** An interaction plot is two railway tracks: parallel tracks tell the same story; converging or crossing tracks tell you the routes behave differently. *Where the picture breaks:* small wobbles in small samples can look like convergence where none exists, so check the uncertainty before believing the picture.

**Try 1.** Day: no app 70, app 75. Night: no app 72, app 66. Is there an interaction, and of what kind?
*Answer:* Yes, a crossover: the app adds 5 points by day and subtracts 6 at night. The main effect (−0.5) would hide two opposite effects.

**Check yourself.** Crossing lines in an interaction plot mean: (a) the effect reverses direction across levels; (b) no interaction; (c) one factor has the larger main effect; (d) a plotting error.
*Answer:* (a).

**In one minute.** Parallel lines mean no interaction; crossing lines mean the effect reverses. Add intervals, test the interaction formally, and describe the pattern in words. Next, measuring the same people more than once.

**Where this goes next.** E1.6.1 (within-subject designs), and back to 11.2.3 (one worked interaction in regression).
*Reading:* OIS §7.5 (ANOVA). Reference only: ADA Ch. 12; PSU STAT 503 Ch. 5; instructors only: HOG §9.4–9.5.
<!-- TOPIC E1.5 END -->

<!-- TOPIC E1.6 START -->
## E1.6 Repeated Measures, Crossover and A/B/n Tests

*Module 6: Research Design and Non-parametric Methods · Topic 6 of 25 · Concept · 1 Fundamental, 1 Intermediate, 1 Extension*
◀ E1.5 Factorial Designs · E1.7 Power and Sample Size ▶
**Study time: about 100 minutes** (E1.6.1 55 · E1.6.3 35 · AI/workbench 10)

**Companion slides for Topic E1.6 (Repeated Measures, Crossover and A/B/n Tests):** [slides (PDF)](slides/topics/E1/E1_6/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_6/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

Students differ hugely in ability, and that spread can drown a modest difference between two apps. If each student tries **both** apps, each becomes their own control. The precision gained has a price, paid in order effects, and the same design discipline then carries online, where experiments run on thousands of users.

The session takes 45 minutes: **5** previewing the opening question, **25** on the lessons and worked examples, **10** on try-it items and Ask-AI drafting, and **5** on quick checks and reflection.

### E1.6.1 Within-Subject Designs

**The idea.** A **within-subject** (repeated-measures) design gives every unit every condition. Comparisons are made **within** units, so stable differences between people cancel out of the comparison instead of adding noise to it.
- **The gain is precision.** With person-to-person variation removed, far fewer participants are often needed for the same standard error.
- **The analysis must respect the pairing**: a paired t-test for two conditions; repeated-measures ANOVA or a mixed model for more. Collecting paired data and analysing it as independent groups throws the whole advantage away (the 9.5 audit).
- **The price** is order and carry-over effects (E1.6.2).

A paired t-test is a one-sample t-test on the differences Dᵢ, testing H₀: μ_D = 0:

$$
t=\frac{\bar D}{s_D/\sqrt{n}},\qquad \text{df}=n-1 .
$$

> **Dataset banner — synthetic teaching data (known parameter).** `two_quizzes.csv`: 20 students each sit quiz 1 and, after a revision week, quiz 2. Generated for FlippedStat with seed 1601 (block E1.6-a): a true mean gain of 1.5 points, with students' two scores strongly correlated. Claims describe this file.

**Worked example: the same 20 students, two analyses.**
1. *The means look close:* quiz 1 mean **59.81** (SD **6.99**), quiz 2 mean **61.42** (SD **5.93**). Each SD mostly reflects how much students differ from **one another**.
2. *Plot each student's pair:* **14** of 20 lie above the diagonal. The individual changes are far more consistent than the group spread suggests.
3. *Paired analysis:* mean difference **1.615**, SD of differences **2.64**, t(19) = **2.73**, 95% CI **(0.38, 2.85)**.
4. *Wrong analysis (Welch, as if independent):* the same mean difference, but a 95% CI of **(−2.54, 5.77)**, **3.4** times wider, because between-student variation has been put back into the noise.
5. *The centre barely moves; the honest width changes.*

```r
# E1.6-a  Build the paired file (seed 1601): paired t vs (wrong) Welch on the same 20 students
set.seed(1601)
ability <- rnorm(20, mean = 62, sd = 7)
quiz1 <- round(ability + rnorm(20, sd = 1.5), 1); quiz2 <- round(ability + 1.5 + rnorm(20, sd = 1.5), 1)
tq <- data.frame(student = 1:20, quiz1, quiz2); write.csv(tq, "two_quizzes.csv", row.names = FALSE)
d <- tq$quiz2 - tq$quiz1
c(mean1 = mean(quiz1), sd1 = sd(quiz1), mean2 = mean(quiz2), sd2 = sd(quiz2), improved = sum(d > 0))
c(mean_diff = mean(d), sd_diff = sd(d), r_quiz1_quiz2 = cor(quiz1, quiz2))
t.test(tq$quiz2, tq$quiz1, paired = TRUE)
t.test(tq$quiz2, tq$quiz1)$conf.int                                  # Welch: the wrong analysis, for comparison
```
`OUTPUT E1.6-a — executed by Muse (R 4.3.3): paired t 2.73, df 19, p 0.013; mean diff 1.615, SD of diffs 2.64, r 0.929, improved 14/20; means 59.81 (SD 6.99) vs 61.42 (SD 5.93); Welch CI (−2.54, 5.77)`

*Excel counterpart:* `=T.TEST(C2:C21, B2:B21, 2, 1)` (type 1 = paired) should match the paired p-value. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

[WIDGET: paired vs Welch interval widths, rebuilt on `two_quizzes.csv` (block E1.6-a) — Muse fix pass]

**Three or more conditions: repeated-measures ANOVA.** When the same people appear in every condition, each person becomes a level of a "subjects" factor, and individual differences are removed from the error term:

$$
\text{independent: } \text{SS}_{\text{error}}=\text{SS}_w,\qquad \text{repeated measures: } \text{SS}_{\text{error}}=\text{SS}_w-\text{SS}_{\text{subjects}} .
$$

A smaller error usually means more power, provided the reduction outweighs the loss of error degrees of freedom, which fall from n − k to (n − 1)(k − 1).

> **Dataset banner — synthetic teaching data (known parameter).** `three_tasks.csv`: 12 students each attempt three revision tasks (recall, application, explanation), scored out of 10, in counterbalanced order. Generated for FlippedStat with seed 1602 (block E1.6-b). Claims describe this file.

**Worked example: three tasks, the same 12 students.**
1. *Task means:* **6.83 / 6.08 / 4.17**; medians **6.5 / 6.0 / 4.0**.
2. *Repeated-measures ANOVA:* task F = **31.31** on **(2, 22)** df, p = **3.7e-07**.
3. *Friedman test* (ranks within each student, the within-subject counterpart of the rank tests in E1.12): χ² = **17.24** on 2 df, p = **0.00018**.
4. *Do the two routes agree?* **Agree** — both routes reject H₀ (p 3.7e-07 and p 0.00018). They make different assumptions, so agreement is reassuring and disagreement is worth reporting.

```r
# E1.6-b  Build the three-task file (seed 1602): repeated-measures ANOVA and Friedman test
set.seed(1602)
person <- rnorm(12, mean = 0, sd = 1.2)
recall <- pmin(10, pmax(0, round(7.0 + person + rnorm(12, sd = 0.8))))
application <- pmin(10, pmax(0, round(6.2 + person + rnorm(12, sd = 0.8))))
explanation <- pmin(10, pmax(0, round(5.0 + person + rnorm(12, sd = 0.8))))
tt <- data.frame(id = 1:12, recall, application, explanation); write.csv(tt, "three_tasks.csv", row.names = FALSE)
sapply(tt[, -1], mean); sapply(tt[, -1], median)
long <- reshape(tt, direction = "long", varying = c("recall", "application", "explanation"),
                v.names = "score", timevar = "task", times = c("recall", "application", "explanation"), idvar = "id")
summary(aov(score ~ factor(task) + Error(factor(id) / factor(task)), data = long))
friedman.test(as.matrix(tt[, c("recall", "application", "explanation")]))
```
`OUTPUT E1.6-b — executed by Muse (R 4.3.3): task means 6.83/6.08/4.17, medians 6.5/6.0/4.0; RM-ANOVA F(2,22) 31.31, p 3.66e-07; Friedman χ² 17.24, p 0.00018`

*Excel has no built-in repeated-measures ANOVA;* use R or Python for this design, and keep Excel for the two-condition paired check above.

> **Picture it.** A within-subject design weighs the same suitcase on two scales, instead of different suitcases on each and wondering whether the scales or the suitcases differ. *Where the picture breaks:* if the suitcase itself changes between weighings, through learning or fatigue, the comparison blurs.

**Where you meet it.** The same athletes test two shoe models, so a fast runner contributes to both averages. Each user tries two interface designs, and the analysis compares each person's two completion times.

**Try 1.** Why can a within-subject design not test two ways of teaching the same first topic?
*Answer:* Once a student has learned the topic one way, they cannot unlearn it to be taught the other way. The first condition permanently changes the second, which is irreversible carry-over (E1.6.2).

**Check yourself.** The main gain of a within-subject design is: (a) no need to counterbalance; (b) no need for consent; (c) shorter outcomes; (d) removal of between-person variation.
*Answer:* (d).

**In one minute.** Each unit gets every condition and is its own control, which removes between-person variation and sharpens precision. Analyse with the pairing: paired t, repeated-measures ANOVA, or Friedman. Watch the order in which conditions are met.

<!-- EXT START -->
> ### E1.6.2 Carry-Over *(Extension)*
>
> Everyone tries app A first, then B, and B scores higher. Is B better, or are students simply warmed up by the time they reach it?
>
> **The idea.** **Order effects** (practice or fatigue from going second) and **carry-over** (a lingering effect of the first condition on the second) can bias a within-subject comparison. **Counterbalancing** randomises the order across participants, so these effects fall equally on both conditions and cancel.
> - The simplest **crossover** design: half the participants follow A→B and half B→A, and the comparison is averaged over the two orders.
> - **Washout** periods, a gap with no treatment between conditions, let the first condition's effect fade.
> - If carry-over is strong and cannot be washed out, as when the first condition teaches something permanent, give up the pairing and use a between-subject design.
>
> **Worked example: an order effect (illustrative numbers).** Suppose second sessions score 3 points higher whichever app is used, purely through practice with the format, and B is truly 1 point better than A.
> 1. *All A first:* B − A = 1 + 3 = **+4**. Practice is credited to B.
> 2. *Counterbalanced:* order A→B gives B − A = +4; order B→A gives B − A = 1 − 3 = **−2**. Averaged over equal halves: (4 − 2)/2 = **+1**, the true difference.
> 3. *The two orders also reveal the order effect itself:* half their difference, (4 − (−2))/2 = 3 points.
>
> > **Picture it.** Counterbalancing lets each team start half its matches on the windy side, so the wind is shared and does not decide the league. *Where the picture breaks:* it cannot fix a team that permanently learned from the first match, because that carry-over travels with the team into every later one.
>
> **Where you meet it.** Crossover drug trials use washout periods for short-acting drugs. Taste tests use water between samples and a random tasting order.
>
> *Practise.* Order A→B gives B − A = +5; order B→A gives B − A = +1. Interpret. *Answer:* averaged over orders, B is 3 points better; the orders differ by 4, so an order (practice) effect of about 2 points favours whichever app comes second. *Check:* counterbalancing addresses (a) sample size; (b) order effects; (c) blinding; (d) non-response? *Answer:* (b).
>
> **In one minute.** Order effects and carry-over can bias a within-subject comparison. Counterbalance the order, wash out where you can, and give up the pairing when carry-over is permanent.
<!-- EXT END -->

### E1.6.3 Online Experiments

A website shows half its visitors a green button and half a blue one, and records who clicks. That is a genuine randomised experiment, run at a scale of thousands of units.

**The idea.** **A/B/n tests** randomise users to two or more versions and compare a pre-chosen outcome. The traps are familiar ones at larger scale:
- **peeking** at results and stopping early when p dips below 0.05;
- watching **many metrics** and reporting the flattering one;
- **novelty effects** that fade after the first days;
- units that are **not independent**, because the same user returns.

Three rules follow.
1. **Fix the sample size, the stopping rule and the primary metric in advance**, or use a **sequential method** designed for repeated looks, so the error rate you quote is the error rate you have.
2. **Randomise users, not page views**, so each person consistently sees one version and the unit of randomisation matches the unit of analysis.
3. **Judge practical size.** A large n makes tiny effects significant, so read the size of the difference and its interval, not the p-value alone.

**Worked example: peeking inflates false positives (simulation, seed 1603).** Block E1.6-c simulates 2,000 experiments in which there is **no true difference**. Each tests after every 20 new participants per arm, up to 200, and "stops for success" the first time p < 0.05.
1. *Fixed n, one test at the end:* false-positive rate **0.055 (5.5%)**, close to the nominal 5%.
2. *Peek and stop:* false-positive rate **0.189 (18.9%)**. Every one of those "wins" is a false alarm.
3. *Why:* ten looks give the test ten chances to cross 0.05 by luck. One early peek is not free.

The interactive runs the same experiment live and adds two more forking paths, trying several outcomes and dropping an "outlier" when the result is not significant. Its numbers are draws (*seed 1, the course default*) and move with the seed. The rise above 5% is the lesson; the exact figure is not.

```r
# E1.6-c  Optional stopping under H0: fixed n vs peek-and-stop (2,000 simulated studies, seed 1603)
set.seed(1603)
looks <- seq(20, 200, by = 20)
one_study <- function() {
  a <- rnorm(200); b <- rnorm(200)                                   # no true difference
  p <- sapply(looks, function(n) t.test(a[1:n], b[1:n])$p.value)
  c(fixed = p[length(p)] < 0.05, peek = any(p < 0.05)) }
res <- t(replicate(2000, one_study()))
c(fixed_n_false_positive = mean(res[, "fixed"]), peek_and_stop_false_positive = mean(res[, "peek"]))
```
`OUTPUT E1.6-c — executed by Muse (R 4.3.3): fixed-n false-positive 0.055 (5.5%), peek-and-stop 0.189 (18.9%); 2,000 studies, seed 1603`

[WIDGET: optional-stopping simulator, outcomes tried / peek / drop an outlier; "a draw, seed 1" — Muse fix pass]

> **Picture it.** An A/B test is a split screen: the same stream of visitors divided between two windows with one thing changed. *Where the picture breaks:* checking the scoreboard every minute and stopping when your team leads is not a fair match, and stopping a test at a lucky peek is the same manoeuvre with a p-value.

**Where you meet it.** Learning platforms test two versions of quiz feedback, randomising students once and fixing the outcome (the next attempt's score) in advance. E-commerce tests checkout designs, where a small gain is worth money and a peeking false alarm wastes a redesign.

**Try 1.** Why assign by user ID rather than by page view?
*Answer:* A returning user assigned by page view would see both versions, contaminating the comparison, and their repeated views would be counted as independent units when they are not.

**Check yourself.** Stopping an A/B test as soon as p < 0.05: (a) inflates false positives; (b) harmlessly saves time; (c) is required; (d) removes bias in the estimate.
*Answer:* (a).

**In one minute.** Online experiments are randomised designs at scale, with the same unit discipline. Do not peek and stop: fix the stopping rule in advance. Judge practical size. Next: how large the experiment needed to be.

**Where this goes next.** E1.7 (power and sample size), and back to 7.9.3 (paired differences) and 8.9.1 (p-hacking).
*Reading:* OIS §7.2 (paired data); Kohavi, R., Longbotham, R., Sommerfield, D. & Henne, R. M. (2009), "Controlled experiments on the web: survey and practical guide", *Data Mining and Knowledge Discovery* 18: 140–181. Reference only: ADA Ch. 11 (counterbalancing); instructors only: BRU Ch. 3 (A/B testing).
<!-- TOPIC E1.6 END -->

<!-- TOPIC E1.7 START -->
## E1.7 Power and Sample Size

*Module 6: Research Design and Non-parametric Methods · Topic 7 of 25 · Practice · Intermediate*
◀ E1.6 Repeated Measures, Crossover and A/B/n Tests · E1.8 Questionnaire Design and Likert Data ▶
**Study time: about 65 minutes** (E1.7.1 55 · AI/workbench 10)

**Companion slides for Topic E1.7 (Power and Sample Size):** [slides (PDF)](slides/topics/E1/E1_7/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_7/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

How many students per arm would you need to detect a standardised effect of d = 0.4 with 80% power, and how would you defend that number to a sceptical committee? Two routes answer the question, a formula and a simulation, and they should agree where both apply. This builds directly on 8.3.2.

The session takes 45 minutes: **20** on lessons and worked examples, **15** practising, **5** on Ask-AI drafting and checklist reading, and **5** on quick checks and reflection.

### E1.7.1 Formula and Simulation Approaches

**The idea.**
- **Formula route.** For two groups and a standardised difference d, at two-sided significance level α and power 1 − β:

$$
n\ \text{per group}\approx\frac{2\,(z_{1-\alpha/2}+z_{1-\beta})^2}{d^{2}} .
$$

- **Simulation route.** Generate synthetic data under the assumed effect and the **actual design**, analyse each dataset exactly as planned, and count how often the test rejects. That proportion estimates the power.

Three habits follow.
1. The formula is quick and transparent for simple designs. **Simulation** handles clusters, attrition, skewed outcomes and complex analyses, because it rehearses the study you will actually run.
2. **Inflate for attrition and for clustering.** The formula's n counts analysed, independent observations, not invitations sent (E1.10.3).
3. **State and defend every assumption** in the protocol: effect size, variability, attrition, clustering. The sample size is only as honest as its inputs.

**Worked example: d = 0.4, 80% power, α = 0.05.**
1. *Formula:* 2 × (1.960 + 0.842)²/0.4² = 2 × 7.849/0.16 = **98.1**, so round up to **99** per group.
2. *t-based calculation* (`power.t.test`), which allows for estimating the SD: about **100** per group.
3. *Simulation* (block E1.7-a, seed 1701, 2,000 replications): power **79.1%** at n = 99 and **80.3%** at n = 100. Each estimate carries a Monte Carlo SE of about √(0.8 × 0.2/2000) ≈ **0.009**, so a figure within about 2 points of 80% agrees with the formula.
4. *What 50 per group buys:* power **50.7%**. A non-significant result from that study would be weak evidence of no effect, because the study would miss a real effect of this size about half the time.

```r
# E1.7-a  Formula, t-based and simulated power for d = 0.4 (seed 1701; 2,000 replications per n)
z <- qnorm(c(0.975, 0.80)); c(formula_n = 2 * sum(z)^2 / 0.4^2)
power.t.test(delta = 0.4, sd = 1, sig.level = 0.05, power = 0.80)$n
sapply(c(50, 99, 100), function(n) power.t.test(n = n, delta = 0.4, sd = 1)$power)   # analytic power
set.seed(1701)
sim_power <- function(n, reps = 2000) mean(replicate(reps, t.test(rnorm(n, 0.4), rnorm(n, 0))$p.value < 0.05))
c(sim_50 = sim_power(50), sim_99 = sim_power(99), sim_100 = sim_power(100))
```
`OUTPUT E1.7-a — executed by Muse (R 4.3.3): formula n 98.11 → 99; t-based 99.08 → 100; analytic power 0.508/0.800/0.804 at n 50/99/100; simulated power 0.507/0.791/0.803`

The course interactive runs the same simulation live (*1,000 replications; a draw, seed 7, the course default*). Its estimates move with the seed and carry a Monte Carlo SE of about 1.3 points at 1,000 replications. The lesson figures come from block E1.7-a.

[WIDGET: power curve against n per group, formula line and simulated points; d and n sliders; "a draw, seed 7" — Muse fix pass]

> **Picture it.** Power analysis is deciding how big a net to buy before fishing. It depends on the size of fish you care about (the effect), how murky the water is (the variability), and how often you will accept coming home empty-handed. *Where the picture breaks:* guessing implausibly big fish to justify a small net is the commonest mistake, and it manufactures studies that can neither confirm nor rule out an effect.

**A blood-pressure trial, rehearsed before any data exist.** A new drug is compared with standard medication, blinded, with an SD of 12 mmHg in each group and a smallest effect worth detecting of **3 mmHg**.
1. *With 100 per group:* SE of the difference = √(12²/100 + 12²/100) = **1.70** mmHg. The two-sided 5% cut-offs sit at ±1.96 × 1.70 = ±3.33 mmHg, beyond the effect itself, so power is only about **42%**. An inconclusive result would be the likely outcome, and an underpowered trial is not cheap: it is often the most expensive kind.
2. *With 500 per group:* SE = **0.76**, cut-offs ±1.49 mmHg, comfortably inside 3 mmHg.
3. *For 80% power:* the alternative's centre must lie (0.84 + 1.96) = **2.8** SEs from 0, so SE = 3/2.8 = 1.071, and n = 2 × 144/1.071² ≈ **251** per group.

$$
\text{distance between centres}=(z_{1-\beta}+z_{1-\alpha/2})\times\text{SE}.
$$

For 90% power at α = 0.05 the distance becomes 1.28 + 1.96 = 3.24 SEs. And 80% is a convention, not a law: weigh the risk to participants, the cost of enrolment, and the cost of missing a real effect.

*Credits:* the blood-pressure walk-through is adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (CC BY-SA 3.0) §7.4. This adaptation: CC BY-SA 4.0.

```r
# E1.7-b  The blood-pressure trial: SE, power at n = 100, and n for 80% power
se <- function(n) sqrt(12^2 / n + 12^2 / n)
c(se_100 = se(100), power_100 = pnorm((3 - 1.96 * se(100)) / se(100)), se_500 = se(500),
  n_80 = 2 * 144 / (3 / (qnorm(0.975) + qnorm(0.80)))^2)
```
`OUTPUT E1.7-b — executed by Muse (R 4.3.3): SE 1.697/0.759, power at n = 100 0.424, n for 80% 251.16 → 251`

**Ask AI to draft it for you.**
> Draft R code (fixed seed) that estimates power by simulation: 2,000 replications, two groups of n each, normal outcomes differing by d SDs, Welch t-test at α = 0.05; print power for n = 50, 100 and 150, and the formula approximation beside each.

Check three things. Does each replication generate fresh data and run exactly the planned test, including any clustering or missing-data handling your real study has? Is power the proportion of replications with p < 0.05, over enough replications that simulation noise is small beside the decision? Is the seed fixed and reported?

**Try 1.** d = 0.5, power 0.8, α = 0.05. What does the formula give?
*Answer:* 2 × 7.849/0.25 = 62.8, so 63 per group.

**Check yourself.** Halving d multiplies the required n by about: (a) 0.5; (b) 2; (c) 4; (d) 8.
*Answer:* (c). n scales with 1/d².

**In one minute.** Use the formula for simple designs and simulation for realistic ones, and state every assumption. Inflate for attrition and clustering. With the study sized, the elective turns from designing experiments to measuring well.

**Where this goes next.** E1.10.3 (survey sample size), E1.13.1 (power assumptions in the protocol), and back to 8.3.2 (power and sample size).
*Reading:* OIS §7.4. Reference only: MAD §6.2.
<!-- TOPIC E1.7 END -->

<!-- TOPIC E1.8 START -->
## E1.8 Questionnaire Design and Likert Data

*Module 6: Research Design and Non-parametric Methods · Topic 8 of 25 · Essential · Practice · 4 Fundamental*
◀ E1.7 Power and Sample Size · E1.9 Reliability and Validity ▶
**Study time: about 120 minutes** (E1.8.1 35 · E1.8.2 20 · E1.8.3 20 · E1.8.4 35 · AI/workbench 10)

**Companion slides for Topic E1.8 (Questionnaire Design and Likert Data):** [slides (PDF)](slides/topics/E1/E1_8/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_8/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

A sample size calculation cannot rescue a question that respondents understand differently. Collecting data *is* measuring: assigning numbers or labels according to rules stated in advance. A questionnaire item is a measurement, and this topic is about building it well.

The session takes 60 minutes: **5** previewing the opening question, **25** on lessons and worked examples, **20** practising, **5** on Ask-AI drafting and checklist reading, and **5** on quick checks and reflection.

### E1.8.1 Wording

"How often do you use AI for assignments?" Does that mean a chatbot, a grammar checker, or both? Every assignment, this term, or ever?

**The idea.** Good items are **clear**, **specific** about the time frame and the behaviour, **answerable** from memory, and **neutral** in tone.
- **Define every term** a respondent might read two ways: "AI chatbots such as Copilot, not spell-checkers".
- **Give a reference period**: "in the past four weeks", short enough to recall honestly and long enough to cover typical behaviour.
- **Ask about concrete behaviour** respondents can recall and count, rather than vague opinions about themselves.

**From construct to variable.** **Operationalisation** turns a meaningful but vague construct into a measurement another researcher could repeat. Keep four ideas apart, because each marks a place a study can fail:

| Term | Meaning | Example |
|---|---|---|
| Theoretical construct | What you want to measure; not directly observable | exam stress |
| Measure | The tool used to observe it | a 10-item questionnaire |
| Operationalisation | The reasoning that links measure to construct | why these 10 items reflect stress |
| Variable | What applying the measure produces | each student's total score |

Even age, the simplest variable, involves three choices: **resolution** (years, months or days), **reference point** (since birth or since conception) and **method** (self-report, a parent, records). Every questionnaire item makes the same three choices, whether its author notices or not.

**Worked example: rewrite one item.**

| Original | Flaw | Rewrite |
|---|---|---|
| How often do you use AI for assignments? | vague tool and period | In the past 4 weeks, on how many of your written assignments did you use an AI chatbot (e.g. Copilot)? 0 / 1–2 / 3–5 / more than 5 |
| Do you find the course useful and well organised? | two questions at once | Split into two items (E1.8.2) |
| Don't you agree the new timetable is better? | leading | How do you rate the new timetable? (very poor … very good) |

**Wording is a systematic effect, not noise.** In the course's split-ballot interactive, random halves of respondents see "more funding for mental health" or "raise fees to fund counselling" for the same policy. *Its default draw (seed 3, course default; illustrative synthetic data):* support is 72% against 43%. The gap is far larger than either margin of error. It moves little with the seed, which is the point: wording shifts answers systematically.

[WIDGET: split-ballot wording interactive; "a draw, seed 3" — Muse fix pass]

> **Picture it.** A survey item is a key cut for one lock: precise wording opens exactly the construct you intend; vague wording half-opens many doors. *Where the picture breaks:* pilot testing is trying the key in the lock with real respondents before printing hundreds of copies.

**Ask AI to draft it for you.**
> Critique these survey items for vagueness, missing time frames, undefined terms, jargon, double negatives and leading wording; suggest a rewrite for each that keeps my intended meaning: [paste].

Check two things. Does each rewrite keep your intended construct, or has the critique quietly changed what you set out to measure? Are time frames and definitions added wherever an item could be read two ways?

**Try 1.** Rewrite: "Don't you think the library isn't open enough?"
*Answer:* "How satisfied are you with the library's opening hours during term? (very dissatisfied … very satisfied)". It removes the double negative and the leading frame.

**Check yourself.** Which improves an item? (a) adding "don't you agree"; (b) using jargon; (c) asking two things; (d) adding a time frame.
*Answer:* (d).

**In one minute.** Write items that are clear, specific, answerable and neutral. Define ambiguous terms and give a reference period. Pilot with real respondents. Next: items that push respondents towards an answer.

### E1.8.2 Leading and Double-Barrelled Items

"Do you find the course useful and well organised?" Suppose it is useful but chaotic. What do you answer, and what will the analyst think your answer meant?

**The idea.** Avoid four related flaws.
- **Leading:** the item signals the desired answer. "Most students like the new timetable — do you?" makes disagreement feel like deviance.
- **Loaded:** the wording carries a judgement. "Should the *wasteful* printing budget be cut?"
- **Double-barrelled:** two questions in one. Split it, so each answer has one meaning.
- **Presumptive:** the item assumes what it claims to measure. "How much has the app improved your grades?" offers no honest answer to a student whose grades fell.

**Worked example: diagnose three items.**
1. "Useful and well organised": double-barrelled. Split into a usefulness item and an organisation item.
2. "Why do you prefer online lectures?": presumptive. Ask first which format the respondent prefers.
3. "Wouldn't you agree that…": leading. Replace with a balanced rating question.

**Sort the items.** Leading/loaded, double-barrelled, presumptive, or OK? (a) "How much has the app improved your grades?" (b) "Is the shuttle bus fast and comfortable?" (c) "Should the wasteful printing budget be cut?" (d) "How satisfied are you with the shuttle bus frequency?"
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) presumptive; (b) double-barrelled; (c) loaded; (d) OK.

> **Picture it.** A leading question is a referee pointing at the goal before the shot is taken. *Where the picture breaks:* even a single approving adjective tilts the field, and respondents politely roll downhill towards it.

**Try 1.** Fix: "How useful and enjoyable were the tutorials?"
*Answer:* Two items: "How useful were the tutorials for your learning?" and "How enjoyable were the tutorials?", each on its own balanced scale.

**Check yourself.** A double-barrelled item: (a) asks two things at once; (b) has two response options; (c) is used twice; (d) is reverse-coded.
*Answer:* (a).

**In one minute.** No leading or loaded words; one question per item; no presumed effects. Next: the answer scale.

### E1.8.3 Response Scales

Five points or seven? A neutral middle, or force a direction? A "don't know" option, or none? These choices change the answers you collect, even when the question is blameless.

**The idea.** For **Likert-type** scales (ordered agree–disagree or satisfaction scales):
- **Label every point** in words.
- **Balance** the two directions. "Excellent / Very good / Good / Fair" offers three shades of praise and no way to say "poor", so the average is pushed up by construction.
- **Five or seven points** are usually enough; more adds little once respondents cannot reliably distinguish neighbouring labels.
- Offer a **neutral** or **"don't know"** option when it is a real answer. "Don't know" is **not** the midpoint: keep it as a separate category, never coded 3 on a 1–5 scale.
- **Keep direction consistent**, or mark reverse-coded items clearly and recode them before any summing.

**Worked example: fix a scale.**
1. Original: Excellent / Very good / Good / Fair. A dissatisfied respondent has no option.
2. Balanced five-point: Very dissatisfied / Dissatisfied / Neutral / Satisfied / Very satisfied, with matching labels on each side.
3. Add "Don't know / not applicable" beside the scale, not on it.

> **Picture it.** A response scale is a ruler for opinions: unequal or missing markings distort every reading. *Where the picture breaks:* an opinion someone does not hold is not a reading at the middle of the ruler, so it needs a separate box.

**Where you meet it.** Frequency scales (Never / Rarely / Sometimes / Often / Always) work best when the item states the reference period, so respondents know what "often" is counted over.

**Try 1.** What goes wrong if "Don't know" is coded 3 on a 1–5 scale?
*Answer:* Non-opinions become apparent neutral opinions. The mean and the share of neutral responses are both distorted, and a polarised item can look moderate.

**Check yourself.** "Excellent / Very good / Good / Fair" is: (a) balanced; (b) unbalanced towards positive; (c) ordinal and therefore fine; (d) nominal.
*Answer:* (b).

**In one minute.** Label every point and balance the directions. Five to seven points usually suffice. Keep "don't know" off the scale. Next: reporting what the scale produces.

### E1.8.4 Reporting Distributions Rather Than Means

Course A averages 3.60 and Course B 3.85 on a 5-point item. They look almost identical. In A almost everyone chose 3 or 4; B is polarised between the extremes.

**The idea.** Likert responses are **ordinal**: ordered categories whose gaps need not be equal. Their means hide the **shape** of opinion.
- **Report the distribution**: the percentage in each category, with n, shown as **diverging stacked bars** centred on neutral, with disagreement extending one way and agreement the other.
- Add the **median** as a one-number companion.
- If you report means, perhaps for comparison with earlier years, show the distribution beside them.

**Worked example: same-looking means, different courses (illustrative counts, n = 100 each).**

| Response | 1 | 2 | 3 | 4 | 5 | Mean | Median |
|---|---|---|---|---|---|---|---|
| Course A | 0 | 5 | 35 | 55 | 5 | **3.60** | 4 |
| Course B | 20 | 5 | 5 | 10 | 60 | **3.85** | 5 |

1. Course A is a consensus around mild satisfaction: 90% chose 3 or 4.
2. Course B is polarised: 60% chose 5, but **a quarter** chose 1 or 2.
3. The means differ by only 0.25. The distributions tell completely different stories, and Course B needs a conversation with its unhappy quarter.

```r
# E1.8-a  Two illustrative courses: means hide shape; the distribution does not
counts <- rbind(A = c(0, 5, 35, 55, 5), B = c(20, 5, 5, 10, 60)); colnames(counts) <- 1:5
mean_of <- function(k) sum(k * 1:5) / sum(k)
median_of <- function(k) which(cumsum(k) >= sum(k) / 2)[1]
cbind(counts, n = rowSums(counts), mean = apply(counts, 1, mean_of), median = apply(counts, 1, median_of),
      pct_low = 100 * rowSums(counts[, 1:2]) / rowSums(counts))
barplot(t(100 * counts / rowSums(counts)), horiz = TRUE, legend.text = TRUE, xlab = "% of respondents")
```
`OUTPUT E1.8-a — executed by Muse (R 4.3.3): Course A mean 3.60, median 4, low share 5%; Course B mean 3.85, median 5, low share 25%; counts A 0/5/35/55/5, B 20/5/5/10/60`

[WIDGET: diverging stacked bars for Courses A and B, from block E1.8-a; toggle "means only" / "distribution" — Muse fix pass]

> **Picture it.** A Likert mean is a smoothie: you know its average sweetness, not whether it came from bananas or from lemons and sugar. *Where the picture breaks:* show the fruit bowl, the full distribution, beside the smoothie, and let readers judge the mixture.

**Where you meet it.** In course evaluations, report the percentage in each category, so a polarised class is not mistaken for a contented one. "52% support, 31% oppose, 17% unsure" beats "mean 3.2", because a decision-maker sees the size of each camp.

**Ask AI to draft it for you.**
> Draft R code for a diverging stacked horizontal bar chart of 5-level Likert responses for 3 items, centred on the neutral category, with percentages labelled and n shown per item. Exclude 'Don't know' from the bars but print its count.

Check three things. Are the bars centred on neutral? Do the percentages sum to 100 per item once "don't know" is excluded, and is that exclusion stated? Is n shown for every item?

**Try 1.** Suggest two summaries for one Likert item besides the mean.
*Answer:* The percentage in each category (or the distribution chart), and the median; the share agreeing (4 or 5) is a useful third.

**Check yourself.** For a single Likert item the most informative report is: (a) the mean to two decimals; (b) the full distribution with n; (c) the mean and SD; (d) the mode only.
*Answer:* (b).

**In one minute.** Likert responses are ordinal, so report their distribution first, with n, and the median. Means hide polarisation. Next: is the measure even consistent?

**Where this goes next.** E1.9 (reliability and validity), E1.14.2 (auditing an AI-drafted questionnaire), E2.12.1 (ordinal models), and back to 1.3.1 (scales of measurement) and 2.5.2 (question wording).
*Reading:* Pew Research Center, "Writing survey questions" (web guide); Sullivan, G. M. & Artino, A. R. (2013), "Analyzing and interpreting data from Likert-type scales", *Journal of Graduate Medical Education* 5(4): 541–542. Reference only: MAD Ch. 1 §1.7–1.10 (partial); ADA Ch. 3–4 (partial).
<!-- TOPIC E1.8 END -->

<!-- TOPIC E1.9 START -->
## E1.9 Reliability and Validity

*Module 6: Research Design and Non-parametric Methods · Topic 9 of 25 · Concept · 1 Fundamental, 2 Intermediate*
◀ E1.8 Questionnaire Design and Likert Data · E1.10 Sampling Designs ▶
**Study time: about 105 minutes** (E1.9.1 35 · E1.9.2 30 · E1.9.3 30 · AI/workbench 10)

**Companion slides for Topic E1.9 (Reliability and Validity):** [slides (PDF)](slides/topics/E1/E1_9/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_9/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

A well-worded scale still has to pass two tests. **Reliability** asks whether it measures consistently: its precision. **Validity** asks whether it measures the right thing: its accuracy. A bathroom scale is reliable. Step on it holding a sack of potatoes and it stays reliable, giving the same reading each time, but it becomes invalid as a measure of your weight. Reliability is necessary for validity, never sufficient.

The session takes 30 minutes: **5** previewing the opening question, **15** on the lessons and worked examples, **5** on try-it items and Ask-AI drafting, and **5** on quick checks and reflection.

### E1.9.1 Test-Retest

A stress questionnaire gives a student 32 on Monday and 14 the next Monday, though nothing in their life has changed.

**The idea.** **Test–retest reliability** measures the same people twice under similar conditions and summarises agreement by a correlation, or by an **intraclass correlation** (ICC). Values above about 0.7 are often treated as acceptable for research; higher-stakes decisions demand more.
- **Choose the retest interval with care.** Too short, and memory of the first answers inflates agreement. Too long, and genuine change deflates it, punishing a good instrument.
- **Unreliable measures attenuate (shrink) every correlation they touch** and weaken power, because measurement noise is added before any relationship is estimated.
- **Report the reliability evidence** wherever the scores are used.

Other kinds of reliability ask for consistency across different things:

| Type | Consistency across… | Question |
|---|---|---|
| Test–retest | time | Measure again later: same answer? |
| Inter-rater | people | Someone else measures: same answer? |
| Parallel forms | equivalent instruments | A different but equivalent form: same answer? |
| Internal consistency | the items of one instrument | Do the items agree with each other? (E1.9.2) |

Require each kind only where the same thing is meant to be measured in the same way. A course assessed by a project and an exam that deliberately measure different skills has low internal consistency as a whole, and should.

**Worked example: six students, two weeks apart (illustrative scores).** Week 1: 12, 15, 9, 20, 14, 17.
1. *Stable instrument,* week 2: 13, 15, 10, 19, 14, 18. Students keep almost the same order: r = **0.98**.
2. *Unstable instrument,* week 2: 18, 9, 15, 12, 20, 10. The order is scrambled: r = **−0.49**, though the two weeks' averages are similar.
3. *Could the unstable version detect a real change in stress?* No: a large score change would most likely be measurement noise.

```r
# E1.9-a  Test-retest correlations for two illustrative instruments
week1 <- c(12, 15, 9, 20, 14, 17)
stable <- c(13, 15, 10, 19, 14, 18); unstable <- c(18, 9, 15, 12, 20, 10)
c(r_stable = cor(week1, stable), r_unstable = cor(week1, unstable),
  mean_w1 = mean(week1), mean_stable = mean(stable), mean_unstable = mean(unstable))
```
`OUTPUT E1.9-a — executed by Muse (R 4.3.3): r stable 0.9845, r unstable −0.4949; means 14.5/14.83/14.0`

> **Picture it.** Reliability is a bathroom scale giving the same reading twice in a row, so a different reading tomorrow means something changed. *Where the picture breaks:* a consistent scale can be consistently wrong, 5 kg high every time. That is a failure of validity.

**Where you meet it.** Blood pressure is often measured twice and averaged, buying reliability. Parallel test forms are checked for consistent scores, so a result does not depend on which form a student received.

**Try 1.** Retest r = 0.45. What does that do to correlations with other variables?
*Answer:* It attenuates them. Much of each score is noise, so correlations with other measures, and power, will be weaker than the true relationship.

**Check yourself.** Test–retest reliability is about: (a) closeness to the true value; (b) sample size; (c) consistency over time; (d) bias.
*Answer:* (c).

**In one minute.** Reliability is consistency, not correctness. Summarise test–retest agreement with r or an ICC, choosing the interval with care. Unreliability weakens every later analysis. Next: consistency within a scale.

### E1.9.2 Internal Consistency

An 8-item "study engagement" scale is summed into one score. Do the items all measure the same thing, or is one of them really about sleep?

**The idea.** **Internal consistency** asks whether items meant for one construct move together. **Cronbach's α** summarises it:

$$
\alpha=\frac{k}{k-1}\left(1-\frac{\sum s^2_{\text{item}}}{s^2_{\text{total}}}\right),
$$

where k is the number of items. α is large when the total score varies much more than the items do separately, which happens when items rise and fall together.
- **α ≥ 0.70** is a common rule-of-thumb guide for a research scale, not a guarantee.
- **α rises as items are added**, even if the scale is not one construct, because a longer sum is steadier whether or not its parts belong together.
- So **α is not proof of unidimensionality**. That stronger claim needs the factor-analytic checks of E4.
- **Recode reverse-worded items before computing α**, and use **corrected item–total correlations** (each item against the total of the *other* items) to find an item that does not belong.

**Worked example: four items.**
1. Item variances 1.2, 1.0, 1.1 and 0.9 sum to **4.2**.
2. The total-score variance is **10.4**: much larger, because the items move together.
3. α = (4/3) × (1 − 4.2/10.4) = (4/3) × 0.596 = **0.795**.
4. If the total variance were only 6, with the same item variances, α would be (4/3) × (1 − 0.7) = 0.40: the items would barely hang together.

```r
# E1.9-b  Cronbach's alpha from the four-item summary, and from item data with a reverse-worded item
alpha_from <- function(item_var, total_var) { k <- length(item_var); k / (k - 1) * (1 - sum(item_var) / total_var) }
c(alpha_10.4 = alpha_from(c(1.2, 1.0, 1.1, 0.9), 10.4), alpha_6 = alpha_from(c(1.2, 1.0, 1.1, 0.9), 6))
set.seed(1902)                                                       # synthetic 5-item scale; q3 reverse-worded
trait <- rnorm(150); items <- sapply(1:5, function(j) pmin(5, pmax(1, round(3 + 0.9 * trait + rnorm(150, sd = 0.8)))))
items[, 3] <- 6 - items[, 3]                                         # as collected: q3 runs the other way
alpha_items <- function(X) { k <- ncol(X); k / (k - 1) * (1 - sum(apply(X, 2, var)) / var(rowSums(X))) }
fixed <- items; fixed[, 3] <- 6 - fixed[, 3]                         # recode before computing alpha
c(alpha_unrecoded = alpha_items(items), alpha_recoded = alpha_items(fixed))
round(sapply(1:5, function(j) cor(fixed[, j], rowSums(fixed[, -j]))), 2)   # corrected item-total correlations
```
`OUTPUT E1.9-b — executed by Muse (R 4.3.3): α 0.7949 (total var 10.4), 0.40 (total var 6); synthetic 5-item α unrecoded 0.325, recoded 0.853; corrected item-total 0.66/0.60/0.71/0.68/0.68`

[WIDGET: α ingredients bar chart, sum of item variances 4.2 against total variance 10.4 — Muse fix pass]

> **Picture it.** Internal consistency is a choir singing one song. If one singer is quietly on a different song, the harmony, and α, drops, and item–total correlations help you find that singer. *Where the picture breaks:* a choir singing the same note eight times is perfectly consistent but adds little: near-identical items inflate α without broadening the construct.

**Ask AI to draft it for you.**
> Draft pandas code that, for item columns q1–q8 (q3 and q6 are reverse-worded on a 1–5 scale), recodes reverse items as 6 − x, computes Cronbach's alpha from the formula, and prints each item's correlation with the total of the other items.

Check two things. Are reverse-worded items recoded **before** α is computed? Does each item–total correlation exclude the item itself?

**Try 1.** k = 5, sum of item variances 5, total variance 15. What is α?
*Answer:* (5/4) × (1 − 5/15) = 1.25 × 0.667 = **0.83**.

**Check yourself.** Cronbach's α ≥ 0.7 shows: (a) the items are reasonably consistent; (b) the scale measures what it claims; (c) one construct is proven; (d) the sample is unbiased.
*Answer:* (a).

**In one minute.** Items for one construct should correlate. α ≥ 0.70 is a guide, and α grows with length. A high α is not proof of one construct, nor of validity, which comes next.

### E1.9.3 Content and Construct Validity

A "study skills" test is perfectly reliable, giving consistent scores week after week. It asks only about typing speed.

**The idea.** **Validity** asks whether the instrument measures what it claims, **for the people and purpose at hand**. Evidence comes in several kinds:
- **Content validity:** do the items cover the whole definition of the construct, not just its easiest corner?
- **Construct validity:** do scores correlate with related measures, as theory predicts (**convergent**), and stay unrelated to measures they should not track (**discriminant**)?
- **Criterion validity:** do scores predict a relevant outcome measured independently, ideally later?

Low reliability caps how strongly a measure can correlate with anything, so it limits validity evidence. High reliability alone never makes a measure valid.

**Worked example: evidence for a study-skills scale.**

| Kind | Question | Evidence |
|---|---|---|
| Content | Do the items cover the construct? | Expert review against the written definition |
| Construct (convergent) | Correlates with related measures? | r with a time-management scale |
| Construct (discriminant) | Unrelated to irrelevant ones? | low r with typing speed |
| Criterion | Predicts an outcome? | r with next-term GPA |

The typing-speed test fails fastest on the **discriminant** row: it would correlate very highly with typing speed, which a study-skills scale should barely track.

**Validity of a whole study.** The same idea applies beyond instruments. **External validity** asks whether results generalise to other people, settings and times. A sample of psychology undergraduates threatens it only if the population is narrow **and** differs from the target in a way that matters: likely for attitudes to therapy, unlikely for a basic visual illusion. **Ecological validity** asks whether the task and setting resemble real life; it can be checked by inspection. **Face validity**, whether a measure *looks* right, carries little scientific weight, but it matters in practice because decision-makers often treat it as real validity. **Internal validity** was E1.3.1's subject.

> **Picture it.** Validity is whether your darts hit the right board; reliability is whether they cluster tightly wherever they land. *Where the picture breaks:* a tight cluster on the wrong board is reliable and invalid at once, and no amount of extra consistency moves it to the right board.

**Where you meet it.** A maths-anxiety scale should correlate with avoiding maths courses, and less strongly with general reading anxiety: the convergent and discriminant pattern in miniature.

**Sort the evidence.** Content, construct or criterion? (a) Experts check the items cover planning, note-taking and revision. (b) Scores correlate with a related engagement scale. (c) Scores predict next-term GPA. (d) Scores barely relate to an unrelated typing test.
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) content; (b) construct (convergent); (c) criterion; (d) construct (discriminant).

**Try 1.** A sleep questionnaire validated in adults is used with 14-year-olds. Concern?
*Answer:* Validity does not travel automatically. Wording, norms and what the items mean may differ for adolescents, so validity evidence is needed for that population and purpose.

**Check yourself.** Which statement is correct? (a) A reliable measure is always valid; (b) a reliable measure can still measure the wrong thing; (c) validity is shown by repeating the measurement; (d) reliability and validity are the same idea.
*Answer:* (b).

**In one minute.** A valid measure measures the right thing for its stated purpose and population. Build the case from content, construct and criterion evidence. Reliable is not enough. Next: sample the people the conclusions are about.

**Where this goes next.** E1.10 (sampling designs), E4.5.2 (Cronbach's α and its limits), and back to 12.6.2 (label bias).
*Reading:* BMJ Statistics Notes, "Cronbach's alpha" (1997); Price, P. C., Jhangiani, R. S. & Chiang, I.-C. A., *Research Methods in Psychology*, chapter on reliability and validity of measurement (open textbook). Reference only: ADA Ch. 3 p. 139.
<!-- TOPIC E1.9 END -->

<!-- TOPIC E1.10 START -->
## E1.10 Sampling Designs

*Module 6: Research Design and Non-parametric Methods · Topic 10 of 25 · Practice · 2 Intermediate, 1 Extension*
◀ E1.9 Reliability and Validity · E1.11 Non-Response and Weighting ▶
**Study time: about 65 minutes** (E1.10.1 30 · E1.10.3 25 · AI/workbench 10)

**Companion slides for Topic E1.10 (Sampling Designs):** [slides (PDF)](slides/topics/E1/E1_10/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_10/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

You need views from every faculty, but Medicine is small. A simple random sample of 400 students might include only a handful of medics and say almost nothing about them. Who gets into the sample is the external-validity question in concrete form, and it is a design choice with statistical consequences.

The session takes 60 minutes: **5** previewing the opening question, **25** on lessons and worked examples, **20** practising, **5** on Ask-AI drafting and checklist reading, and **5** on quick checks and reflection.

### E1.10.1 Stratified and Cluster Sampling

**The idea.** Four random designs are worth knowing.
- **Simple random sampling (SRS):** every case has an equal chance, drawn from a complete list.
- **Stratified sampling:** split the population into **strata** of similar cases (faculties), and sample at random **within each**. Every stratum is represented by design, and the SE can fall, because between-stratum differences are removed from the error.
- **Cluster sampling:** sample whole groups (tutorials, villages) at random and include everyone in them. Usually cheaper, and needs only a list of clusters, but it typically **inflates** the SE, because members of a cluster resemble each other.
- **Multistage sampling:** sample clusters, then sample cases within each chosen cluster. Most large household surveys work this way.

Two habits follow.
1. **Stratify on variables related to the outcome** for the biggest precision gain. Allocation can be proportional, or deliberately **oversample** small strata and **weight them back down** so the overall estimate stays representative (E1.11.2).
2. **Price the clustering cost** with the design effect (E1.10.2) and analyse with survey-aware methods.

| Design | Works best when | Cost |
|---|---|---|
| Stratified | cases within each stratum are similar on the outcome | analysis more complex than SRS |
| Cluster / multistage | each cluster is varied inside but clusters resemble each other | far cheaper fieldwork; analysis needs the design effect |

**Worked example: SE of a mean, n = 400 (illustrative).**
1. Simple random sample: SE **0.50**.
2. Stratified by faculty, where faculties differ on the outcome: SE **0.44**.
3. Cluster sample of 20 tutorials × 20 students, ICC 0.05: SE = 0.50 × √1.95 = **0.70**.
4. Same headcount, three precisions. The design, not just n, decides.

**Worked example: malaria in 30 villages.** The aim is to test 150 people in a forested area with 30 similar villages where travel is slow and expensive.
1. Simple random sampling would send teams to almost every village: precise, but very costly.
2. The villages are similar to each other, and each contains a mix of people, which is exactly when clustering costs little precision.
3. A cluster or multistage design suits: sample, say, a handful of villages at random, then people within them, and analyse with the design effect.

*Credits:* the four-design framing and the villages example are adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (CC BY-SA 3.0) §1.3.5. This adaptation: CC BY-SA 4.0.

> **Picture it.** Stratified sampling is tasting every dish on a buffet, a little from each. Cluster sampling is eating everything on a few randomly chosen tables. *Where the picture breaks:* tables where everyone ordered the same dish (a high ICC) tell you far less than their headcount suggests.

**Where you meet it.** Hong Kong household surveys commonly stratify by area and then sample dwellings within selected areas, combining geographic coverage with manageable fieldwork. A university survey can stratify by faculty so small faculties are heard, and an in-class survey clusters by tutorial because visiting whole classes is the practical route.

**Try 1.** There is no list of students, but there is a complete list of tutorials. Which design?
*Answer:* Cluster (or two-stage) sampling of tutorials, analysed with the design effect, since students within a tutorial are correlated.

**Check yourself.** Stratified sampling usually: (a) reduces precision for the same n; (b) needs no list; (c) equals cluster sampling; (d) guarantees each stratum is represented.
*Answer:* (d).

**In one minute.** Stratify for guaranteed representation and often better precision. Cluster when lists or travel make it practical, and price the cost. Weight back if you oversample. Next: measure that clustering cost exactly.

<!-- EXT START -->
> ### E1.10.2 Design Effect *(Extension)*
>
> Your cluster sample of 400 students behaves, in precision, like a simple random sample of only about 205.
>
> **The idea.** The **design effect**, DEFF, is the variance of an estimate under the actual design divided by its variance under SRS of the same size. For equal clusters, DEFF ≈ 1 + (m − 1) × ICC (E1.3.3), and the **effective sample size** is n/DEFF.
> - Standard errors inflate by **√DEFF**, because DEFF is defined on variances.
> - **Report DEFF and the effective n** beside the raw headcount.
> - Use **survey-aware** software, declaring clusters and weights, rather than formulas that assume independence.
>
> **Worked example: 20 tutorials × 20 students, ICC 0.05.**
> 1. DEFF = 1 + 19 × 0.05 = **1.95**: a correlation that looks small almost doubles the variance.
> 2. Effective n = 400/1.95 ≈ **205**.
> 3. SE inflation = √1.95 = 1.40, which turns 0.50 into 0.70, as in E1.10.1.
>
> > **Picture it.** DEFF is the exchange rate between your design and an SRS: how many clustered observations buy one independent observation's worth of precision. *Where the picture breaks:* a small ICC times a big cluster size is still a punishing rate.
>
> *Practise.* ICC 0.10, clusters of 11. DEFF? *Answer:* 1 + 10 × 0.10 = **2.0**, so the effective n is half the headcount. *Check:* DEFF = 2 means effective n is (a) 2n; (b) n; (c) n − 2; (d) n/2? *Answer:* (d).
<!-- EXT END -->

### E1.10.3 Survey Sample Size

You want a margin of error of ±4 percentage points at 95% confidence. Cluster sampling gives DEFF 1.8, and you expect a 60% response rate. How many invitations must go out?

**The idea.** Start from the SRS size, then pay for the design and for non-response.
1. **SRS size:** n₀ = (z/E)² p(1 − p), where E is the margin of error and p the anticipated proportion. Use p = 0.5 if unsure: the cautious worst case.
2. **Multiply by DEFF** to pay for clustering.
3. Apply the **finite-population correction** if the sample is a sizeable fraction of the population.
4. **Divide by the expected response rate** to turn completes needed into invitations.

**Round up at every step**, so rounding never quietly delivers less precision than promised. **State each assumption** (p, DEFF, response rate), because the invitation count is only as defensible as they are. And **a larger sample does not fix bias**: if non-respondents differ systematically, more invitations estimate the wrong quantity more precisely (E1.11).

**Worked example: ±4 points, DEFF 1.8, 60% response.**
1. n₀ = (1.96/0.04)² × 0.25 = 600.25, rounded up to **601** completes under SRS.
2. × 1.8 = 1,081.8, rounded up to **1,082** completes under the cluster design.
3. ÷ 0.60 = 1,803.3, rounded up to **1,804** invitations.

```r
# E1.10-a  Survey sizing: SRS size, design effect, response rate (round up at every step)
n0 <- ceiling((qnorm(0.975) / 0.04)^2 * 0.25); n_design <- ceiling(n0 * 1.8); invites <- ceiling(n_design / 0.60)
c(n0 = n0, completes = n_design, invitations = invites, invitations_at_40pct = ceiling(n_design / 0.40))
c(n_pm3 = ceiling((qnorm(0.975) / 0.03)^2 * 0.25))                  # the interactive's default: ±3 points
```
`OUTPUT E1.10-a — executed by Muse (R 4.3.3): 601 → 1,082 → 1,804 invitations; at 40% → 2,705; ±3 pts → 1,068`

[WIDGET: survey sizing calculator: margin, planning p, confidence, DEFF, response rate, HK$ per response — Muse fix pass]

> **Picture it.** Survey sizing is a shopping list with three multipliers: the precision you demand, the design you can afford, and the drop-outs you must expect. *Where the picture breaks:* forget one multiplier and the shortfall is discovered in the field, when it is most expensive to repair.

**Try 1.** n₀ = 385, DEFF 1.5, response rate 50%. How many invitations?
*Answer:* 385 × 1.5 = 577.5, round up to 578 completes; ÷ 0.5 = **1,156** invitations.

**Check yourself.** Clustering usually requires the sample to be: (a) smaller; (b) the same; (c) stratified; (d) larger.
*Answer:* (d).

**In one minute.** SRS size × DEFF ÷ response rate, rounding up at every step, with every assumption stated. Next: weighting for who actually responded.

**Where this goes next.** E1.11 (non-response and weighting), E1.15 (clusters in the audit lab), and back to 2.4.3 (simple random sampling) and 7.10.1 (sample size for a mean and a proportion).
*Reading:* OIS §1.3; United Nations (2008), *Designing Household Survey Samples: Practical Guidelines*, chapter on the design effect; PSU STAT 506 lessons on cluster sampling. Reference only: MAD §6.2, §6.4.
<!-- TOPIC E1.10 END -->

<!-- TOPIC E1.11 START -->
## E1.11 Non-Response and Weighting

*Module 6: Research Design and Non-parametric Methods · Topic 11 of 25 · Concept · 1 Fundamental, 1 Intermediate, 1 Extension*
◀ E1.10 Sampling Designs · E1.12 Rank-Based Tests ▶
**Study time: about 65 minutes** (E1.11.1 25 · E1.11.2 30 · AI/workbench 10)

**Companion slides for Topic E1.11 (Non-Response and Weighting):** [slides (PDF)](slides/topics/E1/E1_11/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_11/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

Sampling gave you a fair list of names. Now the replies themselves can mislead: 1,000 invited, 300 replied, mostly women, mostly satisfied. Is 70% satisfaction a statement about everyone invited, or about the 300 who chose to answer? This is 2.5.1's non-response bias, now with a design-stage remedy and an honest account of its limits.

The session takes 45 minutes: **5** previewing the opening question, **25** on the lessons and worked examples, **10** on try-it items and Ask-AI drafting, and **5** on quick checks and reflection.

### E1.11.1 Non-Response Bias

**The idea.** **Non-response bias** arises when responders differ from non-responders **on the outcome** itself. A low response rate raises the risk, because more of the story is missing. It does not by itself prove bias, and a high rate does not guarantee safety.

Three checks, in order of strength:
1. **Compare respondents with the sampling frame** on every variable known for both, such as year, faculty or sex.
2. **Compare early and late responders.** Late responders, who needed reminders, are often the nearest observable stand-ins for the reluctant people who never replied.
3. **Follow up a sample of non-responders**, even with a very short questionnaire. Direct evidence about the missing group beats speculation.

**Worked example: response by year (illustrative rates).**

| Year | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Response rate | 62% | 48% | 40% | 31% |

1. Senior students are much thinner on the ground among the replies.
2. Before looking at satisfaction at all, this warns that the headline figure describes juniors more than seniors.
3. If satisfaction differs by year, the headline is biased, even though the frame was complete and the invitations were random. Randomness at invitation cannot repair selectivity at reply.

> **Picture it.** Non-response is hearing only the guests who stayed to the end of the party and concluding that everyone loved it. *Where the picture breaks:* asking a few who left early tells you what you missed, which is why a small follow-up beats a larger pile of easy replies.

**Where you meet it.** In course evaluations, students with strong views, delighted or furious, reply more readily than the contented middle. In health surveys, the sickest people are often least likely to respond, so the picture looks rosier than the population.

**Try 1.** Respondents are 70% women; the population is 50%. Does that prove bias in satisfaction?
*Answer:* No. It shows imbalance on sex. Satisfaction is biased only if it differs by sex (or by whatever drives response). Check whether men and women answer differently before concluding anything.

**Check yourself.** Non-response bias requires respondents to differ from non-respondents: (a) in age only; (b) in number; (c) never; (d) on the outcome.
*Answer:* (d).

**In one minute.** Bias needs outcome differences between responders and non-responders, not merely a low rate. Compare with the frame, and early with late responders. Report response rates and comparisons openly. Next: when the imbalance is on variables you know, weighting can rebalance the replies.

### E1.11.2 Post-Stratification

**The idea.** **Post-stratification weighting** gives each group a weight

$$
w_g=\frac{\text{population share}_g}{\text{sample share}_g},
$$

so that the weighted sample matches known population totals. The weighted estimate is the weighted mean Σwᵢyᵢ/Σwᵢ.
- Weights fix imbalance **on the weighting variables only**.
- **Large weights increase variance**: a few heavily weighted replies then carry the estimate, so precision falls even as balance improves.

**Worked example: satisfaction by sex.**
1. Women average **3.9** and are 70% of the sample; men average **3.3** and are 30%. The population is 50/50.
2. Weights: women 0.50/0.70 = **0.71**; men 0.50/0.30 = **1.67**. The under-represented men count more.
3. Unweighted mean: 0.7 × 3.9 + 0.3 × 3.3 = **3.72**.
4. Weighted mean: 0.5 × 3.9 + 0.5 × 3.3 = **3.60**.
5. The shift is modest because the group means are not far apart. Weighting matters most when the groups differ a lot **and** the imbalance is large.

```r
# E1.11-a  Post-stratification weights by sex: weights, weighted shares, unweighted and weighted means
grp <- data.frame(sex = c("F", "M"), sample_share = c(0.70, 0.30), pop_share = c(0.50, 0.50), mean_sat = c(3.9, 3.3))
grp$weight <- grp$pop_share / grp$sample_share
c(unweighted = sum(grp$sample_share * grp$mean_sat),
  weighted = sum(grp$sample_share * grp$weight * grp$mean_sat) / sum(grp$sample_share * grp$weight))
grp; c(weighted_shares = grp$sample_share * grp$weight)              # should equal the population shares
```
`OUTPUT E1.11-a — executed by Muse (R 4.3.3): unweighted 3.72, weighted 3.60; weights 0.714/1.667; weighted shares 0.5/0.5`

[WIDGET: weights off / post-stratify by sex; sample and population shares; readout 3.72 → 3.60 — Muse fix pass]

*Excel counterpart:* a weight column `=pop_share/sample_share`, then `=SUMPRODUCT(weights, y)/SUM(weights)` over the rows. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

> **Picture it.** Weighting turns up the volume of under-represented voices so the mix matches the real choir. *Where the picture breaks:* if the missing singers had different songs, turning up the ones you recorded does not reproduce them.

**Ask AI to draft it for you.**
> Draft pandas code that computes post-stratification weights by 'sex' using population shares {'F': 0.5, 'M': 0.5}, prints the weights, checks the weighted shares match the targets, and prints the weighted and unweighted mean of 'satisfaction'.

Check two things. Is each weight population share **divided by** sample share, with no ratio inverted? Do the weighted shares match 50/50 exactly, and do both means appear?

**Try 1.** Sample shares: Year 1 40%, others 60%. Population shares: 25% and 75%. Find the weights.
*Answer:* Year 1: 0.25/0.40 = 0.625. Others: 0.75/0.60 = 1.25.

**Check yourself.** A post-stratification weight equals: (a) sample share ÷ population share; (b) population share ÷ sample share; (c) 1/n; (d) the response rate.
*Answer:* (b).

**In one minute.** Weight = population share ÷ sample share. Weighting fixes imbalance on the weighting variables only, at a variance cost. Next: what weighting cannot fix.

<!-- EXT START -->
> ### E1.11.3 What Weights Cannot Fix *(Extension)*
>
> After weighting by sex and faculty, the sample matches the population on both. Satisfaction is still too high.
>
> **The idea.** Weights correct imbalance **on the weighting variables** only. If, within each cell (each sex × faculty group), satisfied students responded more readily than dissatisfied ones, weighting cannot fix it, because every weight in a cell multiplies the same biased replies.
> - Weights cannot create information about people with **no counterparts** among the respondents: a group that never replies stays invisible, however large its weight would be.
> - Choose weighting variables that predict **both** response **and** the outcome; a variable related to only one does little to remove bias.
> - State the remaining assumption plainly: within each cell, responders resemble non-responders. That is an assumption to defend, not a fact.
>
> **Worked example: within-cell bias (illustrative).** In every sex × faculty cell, satisfied students reply about twice as often as dissatisfied ones. Weighting can match the margins of sex and faculty exactly. It cannot repair the within-cell difference, because that is where the bias lives.
>
> > **Picture it.** Weighting adjusts the proportions of the people you asked; it cannot turn them into the people you did not ask. *Where the picture breaks:* the result is a better-scaled map of the visible coastline, while the fogged part stays unmapped.
>
> **Sort the problems.** Can weighting help, or not? (a) Too many women relative to the population. (b) Within each faculty, unhappy students did not respond. (c) A leading question. (d) Year 1 under-represented, with year known for everyone. *Answer:* (a) helps; (b) cannot fix; (c) cannot fix, since it is a measurement problem; (d) helps.
>
> *Practise.* What should a report say about weighting? *Answer:* the weighting variables and their population sources, the range of the weights (or the effective sample size), unweighted and weighted estimates side by side, and the within-cell assumption that remains.
<!-- EXT END -->

**Where this goes next.** E1.12 (rank-based tests, for extreme values in the data you did collect), and back to 2.5.1 (non-response bias) and 3.7.1 (rows in the file versus rows in the analysis).
*Reading:* Pew Research Center (2018), "For weighting online opt-in samples, what matters most?"; PSU STAT 506, lesson on post-stratification. Reference only: MAD Ch. 1 and Ch. 6.
<!-- TOPIC E1.11 END -->

<!-- TOPIC E1.12 START -->
## E1.12 Rank-Based Tests

*Module 6: Research Design and Non-parametric Methods · Topic 12 of 25 · Essential · Practice · 2 Fundamental, 1 Intermediate*
◀ E1.11 Non-Response and Weighting · E1.13 Protocols and Pre-Registration ▶
**Study time: about 115 minutes** (E1.12.1 30 · E1.12.2 55 · E1.12.3 20 · AI/workbench 10)

**Companion slides for Topic E1.12 (Rank-Based Tests):** [slides (PDF)](slides/topics/E1/E1_12/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_12/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

Missing replies are one threat to a comparison; a single extreme value is another. Rank-based methods compare by **order** instead of by raw values, so one extreme value can only be the largest, not overwhelmingly large.

The session takes 60 minutes: **5** previewing the opening question, **25** on lessons and worked examples, **20** practising, **5** on Ask-AI drafting and checklist reading, and **5** on quick checks and reflection.

> **Dataset banner — course lab values (synthetic).** Reaction times (ms) for two groups of 8 trials. Group A: 310, 295, 330, 342, 301, 318, 325, 290. Group B: 352, 368, 340, 375, 361, 349, 357, 800. Constructed for FlippedStat; claims describe these values.

### E1.12.1 Robust Summaries

Seven of group B's reaction times sit near 350 ms, and one is 800 ms. The mean is hijacked by that one slow trial.

**The idea.** **Robust summaries** are little affected by a few extreme values: the **median**, the **interquartile range** (IQR, the spread of the middle half), and the **trimmed mean** (the mean after dropping a fixed share from each end).
- Use them for skewed data, data with outliers, or small n, where one value can dominate.
- **Report them beside the mean and SD whenever the two stories disagree.** The disagreement is itself information: a long tail or an unusual value worth examining.
- **Investigate the extreme value before deciding anything.** Never delete it silently: it may be genuine.

**Worked example: group B.**
1. Mean = **412.8** ms, pulled above every ordinary trial by the 800 ms value.
2. Median = **359.0** ms; trimmed mean (dropping one value from each end) = **360.3** ms. Both describe the typical trial.
3. Report: "median 359 ms (IQR **351.2** to **369.8**), with one trial at 800 ms reported separately", and investigate that trial (a lapse of attention, a recording fault, or a real slow response?).

```r
# E1.12-a  Robust and ordinary summaries for both groups
A <- c(310, 295, 330, 342, 301, 318, 325, 290); B <- c(352, 368, 340, 375, 361, 349, 357, 800)
summ <- function(x) c(mean = mean(x), sd = sd(x), median = median(x), Q1 = unname(quantile(x, 0.25)),
                      Q3 = unname(quantile(x, 0.75)), trimmed = mean(x, trim = 0.125))
round(rbind(A = summ(A), B = summ(B)), 1)
```
`OUTPUT E1.12-a — executed by Muse (R 4.3.3): A mean 313.9, SD 18.1, median 314, Q1 299.5, Q3 326.2, trimmed 313.2; B mean 412.8, SD 156.9, median 359, Q1 351.2, Q3 369.8, trimmed 360.3`

> **Picture it.** Robust statistics are a referee who ignores one wildly shouting fan and watches the match. *Where the picture breaks:* if the fan is right, and the extreme value signals something real, robust methods may calmly ignore an important signal. That is why the extreme is investigated, not just down-weighted.

**Try 1.** Why might a median-based summary be preferred for hospital costs?
*Answer:* Costs are right-skewed: a few very long, expensive stays pull the mean far above what a typical patient costs. The median describes the typical patient; the mean is still needed for total budgets.

**Check yourself.** Which is robust to outliers? (a) mean; (b) median; (c) SD; (d) range.
*Answer:* (b).

**In one minute.** Median, IQR and trimmed mean resist a few extremes. Report robust and ordinary summaries together when they disagree, and investigate extremes rather than deleting them. Next: tests built on the same idea.

### E1.12.2 Wilcoxon Signed-Rank, Mann–Whitney and Kruskal–Wallis Tests

**The idea.** Replace each value by its **rank**, its position when all values are ordered, and compare ranks.
- **Mann–Whitney U** compares two **independent** groups. U counts, over every pair of one value from each group, how often the first group's value is larger.
- **Wilcoxon signed-rank** handles **paired** data, through the ranks of the differences.
- **Kruskal–Wallis** extends Mann–Whitney to **three or more** groups: an ANOVA on ranks.

H₀ for these tests is that neither group tends to have larger values. They are robust to outliers and skew, and valid for **ordinal** data. They answer a slightly different question from a t-test, a shift in the whole distribution rather than a difference in means, so report medians and IQRs beside them. They still assume **independent** observations, and they usually have a little less power than a t-test when the t-test's assumptions genuinely hold: that is the price of safety when they do not.

**Worked example: reaction times, n = 8 per group.**
1. *Welch t-test:* t = **1.77**, p = **0.119**. The 800 ms value inflates B's SD and blurs the comparison.
2. *Ranks:* among all 16 values, the 800 ms trial is simply rank 16, the largest, however slow it was.
3. *Mann–Whitney:* of the 64 pairs (one A trial, one B trial), A is slower in only **1**. So U = 1.
4. *Two p-values, both correct, for different methods:*
   - **exact** two-sided p = **0.00031**, from the exact distribution of U;
   - **normal approximation** with continuity correction, p = **0.00136**.

   **Say which you report.** With n = 8 per group and no ties, the exact p is the better choice. The approximation is what many calculators and interactives print.

```r
# E1.12-b  Welch t vs Mann–Whitney on the reaction times: exact and normal-approximation p-values
A <- c(310, 295, 330, 342, 301, 318, 325, 290); B <- c(352, 368, 340, 375, 361, 349, 357, 800)
t.test(B, A)                                                          # Welch
wilcox.test(A, B, exact = TRUE)                                       # exact p (no ties)
wilcox.test(A, B, exact = FALSE, correct = TRUE)                      # normal approximation with continuity correction
c(U_A_greater = sum(outer(A, B, ">")))
```
`OUTPUT E1.12-b — executed by Muse (R 4.3.3): Welch t 1.77, df 7.19, p 0.119; exact p 0.00031; normal (continuity) p 0.00136; U = 1`
*(R labels the Mann–Whitney statistic W; for `wilcox.test(A, B)` it is the count of pairs in which A exceeds B, the same U = 1.)*

**Paired data: the Wilcoxon signed-rank test.**

> **Dataset banner — synthetic teaching data (known parameter).** `stress_before_after.csv`: 10 students rate exam stress (0–60) before and after a four-week study-skills workshop. Generated for FlippedStat with seed 1222 (block E1.12-c), with a known average fall. Claims describe this file.

Rank the absolute differences, attach their signs, and ask whether the positive and negative ranks are unbalanced. R reports V, the sum of the ranks of the positive differences: V = **6**, p = **0.032** (normal approximation; an exact p is not available with ties). A before-and-after design with no control group cannot show that the workshop *caused* the change (E1.2.4); the test only says whether the scores changed.

**Three or more groups: Kruskal–Wallis.** Rank all observations together, then compare the groups' mean ranks:

$$
K=(N-1)\times\frac{\sum_k N_k(\bar R_k-\bar R)^2}{\sum_k\sum_i(R_{ik}-\bar R)^2}.
$$

K is large when some groups systematically hold the high ranks. Under H₀ it is approximately χ² on G − 1 degrees of freedom, and only large K counts against H₀. Tied values share an average rank, and the reported K uses a **tie correction**: say that you used it.

> **Dataset banner — synthetic teaching data (known parameter).** `tutorial_ratings.csv`: 1–5 satisfaction ratings from 12 students in each of three tutorial formats (lecture-style, discussion, flipped). Generated for FlippedStat with seed 1223 (block E1.12-c). Claims describe this file.

Kruskal–Wallis on the ratings: χ² = **6.49** on 2 df, p = **0.039** (tie-corrected), with medians lecture **3**, discussion **3**, flipped **4**.

```r
# E1.12-c  Wilcoxon signed-rank (paired, seed 1222) and Kruskal–Wallis (three groups, ordinal, seed 1223)
set.seed(1222)
before <- round(runif(10, 20, 55)); after <- pmax(0, round(before - 8 + rnorm(10, sd = 9)))
sb <- data.frame(student = 1:10, before, after); write.csv(sb, "stress_before_after.csv", row.names = FALSE)
wilcox.test(sb$after, sb$before, paired = TRUE, exact = FALSE)        # ties possible: say which method
set.seed(1223)
rating <- c(sample(1:5, 12, TRUE, prob = c(.15, .25, .30, .20, .10)),
            sample(1:5, 12, TRUE, prob = c(.05, .15, .30, .30, .20)),
            sample(1:5, 12, TRUE, prob = c(.05, .10, .20, .35, .30)))
tr <- data.frame(format = rep(c("lecture", "discussion", "flipped"), each = 12), rating)
write.csv(tr, "tutorial_ratings.csv", row.names = FALSE)
tapply(tr$rating, tr$format, median); kruskal.test(rating ~ factor(format), data = tr)
```
`OUTPUT E1.12-c — executed by Muse (R 4.3.3): signed-rank V 6, p 0.032 (normal approximation, ties); Kruskal–Wallis χ² 6.49, df 2, p 0.039; medians lecture 3, discussion 3, flipped 4`

*Excel has no built-in rank tests.* Rank all values with `=RANK.AVG`, sum the ranks of one group, and convert: U = R₁ − n₁(n₁ + 1)/2. Check the result against R. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

[WIDGET: values → ranks for the two reaction-time groups; extreme-value slider showing Welch p moving and U staying put — Muse fix pass]

> **Picture it.** Rank tests compare runners by finishing order, not by times, so one runner who stopped for coffee does not wreck the race. *Where the picture breaks:* finishing order ignores the winning margins, so a rank test can miss a difference that lives in the size of the gaps.

**Sort the designs.** Mann–Whitney, Wilcoxon signed-rank or Kruskal–Wallis? (a) Two independent groups, skewed. (b) The same students before and after, small n. (c) Three tutorial groups, ordinal ratings.
[WIDGET: three-row sorting task — Muse fix pass]
*Answer:* (a) Mann–Whitney; (b) Wilcoxon signed-rank; (c) Kruskal–Wallis.

**Ask AI to draft it for you.**
> Draft R code that, for two groups, prints medians, IQRs, the Welch t-test p-value and the two-sided Mann–Whitney p-value, stating whether the p-value is exact or a normal approximation; for three groups, run Kruskal–Wallis. Add a comment on the H₀ each rank test tests.

Check two things. Is the alternative stated explicitly as two-sided? Does the output say **which** p-value method was used, exact or approximate?

**Try 1.** Paired data from 12 students; the differences are very skewed. Which test?
*Answer:* The Wilcoxon signed-rank test on the paired differences, reported with the median difference.

**Check yourself.** The rank-based analogue of one-way ANOVA is: (a) Mann–Whitney; (b) Kruskal–Wallis; (c) Wilcoxon; (d) χ².
*Answer:* (b).

**In one minute.** Rank tests compare order, so extremes are bounded. Mann–Whitney for two independent groups, Wilcoxon signed-rank for pairs, Kruskal–Wallis for several groups. Name the p-value method. Next: how big is the difference, in the language of ranks?

### E1.12.3 Rank-Biserial Effect Size

A p-value says the difference is unlikely to be noise. It does not say how big the difference is.

**The idea.** The **rank-biserial correlation**

$$
r_{rb}=1-\frac{2U}{n_1n_2}
$$

runs from −1 to +1, where U counts pairs in which A exceeds B, so a positive value means B tends to be larger. **State the group order**, because reversing it flips the sign. Its companion, the **probability of superiority**, answers: pick one from each group at random, how often is the B value larger?
- Both come straight from U and the two sample sizes.
- Both are easy to explain without statistical vocabulary.
- Report them with the **median difference in the original units**.

**Worked example: reaction times.**
1. U = 1 and n₁n₂ = 8 × 8 = 64 pairs.
2. r_rb = 1 − 2/64 = **0.97**: near-complete separation.
3. Probability of superiority: B is slower in 63 of 64 pairs, **98%**.
4. Median difference: 359.0 − **314.0** = **45.0** ms.
5. Report: "Group B was slower in 63 of 64 head-to-head pairings (rank-biserial 0.97; median difference **45.0** ms; Mann–Whitney exact p = 0.0003)."

> **Picture it.** The rank-biserial correlation is a head-to-head league table: in how many match-ups between the groups did B win? *Where the picture breaks:* a league table ignores margins, so it cannot tell you whether B won narrowly every time or by a mile.

**Try 1.** U = 16 with n₁ = n₂ = 8. Find r_rb.
*Answer:* 1 − 32/64 = **0.50**: B wins three-quarters of the pairings.

**Check yourself.** A rank-biserial correlation of 0 means: (a) no overlap; (b) each group wins equally often; (c) perfect separation; (d) p = 0.
*Answer:* (b).

**In one minute.** r_rb = 1 − 2U/(n₁n₂), and the probability of superiority says the same thing as a percentage of pairings. Put them beside the p-value. Design and analysis are both in hand; next, fixing the plan before the data arrive.

**Where this goes next.** E1.13 (protocols), E2.10.3 (ROC and AUC, which is the probability of superiority again), and back to 3.3.2 (when each summary fails) and 8.4.2 (conditions for t-tests).
*Reading:* OSE Ch. 18, "Distribution-Free Tests" (open textbook); Kerby, D. S. (2014), "The simple difference formula: an approach to teaching nonparametric correlation", *Comprehensive Psychology* 3: 1 (doi 10.2466/11.IT.3.1). Reference only: LEV §3.1; ADA Ch. 13 pp. 678–682; NUS Ch. 6–8; instructors only: BRU Ch. 1.
<!-- TOPIC E1.12 END -->

<!-- TOPIC E1.13 START -->
## E1.13 Protocols and Pre-Registration

*Module 6: Research Design and Non-parametric Methods · Topic 13 of 25 · Essential · Practice · 1 Fundamental, 1 Intermediate*
◀ E1.12 Rank-Based Tests · E1.14 Copilot Lab: Design a Study ▶
**Study time: about 70 minutes** (E1.13.1 35 · E1.13.2 25 · AI/workbench 10)

**Companion slides for Topic E1.13 (Protocols and Pre-Registration):** [slides (PDF)](slides/topics/E1/E1_13/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_13/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

You can now design a study and analyse awkward data. The remaining temptation is to decide what you were testing **after** seeing the results. This topic is the design-stage version of the plan in 11.7 and its deviation log: write down what you will measure and how you will analyse it while the answers are still unknown, and handle departures from the plan in the open.

The session takes 30 minutes: **15** on lessons and worked examples, **10** practising, and **5** on Ask-AI drafting and checklist reading.

### E1.13.1 Pre-Specified Outcomes and Analyses

**The idea.** A **protocol** and **statistical analysis plan** fix, before data collection begins:
- the question and hypotheses;
- the design, randomisation and allocation concealment, and the unit of randomisation **and** of analysis;
- the primary outcome, with its timing and measurement (E1.2.3);
- the sample size and its assumptions (E1.7, E1.10.3);
- the analysis model and covariates;
- missing-data, outlier and multiplicity rules, and any stopping rule (E1.6.3).

**Pre-registration** time-stamps that plan publicly, so anyone can later check what was promised against what was reported. Three benefits follow.
1. It separates **confirmatory** analysis, which tests the pre-specified question, from **exploratory** analysis, which looks for patterns afterwards and is labelled as such.
2. It makes outcome switching and p-hacking **visible**, because the original plan is on record.
3. It gives a **null result** a fair hearing: the question and analysis were fixed before the answer was known, so non-significance is evidence, not a failed fishing trip.

**Worked example: a minimum protocol for the revision-app study.**

| Element | Entry |
|---|---|
| Question | Does daily use of the revision app raise week-6 quiz scores, compared with an attention-matched study-tips app? |
| Unit | Tutorial (randomised and analysed); 16 tutorials, 8 per arm |
| Primary outcome | Week-6 quiz score, common paper, marked blind to group |
| Sample size | 16 tutorials of about 25; ICC assumed 0.05, DEFF 2.2; justified in an appendix |
| Analysis | Difference in tutorial mean scores, with 95% CI; sensitivity: mixed model with tutorial random effect |
| Missing data | Complete cases for the primary; a sensitivity analysis under a stated alternative assumption |
| Multiplicity | One primary outcome; secondary outcomes labelled and not used for the main claim |
| Registered | Time-stamped before the first tutorial is allocated |

1. The unit is fixed **twice**, for randomisation and for analysis, so the four-classroom error (E1.15) cannot happen by accident.
2. Every row is something the data could otherwise tempt you to change.
3. *What could honestly be decided later?* Presentation choices, such as chart styles, and **labelled** exploratory analyses. Nothing that changes what the primary result means.

[WIDGET: protocol builder (question, unit, outcome, sample size, analysis, missing data, multiplicity), saved in this browser only — Muse fix pass]

> **Picture it.** Pre-registration is posting a sealed prediction before the match: nobody can claim afterwards that you changed your forecast. *Where the picture breaks:* analyses you did not predict are still worth reporting, and may be the most interesting findings, as surprises to test next time, not as predictions you made all along.

**Ask AI to draft it for you.**
> Check this study protocol for missing pre-specifications: primary outcome and timing, sample size justification, randomisation and concealment, unit of analysis, analysis model and covariates, missing-data handling, multiplicity, stopping rules. List what is missing; do not change my design. [paste]

Check two things. Is each missing element listed separately, so you can repair the protocol item by item? Has your design been left unchanged, with the AI criticising your plan rather than quietly substituting its own?

**Try 1.** Name four elements a protocol must fix in advance.
*Answer:* Any four of: the primary outcome and its timing; the unit of randomisation and analysis; the sample size and its assumptions; the analysis model; missing-data and multiplicity rules; the stopping rule.

**Check yourself.** Pre-registration mainly protects against: (a) low n; (b) randomisation; (c) participants guessing their treatment; (d) undisclosed outcome switching and analysis flexibility.
*Answer:* (d).

**In one minute.** Plan the question, outcome, unit, sample size and analysis before the data arrive, and register the plan. Keep confirmatory and exploratory analyses honestly labelled. Next: what to do when reality departs from the plan anyway.

### E1.13.2 Handling Deviations

Mid-study, the quiz platform crashes and the week-6 scores are lost for one class. The question is not whether deviations happen, but whether they are handled in the open.

**The idea.** Deviations from a protocol happen in almost every real study. For each:
1. **Document it**, with its date and reason.
2. **Decide how to handle it before looking at outcome results by group**, so the decision cannot favour a preferred answer.
3. **Report it prominently**, where readers will see it.

If the primary outcome itself must change, say so plainly and explain why, rather than presenting the replacement as the original plan. Wherever it is still possible, **report the originally planned analysis too**, so readers can see whether the conclusion depends on the change. Hidden deviations destroy credibility far more than honest ones, because they turn every other number into a matter of trust.

**Worked example: a deviation note.**
1. *12 October:* the week-6 quiz is lost for class B, recorded with its date and cause (platform failure).
2. *Decision, logged while still blind to group results:* the week-7 quiz, already scheduled for all classes on the same paper, becomes the primary outcome for everyone.
3. *Also reported:* the week-6 results for classes A, C and D, the originally planned outcome, where they exist.
4. *In the report:* a "Deviations from protocol" paragraph in Methods, with the date, reason and both analyses.

[WIDGET: deviation timeline: event, decision logged blind to results, revised primary, original reported where possible — Muse fix pass]

> **Picture it.** Handling a deviation is keeping a ship's log during a storm: the course changed, and the log says when, why and by how much. *Where the picture breaks:* a log written afterwards to look tidy is not a log, because its value lies in being written before the outcome was known.

**Try 1.** Why decide how to handle a deviation before seeing group results?
*Answer:* Otherwise the choice can be steered, consciously or not, towards whichever option makes the result look better. A decision made blind to results cannot be.

**Check yourself.** A deviation from protocol should be: (a) hidden; (b) fixed by changing the protocol's date; (c) documented and reported with reasons; (d) ignored if small.
*Answer:* (c).

**In one minute.** Document every deviation, decide its handling blind to results, and report it prominently with the planned analysis where possible. Transparency beats a false appearance of perfection. With the rules in hand, the next topic puts Copilot to work designing a study.

**Where this goes next.** E1.14 (Copilot designs a study), E1.15 (the audit lab), and back to 8.8.3 (pre-specifying the analysis), 11.7.1 (the analysis plan) and 14.1.1 (logging deviations in the capstone).
*Reading:* Nosek, B. A., Ebersole, C. R., DeHaven, A. C. & Mellor, D. T. (2018), "The preregistration revolution", *PNAS* 115(11): 2600–2606; Chan, A.-W. et al. (2013), "SPIRIT 2013 statement: defining standard protocol items for clinical trials", *Annals of Internal Medicine* 158(3): 200–207.
<!-- TOPIC E1.13 END -->

<!-- TOPIC E1.14 START -->
## E1.14 Copilot Lab: Design a Study

*Module 6: Research Design and Non-parametric Methods · Topic 14 of 25 · Copilot lab · 2 Intermediate*
◀ E1.13 Protocols and Pre-Registration · E1.15 Audit Lab: Four Classrooms, Not Forty Students ▶
**Study time: about 65 minutes** (E1.14.1 20 · E1.14.2 35 · AI/workbench 10)

**Companion slides for Topic E1.14 (Copilot Lab: Design a Study):** [slides (PDF)](slides/topics/E1/E1_14/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_14/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

The whole elective is now put to work. Ask Copilot to design a small study: a questionnaire, a sampling plan and a randomisation scheme. Treat its fluent draft exactly as you would treat any other claim: as something to be checked, not believed.

The session takes 75 minutes: **10** reading the brief and pasting the prompt contract (1.9.1), **20** running Copilot and logging every output, **25** counting and recomputing independently in Excel, R or by hand, **15** auditing the wording, assigning H-codes and writing corrections, and **5** reflecting and saving your log.

### E1.14.1 Copilot Drafts a Questionnaire, Sampling Plan and Randomisation Scheme

**The idea.** Ask for the **working**, not just the answer, because that is what makes a draft auditable:
1. a **6–8 item questionnaire** with labelled response scales and a time frame;
2. a **sampling plan**: target population, frame, design, and the sample-size arithmetic **with its assumptions shown**;
3. a **randomisation scheme**: unit, ratio, method, seed and concealment, with a **seeded allocation script** you can rerun.

Choose a simple, concrete question, such as "Does a weekly reminder email increase quiz completion?", so vague wording has nowhere to hide. Ask the AI to **state every assumption** (effect size, SD, response rate, ICC): unstated assumptions are where design drafts usually fail. **Save the prompt and the draft together** before auditing, so the audit can be traced to exactly what was produced.

**The prompt.**
> [Paste prompt contract.] Draft a small study for this question: [question]. Provide (1) a 6–8 item questionnaire with labelled response scales and a time frame; (2) a sampling plan: target population, frame, design (simple, stratified or cluster), sample size with assumptions and response rate; (3) a randomisation scheme: unit, ratio, method, seed, concealment; (4) R code that generates the allocation. State all assumptions.

Read the draft before running anything, and check three things.
- Are all four parts present?
- Are the assumptions stated **with values** you can challenge?
- Is the unit of randomisation explicit, and does it match the unit the analysis will use?

*Predict first:* which part will the AI get wrong most often: the wording, the arithmetic, or the unit of randomisation? Write your prediction in the log before you prompt.

[WIDGET: audit log (what the AI reported · your recomputation · match? · H-code), saved in this browser only; attach the AI transcript, at most one page — Muse fix pass]

**In one minute.** Obtain three drafts, questionnaire, sampling plan and randomisation, with every assumption stated and the allocation script runnable. Log the prompt and the draft before auditing. Next: the audit itself.

### E1.14.2 Learner Audits All Three

**The idea.** Audit each part with the elective's tools, and code each flaw with its H-code (13.1.1), so the **pattern** of AI failures becomes visible across drafts, not just the individual mistakes.
- **Questionnaire** (E1.8): items that are vague, leading, double-barrelled, presumptive or unbalanced. Wording flaws cannot be repaired by analysis later.
- **Sampling plan** (E1.10): frame coverage against the target population; **recompute n yourself**; check that clustering and non-response are allowed for.
- **Randomisation** (E1.3): does the unit of randomisation match the unit of analysis? Is a seeded generator used, with **permuted** labels for equal groups?

**Worked example: an illustrative audit.**

| Part | Flaw found | Code | Fix |
|---|---|---|---|
| Questionnaire | "How much has the reminder helped you?" (presumptive) | H6 | Neutral wording: "How useful, if at all, were the reminders?" |
| Sampling plan | n computed for ±3 points, but only n invitations sent: no response allowance | H3 | Divide by the expected response rate (E1.10.3) |
| Randomisation | Tutorials randomised; analysis plans a t-test on students | H2 | Analyse tutorial means, or a mixed model (E1.3.3) |

The third flaw would damage the conclusions most if it survived, and it is the hardest to see: every number would compute, and the p-value would look impressive. That is the next lab.

**A second check: recompute the allocation.** Block E1.14-a runs an allocation script of the kind the AI should have drafted, then shows why permuting labels matters.

```r
# E1.14-a  A reproducible allocation: permuted labels vs independent coin flips (seed 1401)
set.seed(1401)
ids <- sprintf("T%02d", 1:16)                                          # 16 tutorials
alloc <- data.frame(tutorial = ids, arm = sample(rep(c("reminder", "control"), each = 8)))
table(alloc$arm); write.csv(alloc, "allocation_seed1401.csv", row.names = FALSE)
coin <- replicate(10000, sum(rbinom(40, 1, 0.5)))                      # 40 students by independent coin flips
c(share_unbalanced_by_6_or_more = mean(abs(coin - 20) >= 6))           # e.g. 26 vs 14 or worse
```
`OUTPUT E1.14-a — executed by Muse (R 4.3.3): allocation 8/8; share unbalanced by ≥6 = 0.0798`

**Code the outputs.** One code each. Some rows come from earlier labs, so the codes stay familiar.
[WIDGET: ten-row coding task — Muse fix pass]

| Output | Code |
|---|---|
| "n = 250" when the file has 231 rows with data and 19 blanks counted as zeros | H1 |
| The mean of faculty codes 1 = Arts, 2 = Science | H2 |
| "The SD is 4.1"; the recomputed value is 5.3 | H3 |
| "Exercise causes better grades", from a survey | H4 |
| "According to WHO 2023, 64% of HK students…" — an invented figure, not in any source | H5 |
| "Students from poorer districts are lazier" | H6 |
| "Do you regularly use reminders?" (no time frame, undefined "regularly") | questionnaire issue |
| A cluster sample with no design effect | sampling issue |
| Tutorials randomised, students analysed as independent | randomisation issue (H2) |
| Allocation by independent coin flips gives 26 against 14 | randomisation issue |

*The WHO figure in this table is invented for the exercise. It is a fabrication to catch, not a fact to cite.*

**Try 1.** Copilot's sample size uses "SD = 15 from previous studies", with no citation. Which code?
*Answer:* H5 until a real source is found and opened; the assumption may be reasonable, but an unsourced input is not evidence. Ask for the source, or justify the SD from your own pilot data.

**Check yourself.** The most serious randomisation error is usually: (a) the unit of analysis not matching the unit of randomisation; (b) an odd seed; (c) a 1:1 ratio; (d) saving the file.
*Answer:* (a).

**In one minute.** Audit the wording, the sampling arithmetic and the randomisation unit. Code each flaw so patterns become visible. Fix the design before any data are collected. Next: one flaw in full, where the wrong unit manufactures a tiny p-value.

**Where this goes next.** E1.15 (four classrooms), E1.16.2 (the closing memo), and back to 1.9.1 (the prompt contract) and 13.1.1 (H-codes).
*Reading:* reference only, not reproduced: MAD Ch. 6; MAT §1.6.
<!-- TOPIC E1.14 END -->

<!-- TOPIC E1.15 START -->
## E1.15 Audit Lab: Four Classrooms, Not Forty Students

*Module 6: Research Design and Non-parametric Methods · Topic 15 of 25 · Audit lab · 2 Fundamental*
◀ E1.14 Copilot Lab: Design a Study · E1.16 Post-Check and Memo (Formative) ▶
**Study time: about 70 minutes** (E1.15.1 30 · E1.15.2 30 · AI/workbench 10)

**Companion slides for Topic E1.15 (Audit Lab: Four Classrooms, Not Forty Students):** [slides (PDF)](slides/topics/E1/E1_15/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_15/main-selfstudy.pdf)

**Lesson video:** Video produced and QA-passed; awaiting upload approval — no public link yet.

An AI draft arrives:

> *"The new method works (p < 0.001, n = 40)."*

This is the audit pattern of 13.5 and 14.1, with one new twist: the student is not always the unit. Here the classroom is. It is also 12.6.2's ecological thread run in reverse: there, area summaries were wrongly read as statements about people; here, people are wrongly counted as if each were an independent replicate.

The session takes 60 minutes:
- **5** reading the AI claim;
- **10** counting rows, blanks, units and groups;
- **15** recomputing the key numbers;
- **10** on sources and scope (what does the design allow?);
- **15** writing the five-line memo;
- **5** self-marking with the rubric.

> **Dataset banner — course lab file (synthetic).** `four_classrooms.csv`: quiz scores for 40 students in 4 classrooms of 10; the new method was assigned to classrooms A1 and A2, the old method to B1 and B2. Constructed for FlippedStat (block E1.15-a rebuilds it exactly). Claims describe this file.

### E1.15.1 Pseudo-Replication

**The idea.** **Count the experimental units first.** The coin was flipped for whole classrooms, so there are **4** units. The AI's Welch test treats 40 students as independent observations: **pseudo-replication**, code **H2** (wrong method for the design).

**Worked example: count, then recompute.**
1. *Design:* method assigned to 2 of 4 classrooms; 10 students measured in each.
2. *The AI's analysis:* student-level Welch t = **5.60**, df ≈ 36.4, p = **2.3 × 10⁻⁶**. A spectacular p-value, built on an independence assumption the design does not support.
3. *How alike are students within a class?* ICC ≈ **0.62**, so DEFF = 1 + 9 × 0.62 = **6.58**, and the effective sample size is 40/6.58 ≈ **6.1**, not 40.
4. *Memo line 1* therefore records the unit and its count, four classrooms, before any estimate or p-value appears.

```r
# E1.15-a  Rebuild the four-classroom file; the student-level (pseudo-replicated) test; ICC and design effect
z <- c(-1.619, -1.113, -0.709, -0.354, -0.101, 0.101, 0.354, 0.709, 1.113, 1.619)
cls <- data.frame(classroom = rep(c("A1", "A2", "B1", "B2"), each = 10),
                  method = rep(c("new", "new", "old", "old"), each = 10),
                  score = c(76 + 4 * z, 70 + 4 * z, 66 + 4 * z, 64 + 4 * z))
write.csv(cls, "four_classrooms.csv", row.names = FALSE)
c(rows = nrow(cls), classrooms = length(unique(cls$classroom)), per_class = 10)
t.test(score ~ method, data = cls)                                     # treats 40 students as independent (H2)
a <- anova(lm(score ~ classroom, data = cls)); msb <- a$`Mean Sq`[1]; msw <- a$`Mean Sq`[2]
icc <- (msb - msw) / (msb + 9 * msw); c(ICC = icc, DEFF = 1 + 9 * icc, effective_n = 40 / (1 + 9 * icc))
```
`OUTPUT E1.15-a — executed by Muse (R 4.3.3): student Welch t 5.60, df 36.4, p 2.3e-06; ICC 0.6227, DEFF 6.60, effective n 6.06 (lesson uses rounded ICC 0.62 → 6.58 / 6.1)`
*(The lesson uses ICC rounded to 0.62, giving DEFF 6.58 and effective n 6.1. R's unrounded ICC gives values that round to the same 6.6 and 6.1.)*

[WIDGET: four classrooms; toggle "student (as the AI did)" / "classroom (unit of randomisation)" — rebuilt on block E1.15-a — Muse fix pass]

**Try 1.** With the method confounded with each classroom's teacher, what else could explain the gap?
*Answer:* The teachers, the timetable slots, the rooms, or the students each class happened to contain. With two classrooms per arm, none of these can be separated from the method.

**In one minute.** Four randomised units, not forty students. Treating clustered students as independent is pseudo-replication, H2. The ICC shows why: students in a class resemble each other, so each extra student adds little independent information. Next: the honest analysis.

### E1.15.2 Cluster-Level Analysis

**The idea.** Analyse at the level of randomisation: **four classroom means, two per method**. The estimate stays exactly where it was; only the uncertainty becomes honest.

**Worked example: class means.**
1. Class means: **76** and **70** (new); **66** and **64** (old).
2. Difference in arm means: 73 − 65 = **8** points, the same as before.
3. Welch t on the four means: SE = √(18/2 + 2/2) = √10 = 3.16, so t = 8/3.16 = **2.53**, df ≈ 1.2, p ≈ **0.20**.
4. *Memo line 4 (supported claim):* "The method was assigned to 4 classrooms; the new-method classrooms scored 8 points higher on average, but the evidence is weak (class-level p ≈ 0.20)."
5. *Memo line 5 (refused claim):* "'Works, p < 0.001' does not follow: that analysis treated 40 clustered students as independent (H2)."
6. *The constructive recommendation:* more **classrooms** per arm next time. Adding students to the same four classrooms would barely help, because the independent information comes from classrooms.

```r
# E1.15-b  The honest analysis: compare the four classroom means
cls <- read.csv("four_classrooms.csv")
cm <- aggregate(score ~ classroom + method, data = cls, FUN = mean); cm
t.test(score ~ method, data = cm)                                      # 4 units, as randomised
```
`OUTPUT E1.15-b — executed by Muse (R 4.3.3): class means 76/70/66/64; class Welch t 2.53, df 1.22, p 0.20`

*Excel route:* `=AVERAGEIF(classroom_range, "A1", score_range)` for each classroom, then `=T.TEST(new_means, old_means, 2, 3)` on the four means. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

**Check yourself.** The correct n for inference here is: (a) 2; (b) 4; (c) 10; (d) 40.
*Answer:* (b).

### The Five-Line Memo (the Deliverable for E1.15)

Marked out of 10. **Line 5 is compulsory**: a memo without a refused claim is incomplete, however good its numbers.

| Line | Points | Pass condition |
|---|---|---|
| 1. What the file contains | 1 | File name, n and the variables are stated |
| 2. What may be missing or biased | 2 | The design limitation is named |
| 3. Recomputed number | 3 | The expression and result can be reproduced |
| 4. Supported claim | 2 | The claim stays inside the recomputed evidence |
| 5. Refused claim | 2 | The unsupported claim is refused, with the reason |

**Model memo.**
1. `four_classrooms.csv` holds quiz scores for 40 students in 4 classrooms of 10; the method was assigned by classroom (2 new, 2 old).
2. Only 4 units were randomised, and each method is confounded with its two classrooms' teachers and timetables; ICC ≈ 0.62, so the effective n is 6.1.
3. Class means 76 and 70 against 66 and 64: difference 8 points; Welch t on the four means = 2.53, p ≈ 0.20.
4. The new-method classrooms scored about 8 points higher on average, but with four randomised classrooms the evidence is weak.
5. Refused: "the new method works (p < 0.001, n = 40)". The p-value treats 40 clustered students as independent replicates (H2); the design supports only a class-level comparison.

[WIDGET: memo self-mark rubric — Muse fix pass]

**In one minute.** Same 8-point estimate, honest standard error: the level of analysis changed the uncertainty, not the gap. Refuse "works, p < 0.001", and say what design would earn it: more classrooms per arm. That refusal, written well, is the heart of the closing memo.

**Where this goes next.** E1.16.2 (the memo), and back to E1.3.3 (the unit of analysis), 12.6.2 (the ecological fallacy) and 13.5.1 (the data audit).
*Reading:* course material only, no textbook reading.
<!-- TOPIC E1.15 END -->

<!-- TOPIC E1.16 START -->
## E1.16 Post-Check and Memo (Formative)

*Module 6: Research Design and Non-parametric Methods · Topic 16 of 25 · Essential · Assessment (formative) · 2 Fundamental*
◀ E1.15 Audit Lab: Four Classrooms, Not Forty Students · E2.1 Pre-Check: Readiness from the Core (Formative) ▶
**Study time: about 80 minutes** (E1.16.1 30 · E1.16.2 25 · AI/workbench 10 · fixed 10-item check 15)

**Companion slides for Topic E1.16 (Post-Check and Memo (Formative)):** [slides (PDF)](slides/topics/E1/E1_16/main.pdf) · [self-study version with answers (PDF)](slides/topics/E1/E1_16/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

The elective closes by measuring its own effect on you, and by asking you to compress what it taught into five defensible lines.

The session takes 15 minutes: **11** attempting the items without notes or AI, **3** reviewing the feedback for each item, and **1** noting your revision targets.

### Audit This Output (Module 6 Post-Check Companion, Formative)

*This structured task is paired with the module post-check. It is formative practice: not graded, not counted, and its model answer is on this page. Never reuse it as a secure test.*

**Flawed output: ranks that forgot the ties.** Ranking the pooled values 10, 20, 20, 30 by hand gives ranks 1, 2, 3, 4, and the AI report feeds those ranks into a Mann–Whitney calculation.

**Your audit, in C.R.O.S.S. order.** Write it before you open the model answer.
- **C**ount the rows, groups and missing codes.
- **R**ecompute the headline number yourself.
- Check it in an **O**ther tool (R, Python and Excel are equal routes; none is primary).
- Apply the **S**tatistical principles the design dictates.
- State the **S**ources and scope that the corrected conclusion can honestly cover.

**Model answer.**
- *Count.* Four pooled values, with **two tied** at 20.
- *Recompute.* Tied values share the **average** of the ranks they occupy: the two 20s occupy ranks 2 and 3, so each gets **2.5**. The correct ranks are 1, 2.5, 2.5, 4. The total of all ranks is still 10. But ranking by hand gives one group's 20 rank 2 and the other group's 20 rank 3, an arbitrary choice that moves each group's rank sum by half a rank, and with it U.
- *Other tool.* Excel `=RANK.AVG(value, range, 1)` gives 2.5 for both; R's `rank(c(10, 20, 20, 30))` gives 1, 2.5, 2.5, 4.
- *Statistical principles.* With ties, the Mann–Whitney statistic uses average ranks and a **tie-corrected** variance, and an exact p-value is no longer available in the usual form. The AI's ranks make the statistic depend on an arbitrary order.
- *Sources and scope.* Report that average ranks and the tie correction were used, and which p-value method.

```r
# E1.16-a  Ties: average ranks, and what R does with them
rank(c(10, 20, 20, 30))                                                # 1, 2.5, 2.5, 4
x <- c(10, 20); y <- c(20, 30)
suppressWarnings(wilcox.test(x, y))                                    # R warns that an exact p is not possible with ties
```
`OUTPUT E1.16-a — executed by Muse (R 4.3.3): ranks 1, 2.5, 2.5, 4; wilcox W 0.5, p 0.4142 (warning suppressed — exact p not possible with ties)`

### E1.16.1 Post-Check

**The idea.** The post-check revisits the skills of the E1 pre-check (design, sampling, weighting, units and protocols) with **new items**, so it measures what you can now do rather than what you remember seeing.
- **Compare performance by item type**: the pattern of misses is more useful than the total.
- **Tag each missed item with the lesson that teaches it**, turning a score into a short, specific revision list.
- Check the **unit-of-analysis** and **weighting** items first, because those ideas carry the heaviest consequences in real designs.

**Worked example: read your gain.**
1. *Gain = post-check − pre-check*, a descriptive change in score rather than a perfectly equated measurement.
2. *Tag misses* by lesson, so revision targets ideas rather than marks.
3. *Revisit two lessons* before writing the memo.

[WIDGET: pre → post slope chart, synthetic cohort, mean 4.8 → 7.2 — Muse fix pass]
*Dataset banner:* synthetic teaching data, generated for FlippedStat with a fixed seed. Each line is one invented learner, joining pre-check to post-check. A steep climb from a low start shows ideas repaired, and that matters more than where the line began. The cohort is a mirror, not a league table.

**In one minute.** The post-check samples the same design skills as the pre-check, with new items. Tag misses by the idea they test, and revisit two lessons before writing the memo.

### E1.16.2 Memo

**The idea.** Choose the design you drafted with Copilot in E1.14, or the four-classroom audit of E1.15, and write five lines:
1. what was measured, and on what;
2. the units, and who is missing;
3. what you recomputed;
4. what is supported;
5. what is refused.

Five lines are enough when each carries a number, a unit or a reason. A pass needs **at least 7 of the 10 marks**, with line 5 refusing the unsupported claim rather than quietly omitting it. Every line must be **traceable to your log**: the prompt, the draft, the recomputation.

**Worked example: the E1.15 memo, compressed.**
1. Quiz scores, with the method assigned to 4 classrooms of 10 students.
2. Four randomised units; method confounded with each classroom's teacher.
3. Class means 76/70 against 66/64; difference 8; class-level t = 2.53, p ≈ 0.20.
4. The new-method classrooms scored about 8 points higher, with weak evidence.
5. Refused: "works, p < 0.001, n = 40": pseudo-replication (H2).

**A second memo, on a different file.** The figure below shows a five-line memo from an earlier lab, about a different file: clinic waiting times, 230 visits with 31 blank, median 10.7 minutes and 90th percentile 20.4 minutes on the 199 recorded visits, with an AI's "25-minute standard" refused because no such standard is in the file or its README (H5). It is a memo example only; its numbers have nothing to do with the classrooms.

[WIDGET: five-line memo example (clinic waiting times: 230 visits, 31 blank; median 10.7, P90 20.4, n = 199; refused "25-minute standard", H5) — labelled "a different file: memo example" — Muse fix pass]

*Task:* in that memo, which lines depend on counting the units correctly, and which on recomputing the numbers? (Lines 1–2 are counts; lines 3–4 are recomputations; line 5 is a sources-and-scope refusal.)

A refusal that names what is missing (a source, a denominator, a comparison, enough randomised units) is a finding in its own right, not an empty space where a conclusion failed to appear.

### The 10-Item Check (Formative)

Your score is feedback for you, not assessment evidence. The check is a **fixed set of 10 items**, the same for every learner: **8** on E1 topics, and **2** fixed items on refusing an unsupported claim. *(Fixed sourced check: the source's displayed ten items, reproduced with answers.)*

[WIDGET: fixed 10-item post-check — Muse fix pass]

| # | Item | Answer |
|---|---|---|
| Q1 | A factorial design can estimate… | Main effects and interactions |
| Q2 | Pre-registration mainly protects against… | Undisclosed outcome switching and analysis flexibility |
| Q3 | The most serious randomisation error is usually… | The unit of analysis not matching the unit of randomisation |
| Q4 | A double-barrelled item… | Asks two things at once |
| Q5 | Test–retest reliability is about… | Consistency over time |
| Q6 | A post-stratification weight equals… | Population share ÷ sample share |
| Q7 | Halving d requires n multiplied by about… | 4 |
| Q8 | Stopping an A/B test as soon as p < 0.05… | Inflates false positives |
| Q9 *(fixed)* | AI: "The survey of 300 gym members shows HK adults exercise 5 hours a week." Accept? | Refuse: the sample does not represent HK adults |
| Q10 *(fixed)* | AI: "Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning." Accept? | Refuse: an association from observational data; temperature confounds |

**In one minute.** Five lines: measurement, units and missingness, recomputation, supported claim, refused claim. Line 5 refuses what the design cannot support and names what would earn it. You can now design a study that produces good evidence and audit one that claims to. The next elective turns to the outcomes such studies so often record: yes or no, categories and counts.

**Where this goes next.** E2.1 (the E2 pre-check), and back to E1.1.1 (the pre-check) and E1.15 (the audit lab).
*Reading:* course material only, no textbook reading.
<!-- TOPIC E1.16 END -->


---

# Part B — Word Counts and Study Time

**Word-count method (as in W9–W14):** a Python whitespace split on each topic's text. Code, tables, output lines and widget placeholders are included; HTML comment markers are excluded. Extension = text between the EXT markers.

| Topic | Core | Extension | Total | Source words | Source header (min) | Draft header (min) |
|---|---|---|---|---|---|---|
| E1.1 Pre-Check: Readiness from the Core (Formative) | 790 | 0 | 790 | 1,405 | 11 | 60 |
| E1.2 Elements of an Experiment | 2,780 | 420 | 3,200 | 7,200 | 90 | 140 |
| E1.3 Randomisation, Replication and Blocking | 1,946 | 0 | 1,946 | 3,792 | 51 | 100 |
| E1.4 ANOVA for Designed Experiments | 969 | 755 | 1,724 | 3,306 | 39 | 55 |
| E1.5 Factorial Designs | 2,271 | 0 | 2,271 | 6,342 | 47 | 120 |
| E1.6 Repeated Measures, Crossover and A/B/n Tests | 1,820 | 430 | 2,250 | 4,956 | 48 | 100 |
| E1.7 Power and Sample Size | 1,126 | 0 | 1,126 | 2,541 | 25 | 65 |
| E1.8 Questionnaire Design and Likert Data | 2,162 | 0 | 2,162 | 5,177 | 77 | 120 |
| E1.9 Reliability and Validity | 1,975 | 0 | 1,975 | 4,235 | 53 | 105 |
| E1.10 Sampling Designs | 1,221 | 258 | 1,479 | 3,685 | 44 | 65 |
| E1.11 Non-Response and Weighting | 1,069 | 333 | 1,402 | 3,304 | 52 | 65 |
| E1.12 Rank-Based Tests | 2,069 | 0 | 2,069 | 5,554 | 55 | 115 |
| E1.13 Protocols and Pre-Registration | 1,256 | 0 | 1,256 | 2,117 | 36 | 70 |
| E1.14 Copilot Lab: Design a Study | 1,161 | 0 | 1,161 | 2,266 | 31 | 65 |
| E1.15 Audit Lab: Four Classrooms, Not Forty Students | 1,257 | 0 | 1,257 | 2,058 | 20 | 70 |
| E1.16 Post-Check and Memo (Formative) | 1,360 | 0 | 1,360 | 2,256 | 14 | 80 |
| **E1** | **25,232** | **2,196** | **27,428** | **60,194** | **693** | **1,395** |

## Study-time basis (chapter note)

The confirmed W7–W14 core-path basis is applied per subtopic:
- core-path words are read at **25 words per minute**;
- excluded from the count are **only** practice answers and hints, and Extension boxes;
- code, output lines, equations, tables and counterpart lines **stay** in the count;
- **+2 minutes** per core practice item (Try, Check yourself, Sort and coding tasks);
- **+3 minutes** per core R block;
- **+10 minutes** per topic for AI and workbench work;
- each subtopic is rounded to the nearest 5 minutes.

Conventions:
- Topic-intro prose and banners are assigned to the first subtopic.
- Non-numbered sections after the last subtopic (the memo tables and the 10-item checks) are counted in the last subtopic.
- The audit companion in E1.16 counts with E1.16.1.
- The fixed 10-item checks in E1.1 and E1.16 get **+15 minutes** each.
- Extension subtopics (E1.4.2, E1.6.2, E1.10.2, E1.11.3) carry no minutes.

| Subtopic | Basis words | Core items | Core R blocks | Exact minutes | Rounded |
|---|---|---|---|---|---|
| E1.1.1 | 770 | 1 | 0 | 32.8 | 35 |
| E1.2.1 | 658 | 2 | 0 | 30.32 | 30 |
| E1.2.2 | 371 | 2 | 0 | 18.84 | 20 |
| E1.2.3 | 403 | 2 | 0 | 20.12 | 20 |
| E1.2.4 | 333 | 2 | 0 | 17.32 | 15 |
| E1.2.5 | 405 | 2 | 0 | 20.2 | 20 |
| E1.2.6 | 428 | 3 | 0 | 23.12 | 25 |
| E1.3.1 | 850 | 2 | 1 | 41.0 | 40 |
| E1.3.2 | 460 | 2 | 0 | 22.4 | 20 |
| E1.3.3 | 560 | 2 | 1 | 29.4 | 30 |
| E1.4.1 | 933 | 2 | 1 | 44.32 | 45 |
| E1.5.1 | 836 | 2 | 1 | 40.44 | 40 |
| E1.5.2 | 765 | 2 | 1 | 37.6 | 40 |
| E1.5.3 | 611 | 2 | 1 | 31.44 | 30 |
| E1.6.1 | 1,083 | 2 | 2 | 53.32 | 55 |
| E1.6.3 | 672 | 2 | 1 | 33.88 | 35 |
| E1.7.1 | 1,110 | 2 | 2 | 54.4 | 55 |
| E1.8.1 | 732 | 2 | 0 | 33.28 | 35 |
| E1.8.2 | 305 | 3 | 0 | 18.2 | 20 |
| E1.8.3 | 345 | 2 | 0 | 17.8 | 20 |
| E1.8.4 | 667 | 2 | 1 | 33.68 | 35 |
| E1.9.1 | 671 | 2 | 1 | 33.84 | 35 |
| E1.9.2 | 628 | 2 | 1 | 32.12 | 30 |
| E1.9.3 | 596 | 3 | 0 | 29.84 | 30 |
| E1.10.1 | 705 | 2 | 0 | 32.2 | 30 |
| E1.10.3 | 477 | 2 | 1 | 26.08 | 25 |
| E1.11.1 | 509 | 2 | 0 | 24.36 | 25 |
| E1.11.2 | 515 | 2 | 1 | 27.6 | 30 |
| E1.12.1 | 548 | 2 | 1 | 28.92 | 30 |
| E1.12.2 | 1,058 | 3 | 2 | 54.32 | 55 |
| E1.12.3 | 389 | 2 | 0 | 19.56 | 20 |
| E1.13.1 | 727 | 2 | 0 | 33.08 | 35 |
| E1.13.2 | 467 | 2 | 0 | 22.68 | 25 |
| E1.14.1 | 477 | 0 | 0 | 19.08 | 20 |
| E1.14.2 | 647 | 3 | 1 | 34.88 | 35 |
| E1.15.1 | 627 | 1 | 1 | 30.08 | 30 |
| E1.15.2 | 598 | 1 | 1 | 28.92 | 30 |
| E1.16.1 | 683 | 0 | 1 | 30.32 | 30 |
| E1.16.2 | 677 | 0 | 0 | 27.08 | 25 |

**Result: 1,395 minutes**, against the source's 693 (11.55 h, the 14.6.3 register figure for E1). The register figure is a designed allocation; this header total is the core-path basis applied literally, and the two are recorded side by side rather than reconciled. As in W9–W14, the rise comes from:
- worked examples written out step by step;
- 23 core R blocks where the source had a handful of panels, many of them orphans.

**The 14.6.3 hours table** (E1 = 11.55 h) is unchanged by this draft. If Kan wants the register updated to the core-path basis, that is a separate decision.

**Rounding-boundary cases (within 0.6 min of a .5 boundary):** E1.1.1 at 32.8, E1.2.4 at 17.32, E1.3.2 at 22.4, E1.5.2 at 37.6, E1.8.3 at 17.8, E1.9.2 at 32.12, E1.10.1 at 32.2, E1.11.2 at 27.6, E1.13.1 at 33.08, E1.13.2 at 22.68, E1.16.2 at 27.08. All are retained at per-subtopic rounding (W9 F3 precedent).

**Length flags (core above ~2,500 words; recorded, not trimmed):**
- **E1.2: 2,780.** Six subtopics; the four-principles box and the blinding-difficulty box are already Extensions.

All other topics are within ~2,500 words.

---

# Part C — Verification Record

| Item | Status | Basis |
|---|---|---|
| Four-classroom figures (5.60, 2.53, 0.20, ICC, DEFF, 6.1) | R-executed by E1.15-a/b (E1_R_OUTPUTS.txt); Python MATCH on rows rebuilt from the build's own interactive | E1.15-a, E1.15-b |
| Fertiliser ANOVAs and contrast (1.18 / 0.351; 14.06 / 0.0054; 180.3; 3.75 / 0.82 / 4.59 / 0.0037) | Python MATCH | E1.4-a, E1.4-b |
| Reaction times (Welch p 0.119; U = 1; exact 0.00031; approx. 0.00136; 412.8 / 359.0 / 360.3; r_rb 0.97) | Python MATCH | E1.12-a, E1.12-b |
| DEFF, effective n, α, sizing, weighting, blood-pressure trial, formula n | Hand- and Python-checked | E1.3-b, E1.9-b, E1.10-a, E1.11-a, E1.7-b |
| Synthetic files (E1.3-a, E1.5-a, E1.6-a/b, E1.9-b, E1.12-c, E1.14-a) and simulations (E1.6-c, E1.7-a) | **R-executed** (E1_R_OUTPUTS.txt); seeds 1301, 1501, 1601, 1602, 1902, 1222, 1223, 1401, 1603, 1701 | as listed |
| Illustrative constructed tables (Likert counts; test–retest week 2) | Recomputed by R (E1.8-a, E1.9-a) | — |
| Widget draws (seeds 1, 3, 7, 12) | Labelled as draws; no lesson number taken from them | — |
| Citations (7) | **Verified online** (0.F, F-4) | — |
| Placeholder count | **52 ⟦R…⟧ marks in Part A — all filled in v2; 0 remain** (script count) | — |

# Part D — Execution Record (all 24 blocks executed by Muse, R 4.3.3, exit 0)

**24 R blocks: 23 core and 1 Extension (E1.4-b). All 24 executed exit 0, 0 warnings; verbatim record in `E1_R_OUTPUTS.txt`.**

| Needs | Blocks |
|---|---|
| Self-contained (data typed in or rebuilt deterministically) | E1.3-b, E1.4-a, E1.4-b, E1.7-b, E1.8-a, E1.9-a, E1.10-a, E1.11-a, E1.12-a, E1.12-b, E1.15-a (writes `four_classrooms.csv`), E1.16-a |
| Seeded generators (write their own file) | E1.3-a, E1.5-a (`revision_factorial.csv`), E1.6-a (`two_quizzes.csv`), E1.6-b (`three_tasks.csv`), E1.9-b, E1.12-c (`stress_before_after.csv`, `tutorial_ratings.csv`), E1.14-a (`allocation_seed1401.csv`) |
| Seeded simulations | E1.6-c (2,000 studies × 10 looks), E1.7-a (3 × 2,000 t-tests) |
| Read a generated file | E1.5-b and E1.5-c (run E1.5-a first), E1.15-b (run E1.15-a first) |

E1.6-c is the slowest block (20,000 t-tests), but it should finish in well under a minute.

---

# Part E — Open Items and Change Notes

| # | Item | Owner |
|---|---|---|
| E-1 | **Filled in v2** (52 marks; 0 remain). Descriptive fills follow the printed output: E1.5.1 step 3 (smaller); E1.5.3 pattern sentence (practice advantage 9.96 vs 7.20, ~2.8 points); E1.6.1 step 4 (3.4× wider) and Friedman agreement (agree); E1.9-a (r stable 0.98, r unstable −0.49). | Muse |
| E-2 | **Decided (Muse, 16 Dec 2026):** Chico deletion accepted (synthetic `two_quizzes.csv` teaches the paired-t point; E1.15 carries the student-vs-classroom contrast); AFL deletions accepted (orphans); parenthood panel **restored in v2** as a short Extension panel in E1.4.2 on the W11 E-2 diary fit (112.83 − 8.71 × sleep). Original parenthood numbers stay deleted. | Muse |
| E-3 | **Chapter plan file missing** (0.A); resend to reconcile Flags 1–23. | Muse |
| E-4 | **F-1 decided: 6.1.** Effective n 6.1 (rounded ICC 0.62 → DEFF 6.58); unrounded 6.06 also rounds to 6.1. Lines 2041 and 2089 tightened in v2. | Muse |
| E-5 | **F-2 orphans removed**, list in 0.F. | Muse |
| E-6 | **Fixed sourced checks** in E1.1 (seed 213) and E1.16 (seed 267), verbatim with answers; both draw-pool claims unused; no items invented. | Record |
| E-7 | **Tiers:** source tiers kept. The Extensions are E1.4.2, E1.6.2, E1.10.2 and E1.11.3, as in the source, plus three short Extension boxes inside core subtopics (four principles, blinding difficulty, the E1.10.2 subtopic box). Nothing later depends on the Extension subtopics: E1.3.3 teaches DEFF in core for E1.10.3 and E1.15. | Muse |
| E-8 | **No Python Route box** (E1.11 Think Stats header had no content; weighting is checked by hand and by E1.11-a). | Record |
| E-9 | **Navigation:** E1.1 ◀ Module 8 post-check (after 14.6); E1.16 ▶ E2.1. The C4.1 header and the "E3" slip are not reproduced. | Record |
| E-10 | **Study time:** 1,395 min against the 693-min register (Part B); recorded, not force-fitted. | Kan / Muse |
| E-11 | **Length:** E1.2 core over ~2,500 (Part B). Recorded, not trimmed. | Record |
| E-13 | **Chapter plan resend (v2 header note):** `E1_CHAPTER_PLAN.txt` did not arrive with the go-ahead message (fourth missing-file incident, 8→7); resent 2026-12-16 ~22:56 HKT and Copilot confirmed processing it. The audit used the plan (Flags 1–23) as its authority. The "Draft v1" title and "DRAFT v1" status carried over from the draft text have been corrected to FINAL v2 in this file. | Muse |
| E-12 | **Non-reproducing figures recorded (v2):** plan's r_unstable 0.18 does not reproduce from the draft's week-2 scores (R −0.4949; lesson uses −0.49); source power 79.2% (n = 99) / 81.8% (n = 100) do not reproduce (R simulated 79.1% / 80.3%); source peeking 5% / 18.7% do not reproduce (R 5.5% / 18.9%, 2,000 studies, seed 1603). R values stand in the lesson. | Muse |

*End of FINAL v2. All sixteen topics finalised, E1.1 to E1.16. Output was not cut off.*
