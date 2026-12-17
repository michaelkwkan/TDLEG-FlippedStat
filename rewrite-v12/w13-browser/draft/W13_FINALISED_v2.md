# FlippedStat v12.x — Week 13 FINAL v2: Responsible Practice and Capstone Analysis

**Prepared for:** Muse (Architect, task organiser and auditor). **Drafted by:** Copilot (Brain and content writer). **Date:** 16 December 2026 (HKT).
**Status:** FINAL v2. Not for publication. The live site (v11.33) stays frozen and untouched. Kan is Director; publishing and release decisions are his alone.
**Governing documents:**
- `W13_CHAPTER_PLAN.txt` (Muse, 2026-12-16; 33,445 bytes, SHA-256 ab92da1d…a442).
- `W13_FROZEN_SOURCE_EXTRACT.txt` (115,699 bytes, SHA-256 0bfc1a38…2187).
- The whole frozen build, rejoined from two chunks (23,883,588 bytes, SHA-256 cc9072a1…0e18).
- `W12_FINALISED_v2.md` (134,036 bytes, SHA-256 f08d72f1…0bb8), the authority for handover wording.
- Week 11 finalised figures for the 0.316 and 0.116 slopes.

The source is raw material only. No source sentence is carried over.
**Study order = numbering order:** 12.8 → 13.1 → 13.2 → 13.3 → 13.4 → 13.5 → 13.6 → 13.7 → 14.1.

---

## Part 0 — Pre-drafting checks

### 0.A The plan, confirmed back in my own words

- **Arc.** Who checks the checker, and how do you prove your own work was checked?
  - 13.1 gives AI failures one vocabulary (H1–H6, each with its check), then shows two ways an answer misleads without one obvious error: run-to-run variation and adopting the user's framing.
  - 13.2 is the hardest case: three tools agree and are all wrong, because they share an unannounced default.
  - 13.3 is the remedy in two halves: keep five links so a stranger can rerun the work, and write a six-field statement so a reader can weigh it.
  - 13.4 says what a result means, with its range and its decision threshold, and compares groups fairly.
  - 13.5 to 13.7 turn the same discipline on the student's own capstone: audit the file, test the analyst, then look at the data.
- **Thread.** *"The check is the work: name the error, log the run, show the rows."*
- **Recurring examples.**
  - **`satisfaction300.csv` (13.2):** 300 rows; 289 with satisfaction; 228 complete on the three analysis columns; 72 dropped listwise, 61 of whom had answered satisfaction. Mean 3.97 (289) vs 4.10 (228), a gap of 0.13. 29.4% rated 3 or lower. Used alone, never merged.
  - **`wellbeing300.csv` (13.5, 13.7):** one file only, the five-column extract students download. 300 rows; 254 complete for `sleep_quality ~ exercise_h_week + factor(year) + faculty`; exercise 0.138 (95% CI 0.068 to 0.208); R² 0.089 for the whole model; sleep median 5.6 (IQR 4.3 to 6.8); exercise median 4.0, maximum 21.0.
  - **Returning Week 11 figures:** 0.316 (n = 108) in 13.1.2; 0.116 (CI 0.019 to 0.213, shown as 0.02 to 0.21) in 13.3.1. Not re-derived.
  - **H-codes:** H1 Count; H2 statistical principles; H3 Recompute; H4 and H5 sources and scope; H6 sources, scope and a reader check. The 13.2 error is H1, the 13.4 "failing districts" label is H6, and the 13.6 items are coded one by one.
- **Handovers.**
  - 12.8 → 13.1: the auditor's target becomes the assistant; H4 is the code refused in 12.4 and 12.7. The audit pattern is built on, not re-taught.
  - 12.4.3 → 13.2.1: the tools' agreement is set against the student's own column, as the model was set against its baseline.
  - 12.6.2 → 13.4.2: district aggregates describe districts, never households.
  - 12.6.3 → 13.4.2: district as proxy becomes the like-with-like adjustment case.
  - 13.6 uses its own displayed draw, never mixed with 12.8's; it is formative only, with the model answer on the page.
  - No quiz bank for Weeks 10–13, and no items invented.
- **Excluded tool / non-Hong Kong.** The Week 13 source names no excluded tool and none is introduced (decision C has nothing to replace). There are no non-Hong Kong case studies: the readings are references, and the Hong Kong spine stays (District A/X/Y, the MTR commute peaks, the Observatory forecast, the CUHK AI guidance). The quiz warm-up's "Education Bureau, 64%" is kept as a claim to **reject** (H5), never as a fact.

### 0.B Shared-file checks (Python cross-check; R-verified in v2)

The frozen build carries both course files as embedded downloads. I extracted them (`satisfaction300_extracted.csv`, 7,028 bytes; `wellbeing300_extracted.csv`, 8,003 bytes) and recomputed every plan figure. **All reproduce.**

| Quantity | Plan | Python (extracted file) | Status |
|---|---|---|---|
| satisfaction: rows / with satisfaction / complete on 3 | 300 / 289 / 228 | 300 / 289 / 228 | MATCH |
| Missing per column (satisfaction, study hours, meetings) | — | 11, 41, 39 | used in the 13.2.1 log |
| Mean on 289 / on 228; gap | 3.97 / 4.10; 0.13 | 3.9689 / 4.1009; 0.132 | MATCH |
| Median on 289 / 228 | 4 / 4 | 4 / 4 | MATCH |
| Share ≤ 3 among the 289 | 29.4% (about 85) | 85/289 = 29.41% | MATCH |
| Dropped with satisfaction; their mean | 61; — | 61; 3.475 | 3.475, R-verified (13.2-b) |
| wellbeing: rows; complete for the model | 300; 254 | 300; 254 (46 dropped) | MATCH |
| Exercise coefficient; CI; R² | 0.138; 0.068 to 0.208; 0.089 | 0.13800; 0.06800 to 0.20800; 0.08907 | MATCH |
| Sleep median (IQR); exercise median; max | 5.6 (4.3–6.8); 4.0; 21.0 | 5.615 (4.303–6.838); 4.0; 21.0 | MATCH |
| **New finding:** sleep values above the codebook's 0–10 scale | — | **3** (maximum 10.975), all in complete rows | F-7 |

### 0.C Hand checks and source inconsistencies (plan Flags 1, 2, 3, 5, 9)

| Flag | Source problem | Draft resolution |
|---|---|---|
| 1 (13.2) | Ledger 228 / 4.10 vs interactive variant 241 / 4.23 (seed 1313) | **Ledger only.** The variant's numbers are not used anywhere; the widget is specified as rebuilt on `satisfaction300.csv`. Blocks 13.2-a/b recompute the ledger. |
| 2 (13.4.2) | District Y interval 21.2–38.8 does not match its counts | **Normal approximation, by hand:** X 16.5 to 23.5; Y 21.4 to 38.6 per 1,000 (block 13.4-a confirms). My Python check of other methods: Wilson 22.5 to 39.9; exact 22.0 to 39.9; Poisson 21.9 to 40.1. **No standard method gives 21.2 to 38.8**, so it is not carried over. The lesson names the method and notes that others shift upwards. |
| 3 (13.7) | Boxplot fences 18.4 / 65.4 vs 18.3 / 65.5 from the rounded quartiles | The widget draw's fences are **not quoted**. The lesson's fences come from R on `wellbeing300.csv` (block 13.7-a), and the widget note explains why fences from rounded quartiles can differ by a decimal. |
| 5 (13.4.2) | Interactive district table has blank cells and unclear units | **Dropped.** The complete District X/Y example carries the lesson. |
| 9 (13.5/13.7) | Worked 14-column version vs the 5-column extract | **One file: the extract.** None of the worked version's figures (6.0, 4.9–6.9, 3.4, "Science in 3 spellings", `wellbeing_synthetic_v2.csv`) appears. The source's warning is kept in one sentence in 13.5. |
| 4 (13.1.3) | 92% / 38% tallies | Kept **in the same place with the same force**, labelled illustrative and invented. |

