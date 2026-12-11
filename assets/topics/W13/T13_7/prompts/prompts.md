# Topic 13.7 prompts (source copies; students copy from the slides)

## weak_prompt

Analyse the attached student data and prove that tutoring
boosts final scores. Remove any outliers, summarise the
results, and tell me the average score.

## improved_prompt

You are my statistics workbench in Copilot Chat (CUHK
account). I attach one synthetic teaching file only:
capstone_exploration_synthetic.csv, 240 rows, 4 columns.
prior = prior attainment (points, complete).
hours = study hours per week (blank = missing).
tutor = 1 if tutoring was taken up, 0 otherwise.
score = final score (points, blank = missing).
Explore only. Do not fit a model, do not delete rows,
and do not use causal verbs such as "boosts".
Step 1: print the rows and columns you read, the missing
count in each column, and the complete-case count.
Step 2: report hours missingness separately for prior
below 55 and prior at least 55, with both denominators.
Step 3: for prior, hours and score, report n, mean,
median, sample SD, Q1 and Q3 on the observed rows.
Step 4: give the mean score on complete cases and on all
observed scores, each with its n.
Step 5: histogram counts for score in 10-point bins from
20 to 100, left-closed, and state the bin width and n.
Step 6: IQR fences for score; flag values outside them,
count them, and keep them in every summary.
Step 7: on complete cases only, Pearson and Spearman
correlations of hours with score, labelled exploratory,
plus mean score by tutor group with n and SD.
Write runnable code in base R and in Python (pandas,
numpy, scipy) that prints every number above, and show
the code before the results. There is no randomness in
this task, so no seed is needed. Separate computed
results, interpretation and assumptions. Then append
the five-clause contract below, word for word.

## five_clause_contract

1. Use only the attached file. Before any analysis,
report the rows and columns you read and the missing
values in each column.
2. Show the code or formula for every number. If you
did not execute code, say so.
3. Separate computed results, interpretation and
assumptions.
4. Do not use causal language unless the design
assigned the treatment. Do not introduce thresholds,
sources or figures that are not in the file or this
prompt.
5. End with three checks a human should perform before
trusting this output.

## followup_prompts

Follow-up 1 (defaults): "Recompute Q1 of score with the
inverted-CDF quantile definition instead of the default
linear (type 7) definition, and print both values to
three decimals. Which rows, if any, changed?"
Follow-up 2 (defaults): "Print the SD of score with
ddof = 1 and with ddof = 0, and state which one your
first summary used and why the two differ."
Follow-up 3 (assumptions): "Redo the score histogram
with right-closed bins instead of left-closed bins.
Report every count that changes, and check whether any
score sits exactly on a bin edge."

## transfer_prompt

You are my statistics workbench in Copilot Chat (CUHK
account). I attach one synthetic teaching file only:
transfer_workshop_synthetic.csv (scoped: T13_7/transfer_workshop_synthetic.csv), 180 rows, 4 columns.
baseline = baseline quiz (points, complete).
practice = practice hours per week (blank = missing).
attended = 1 if the workshop was attended, else 0.
quiz = final quiz (points, blank = missing).
Explore only: no model, no row deletion, no causal
verbs. First print rows, columns, missing counts and
the complete-case count. Then report practice
missingness for baseline below 52 and at least 52,
with denominators; n, mean, median, sample SD, Q1 and
Q3 for baseline, practice and quiz on observed rows;
mean quiz on complete cases and on all observed quiz
scores, each with its n; IQR fences for quiz with the
flagged count, keeping flagged rows; and, on complete
cases, correlations of practice and baseline with quiz,
labelled exploratory, plus mean quiz by attended group
with n and SD. Write runnable code in base R and in
Python (pandas, numpy) printing every number, code
before results. There is no randomness, so no seed is
needed. Separate results, interpretation and
assumptions, then append the five-clause contract from
Topic 1.9 word for word.

## prompt_card

PROMPT CARD: EXPLORE BEFORE YOU MODEL
Attach synthetic or approved open data only, in
Copilot Chat with your CUHK account. State the file
name, rows, columns, types, units and blank meaning.
Order: rows and missingness first; missingness by
subgroup with denominators; summaries with n;
histogram with bin width and n; fences flag, never
delete; correlations on stated rows, exploratory.
Forbid silent deletion, modelling and causal verbs.
Demand runnable R and Python code before results,
results separated from interpretation/assumptions.
Append the five-clause contract (Topic 1.4; revisited in Topic 1.9) verbatim.
Audit with C.R.O.S.S. before believing any sentence.

