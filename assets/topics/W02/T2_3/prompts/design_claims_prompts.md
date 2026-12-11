# Topic 2.3 Types of study — prompts (v1.4)

Paste into Copilot (CUHK account) after the five-clause prompt contract
(Topic 1.9); synthetic or approved open data only. The prompt text below is
identical to the copy-ready prompt text on the slides.

## Weak prompt (shown for contrast — do not use)

Does the app work? Analyse my data and tell me the effect.

## Improved prompt (in full, as on the slides)

I am a non-statistics major studying study designs with synthetic teaching data. The file design_population_synthetic.csv has 400 rows (one per student) and 7 columns: student_id (integer), preparation (categorical: strong/weak), app_selfchosen, pass_if_app, pass_if_no_app, observed_pass (all 0/1 indicators, unitless) and prior_score (numeric, points 0-100, with -99 meaning missing). My question is what each design can claim: the census pass rate, a random-sample estimate, the observational app comparison overall and within preparation groups, and a randomised experiment assigning half the students to the app. Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the row count and missing count first; (2) uses seed 20261210 for the sample of 50 and the random assignment; (3) checks balance by reporting the strong-preparation share among self-chosen and among assigned app users; (4) reports differences in percentage points, with no confidence interval or test. Present computed results, interpretation and assumptions in separate sections. Use causal language only for the randomised comparison, never for the observational one. Follow the five-clause prompt contract pasted above.

Code shipped: `code/design_claims.R`, `code/design_claims.py` (AI-generated
code, checked by running). Verbatim outputs: `outputs/design_claims_r.txt`
(R 4.3.3), `outputs/design_claims_python.txt` (Python 3.12.3, pandas 2.1.4,
numpy 1.26.4). Data: `data/design_population_synthetic.csv`.

## Follow-up prompts

### Critique the sampling plan

Here is my plan: email the questionnaire to students in one hall and generalise to all CUHK students. Critique the frame, the selection and the likely non-response, and say what claim the design can actually support.

The output changes from a number to a design audit.

### Classify before concluding

Classify each of these four study descriptions as census, sample survey, experiment or observational study, name the deciding design feature, and state which of description, generalisation and cause each can claim: [paste descriptions].

Check its classifications against the two classifying questions before trusting any of them.

### Debug and explain

Here is the error message I got: [paste it]. Explain what it means, show the corrected code, and explain what every default argument in the corrected code does.

This is how the seed-stream and missing-code differences above would surface.

### Check the assumptions

In the randomised comparison, check balance on preparation and prior_score between the assigned groups, and repeat the assignment within preparation blocks. What changes, and why?

A good answer reports the blocked comparison and connects it to the blocking principle.

### Cross-check

Redraw the four comparisons as a bar chart in both R and Python, with the true simulated effect marked, so I can cross-check the figure.

The chart in this section is that figure, redrawn in TikZ from the same output.

## Prompt card (final slide and appendix)

I am a non-statistics major studying study designs with [synthetic / approved open] data. The file [file] has [n] rows; [var1] is [type, unit, missing code] and [var2] is [type]. My question is what each design can claim: [census rate / random-sample estimate / observational comparison overall and within groups / randomised comparison]. Please write R (base R) and Python (pandas, numpy) code that prints n and missing counts first, uses seed [seed] for any sampling or assignment, checks balance on [confounder], and reports differences in percentage points with any interval or test method named. Separate results, interpretation and assumptions; causal language only if the treatment was randomly assigned. Follow the five-clause prompt contract.