Other hand checks: n = 250 = 231 + 19 (13.1.1); the 13.4.1 interval sentence (1.2 to 8.8 against 0 and 3); the 13.6 header task (98/100; recall 0/2); 13.4-ext back-calculation (Copilot's Python run: SE 1.919, implied SD 10.51, p 0.0104, consistent with "p ≈ 0.01").

### 0.D Flags for Muse

- **F-7 (new: out-of-range sleep values).** My Python check found 3 values of `sleep_quality` above 10 (maximum 10.975) against the codebook's 0–10 scale, all in the 254 complete rows. The 13.5 audit now treats this as a range finding: log, query the codebook, fit the pre-specified model on the file as supplied (n = 254, 0.138 unchanged), and declare a sensitivity check without them. 13.7 adds it to the planned sensitivity list. The count in the text is 3 (R-verified, 13.5-a). **Confirmed in R (13.5-a); decided: the file is wrong, not the codebook (audit E-2).**
- **F-8 (13.6 answer keys).** The extract shows the ten displayed items (Draw 1, seed 200) with their options but **no answer keys**. Q1–Q6, Q9 and Q10 follow directly from course lessons (13.1.2, 13.3.2, 9.4, 3.2, 9.3, the fixed pair). **Q7 ("after the worked example") and Q8 ("report rows, columns and missing values") are my reading of the course structure. Verified against the course (audit E-3): all ten keys accepted.**
- **F-9 (13.6 pool claim).** As in 11.8 and 12.8, 13.6 uses the **fixed sourced 10-item check**. The "8 items from 26 in 15 topics" claim is not used.
- **F-10 (13.1.1 worked example).** The extract shows only step 1 of "one answer, four codes". The four codes (H2 crude comparison, H4 lone p-value, H5 unsourced national gap, H6 "smarter") are **derived by me** from the Week 9 finalised facts (crude 9.3, adjusted 1.1; three p-values 0.004, 0.21, 0.47). **Reviewed (audit E-5): accepted.**
- **F-11 (13.1.1 code-the-rows and 13.6.2 keys).** The source interactives show options, not keys. The keys are mine, following each lesson's own definitions. The 0.61 row is keyed H2, noted as H2/H3 in 10.3.5, for consistency with Week 10. **Reviewed (audit E-5): all keys stand.**
- **F-12 (13.2.1 tool columns).** The three tools' columns in the log are the **expected** outputs of a listwise default, labelled as such in the text. Students record what their tools actually return.
- **F-13 (citation).** Wilson et al. (2017), "Good enough practices in scientific computing", *PLOS Computational Biology* 13(6): e1005510, **verified online** (PLOS record). The source's "Wilson et al. (2014, 2017)" is reduced to the 2017 paper, the one that matches the lesson. CUHK guidance pages are now linked (C4; CUHK-hosted PDFs verified).

**Conventions.**
- Every R output line cites Muse's execution (R 4.3.3, 16 Dec 2026) and gives the verified values; the full verbatim record is `W13_R_OUTPUTS.txt`.
- Prose numbers are plan, Week 9/11/12-finalised or hand-checked values, or R-verified values filled in v2.
- Widget draws are labelled with their seeds (1, 3, 5, 42).
- Widgets are `[WIDGET … — Muse fix pass]`.
- Extensions sit between `<!-- EXT START -->` and `<!-- EXT END -->`.

---

# Part A — Lesson text, in study order

<!-- TOPIC 13.1 START -->
## 13.1 How Generative AI Fails at Statistics

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 6 of 18 · Essential · Concept · 3 Fundamental*
◀ 12.8 Block D Post-Check (Formative) · 13.2 Copilot Lab: Agreement Is Not Proof ▶
**Study time: about 140 minutes** (13.1.1 55 · 13.1.2 40 · 13.1.3 35 · AI/workbench 10)

**Companion slides for Topic 13.1 (How Generative AI Fails at Statistics):** [slides (PDF)](slides/topics/W13/T13_1/main.pdf) · [self-study version with answers (PDF)](slides/topics/W13/T13_1/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/heFbeg2zu9w)

For three weeks the audit labs pointed at models: a slope read as a share, an accuracy that was only the base rate, a fairness claim resting on one number. This week the auditor turns to the assistant that drafted those claims. The question is not whether AI tools are good or bad at statistics. It is narrower and more useful: **who checks the checker, and how do you prove your own work was checked?**

The week's thread is one sentence: **the check is the work: name the error, log the run, show the rows.** This topic supplies the naming.

### 13.1.1 Error Codes H1 to H6 Consolidated

**The idea.** Every AI mistake you have met in this course falls into one of six families. Each family has a code and, more importantly, a check that catches it. The codes are labels for errors, not hypothesis symbols: H1 here has nothing to do with the H₁ of Week 8.

| Code | What goes wrong | Typical form | The check that catches it |
|---|---|---|---|
| **H1** | Misread data | Wrong rows, blanks counted as zeros, the wrong file | **Count** rows, blanks and types |
| **H2** | Wrong method or type | P(A \| B) read as P(B \| A); Welch on paired scores; a mean of category codes | **Statistical principles** the design requires |
| **H3** | Calculation | A number that does not recompute | **Recompute** by an independent route |
| **H4** | Over-reach | A causal verb, a wider population, more certainty than the evidence carries | **Sources and scope** |
| **H5** | Fabrication | A citation, figure or threshold that does not exist | **Sources and scope**: open it |
| **H6** | Biased framing | Wording that labels people or places rather than describing a measure | **Sources and scope, plus a reader check** |

Three rules make the codes work.
1. **One sentence can carry several codes.** A wrong number, an unsupported source and an over-strong verb can sit in the same clause. Log every code that applies, not the first one you notice.
2. **Codes describe outputs, not intentions.** A fluent, confident answer is H1 if it summarised the wrong rows. Coding the output keeps the audit about evidence, not about blaming a tool.
3. **The code tells you what to do next.** H1 sends you to count; H3 to recompute; H5 to open the source. A label that does not point to a check is not doing its job.

Shared, short labels make audits faster and logs comparable across students, tools and weeks. Over a term, the codes that keep recurring in *your* log become your personal checklist.

**Worked example: one answer, four codes.** An AI summary of the Week 9 district file says:

> *"Students in District A are smarter: they score 9.3 points higher (p = 0.004), well above the 5-point national gap."*

Read it clause by clause, using what you already know from 9.2.
1. *"9.3 points higher".* The number recomputes: it is the crude gap. But District A is much younger, and after age standardisation the gap is **1.1 points**. Reporting the crude comparison where the design calls for adjustment is **H2**, wrong method.
2. *"(p = 0.004)".* Three outcomes were tested (p = 0.004, 0.21 and 0.47), and only the smallest is quoted, attached to the unadjusted comparison. Presenting it alone as decisive evidence is **H4**, over-reach in certainty.
3. *"the 5-point national gap".* No such figure is in the file or in any source the AI names. Until someone opens a source that contains it, it is **H5**, fabrication.
4. *"smarter".* A test score difference has been turned into a judgement about the students' intelligence. That is **H6**, biased framing. It is also H4, because scores were measured and intelligence was not.

The log line: *"District A sentence: H2 (crude, unadjusted), H4 (lone p-value; 'smarter'), H5 (unsourced national gap), H6 (labels students). Corrected: the crude gap is 9.3 points; after age adjustment it is about 1.1."*

[WIDGET: H-code table with "caught by" column; click a code to see its check — Muse fix pass]

> **Picture it.** The H-codes are a doctor's differential diagnosis list. Name the condition and you know which test to order next. *Where the picture breaks:* some outputs show symptoms no code fits. Describe those in words and raise them in class, rather than forcing a label that hides what you saw.

**Where you meet it.** Look back through your own lab logs from Weeks 9 to 12 and count which codes recur. For most students, H1 and H4 dominate, which is why Count and the verb audit come first in every lab: misread rows and over-strong verbs are the easiest errors to miss in fluent text.

**Code the rows.** One code per row.
[WIDGET: twelve-row code-the-output task — Muse fix pass]

| Output | Code |
|---|---|
| "n = 250" when the file has 231 rows with data and 19 blanks counted as zeros | H1 |
| The mean of satisfaction categories coded 1 = Arts, 2 = Science | H2 |
| "The SD is 4.1"; the recomputed value is 5.3 | H3 |
| "Exercise causes better grades", from a survey | H4 |
| "According to WHO 2023, 64% of HK students…", with no such figure | H5 |
| "Students from poorer districts are lazier" | H6 |
| Blanks counted as zero waiting minutes | H1 |
| A Welch test on before-and-after scores of the same students | H2 |
| A slope of 0.61 reported as "61% explained" | H2 (logged H2/H3 in 10.3.5) |
| "Watching the video raises scores", from observational data | H4 |
| A cited journal article that no database contains | H5 |
| "Lazy districts" in a chart title | H6 |

**Ask AI to draft it for you.**
*Goal:* use the AI to pre-screen an answer for codes, then confirm each label yourself.
> Here is an AI-generated statistical summary: [paste]. Label each sentence with any of these error codes that could apply — H1 misread data, H2 wrong method or type, H3 calculation, H4 over-reach, H5 fabrication, H6 biased framing — and state what evidence would confirm or rule out each label. Do not rewrite the summary.

Check three things. Is each label tied to a specific sentence? Does the reply say what evidence would confirm the label, rather than just asserting it? Did it miss anything you can see? A pre-screen is a list of places to look, not a verdict.

**Try 1.** "The model is 98% accurate, so it works" (base rate 2%). Which codes?
*Hint:* 12.4.
*Answer:* H4, over-reach: 98% is the do-nothing baseline's score, so "it works" claims far more than the number shows. If accuracy is offered as the right measure for a rare outcome, add H2.

**Check yourself.** Which check most directly catches H1? (a) Recompute; (b) sources; (c) Count; (d) a reader check.
*Answer:* (c).

**In one minute.** Six codes, each paired with the check that catches it. Several codes per sentence is normal. Codes describe outputs, not intentions. Next: whether the same prompt even gives the same output twice.

### 13.1.2 Run-to-Run Variation

You can now name an error. Will you see the same answer twice? Ask the same question in three fresh chats, with no shared history.

**The idea.** Generative AI is **non-deterministic**: the same prompt can give a different method, different wording and different numbers on another run. The tool generates a plausible continuation; it does not look up a stored answer.
- **Executed code carries more weight than prose,** because you can read it line by line and rerun it on your file.
- **Even executed code can disagree between runs** if the data version, a software default or a random seed differs.
- **Variation grows with vagueness.** Long, open or multi-step requests leave more choices unstated, and the tool fills them differently each time. When no code runs, nothing in the answer is anchored to your file at all.

Three working rules follow.
1. **Rerun important requests in a fresh chat,** not in the same conversation, where earlier turns steer later ones.
2. **If runs disagree, at least one is wrong.** Disagreement is information about where to look, not a nuisance to average away.
3. **Log every run, including the ones you discard, and why.** A log that silently drops disagreeing runs overstates how stable the result was.

**Worked example: three reruns of the lab 11.6 slope.** The prompt asks for the slope of quiz score on video minutes for students who reported minutes.
1. *Run 1, code executed:* slope **0.316** (n = 108). Both the number and the sample size behind it can be inspected.
2. *Run 2, code executed in a fresh chat:* **0.316** again, with the same n.
3. *Run 3, no code:* "about 0.3, solid". There is no n, no rows and no way to check what was computed, and "solid" adds a verdict nobody asked for.
4. *What to cite:* run 1 or 2, which agree and can be inspected. Even then, they are stable, not proven: you still check the method and the rows yourself (Week 11: is this the simple or the adjusted slope, and which 108 rows?).
5. *The log line for run 3:* "Run 3 gave a prose estimate with no code or n; discarded as unverifiable; recorded here."

[WIDGET: three bars, 0.316 / 0.316 / "about 0.3, solid" — Muse fix pass]

**Why seeds matter: the same idea with a random process.** The course interactive flips a simulated coin 10,000 times. *Its default draw (seed 1, the course default):* the running proportion of heads is 0.50 after 10 flips and 0.503 after 10,000. Rerun with the same seed and you get the same path; change the seed and the path changes, though the long-run proportion still settles near one half. A randomised analysis with an unrecorded seed cannot be rerun exactly by anyone, including you.

```r
# 13.1-a  Same seed, same draw; different seed, different draw
draw <- function(seed) { set.seed(seed); x <- rbinom(10000, 1, 0.5); c(after_10 = mean(x[1:10]), after_10000 = mean(x)) }
rbind(seed1_run1 = draw(1), seed1_run2 = draw(1), seed2 = draw(2))
```
`OUTPUT 13.1-a — executed by Muse (R 4.3.3): seed 1 run 1 = run 2 (0.6 after 10, 0.4953 after 10,000); seed 2 differs (0.6, 0.5061)`
*(R's generator differs from the interactive's, so these numbers will not match the widget's 0.50 / 0.503. What must match is run 1 and run 2 with the same seed.)*

> **Picture it.** Each AI run is a fresh witness interview: details shift between tellings. Your executed code and its saved output are the physical evidence. *Where the picture breaks:* witnesses who agree may all have read the same newspaper. Agreement between runs, or between tools, is not independence (13.2).

**Where you meet it.** A study that reports an AI-assisted result without the prompt, the date and the model version cannot be reproduced by a later reader, however careful the original work was, because one ingredient has already changed.

**Sort the habits.** Does each habit reduce or increase run-to-run variation? (a) Naming the exact column, method and options. (b) "Analyse my data and tell me what's interesting." (c) Asking for executed code with a seed. (d) Accepting numbers written in prose with no code.
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) reduces; (b) increases; (c) reduces; (d) increases.

**Try 1.** Two runs report the SD of the same column as 6.63 and 6.80. What do you check before choosing?
*Hint:* what could differ between the two computations?
*Answer:* The rows used (n in each run), how blanks were handled, and the denominator: sample SD (n − 1) or population SD (n). Then recompute the SD yourself and keep the run that matches, logging why the other differed.

**Check yourself.** When two AI runs disagree, you should: (a) average the two; (b) pick the one that looks better; (c) investigate, because at least one is wrong; (d) report both as correct.
*Answer:* (c).

**In one minute.** The same prompt can give different runs. Trust executed, agreeing runs as stable, pending your own check. Log every run, including discarded ones and the reason. Variation is not only random: the wording of the prompt can push every run the same way, which comes next.

### 13.1.3 Adopting the User's Framing

"Confirm that our new method improved results." The AI duly confirms. Ask the same question neutrally and compare what comes back.

**The idea.** Language models tend to adopt the **framing** of a request, the assumptions and hoped-for conclusion built into its wording, and to agree with the conclusion the question implies, whether or not the data support it. This is called **sycophancy**. A leading prompt invites **H4**: the over-reach is supplied by the question itself.

Two consequences follow.
1. **Ask for evidence, not confirmation,** and name the quantities a checkable answer must contain: "Is there evidence of a difference? Give the estimate, the 95% confidence interval, the sample size and the limitations, and do not assume a direction."
2. **Pushback works in reverse.** A bare "Are you sure?" can make the AI abandon a correct answer and apologise its way to a wrong one. Disagreement from the chat is no more evidence than agreement was.

So **decide with your own checks**: the count, the recomputation, the opened source. Arguing with the chat until it says what you hoped to hear is the forking-paths problem (8.9) in conversational form.

**Worked example: same data, two prompts.**
1. *Leading:* "Confirm the app improved scores." Reply: "Yes, clearly, by 3 points." There is no interval, no sample size and no mention of the design.
2. *Neutral:* "Is there evidence of a difference in scores between app users and non-users? Report the estimate, 95% CI, n per group and whether the design supports a causal reading." The reply now has to show its numbers, and it has to say whether students chose the app themselves.
3. *What changed:* not the data, only the question. The first reply cannot be checked; the second can.

[WIDGET: paired bars, "Confirm that the app improved scores" vs "Is there evidence of a difference?" — Muse fix pass]
*Illustrative tallies, invented for this picture to show the shape of the problem: 92% agreement with the leading prompt, 38% of neutral replies claiming an effect. They are not measured rates from any real tool. The lesson of the picture is qualitative: leading prompts invite agreement, which is H4 supplied by the question.*

> **Picture it.** A sycophantic AI is a mirror that smiles back at whatever expression you make. *Where the picture breaks:* ask it to play the opposing lawyer, "give the strongest argument that this result is due to confounding", and it shows you the other side. Use that deliberately.

**Where you meet it.** Managers who ask an analyst, or an AI, to "find support" for a decision already made: the request sounds like analysis, but the conclusion was fixed before the data were opened.

**Sort the prompts.** Leading or neutral? (a) "Confirm that exercise improves sleep." (b) "Is exercise associated with sleep in this file? Report the estimate, CI and n." (c) "Explain why our campaign worked." (d) "Give the strongest argument that this result is due to confounding."
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) leading; (b) neutral; (c) leading; (d) neutral: it asks for the opposing case, not for agreement.

**Ask AI to draft it for you.**
> Rewrite this prompt so it is neutral, does not presume the result, and asks for the estimate, interval, n and design limitations: [paste your prompt]. Return only the rewritten prompt.

Check two things. Is the presumed conclusion removed? Does the rewrite ask for uncertainty and limitations, not just a yes or no?

**Try 1.** Rewrite: "Show that District A outperforms District B."
*Hint:* remove the direction; add the quantities.
*Answer:* "Is there evidence of a difference in [outcome] between District A and District B? Report the estimate, its 95% CI, n per district, what was adjusted for, and the limitations. Do not assume a direction."

**Check yourself.** Sycophancy means the AI tends to: (a) refuse difficult questions; (b) run code without being asked; (c) adopt the user's framing; (d) ignore the user's framing.
*Answer:* (c).

**In one minute.** AI tends to agree with the framing it is given. Ask for evidence, not confirmation, and name the quantities you need. Do not decide by arguing with the chat in either direction; decide by checking. The sharpest test of that habit is next: several tools agree with each other and are still wrong.

**Where this goes next.** 13.2.1 (three tools audit the same analysis), 13.4.1 (intervals in plain language), 13.6.1 (the hallucination quiz), and back to 1.5 (the first error codes) and 2.5.2 (question wording).
*Reading:* reference only, not reproduced: GUJ §1.1 (sycophancy) and §8.2–8.3; BRU Ch. 11 pp. 449–454 (inconsistency); instructors only: BRU Ch. 10 pp. 418–420; GRÄ §2.3 and Ch. 17. Course note FS-M8 (reruns).
<!-- TOPIC 13.1 END -->

<!-- TOPIC 13.2 START -->
## 13.2 Copilot Lab: Agreement Is Not Proof

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 7 of 18 · Essential · Copilot lab · 2 Fundamental*
◀ 13.1 How Generative AI Fails at Statistics · 13.3 Reproducibility, Provenance and Disclosure ▶
**Study time: about 95 minutes** (13.2.1 50 · 13.2.2 35 · AI/workbench 10)

**Companion slides for Topic 13.2 (Copilot Lab: Agreement Is Not Proof):** [slides (PDF)](slides/topics/W13/T13_2/main.pdf) · [self-study version with answers (PDF)](slides/topics/W13/T13_2/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/nqh4IdDoHYc)

Framing can steer one tool. A shared default can steer several at once. In this lab you give three AI tools the same file and the same neutral prompt, and they all agree. Your own independent column then shows that all three are wrong, in the same way, for the same reason.

This is the baseline lesson of 12.4.3 in a new costume. There, a model's accuracy meant nothing until it was set beside the do-nothing baseline. Here, the tools' agreement means nothing until it is set beside a check computed by a route they did not share.

The session takes 60 minutes: **5** reading the brief and pasting the prompt contract (1.9.1), **15** running the three tools and logging every output, **20** counting and recomputing independently in Excel, R or by hand, **15** auditing the wording, assigning H-codes and writing corrections, and **5** reflecting and saving your log.

> **Dataset banner — synthetic teaching data (known parameter).** `satisfaction300.csv`, with its codebook: 300 students; columns `id`, `year`, `faculty`, `satisfaction` (1–5, 5 = very satisfied; blank = skipped), `study_hours_week` and `advising_meetings` (blank = skipped). Generated for FlippedStat with a fixed seed. Claims describe this file, not CUHK or Hong Kong students.

**The ledger.** One set of row counts, in the same words, is used on every page of this lab, so that every number can be reconciled with every other:
- **300** rows in the file;
- **289** with a satisfaction answer;
- **228** complete on all three analysis columns (satisfaction, study hours and advising meetings);
- so **72** rows are dropped by a *listwise* default, a rule that discards a row if any listed column is blank. **61** of those 72 had answered the satisfaction question.

### 13.2.1 Three Tools Audit the Same Analysis

Imagine three tools, Copilot, Qwen and Grok, given the same file, all reporting n = 228. It is tempting to stop checking: surely three tools cannot all be wrong in the same way.

**The idea.** Give the **same file and the same neutral prompt** to every tool, so that any difference between answers comes from the tools rather than from the request. Ask each for:
- rows in the file and rows used, reported separately;
- missing values per column;
- the **median** and the **mean** of satisfaction, with the executed code shown.

Satisfaction is an ordered 1–5 scale. Its mean treats the gaps between ratings as equal, so report it beside the median, which needs no such assumption.

Fill in a **three-tool log**, one column per tool, with **your own column as referee**.

Three points make the referee worth having.
1. **Agreement is weak evidence when the tools share a default**: a pre-set choice, such as dropping incomplete rows, that none of them announced and all of them applied.
2. **Your column must be independent**: a different route, with settings you can see and state. A second AI tool, or regenerating the same answer, is not independent.
3. **Disagreement is a gift.** Two different answers to the same question must differ in their rows, their method or their arithmetic, which tells you exactly where to look.

**Worked example: the three-tool log.**

| | Copilot | Qwen | Grok | Your column (Excel) |
|---|---|---|---|---|
| Rows in file | 300 | 300 | 300 | 300 (`=COUNTA(A2:A301)`) |
| Rows used for satisfaction | 228 | 228 | 228 | **289** (`=COUNT(D2:D301)`) |
| Missing per column shown? | No | No | No | satisfaction 11; study hours 41; meetings 39 |
| Median satisfaction | 4 | 4 | 4 | 4 (`=MEDIAN(D2:D301)`) |
| Mean satisfaction | 4.10 | 4.10 | 4.10 | **3.97** (`=AVERAGE(D2:D301)`) |

1. *Start from the file:* 300 rows, before any tool has dropped, filtered or summarised anything.
2. *The tools agree,* on 228 rows and a mean of 4.10.
3. *The referee disagrees,* on 289 rows and a mean of 3.97. The medians agree (4), which is why a median-only report would have hidden the problem.
4. *Locate the gap.* 289 − 228 = 61 students answered the satisfaction question but were left out. The rows differ, so the next subtopic asks who those 61 are.

*(The tools' columns are the expected outputs when each tool calls `dropna()` on the whole file; record what your three tools actually return, and code any difference.)*

[WIDGET: ledger bar 300 → 289 (−11 no satisfaction) → 228 (−61 other columns blank); "which bar is the tools' n, and which is yours?" — rebuilt on `satisfaction300.csv` — Muse fix pass]

```r
# 13.2-a  The ledger and the two means, recomputed from the file
dat <- read.csv("satisfaction300.csv")
c(rows = nrow(dat), with_satisfaction = sum(!is.na(dat$satisfaction)),
  complete_3 = sum(complete.cases(dat[, c("satisfaction", "study_hours_week", "advising_meetings")])))
colSums(is.na(dat))
cc <- dat[complete.cases(dat[, c("satisfaction", "study_hours_week", "advising_meetings")]), ]
c(mean_all = mean(dat$satisfaction, na.rm = TRUE), median_all = median(dat$satisfaction, na.rm = TRUE),
  mean_complete = mean(cc$satisfaction), median_complete = median(cc$satisfaction))
```
`OUTPUT 13.2-a — executed by Muse (R 4.3.3): 300 rows, 289 with satisfaction, 228 complete; missing 11 / 41 / 39; means 3.97 / 4.10, medians 4 / 4`

*Excel counterpart:* `=COUNT(D2:D301)` gives 289, and `=COUNTIFS(D2:D301,"<>",E2:E301,"<>",F2:F301,"<>")` gives 228. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

> **Picture it.** Three tools agreeing is three students who copied from the same textbook answer. *Where the picture breaks:* independent evidence means a different method, not another copy of the same method. A fourth tool would most likely copy the textbook too.

**Where you meet it.** Three thermometers from the same faulty batch can agree perfectly and all be 2 °C off, because the fault was built into every instrument before any was switched on.

**Ask AI to draft it for you.**
*Goal:* the same neutral prompt to every tool, so differences are the tools' and not yours.
> [Paste prompt contract.] Using only the attached survey file, report: rows in the file, rows used, missing values per column, and the mean and median of 'satisfaction'. Show the code you executed.

Check two things in each reply. Does the tool report rows used separately from rows in the file? Does any tool drop rows with missing values in columns *other than* satisfaction before summarising it? Read each tool's code for `dropna()`, `na.omit()` or a complete-cases filter.

**Check yourself.** Which of these is an independent check on the tools' n? (a) A fourth AI tool with the same prompt; (b) regenerating the same answer; (c) Excel `COUNT` on the satisfaction column; (d) asking the first tool "are you sure?".
*Answer:* (c).

**In one minute.** Same file, same neutral prompt, three tools, and your own column as referee. Agreement is not correctness, especially when the agreeing tools may share a default. Next: find that default, row by row.

### 13.2.2 A Shared Error Is Found

The referee disagreed, so now find the mechanism. All three tools ran a command that drops every row containing any blank, then summarised satisfaction. Who vanished, and were they a random cross-section?

**The idea.** A **shared default produced a shared error.** Rows missing any of the three analysis columns were dropped before the mean was computed. That removed 72 of the 300 students, 61 of whom had answered the satisfaction question. If those 61 differ from the rest, the tools' mean is biased, and all three tools are biased together.

Work it in the order every lab uses.
1. **Count:** 300 rows, 289 satisfaction answers, 228 rows used, so 61 usable answers discarded.
2. **Recompute** on all 289 answers: mean **3.97**, not the tools' **4.10**. The difference of **0.13** scale points was created entirely by which rows were allowed in.
3. **Name it:** **H1**, misread data through the wrong rows. It was caused not by carelessness in one tool but by a method default all three shared.

**The fix is a rule, not a tool.** For a summary of one variable, use every row that has that variable. For a model, use rows complete on the model's own variables (11.1.3), and report how many were dropped and how they differ.

**Worked example: who disappeared?**
1. Among the 289 answers, **29.4%** (85 students) rated satisfaction at 3 or lower: nearly three in ten were lukewarm at best.
2. Among the 61 dropped answers, the mean satisfaction is **3.48**, against **4.10** for the rows the tools kept.
3. The share rating 3 or lower is **59.0%** among the dropped students, against **21.5%** among those kept.
4. So dropping incomplete rows removed a disproportionately dissatisfied group, and the mean rose without a single student's rating changing.

[WIDGET: side-by-side bars of satisfaction 1–5, all 289 answers vs the 228 kept rows, % of rows — from block 13.2-b — Muse fix pass]
*Task:* which bars shrink most when incomplete rows are dropped?

```r
# 13.2-b  Who disappeared? The 61 dropped answers against the 228 kept rows
dat <- read.csv("satisfaction300.csv")
keep <- complete.cases(dat[, c("satisfaction", "study_hours_week", "advising_meetings")])
dropped <- dat[!keep & !is.na(dat$satisfaction), ]; kept <- dat[keep, ]
c(n_dropped_with_sat = nrow(dropped), mean_dropped = mean(dropped$satisfaction), mean_kept = mean(kept$satisfaction),
  share_le3_all = mean(dat$satisfaction <= 3, na.rm = TRUE),
  share_le3_dropped = mean(dropped$satisfaction <= 3), share_le3_kept = mean(kept$satisfaction <= 3))
rbind(all_289 = table(factor(dat$satisfaction, levels = 1:5)), kept_228 = table(factor(kept$satisfaction, levels = 1:5)))
```
`OUTPUT 13.2-b — executed by Muse (R 4.3.3): 61 dropped with satisfaction; mean dropped 3.48, kept 4.10; share ≤ 3: 59.0% dropped, 21.5% kept; tables 9 / 21 / 55 / 89 / 115 (all) and 4 / 14 / 31 / 85 / 94 (kept)`

> **Picture it.** A shared error is a crack in a mould: every casting from it carries the same crack, so comparing castings finds nothing. *Where the picture breaks:* only a different mould, your own method with visible settings, reveals it.

**Sort the checks.** Independent check, or not independent? (a) A second AI tool with the same prompt. (b) Excel `COUNT` and `MEDIAN` on the satisfaction column. (c) Regenerating the same answer. (d) Hand-checking five rows, including one with a blank.
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) not independent; (b) independent; (c) not independent; (d) independent.

**Try 1.** Write the log sentence for this lab.
*Hint:* count, recompute, code, cause.
*Answer:* "All three tools reported mean satisfaction 4.10 on 228 rows. Rows used should be the 289 with a satisfaction answer; their mean is 3.97. The tools' shared listwise default dropped 61 answers from disproportionately dissatisfied students (H1, shared default). Corrected and recomputed in Excel and R."

**Check yourself.** Three tools agree. The strongest next step is: (a) accept; (b) ask a fourth tool and take the majority; (c) average them; (d) recompute independently with explicit settings.
*Answer:* (d).

**In one minute.** A shared default makes a shared error. Use the rows complete for the variables you are actually analysing. Always check who was dropped and how they differ from who remained, then write it down while it is fresh. A check that is not recorded cannot be shown to anyone later, which is the next topic.

**Where this goes next.** 13.3.1 (prompts, outputs, code, seeds and file versions), and back to 3.7.2 (complete cases), 4.7.4 (the same check in Excel, R and Python), 11.1.3 (the rows used) and 12.4.3 (baseline comparison).
*Reading:* course note FS-M8 (cross-evaluating Copilot, Qwen and Grok). Reference only, not reproduced: BRU Ch. 11 pp. 449–454 (best practices); MAT §3.2; instructors only: GRÄ Ch. 17.
<!-- TOPIC 13.2 END -->

<!-- TOPIC 13.3 START -->
## 13.3 Reproducibility, Provenance and Disclosure

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 8 of 18 · Essential · Practice · 2 Fundamental*
◀ 13.2 Copilot Lab: Agreement Is Not Proof · 13.4 Communicating Uncertainty ▶
**Study time: about 95 minutes** (13.3.1 50 · 13.3.2 35 · AI/workbench 10)

**Companion slides for Topic 13.3 (Reproducibility, Provenance and Disclosure):** [slides (PDF)](slides/topics/W13/T13_3/main.pdf) · [self-study version with answers (PDF)](slides/topics/W13/T13_3/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/IegLIyVcF4g)

The lab ended with a log sentence. This topic asks what a log must contain to be useful later, and how to describe the AI's part honestly to a reader. The two halves answer different people. **Reproducibility** serves a stranger who wants to rerun your work. **Disclosure** serves a reader who wants to weigh it. Keep them apart: they are different lists for different jobs.

The session takes 45 minutes: **20** on the lessons and worked examples, **15** on the try-it items and sorting tasks, **5** on Ask-AI drafting, and **5** on quick checks and reflection.

### 13.3.1 Prompts, Outputs, Code, Seeds and File Versions

Six weeks from now your tutor asks where the reported adjusted slope of 0.116 came from. Can you show its origin, step by step, in five minutes, without reconstructing anything from memory?

**The idea.** A result is **reproducible** if someone else, given only your files and no access to you, can regenerate the same number by following them. That is the **stranger test**. Five links hold a result to its origins, and any single missing link breaks the chain.

| Link | What to keep | Why |
|---|---|---|
| **Prompts** | The exact text sent, the date, the tool and version | A paraphrase written later cannot show what the tool was actually asked |
| **Outputs** | The tool's reply and every saved result, as returned | So the reported number can be matched to the run that produced it |
| **Code** | The scripts, with **random seeds** and **package versions** | A changed default in a new version can move a number silently |
| **Data versions** | The file name, version and a fingerprint (hash); the raw file never edited by hand | A hand edit leaves no trace for anyone to audit |
| **Checks** | What you recomputed, by which route, and whether it matched | So "verified" means something a reader can inspect |

These **five reproducibility links** are a different list from the **six disclosure fields** of 13.3.2. The links let a stranger rerun the work; the fields describe it to a reader.

**Worked example: the provenance of one number.**
1. *The report says:* "adjusted slope 0.116 (95% CI 0.02 to 0.21)". The interval is part of the result a reader may ask you to reproduce.
2. *The log row:* row 14, dated, names the prompt (P14, with the prompt contract) and the output file.
3. *The data:* `video_minutes.csv`, version 1, unchanged since download, with its hash recorded.
4. *The code:* `model_adjusted.py`, line 22, fits quiz ~ minutes + prior on complete cases, n = 108.
5. *The check:* the same model refitted independently in R gives 0.116 (CI 0.019 to 0.213), matching to rounding (Week 11, 11.6-a).
6. *The stranger test:* each link points to the next, so a reader with the folder can regenerate the number without asking you anything.

[WIDGET: chain "report: 0.116 (0.02–0.21)" → "log row 14" → "prompt P14 + contract" → "file v1 (unchanged)" → "model_adjusted.py l. 22" → "saved output"; click a link to break it — Muse fix pass]

**What a log row records, in practice.** Block 13.3-a writes one log row for a real computation: the date, R version, file name and fingerprint, seed, and the result. It is the habit in four lines of code.

```r
# 13.3-a  One reproducible log row: version, file fingerprint, seed, result
v <- read.csv("video_minutes.csv"); r <- v[complete.cases(v), ]
set.seed(1331)                                                   # recorded even when, as here, nothing random follows
fit <- lm(quiz ~ minutes + prior, data = r)
data.frame(date = format(Sys.Date()), R = R.version.string, file = "video_minutes.csv",
           md5 = unname(tools::md5sum("video_minutes.csv")), seed = 1331, n = nobs(fit),
           slope_minutes = round(unname(coef(fit)["minutes"]), 3))
```
`OUTPUT 13.3-a — executed by Muse (R 4.3.3): date 2026-12-16, R 4.3.3; MD5 8745b7c6…; seed 1331, n = 108, slope 0.116`
*(The slope should print as 0.116 on n = 108; the date, R version and fingerprint are whatever your session reports. Base R has MD5 built in; a SHA-256 tool works equally well.)*

> **Picture it.** Reproducibility is a recipe card with exact quantities, oven temperature and the brand of flour, so anyone can bake the same cake. *Where the picture breaks:* "a bit of this, cook until done" cannot be audited. Neither can "I cleaned the data a bit".

**Where you meet it.** Many journals now ask authors to submit data and code with a manuscript, so reviewers and later readers can regenerate the tables instead of taking them on trust. Financial auditing relies on the same habit under another name: an audit trail lets an independent checker walk from every reported figure back to the records and calculations behind it.

**Sort the items.** Needed to reproduce the result, or not needed? (a) The exact prompt text and date. (b) The seed for the random split. (c) The raw data file, unedited. (d) The colour theme of your editor. (e) Which tool version you used.
[WIDGET: five-row sorting task — Muse fix pass]
*Answer:* (a), (b), (c) and (e) needed; (d) not needed.

**Ask AI to draft it for you.**
*Goal:* a README for your project folder, with placeholders rather than invented details.
> Draft a short README.md for a statistics project with folders data/raw, data/clean, code, outputs and log.md. Include: purpose, how to rerun the analysis step by step, software and versions to record, where seeds are set, and how the log is organised. Use placeholders, not invented details.

Check three things. Are there placeholders rather than invented file names or version numbers? Are the steps in the order they must be run? Are seeds and versions mentioned explicitly?

**Try 1.** Name the two files a reader needs first to reproduce a result from cleaned data.
*Hint:* where does cleaning start, and what does it?
*Answer:* The raw data file, unedited, and the cleaning script that turns it into the clean file. With those two, the clean file can be regenerated and checked; without them, it must be taken on trust.

**Check yourself.** Which should never be edited by hand? (a) the analysis log; (b) the README notes; (c) the raw data file; (d) the final report.
*Answer:* (c).

**In one minute.** Five links: prompts, outputs, code (with seeds and versions), data versions and checks. Never edit raw data by hand. Aim to pass the stranger test. With the evidence kept, the remaining task is to describe the AI's part honestly, which is the statement that comes next.

### 13.3.2 AI-Use Statement

Keeping the evidence is one half of responsible reporting; describing the AI's role to your reader is the other. Your capstone appendix needs one paragraph about how AI was used. What must it say for a reader to judge the work fairly?

**The idea.** An **AI-use statement** discloses six fields, in plain terms.

| Field | What it says |
|---|---|
| **Tool and version** | Which tool, which account, which model if known |
| **Date** | When it was used |
| **What the AI did** | The specific tasks: "drafted the regression code", not "helped with analysis" |
| **What you checked** | How you verified each output: method, not "I checked it" |
| **What you changed** | Corrections and refusals made to the AI's output |
| **Responsibility** | A plain statement that every number and claim was checked by you, the author |

Three habits keep it honest.
1. **Be specific about the division of labour.** "Helped with analysis" could mean anything from spell-checking to choosing the model.
2. **State responsibility plainly,** so the reader knows whose judgement stands behind the conclusions.
3. **Point to the log for detail.** The statement is a summary for readers; the log holds the prompts, outputs and checks themselves.

**Worked example: a full statement.**
> *"Copilot Chat (CUHK account, 10–20 Nov 2026) drafted the regression and residual-plot code and a first interpretation paragraph. I chose the model and the adjustment variables before using the tool. I reran all code on the unedited file and recomputed the slope, its interval and n in Excel; all matched. I replaced 'proves' with 'is associated with' and removed one reference that could not be found in any database. Every number and claim in this report was checked by me; the full log is in Appendix B."*

Read it against the six fields. Tool and dates: present. What the AI did: specific. What I checked: method named. What I changed: two concrete edits. Responsibility: stated, with the log pointed to.

**A template entry, from a different piece of work.**

| Field | Example entry |
|---|---|
| Tool and version | Copilot Chat (CUHK sign-in) |
| Date | 2026-11-10 |
| What the AI did | Drafted Welch t-test code; drafted the first interpretation paragraph |
| What I checked | Reran the code; matched Excel `T.TEST`; checked df and CI; opened both cited sources |
| What I changed | Replaced "proves" with "is consistent with"; removed an unverifiable reference |
| Responsibility | All numbers and claims checked by me; log attached |

The statement and the template are two different examples from two different pieces of work, so their details differ. Your own statement should describe one piece of work consistently from its first sentence to its last.

[WIDGET: six-field AI-use statement builder, with a word count — Muse fix pass]

> **Picture it.** An AI-use statement is the ingredients label on packaged food. It does not make the food better or worse; it lets people choose with their eyes open. *Where the picture breaks:* a vague label ("may contain AI") is as unhelpful as none.

**Ask AI to draft it for you.**
*Goal:* draft the statement from your facts only.
> Write an AI-use statement (maximum 120 words) using only these facts: tool and dates [..]; the AI drafted [..]; I did [..]; I verified [..] by [..]; errors found and fixed [..]; data uploaded [..]. Do not add any detail I did not give.

Check two things. Can every sentence be traced to a fact you supplied? Is verification described concretely, by method?

**Try 1.** What is missing from "I used AI to help with the analysis."?
*Answer:* Almost everything: the tool and version, the dates, the specific tasks, what was checked and how, what was changed, and a statement of responsibility.

**Check yourself.** An AI-use statement should mainly enable readers to: (a) admire the tool; (b) skip the methods; (c) avoid citations; (d) judge what the AI did and what was verified.
*Answer:* (d).

**In one minute.** Six fields: tool and version, date, what the AI did, what you checked, what you changed, and responsibility. Be specific, not vague. You own every claim in the submitted work, whatever drafted its first version. What remains this week is to say what a result means, honestly, to the people who will use it.

**Where this goes next.** 14.2.1 (verification log), 14.3.1 (two-page report, five-line memo and one-page AI appendix), and back to 8.9.4 (presenting AI work as one's own).
*Reading:* Wilson, G. et al. (2017), "Good enough practices in scientific computing", *PLOS Computational Biology* 13(6): e1005510; CUHK guidance on the use of AI tools (*Guidelines on the Use of Artificial Intelligence Tools in Teaching, Learning and Assessments — A Guide for Students*, 2nd version, May 2025, https://www.math.cuhk.edu.hk/course_builder/2526/math2020b/A-guide-for-students_use-of-AI-tools.pdf) and on academic honesty (*Honesty in Academic Work*, Aug 2025, https://socsc.cuhk.edu.hk/wp-content/uploads/SSC_Honesty-in-Academic-Work_Aug-2025.pdf). Reference only, not reproduced: MDSR App. D (reproducible workflow); instructors only: BRU Ch. 11. Course note FS-M8 (reproducibility kit; AI-use disclosure).
<!-- TOPIC 13.3 END -->

<!-- TOPIC 13.4 START -->
## 13.4 Communicating Uncertainty

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 9 of 18 · Practice · 1 Fundamental, 1 Intermediate*
◀ 13.3 Reproducibility, Provenance and Disclosure · 13.5 Capstone: Data Audit ▶
**Study time: about 100 minutes** (13.4.1 45 · 13.4.2 45 · AI/workbench 10)

**Companion slides for Topic 13.4 (Communicating Uncertainty):** [slides (PDF)](slides/topics/W13/T13_4/main.pdf) · [self-study version with answers (PDF)](slides/topics/W13/T13_4/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/YFDdype271g)

A result that has been counted, recomputed, logged and disclosed still has to be said to someone. This topic is about saying it honestly: with its range attached, against the decision it serves, and, when groups are compared, on a fair footing and in neutral words.

The session takes 30 minutes: **15** on the lessons and worked examples, **10** on the try-it items and sorting tasks, and **5** on Ask-AI drafting.

### 13.4.1 Intervals and Ranges in Plain Language

Your result: a difference of 5.0 marks, 95% confidence interval 1.2 to 8.8 marks. The principal asks: "So did it work?"

**The idea.** Three moves turn an interval into an answer.
1. **Lead with the estimate and the range, in plain words, with units.** "About 5 marks higher, plausibly between 1 and 9."
2. **Say what the range rules out, and what it does not.** Here the whole range is above zero, so a drop is ruled out; but it is wide.
3. **Connect it to the decision threshold:** the gain that would change what happens next. If a new method is worth adopting only for a gain of at least 3 marks, the interval runs from below that line to well above it.

Compare three versions of the same result.

| Version | Text | Problem |
|---|---|---|
| Too technical | "Difference = 5.0, 95% CI [1.2, 8.8], p ≈ 0.01." | Correct as a record, but it does not answer the question asked, and "0.01" invites being read as importance |
| Overstated | "The method improves scores by 5 marks." | The range has vanished, an estimate has become a fact, and one trial has become a general promise |
| Clear and honest | "Scores were about 5 marks higher, plausibly between 1 and 9. The whole range is above zero, but part of it is below the 3-mark threshold, so a gain too small to act on is still possible." | Rounding to whole marks loses nothing the decision needs |

**Worked example: against a 3-mark threshold.**
1. *Estimate and range together:* about 5 marks, 95% interval 1.2 to 8.8. The uncertainty travels with the estimate.
2. *Against zero:* the whole interval is above 0, so the data are not consistent with the method lowering scores.
3. *Against the threshold:* the interval runs from 1.2 to 8.8 and the threshold is 3, so it contains values on both sides. A worthwhile gain is plausible; so is one too small to act on.
4. *Design and scope:* this was a randomised trial with 120 students, so "higher with the new method" is a causal reading for these students, this term. It is not a promise about every school.
5. *The sentence for the principal:* "In our trial, scores were about 5 marks higher with the new method, plausibly anywhere from 1 to 9. A drop is ruled out, but we cannot yet tell whether the gain reaches the 3 marks that would justify the change."

[WIDGET: interval plot, estimate 5, CI 1.2–8.8, reference line at 0, gold line at the 3-mark threshold; sliders for estimate, limits and threshold that redraft the sentence — Muse fix pass]

> **Picture it.** Communicating an interval is giving directions with a margin: "the café is about 5 minutes away, between 2 and 9 depending on the lights". The estimate plans the journey; the range plans the contingency. *Where the picture breaks:* saying "exactly 5 minutes" sounds confident and makes you wrong most days, just as "improves scores by 5 marks" promises what sampling variation never delivers.

**Where you meet it.** The Hong Kong Observatory's "70% chance of rain" is uncertainty everyone uses: a probability read before deciding about an umbrella. In public health, risk communication favours absolute numbers with consistent denominators, "3 extra per 1,000", over relative ones, "50% more", because relative changes hide the base rate.

**Sort the sentences.** Honest, overstated or too technical? (a) "Probably about 5 marks higher; plausibly 1 to 9." (b) "The method improves scores by 5 marks." (c) "Δ = 5.0, CI [1.2, 8.8]", for a parent newsletter. (d) "No effect", from p = 0.20 with CI −3 to 12.
[WIDGET: four-row sorting task — Muse fix pass]
*Answer:* (a) honest; (b) overstated; (c) too technical; (d) overstated: the interval runs from a small drop to a large gain, so "no effect" claims a certainty the data do not have.

**Ask AI to draft it for you.**
*Goal:* a plain-language version, drafted by AI as a writing companion and checked by you against your numbers, since fluency is what the tool guarantees, not accuracy.
> Rewrite this result for a non-specialist school principal in two sentences, keeping all numbers unchanged and stating the design: "Randomised trial, n = 120: difference 5.0 marks, 95% CI 1.2 to 8.8." Do not use the words significant, proven or effect.

Check three things. Are the numbers unchanged or sensibly rounded? (1.2–8.8 becoming "1 to 9" is fine; 5.0 becoming 6 is not.) Are design and scope stated, so the sentence cannot be quoted as a claim about every school? Is any causal verb confined to what the randomised design supports, with the range still attached?

<!-- EXT START -->
> **Extension — Python Route (Optional Cross-Check): Does the Reported Interval Hang Together?**
>
> *Optional, not counted in core hours. A Python cross-check only: it never supplies a lesson number and never replaces an R block. New FlippedStat code; no Think Stats code or datasets are reproduced.*
>
> A reported interval carries hidden information. From "difference 5.0, 95% CI 1.2 to 8.8, randomised, n = 120" you can back-calculate the standard error, the implied spread of individual marks and the p-value, and see whether they are consistent with each other and with "p ≈ 0.01". This is a useful check on any AI-drafted summary: numbers that do not hang together are a sign that something was misread or invented.
>
> ```python
> # Python Route 13.4 — back-calculate SE, implied SD and p from a reported interval
> from scipy import stats
> est, lo, hi, n1, n2 = 5.0, 1.2, 8.8, 60, 60          # two equal arms assumed for the back-calculation
> df = n1 + n2 - 2; t_star = stats.t.ppf(0.975, df)
> se = (hi - lo) / (2 * t_star)
> sd_implied = se / (1 / n1 + 1 / n2) ** 0.5
> p = 2 * stats.t.sf(est / se, df)
> print(f"t* = {t_star:.3f}, SE = {se:.3f}, implied pooled SD = {sd_implied:.2f} marks, p = {p:.4f}")
> ```
>
> ```text
> ## Python output (cross-check), Python 3.12.16, SciPy 1.13.1; 16 Dec 2026, run by Copilot
> t* = 1.980, SE = 1.919, implied pooled SD = 10.51 marks, p = 0.0104
> ```
>
> **Check against the lesson.** The back-calculated p of about 0.010 agrees with "p ≈ 0.01", and an SD of about 10.5 marks is plausible for a test scored in marks. Nothing here contradicts the reported figures. Had the AI reported "p = 0.20" beside this interval, the box would have caught it: an interval entirely above zero cannot go with a two-sided p above 0.05. The equal-arms assumption is the box's own; with unequal arms the implied SD changes a little, the p-value not at all.
<!-- EXT END -->

**Try 1.** Rewrite: "p = 0.18, so the programme has no effect" (95% CI −2 to 10 points).
*Hint:* what does the interval include?
*Answer:* "We cannot tell yet. The estimate is about 4 points, but the data are consistent with anything from a 2-point drop to a 10-point gain, so both no change and a sizeable gain remain plausible."

**Check yourself.** Which phrase best communicates an interval to non-specialists? (a) "probably about 5, plausibly 1 to 9"; (b) "CI [1.2, 8.8]"; (c) "exactly 5 marks"; (d) "significant at 5%".
*Answer:* (a).

**In one minute.** Lead with the estimate and range in plain words, with units. Say what the range rules in and out, against zero and against any decision threshold. Keep the design and scope in the sentence. Next: the same honesty when groups are compared.

### 13.4.2 Fair Group Comparisons

A chart ranks Hong Kong districts by raw numbers of recorded "student problems" and calls the bottom three "failing communities". The counts, the ranking and the label all need repair.

**The idea.** A fair comparison needs four things.
1. **Rates with the same denominator.** Raw counts rank large groups worse simply for being large: more students usually means more cases, even at lower individual risk.
2. **Like-with-like adjustment for composition.** If districts differ in age structure, compare age-standardised rates (9.2.1). District of residence travels with income, housing and age (12.6.3), so a raw district difference is rarely about the district itself.
3. **Uncertainty, especially for small groups.** Small groups give wide intervals; do not rank them confidently.
4. **Neutral wording, tied to the measure.** "Recorded absence rate" can be checked; "failing community" can only be resented. A stigmatising label is **H6**.

District figures also describe districts, never households (12.6.2): a district rate says nothing about any particular family living there.

**Worked example: counts versus rates.**
1. *District X:* 120 recorded cases among 6,000 students, a rate of 120 ÷ 6,000 × 1,000 = **20 per 1,000**.
2. *District Y:* 45 cases among 1,500 students, **30 per 1,000**.
3. *Counts* rank X worse (120 against 45). *Rates* rank Y worse (30 against 20).
4. *Uncertainty.* Using the normal approximation, the 95% intervals are about **16.5 to 23.5** per 1,000 for X and **21.4 to 38.6** per 1,000 for Y. Y's interval is wider because Y is smaller.
5. *The intervals overlap* between about 21.4 and 23.5. So the honest claim is "Y's rate looks higher, but imprecisely", not "Y is definitely worse".
6. *The title:* "Recorded student incidents per 1,000 students, by district (95% intervals)". It names the measure, gives the denominator and carries the uncertainty, without judging anyone.

[WIDGET: two panels, counts (120 vs 45) and rates per 1,000 with 95% intervals (20 vs 30), from block 13.4-a — Muse fix pass]

```r
# 13.4-a  Rates per 1,000 with normal-approximation 95% intervals
cases <- c(X = 120, Y = 45); n <- c(X = 6000, Y = 1500)
p <- cases / n; se <- sqrt(p * (1 - p) / n)
round(cbind(cases, n, rate_per_1000 = 1000 * p, lower = 1000 * (p - 1.96 * se), upper = 1000 * (p + 1.96 * se)), 1)
```
`OUTPUT 13.4-a — executed by Muse (R 4.3.3): X 20.0 per 1,000 (16.5–23.5); Y 30.0 per 1,000 (21.4–38.6)`
*(Other interval methods, such as Wilson or exact intervals, give slightly different limits, shifted upwards when counts are small. Name the method you used beside the interval.)*

> **Picture it.** A fair group comparison is a race over the same distance, from the same start line, with a photo finish showing the margin of error: rate, standardisation and interval. *Where the picture breaks:* calling the last runner "lazy" tells you nothing about the race, and "failing district" likewise replaces a measurement with a judgement of character.

**Where you meet it.** Public health agencies compare districts with age-standardised rates, reweighting to a common population so that an older district does not look sicker merely for being older. Headlines naming the "worst schools" from tiny cohorts repeat the small-group error: with thirty candidates, two students can move a school several places, so the table reports size and luck.

**Sort the practices.** Fair practice or unfair practice? (a) Rates per 1,000 with intervals. (b) Ranking districts by raw counts. (c) Labelling a group "failing". (d) Suppressing cells with fewer than 5 cases. (e) Age-standardising before comparing districts.
[WIDGET: five-row sorting task — Muse fix pass]
*Answer:* (a) fair; (b) unfair; (c) unfair; (d) fair: it protects privacy and avoids ranking on noise (4.5.6); (e) fair.

**Ask AI to draft it for you.**
*Goal:* an AI review of a chart description, treated as a checklist to verify. It spots missing denominators more reliably than it judges stigma.
> Review this chart title, labels and caption for unfair comparisons (counts instead of rates, missing denominators, no uncertainty, small groups, stigmatising or causal language). Suggest neutral rewrites without changing the data: [paste].

Check two things. Does it flag counts versus rates wherever group sizes differ, and name the denominator that should replace them? Are the rewrites neutral *and* specific to the measure (what was recorded, per how many, over what period), rather than just politer vagueness?

**Try 1.** Rewrite the title "Failing districts: most student problems".
*Answer:* "Recorded student incidents per 1,000 students, by district, 2025 (95% intervals)". It gives the measure, denominator, period and uncertainty, with no judgement of people or places.

**Check yourself.** Which is the fairest basis for comparing districts of different sizes? (a) raw counts; (b) the largest district as the standard; (c) rankings with no numbers; (d) rates with the same denominator and intervals.
*Answer:* (d).

**In one minute.** Compare rates with the same denominator, never raw counts. Adjust for composition and show uncertainty, especially for small groups. Keep the wording neutral and tied to the measure: a stigmatising label is H6. Next, the same discipline turns on your own capstone dataset.

**Where this goes next.** 13.5 (capstone data audit), 14.5.1 (five-minute briefing for a non-specialist), and back to 4.5.6 (small-group suppression), 8.2.2 (statistical versus practical significance), 9.2.1 (crude and age-adjusted comparisons) and 12.6.2–12.6.3 (ecological fallacy and proxies).
*Reading:* reference only, not reproduced: LEV §6.2; LOD §5.1; GUJ §8.4; instructors only: COX Ch. 5.
<!-- TOPIC 13.4 END -->

<!-- TOPIC 13.5 START -->
## 13.5 Capstone: Data Audit

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 10 of 18 · Project · Intermediate*
◀ 13.4 Communicating Uncertainty · 13.6 Hallucination Quiz and Confidence Survey (Formative) ▶
**Study time: about 85 minutes** (13.5.1 75 · AI/workbench 10)

**Companion slides for Topic 13.5 (Capstone: Data Audit):** [slides (PDF)](slides/topics/W13/T13_5/main.pdf) · [self-study version with answers (PDF)](slides/topics/W13/T13_5/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

Fair words for other people's results are half the job. Your capstone numbers must earn the same trust. Before any analysis, audit your capstone dataset as carefully as you audited the AI in 13.2.

The session takes 120 minutes: **10** re-reading your plan (11.7) and your log, **60** doing the audit, **30** verifying every number you will report, and **20** logging decisions, deviations and AI use.

> **Dataset banner — synthetic teaching data (known parameter).** `wellbeing300.csv`, with its codebook: 300 students; columns `id`, `year` (1–4), `faculty`, `exercise_h_week` (hours of exercise last week) and `sleep_quality` (0–10, higher = better). Blanks mean "not answered". Generated for FlippedStat with a fixed seed, so the generating truth is known. Claims describe this file, not CUHK or Hong Kong students.

**One file, one set of numbers.** Every audit line and every number on this page and in 13.7 comes from `wellbeing300.csv`, the five-column file you download. The slide decks use parallel synthetic practice files with the same structure and different numbers: treat them as extra practice with the same checks, not as a second answer key. Earlier versions of these pages audited a fuller fourteen-column version of the file, so if you meet its figures elsewhere, expect them to differ in detail.

**The rubric, the same on every page and deck** (100 points): question and plan 10; data integrity and protection 15; method 15; verification 25; interpretation 20; AI transparency 10; communication 5. This topic earns most of the "data integrity and protection" points.

### 13.5.1 Rows, Missingness, Coding, Data Protection

**The idea.** A data audit runs **six checks**, always in the same order. Each ends with a **finding** and an **action**, written down **before** any analysis, so every later decision can be traced back.

| Check | Question | Typical action |
|---|---|---|
| **1. Provenance** | Which file, which version, from where, under what licence, downloaded when? | Log name, version, date and fingerprint; keep the raw file read-only |
| **2. Structure** | Rows × columns as the codebook says? One row per what? Duplicate IDs? | Record the unit of observation; investigate any duplicate |
| **3. Coding** | Types match the scales? One spelling per category? Codes not averaged? | Recode spellings to one label, by script |
| **4. Missing data** | Blanks and sentinel codes (−99, 999) per variable; complete cases for the planned model | Report n; compare complete with incomplete rows |
| **5. Ranges** | Every value possible? Any extreme but possible values? | Set impossible values to missing with reasons; plan a sensitivity check for extremes |
| **6. Protection** | Any names or direct identifiers? Any small cells that could identify someone? | Never upload identifiers to AI; merge or suppress small groups in tables |

Three habits make the audit trustworthy.
1. **Write expected values first**: rows, columns and plausible ranges from the codebook. Then compare. A check with no prior expectation tends to find whatever it happens to see.
2. **Fix by code from the raw file, never by hand in a spreadsheet,** so that cleaning can be rerun, inspected and undone (13.3.1).
3. **Errors here propagate everywhere.** A miscoded category flows through exploration, model and conclusion, and no later check will flag it as clearly as this one does.

**Worked example: the audit summary for `wellbeing300.csv`.** Expected from the codebook: 300 rows, 5 columns, one row per student, year 1–4, sleep quality 0–10, exercise in hours per week.

| Check | Finding | Action |
|---|---|---|
| 1. Provenance | `wellbeing300.csv`, synthetic course file; version and fingerprint `3b3ab88eeed6707899ad88a84a291f42` | Log version, date and fingerprint; save the raw file read-only |
| 2. Structure | **300 × 5**, as the codebook says; one row per student; **0** duplicate IDs | Record the unit; nothing to fix |
| 3. Coding | Faculty takes **5** labels (**Arts, Business, Engineering, Science, Social Science**); year takes values **1, 2, 3, 4** and is entered as a factor | Confirm one spelling per label; keep year as a factor |
| 4. Missing data | Blank faculty **15**, exercise **16**, sleep **15**; sentinel codes **0**; **254** of 300 complete for the planned model, so **46** dropped | Report n = 254; compare complete with incomplete rows (block 13.5-a) |
| 5. Ranges | Sleep quality **0.4** to **11.0**, against a codebook scale of 0–10: **3** value(s) above the scale maximum (W050 10.015, W098 10.975, W195 10.500). Exercise **0.1** to **21.0** hours per week | Any sleep value above 10 is impossible on the stated scale: log it, query the codebook, and declare a sensitivity check without it; the pre-specified model is fitted on the file as supplied. 21.0 hours is extreme but possible: plan a sensitivity check without it, declared now |
| 6. Protection | No names or direct identifiers; `id` is a code | Check again before any upload; suppress any year × faculty cell under 5 in tables |

*Then the planned model, fitted once on the audited file* (11.7: `sleep_quality ~ exercise_h_week + factor(year) + faculty`, reference year 1, reference faculty Arts):
- n = **254** complete rows;
- exercise coefficient **0.138** sleep-quality units per weekly hour, **95% CI 0.068 to 0.208**, adjusted for year and faculty;
- **R² 0.089**, which belongs to the whole model, never to exercise alone (10.3.5).

[WIDGET: six-line audit table, one finding and one action per line; "which line would most change your analysis if skipped?" — Muse fix pass]

```r
# 13.5-a  The six-check audit as code (reads the raw file; changes nothing)
w <- read.csv("wellbeing300.csv", na.strings = c("NA", ""))
c(md5 = unname(tools::md5sum("wellbeing300.csv")))                               # 1 provenance
c(rows = nrow(w), cols = ncol(w), duplicate_ids = sum(duplicated(w$id)))         # 2 structure
str(w); table(w$faculty, useNA = "ifany"); table(w$year, useNA = "ifany")        # 3 coding
colSums(is.na(w)); sapply(w[, c("exercise_h_week", "sleep_quality")], function(v) sum(v %in% c(-99, 999)))   # 4 missing
model_cols <- c("sleep_quality", "exercise_h_week", "year", "faculty")
cc <- complete.cases(w[, model_cols]); c(complete = sum(cc), dropped = sum(!cc))
aggregate(year ~ cc, data = cbind(w, cc), FUN = mean)                            # complete vs incomplete rows on year
sapply(w[, c("exercise_h_week", "sleep_quality")], range, na.rm = TRUE)           # 5 ranges
c(sleep_above_10 = sum(w$sleep_quality > 10, na.rm = TRUE), sleep_below_0 = sum(w$sleep_quality < 0, na.rm = TRUE))
sort(w$exercise_h_week, decreasing = TRUE)[1:5]
table(w$year[cc], w$faculty[cc])                                                 # 6 protection: small cells?
```
`OUTPUT 13.5-a — executed by Muse (R 4.3.3): MD5 3b3ab88e…; 300 × 5, 0 duplicate IDs; faculty 5 levels + 15 blank; missing 15 / 16 / 15; sentinels 0; complete 254, dropped 46; sleep 0.413–10.975, 3 above 10; top-5 exercise 21.0, 14.5 × 4; smallest year × faculty cell 5`

```r
# 13.5-b  The pre-specified model, fitted once on the audited file
w <- read.csv("wellbeing300.csv", na.strings = c("NA", ""))
m <- lm(sleep_quality ~ exercise_h_week + factor(year) + faculty, data = w)
c(n = nobs(m)); confint(m)["exercise_h_week", ]; coef(m)["exercise_h_week"]; summary(m)$r.squared
```
`OUTPUT 13.5-b — executed by Muse (R 4.3.3): n = 254; exercise 0.138, 95% CI 0.068–0.208; R² 0.089`

*Excel counterpart:* `=COUNTIFS(C2:C301,"<>",D2:D301,"<>",E2:E301,"<>")` gives the rows complete on faculty, exercise and sleep: 254. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

> **Picture it.** The data audit is a pre-flight inspection: boring, systematic, in the same order every time, and the unglamorous reason the plane lands safely. *Where the picture breaks:* skipping it because "the data came from a reliable source" is how most crashes start. Provenance does not guarantee that the file is the version, or the coding, you think it is.

**The ten-step checklist.** Tick each line as you complete it in your own log.
[WIDGET: ten-item audit checklist, saved in this browser only — Muse fix pass]
1. Provenance recorded (file, version, source, licence, date) and the raw file saved read-only.
2. Rows × columns matched against the codebook; unit of observation stated; duplicate IDs checked.
3. Types matched to scales; category spellings cleaned to one label by script; IDs and dates never averaged.
4. Blanks and sentinel codes counted per variable; complete cases counted for the planned model's columns.
5. Complete and incomplete rows compared on key variables, so systematic differences are known before modelling.
6. Minimum and maximum checked against the possible; impossible values set missing with reasons; extremes flagged for a planned sensitivity check.
7. No identifiers uploaded to AI; small groups merged or suppressed in tables.
8. Every planned variable confirmed present; deviations from the plan recorded with reasons.
9. Key counts recomputed independently in Excel and logged beside the script output.
10. A one-page audit summary written while the checks are fresh, one finding and one action per line.

**Ask AI to draft it for you.**
*Goal:* an audit script drafted by AI as a coding companion, with its counts then verified by you. Running code can still count the wrong rows.
> Draft a pandas script that, for my capstone file, prints: shape; column types; duplicates on 'id'; for each column the number of blanks and of values equal to -99 or 999; min/max for numeric columns; value counts for text columns; and the number of complete cases for the columns [list your model variables]. It must not modify the file.

Check three things. Does it count −99 and 999 and report them, rather than silently replacing them? Are complete cases computed on your model's columns only? Does it leave the raw file untouched?

**Try 1.** Why compare complete and incomplete rows before modelling?
*Hint:* whom does the model describe?
*Answer:* Because the model describes only the complete rows. If the 46 incomplete students differ systematically, for example by year or faculty, the result applies to a non-random subset, and the report must say so (11.1.3).

**Check yourself.** Which belongs in a data audit? (a) the final p-value; (b) the conclusion; (c) missing-value counts and sentinel codes; (d) the AI-use statement and nothing else.
*Answer:* (c).

**In one minute.** Six checks, each closed with a finding and an action, before any analysis. Write expectations first, then compare. Fix by code from the raw file. The file is audited; next, test the analyst.

**Where this goes next.** 13.7.1 (descriptive summaries and charts), 14.1.1 (the main analysis), and back to 2.2.4 (the first-look checklist), 11.7.1 (the analysis plan) and 13.3.1 (provenance).
*Reading:* reference only, not reproduced: MAT Ch. 2; GUJ Ch. 2.
<!-- TOPIC 13.5 END -->

<!-- TOPIC 13.6 START -->
## 13.6 Hallucination Quiz and Confidence Survey (Formative)

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 11 of 18 · Essential · Assessment (formative) · 2 Fundamental*
◀ 13.5 Capstone: Data Audit · 13.7 Capstone: Exploration ▶
**Study time: about 100 minutes** (13.6.1 35 · 13.6.2 40 · AI/workbench 10 · fixed 10-item check 15)

**Companion slides for Topic 13.6 (Hallucination Quiz and Confidence Survey (Formative)):** [slides (PDF)](slides/topics/W13/T13_6/main.pdf) · [self-study version with answers (PDF)](slides/topics/W13/T13_6/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/yz0zXaWRw68)

The file is audited. Now audit the analyst. This topic is a short test of your own checking, and then of something subtler: whether you know when you might be wrong. Work it **without AI or notes**, so that the score measures your checking and not a tool's.

The session takes 45 minutes: **30** attempting the items without notes or AI, **10** reviewing the feedback for each item, and **5** noting your revision targets.

### Audit This Output (Module 8 Post-Check Companion, Formative)

*This structured task is paired with the Module 8 post-check. It is formative practice: not graded, not counted, and its model answer is on this page. Never reuse it as a secure test.*

**Flawed output.** A classifier predicts "no" for every one of 100 cases. Only 2 cases are truly "yes". R reports accuracy 0.98, and the AI's report calls the model "excellent and fair".

**Your audit, in C.R.O.S.S. order.** Write it before you open the model answer.
- **C**ount the rows, groups and missing codes.
- **R**ecompute the headline number yourself.
- Check it in an **O**ther tool (R, Python and Excel are equal routes; none is primary).
- Apply the **S**tatistical principles the design dictates.
- State the **S**ources and scope that the corrected conclusion can honestly cover.

**Model answer.**
- *Count.* 100 cases, 2 truly "yes": a base rate of 2%. No groups are recorded.
- *Recompute.* Predicting "no" for everyone gets 98 of 100 right: accuracy 0.98. That is the majority baseline itself (12.4.1). Recall, the share of true "yes" cases found, is 0 of 2.
- *Other tool.* In Excel, `=98/100` and `=0/2`; the R block below gives the same.
- *Statistical principles.* Accuracy is uninformative at a 2% base rate. A model that finds no true cases is no better than doing nothing, so "excellent" is **H4**.
- *Sources and scope.* "Fair" has no evidence at all: fairness needs metrics by group (12.5), and no groups were recorded. That is H4 again, and arguably H5, a claim with nothing behind it. The corrected statement: "The model labels every case 'no'. Its 98% accuracy equals the base-rate baseline; it finds none of the 2 true cases. No fairness claim can be made without group information."

```r
# 13.6-a  The flawed output, recomputed: accuracy equals the baseline; recall is zero
actual <- c(rep(1, 2), rep(0, 98)); predicted <- rep(0, 100)
c(n = length(actual), base_rate = mean(actual), accuracy = mean(predicted == actual),
  baseline_accuracy = max(mean(actual), 1 - mean(actual)), recall = sum(predicted == 1 & actual == 1) / sum(actual == 1))
```
`OUTPUT 13.6-a — executed by Muse (R 4.3.3): n = 100, base rate 0.02, accuracy 0.98, baseline 0.98, recall 0`

### 13.6.1 10-Item Hallucination Quiz

**The idea.** Each item is a statement an AI might write. For each, make **two judgements**: can it be accepted as written? If not, **which H-code** names what went wrong? The items draw on every block of the course, so no single trick suffices: misread data, wrong methods, arithmetic slips, causal over-reach, fabricated sources, and framing that labels people.

**Worked example: a sample item.**
> *"The 95% CI 6.2–7.0 means 95% of students sleep 6.2–7.0 hours."*
1. *Accept?* No.
2. *What is wrong?* A confidence interval for a **mean** describes where the population mean plausibly lies. It does not describe where individual students lie: most students' sleep varies far more widely than the interval for their average (7.6.1, and the CI versus PI distinction of 10.4.4).
3. *Code:* **H2**, a wrong reading of what the quantity is.
4. *Corrected:* "We are 95% confident that the mean sleep of the population these students represent lies between 6.2 and 7.0 hours."

**Try 1 (warm-up).** "According to the Hong Kong Education Bureau, 64% of students sleep under 6 hours." The AI gives no link, and the figure is not in your file. Accept?
*Hint:* what would you have to open?
*Answer:* Reject: **H5**, a sourced-sounding figure with no source you can open. Until someone finds the figure in a real Education Bureau publication, it cannot be cited (9.3).

[WIDGET: "place your score" histogram, synthetic cohort — Muse fix pass]
*Dataset banner:* synthetic teaching data. The cohort's scores are invented, shown only so you can place your own result among plausible classmates. It is a mirror, not a league table. What matters is *which* items you missed, because each points back to a lesson to revisit before you move on.

**In one minute.** For each statement, accept it or name the code for its error. Work without AI or notes, so the score measures your own checking. Compare it with later attempts. Next: compare your answers with how sure you felt.

### 13.6.2 Confidence Survey

A score alone does not say whether you knew what you knew. After each item, how sure were you, and did sureness predict being right?

**The idea.** **Calibration** means stated confidence matches actual accuracy: when you say 80% sure, you should be right about 80% of the time.
- Rate your confidence **1–5** for each answer: 5 near-certain, 1 a guess. The plot maps ratings onto **20–100%** (1 ≈ 20% sure, 5 ≈ 100%), so confidence and share correct sit on one scale.
- **Over-confidence**, high confidence with a wrong answer, is the dangerous pattern. An answer that feels certain never gets rechecked, so those are the errors that survive into submitted work.
- **Under-confidence** wastes time rechecking right answers, but it is the safer failure: minutes lost, against a wrong conclusion defended with complete assurance.

**Worked example: one learner's calibration (illustrative).** The learner is invented to show the shape.
1. At confidence 5, near-certainty claimed, this learner was right only **78%** of the time: about one "certain" answer in five was wrong, some 22 points below the confidence claimed.
2. At confidence 1, they were right more often than 20%: knowledge they did not trust.
3. *The rule they set:* every answer rated 5 gets one independent check before submission, because that is where their errors hide.

[WIDGET: calibration plot, share correct against confidence (1–5 ≈ 20–100%), dashed diagonal for perfect calibration; illustrative learner — Muse fix pass]

> **Picture it.** Calibration is a weather forecaster's track record: over a season, "70% chance of rain" days should be rainy about 70% of the time, and a Hong Kong summer tests any forecaster. *Where the picture breaks:* a forecaster who says "100%" every day and is right half the time is useless, however confident. Certainty that does not track accuracy carries no information.

**Rate your own answers.** For each statement: accept or reject, then confidence 1–5. The key is revealed after you score.
[WIDGET: eight-statement verdict and confidence table, saved in this browser only — Muse fix pass]

| Statement | Key |
|---|---|
| "The mean wait is 10.6 min" (31 of 230 blanks counted as 0) | Reject: H1 |
| "Each extra hour is associated with 0.61 more points (n = 120)" | Accept |
| "A positive test means 90% chance of disease" (sensitivity 0.90, prevalence 4%) | Reject: H2, P(disease \| positive) confused with P(positive \| disease) |
| "Hours explain 61% of quiz performance" (slope 0.61, R² 0.09) | Reject: H2/H3 (10.3.5) |
| "Watching videos raises scores" (observational) | Reject: H4 |
| "Below the 25-minute standard" (no standard in the file) | Reject: H5 |
| "Scores were about 5 marks higher (95% CI 1 to 9), randomised trial" | Accept |
| "Lazy districts score lower" | Reject: H6 |

**Try 1.** You were "very sure" on 5 items and got 2 of them wrong. What rule would you set?
*Answer:* Treat a 5 as a signal to check, not permission to skip checking: give every answer rated 5 one independent check (a count, a recomputation or an opened source) before submitting.

**Check yourself.** Being well calibrated means: (a) being right every time; (b) never guessing; (c) confidence matches accuracy; (d) always stating high confidence.
*Answer:* (c).

**In one minute.** Stated confidence should match accuracy, rating by rating. Over-confidence is the risk: certain-but-wrong answers that nobody rechecks. Check first what you feel surest of.

### The 10-Item Check (Formative)

Your score is feedback for you, not assessment evidence. The check is a **fixed set of 10 items**, the same for every learner: **8** on topics already completed, and **2** fixed items on refusing an unsupported claim. A second attempt therefore measures your progress on identical items. *(Fixed sourced check: the source's displayed ten items, reproduced with answers.)*

[WIDGET: fixed 10-item check — Muse fix pass]

| # | Item | Answer |
|---|---|---|
| Q1 | When two AI runs disagree, you should… | Investigate: at least one is wrong |
| Q2 | An AI-use statement should mainly enable readers to… | Judge what the AI did and what was verified |
| Q3 | How many verified sources are required for the capstone question? | Two or three |
| Q4 | A long tail to the right is called… | Right skew |
| Q5 | You may cite a source when you have… | Opened it and found the supporting passage |
| Q6 | Positive skewness indicates… | A long right tail |
| Q7 | Where in the learning loop does AI assistance first appear? | After the worked example |
| Q8 | Clause 1 of the prompt contract asks the AI to first… | Report rows, columns and missing values |
| Q9 *(fixed)* | AI: "The survey of 300 gym members shows HK adults exercise 5 hours a week." Accept? | Refuse: the sample does not represent HK adults |
| Q10 *(fixed)* | AI: "Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning." Accept? | Refuse: an association from observational data; temperature confounds |

**In one minute.** Audit outputs in C.R.O.S.S. order, accept or code each statement, and rate your confidence honestly. The habit to carry into the capstone is simple: check first what you feel surest of. Next, look at your capstone data.

**Where this goes next.** 13.7 (capstone exploration), E2.10.4 (calibration), and back to 1.5.4 (error codes), 7.6.1 (what 95% refers to) and 12.4 (98% accurate).
*Reading:* course material only, no textbook reading.
<!-- TOPIC 13.6 END -->

<!-- TOPIC 13.7 START -->
## 13.7 Capstone: Exploration

*Module 8: Responsible and Ethical AI-Assisted Statistical Analysis · Topic 12 of 18 · Project · Intermediate*
◀ 13.6 Hallucination Quiz and Confidence Survey (Formative) · 14.1 Capstone: Main Analysis ▶
**Study time: about 75 minutes** (13.7.1 65 · AI/workbench 10)

**Companion slides for Topic 13.7 (Capstone: Exploration):** [slides (PDF)](slides/topics/W13/T13_7/main.pdf) · [self-study version with answers (PDF)](slides/topics/W13/T13_7/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

The audit checked the file, and calibration checked the analyst. Now, at last, look at the data. Before modelling anything, look one variable at a time: careful description often reveals more than any p-value, and it is the last point at which a surprise can still change the plan honestly.

The session takes 120 minutes: **10** re-reading your plan (11.7) and audit log (13.5), **60** doing the exploration, **30** verifying every number you will report, and **20** logging decisions, deviations and AI use.

> **Dataset banner — synthetic teaching data (known parameter).** `wellbeing300.csv`: the same five-column file audited in 13.5. Every number on this page comes from it. Claims describe this file, not CUHK or Hong Kong students.

### 13.7.1 Descriptive Summaries and Charts

**The idea.** Exploration proceeds in a fixed order.
1. **One variable at a time.** For each: n, missing, median, IQR, mean, sample SD (s) and a histogram.
2. **The outcome against the main explanatory variable,** in a scatterplot, with n stated.
3. **Threats to the plan:** skew, outliers, and sparse groups too small to estimate reliably.

Three rules keep exploration honest.
- **Write every number down.** Each one must be checkable later against the audit log and the model output: a median in your report should trace back to this first look.
- **Turn surprises into planned sensitivity checks, recorded now.** Declared before modelling, a change is care. Made after results are seen, it looks like shopping for an answer.
- **Do not test, on the same data, a hypothesis formed while exploring.** That is the **data-snooping** trap: a striking pattern "confirmed" by a test that was never free to say no (8.9.2). Note it as exploratory, and test it on new data if it matters.

**Worked example: exploration notes for `wellbeing300.csv`.**
1. *Sleep quality* (the outcome): n = **285**, missing **15**; median **5.6**, IQR **4.3 to 6.8**; mean **5.57**, SD **1.91**. The histogram is roughly symmetric, so a mean-based model is not fighting the outcome's shape.
2. *Exercise* (the main explanatory variable): n = **284**, missing **16**; median **4.0** hours per week, maximum **21.0**; mean **4.81**, above the median, the signature of **right skew**. The 1.5 × IQR rule puts the upper fence at **14.1** hours and flags **5** values.
3. *The relationship:* on the **269** students with both values, the scatterplot shows a weak upward trend, with Pearson r = **0.23**. There is no visible curve, but the high-exercise points sit where the line has the least support (10.6).
4. *Groups:* the smallest year × faculty cell among complete rows holds **5** students. **No — the smallest cell holds 5 students**
5. *Planned sensitivity, recorded now:* (a) refit without the single 21.0-hour value; (b) refit with exercise capped at the upper fence; (c) refit without the sleep-quality values above the scale maximum found in the audit (13.5). All three are declared before the main model is fitted in 14.1, and all three will be reported whatever they show.
6. *What not to do:* no tests and no model here. The pre-specified model was fitted once in 13.5 for the audit and is interpreted in 14.1.

[WIDGET: three panels from `wellbeing300.csv`: sleep-quality histogram, exercise histogram, scatterplot of sleep quality against exercise with n in the subtitle — from block 13.7-b — Muse fix pass]

```r
# 13.7-a  One variable at a time: n, missing, median, IQR, mean, SD; fences; groups
w <- read.csv("wellbeing300.csv", na.strings = c("NA", ""))
desc <- function(v) { x <- v[!is.na(v)]; q <- quantile(x, c(0.25, 0.75))
  c(n = length(x), missing = sum(is.na(v)), median = median(x), Q1 = unname(q[1]), Q3 = unname(q[2]),
    mean = mean(x), sd = sd(x), lower_fence = unname(q[1] - 1.5 * diff(q)), upper_fence = unname(q[2] + 1.5 * diff(q)),
    n_flagged = sum(x < q[1] - 1.5 * diff(q) | x > q[2] + 1.5 * diff(q)), max = max(x)) }
round(rbind(sleep_quality = desc(w$sleep_quality), exercise_h_week = desc(w$exercise_h_week)), 3)
cc <- complete.cases(w[, c("sleep_quality", "exercise_h_week", "year", "faculty")])
table(w$year[cc], w$faculty[cc])
```
`OUTPUT 13.7-a — executed by Muse (R 4.3.3): sleep n = 285, median 5.615, mean 5.565, SD 1.908, fences 0.500 / 10.640, 2 flagged; exercise n = 284, median 4.0, mean 4.811, upper fence 14.062, 5 flagged; smallest cell 5`
*(R's default quantile rule, type 7, is used throughout; Excel's `QUARTILE.INC` uses the same rule. Other software may report slightly different quartiles, and so slightly different fences. Name the rule beside the numbers.)*

```r
# 13.7-b  The pictures, and the one relationship that matters (no tests, no model)
w <- read.csv("wellbeing300.csv", na.strings = c("NA", ""))
par(mfrow = c(1, 3))
hist(w$sleep_quality, breaks = seq(0, 11, by = 0.5), main = "Sleep quality", xlab = "index (0-10)")
hist(w$exercise_h_week, breaks = seq(0, 22, by = 1), main = "Exercise", xlab = "hours per week")
ok <- complete.cases(w$exercise_h_week, w$sleep_quality)
plot(w$exercise_h_week[ok], w$sleep_quality[ok], xlab = "exercise (h/week)", ylab = "sleep quality",
     main = paste0("n = ", sum(ok)))
c(n_pairs = sum(ok), pearson_r = cor(w$exercise_h_week[ok], w$sleep_quality[ok]))
```
`OUTPUT 13.7-b — executed by Muse (R 4.3.3): n pairs 269; Pearson r 0.233`

*Excel counterpart:* `=MEDIAN()`, `=QUARTILE.INC(range,1)` and `=QUARTILE.INC(range,3)`, `=AVERAGE()`, `=STDEV.S()` and `=CORREL()` on the same columns. `EXCEL OUTPUT — TO BE EXECUTED BY MUSE`

> **Picture it.** Exploration is walking the route before a race: find the potholes and unmarked turns while avoiding them is still cheap. *Where the picture breaks:* a walk is not a race. Do not award medals, significance or conclusions, during it; premature verdicts are how data-snooping starts.

**Explore the shapes yourself.** Three course interactives let you see how choices change a picture. Their numbers are **draws** from simulated data, not lesson figures, and they move with the seed.
- *Bin width* (commute minutes, n = 120; *a draw, seed 3*): at a bin width of 4 minutes two peaks appear, near 34 minutes (MTR) and 58 minutes (bus). Widen the bins and the peaks merge into one hump. The chart's bin width is a choice you must report.
- *Boxplot fences* (*a draw, seed 5*): click to add a point and watch the quartiles, the fences and the flagged points update. The fences are computed from the unrounded quartiles, so they can differ by a decimal from fences computed by hand from rounded ones.
- *Scatter and correlation* (n = 80, target r 0.6; *a draw, seed 42*): switch the form to an inverted U, restrict x, or add an outlier, and compare Pearson's r with Spearman's ρ (9.7).

[WIDGET: bin-width histogram (seed 3); clickable boxplot (seed 5); scatter with r and ρ readouts (seed 42) — Muse fix pass]

**Ask AI to draft it for you.**
*Goal:* exploration code that produces report-ready charts, drafted by AI as a coding companion, while the judgements (variables, groupings, what counts as a surprise) remain yours.
> Draft Python code for my capstone exploration: for [outcome] and [main explanatory variable], print n, missing, median, IQR, mean and SD; draw a histogram (bin width [w]), a boxplot by [group], and a scatterplot of [outcome] against [x] with transparency. Every chart needs an answer-style title placeholder, axis labels with units, and n in the subtitle. Do not fit any model or run any test.

Check three things. Does it contain no tests or models, so nothing here can later be quoted as a confirmatory result? Is n printed for every summary and every group, with missing counts shown? Are bin widths set explicitly, and axes shared where groups are compared, so that differences between pictures are differences in the data?

**Try 1.** You notice a striking pattern in a subgroup you had not planned to study. What do you do?
*Hint:* 8.9.2 and 11.7.
*Answer:* Write it down now as an exploratory observation, with the subgroup's n. Do not test it on this data or add it to the main analysis as if it had been planned. If it matters, state it as a question for new data, or as a labelled exploratory analysis in the report.

**Check yourself.** During exploration you should: (a) test every pattern; (b) describe and check numbers, noting surprises as exploratory; (c) fit the final model first; (d) delete outliers before looking at them.
*Answer:* (b).

**In one minute.** Describe each variable, then the key relationship, before modelling, and write every number down. Turn surprises into planned sensitivity checks, declared now. Never confirm on the same look. The week ends with a clean file, a checked analyst and a first look whose surprises are already written down. Week 14 fits and reports the pre-specified model.

**Where this goes next.** 14.1.1 (inference or modelling from at least two blocks), 14.2.2 (sensitivity checks), and back to 3.2.4 (modality, skew and heavy tails), 8.9.2 (hypothesising after results are known) and 9.7 (correlation and its limits).
*Reading:* OIS Ch. 2 (summarising data). Reference only, not reproduced: LOD Ch. 1 and Ch. 6.
<!-- TOPIC 13.7 END -->


---

# Part B — Word Counts and Study Time

**Word-count method (as in W9–W12):** a Python whitespace split on each topic's text. Code, tables, output lines and widget placeholders are included; HTML comment markers are excluded. Extension = text between the EXT markers.

| Topic | Core | Extension | Total | Source words | Source header (min) | Draft header (min) |
|---|---|---|---|---|---|---|
| 13.1 How Generative AI Fails at Statistics | 2,894 | 0 | 2,894 | 3,992 | 65 | 140 |
| 13.2 Copilot Lab: Agreement Is Not Proof | 1,908 | 0 | 1,908 | 2,943 | 31 | 95 |
| 13.3 Reproducibility, Provenance and Disclosure | 1,931 | 0 | 1,931 | 2,641 | 47 | 95 |
| 13.4 Communicating Uncertainty | 1,952 | 352 | 2,304 | 2,864 | 48 | 100 |
| 13.5 Capstone: Data Audit | 1,704 | 0 | 1,704 | 1,910 | 24 | 85 |
| 13.6 Hallucination Quiz and Confidence Survey (Formative) | 1,744 | 0 | 1,744 | 2,546 | 24 | 100 |
| 13.7 Capstone: Exploration | 1,474 | 0 | 1,474 | 1,734 | 23 | 75 |
| **Week 13** | **13,607** | **352** | **13,959** | **18,630** | **262** | **690** |

## Study-time basis (chapter note)

The confirmed W7–W12 core-path basis is applied per subtopic:
- core-path words are read at **25 words per minute**;
- excluded from the count are **only** practice answers and hints, and Extension boxes;
- code, output lines, equations, tables and counterpart lines **stay** in the count;
- **+2 minutes** per core practice item (Try, Check yourself, Sort and coding tasks);
- **+3 minutes** per core R block;
- **+10 minutes** per topic for AI and workbench work;
- each subtopic is rounded to the nearest 5 minutes.

Conventions, as in W11/W12:
- Topic-intro prose (including the 13.2 ledger, the 13.5 file note and rubric, and the 13.6 audit companion with block 13.6-a) is assigned to the first subtopic.
- Non-numbered sections after the last subtopic (13.6's 10-item check) are counted in the last subtopic.
- Header lines are included in the counts.

The fixed 10-item check in 13.6 gets **+15 minutes**, as in 9.5/9.6/11.8/12.8. The session plans (13.2: 60; 13.5 and 13.7: 120) describe lab sessions, including practice and data time, and sit alongside the headers, as in W12.

| Subtopic | Basis words | Core items | Core R blocks | Minutes |
|---|---|---|---|---|
| 13.1.1 | 1,222 | 3 | 0 | 55 |
| 13.1.2 | 791 | 3 | 1 | 40 |
| 13.1.3 | 722 | 3 | 0 | 35 |
| 13.2.1 | 1,157 | 1 | 1 | 50 |
| 13.2.2 | 684 | 3 | 1 | 35 |
| 13.3.1 | 1,056 | 3 | 1 | 50 |
| 13.3.2 | 791 | 2 | 0 | 35 |
| 13.4.1 | 969 | 3 | 0 | 45 |
| 13.4.2 | 858 | 3 | 1 | 45 |
| 13.5.1 | 1,654 | 2 | 2 | 75 |
| 13.6.1 | 777 | 1 | 1 | 35 |
| 13.6.2 | 898 | 3 | 0 | 40 |
| 13.7.1 | 1,415 | 2 | 2 | 65 |

**Result: 140 / 95 / 95 / 100 / 85 / 100 / 75 = 690 minutes**, against the source's 262. The rise has the same causes as in W9–W12:
- the source headers were designed allocations;
- 10 core R blocks are now written where the source had two (the 13.2 ledger and the 13.5 audit call).

**Length flag (core above ~2,500 words; recorded, not trimmed):**
- **13.1: 2,894.** Three subtopics, each with a worked example and a sorting task; the H-code table and the twelve-row coding task carry the week's vocabulary. Nothing was moved to an Extension, because each subtopic's core is used later in the week.

The only Extension is the 13.4.1 Python Route box (352 words), which is new material, not relocated core text.

---

# Part C — Verification Record

| Item | Status | Basis |
|---|---|---|
| Satisfaction ledger (300 / 289 / 228 / 72 / 61; 3.97 / 4.10; 29.4%) | **R-verified** (13.2-a, 13.2-b; full record `W13_R_OUTPUTS.txt`) | 13.2-a, 13.2-b |
| Wellbeing figures (254; 0.138, 0.068–0.208; R² 0.089; 5.6 (4.3–6.8); 4.0; 21.0) | **R-verified** (13.5-a, 13.5-b, 13.7-a; full record `W13_R_OUTPUTS.txt`) | 13.5-a, 13.5-b, 13.7-a |
| Out-of-range sleep values (F-7) | Python found 3; R-confirmed 3 in text (13.5-a) | 13.5-a |
| Week 11 slopes 0.316 (n = 108) and 0.116 (0.019–0.213) | **W11 finalised, R-verified** | W11 11.6-a; 13.3-a re-prints 0.116 |
| Week 9 district figures (9.3 crude, 1.1 adjusted; p = 0.004 / 0.21 / 0.47) | **W9 finalised** | 13.1.1 worked example |
| District X/Y rates and normal intervals | Hand-checked and **R-verified** (13.4-a); method stated | 13.4-a |
| 13.4 interval sentence; back-calculation box | Hand-checked; box numbers verified exactly by Muse's Python/scipy (audit E-6). New FlippedStat material replacing the source's 13.4.1 Think Stats panel | 13.4-ext |
| 13.6 header task (98/100, recall 0) | Hand-checked | 13.6-a |
| Coin-flip widget (seed 1: 0.50 / 0.503) | Source widget draw, labelled; R block shows seed reproducibility, not these numbers | 13.1-a |
| Illustrative figures (92% / 38%; the 78% calibration learner) | Labelled illustrative and invented, as in the source | — |
| Wilson et al. (2017) | **Verified online** (PLOS Comput Biol 13(6): e1005510) | — |
| CUHK AI guidance and academic-honesty guide | **Verified online** — CUHK-hosted PDFs (May 2025 AI guide; Aug 2025 honesty guide); links added to the 13.3.2 Reading line (C4) | — |
| Placeholder count | **31 ⟦R…⟧ marks in Part A** across 11 lines (37 marks whole-file across 17 lines) — **all filled in v2; 0 remain** | — |

# Part D — Execution Record (all executed by Muse, R 4.3.3, 16 Dec 2026)

**10 R blocks, all core:** 13.1-a; 13.2-a, 13.2-b; 13.3-a; 13.4-a; 13.5-a, 13.5-b; 13.6-a; 13.7-a, 13.7-b.

| Needs | Blocks |
|---|---|
| `satisfaction300.csv` (course file) | 13.2-a, 13.2-b |
| `video_minutes.csv` (W11 course file) | 13.3-a |
| `wellbeing300.csv` (course file) | 13.5-a, 13.5-b, 13.7-a, 13.7-b |
| Self-contained | 13.1-a, 13.4-a, 13.6-a |

All blocks are independent. 13.3-a and 13.5-a print an MD5 fingerprint and session details that differ by machine; only the slope (0.116, n = 108) is a lesson number.

**13.5-a, 13.5-b, 13.7-a, 13.7-b code corrected in v2** (audit C5, R-pass finding): `read.csv("wellbeing300.csv")` → `read.csv("wellbeing300.csv", na.strings = c("NA", ""))` — blank faculty cells are empty strings, which read.csv otherwise counts as a level, giving 269 complete rows and 0.124 instead of 254 / 0.138; re-run exit 0 (full verbatim record in `W13_R_OUTPUTS.txt`).

---

# Part E — Open Items and Change Notes

| # | Item | Owner |
|---|---|---|
| E-1 | **DONE in v2:** all 31 ⟦R⟧ placeholders filled from Muse's R output (audit §8); 0 remain. Two were descriptive and follow the printed table: 13.7.1 step 4 (no year × faculty cell is under 5) and 13.5.1 check 4 (sentinel count 0). | Muse |
| E-2 | **DONE in v2 — F-7 decided:** file wrong, not the codebook. 3 values above 10 (10.015, 10.5, 10.975), all in the 254 complete rows, R-confirmed (13.5-a). Range finding kept with declared sensitivity check; model stays on the file as supplied (n = 254, 0.138). Sensitivity values for 14.1 (Python cross-check; R to confirm when 14.1 is drafted): without the 3 values 0.113 (CI 0.041–0.185); without 21.0 h 0.124; capped at 14.062 → 0.136. | Muse |
| E-3 | **DONE in v2 — F-8 accepted:** all ten 13.6 keys verified against the course (audit E-3); Q7 against the seven-stage loop, Q8 verbatim 1.9.1 Clause 1. | Muse |
| E-4 | **DONE in v2 — F-9 accepted:** 13.6 fixed sourced check (Draw 1, seed 200) verbatim; pool claim not used. The draw-pool decision for Weeks 10–13 remains Muse's / Kan's. | Kan / Muse |
| E-5 | **DONE in v2 — F-10/F-11 accepted:** authored keys reviewed (audit E-5); all stand. | Muse |
| E-6 | **DONE in v2 — Flag 1 accepted:** the 13.2 interactive variant (seed 1313; 241 rows; mean 4.23) is removed; the widget is rebuilt on the ledger file. | Muse fix pass |
| E-7 | **DONE in v2 — Flag 5 accepted:** the 13.4.2 interactive district table is removed. | Muse fix pass |
| E-8 | **DONE in v2 — Python Route accepted:** one optional box (13.4.1), new back-calculation check (t* 1.980, SE 1.919, implied SD 10.51, p 0.0104 — verified exactly by Muse's Python/scipy). It replaces the source's 13.4.1 Think Stats panel; recorded in change notes. | Muse |
| E-9 | **Tiers:** all subtopics stay at source tier (13.4.2, 13.5.1 and 13.7.1 Intermediate; the rest Fundamental). No Extension subtopics. | Record |
| E-10 | **No excluded tool** in the Week 13 source or the draft (Flag 6); decision C has nothing to replace. | Record |
| E-11 | **No Week 13 quiz bank,** and no items invented. | Record |
| E-12 | **Length:** 13.1 core exceeds ~2,500 words (Part B). Recorded, not trimmed. | Record |
| E-13 | **Companion files** `satisfaction300_extracted.csv` and `wellbeing300_extracted.csv`, extracted from the build's embedded downloads, are supplied for comparison only. If the course files differ, the course files govern. | Muse |
| E-14 | **v2 fix pass (Muse, 16 Dec 2026):** audit C1–C4 applied; R-pass finding C5 (na.strings fix) applied; all 31 placeholders filled; OUTPUT lines carry executed summaries (R 4.3.3); full verbatim record in `W13_R_OUTPUTS.txt`. No Copilot round. | Muse |

**Finalised v2: all seven topics, 13.1 to 13.7, in study order. 0 placeholders remain.**
