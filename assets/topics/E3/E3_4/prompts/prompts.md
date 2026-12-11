# Topic E3.4 prompts (source only; students copy from the slides)

## Weak prompt (shown so students can recognise and avoid it)

Cross-validate a model on the attached student data and tell me
the RMSE. Tune it so the score is as good as possible.

## Improved prompt

I am a student learning cross-validation. Use Copilot with my CUHK
account and only the attached synthetic file
"schools_synthetic.csv" (scoped: E3_4/schools_synthetic.csv). It has 200 rows, one per student in 20
schools, and 11 columns: "school" (group id, text), "outer_fold"
(recorded fold 1 to 5, integer, constant within a school),
"study_hours" (numeric, hours per week), "prior_score" (numeric,
marks, some values missing and shown as empty), "q1" to "q6"
(numeric questionnaire subscales), and "score" (numeric, marks,
the outcome). Deployment is to students in NEW schools, so no
school may appear on both sides of any split.
My question: what RMSE should we expect in new schools from a
ridge regression of "score" on the other eight predictors, when
the ridge penalty alpha is tuned honestly?
Please write R code (base R only) and Python code (pandas and
numpy only) that do exactly this:
1. Print the number of rows, the number of schools, and the
missing count in every column before any modelling.
2. Use the recorded "outer_fold" column for 5 outer folds. Do
not shuffle rows and do not invent a new fold assignment.
3. Inside each outer training set, tune alpha over 0.1, 1, 10,
100, 1000 using 4 inner folds grouped by "school": sort the
training schools and deal them to inner folds 1, 2, 3, 4, 1, ...
4. In every fit, median-impute and standardise using training
rows only (standard deviation with denominator n - 1), then fit
ridge on centred "score" with penalty alpha times the identity.
Never fit imputation or scaling on all rows.
5. For each outer fold print the number of test schools, the
chosen alpha, the inner-best RMSE and the outer RMSE. Then
print the outer mean RMSE, the fold range, the inner-best mean
labelled "do not report this", and the total number of fits.
Keep results, interpretation and assumptions separate. Make no
causal claim: these are observational records. State every
default you rely on. Then follow the five-clause contract that
I paste immediately after this prompt, word for word.

## Five-clause contract (Topic 1.4; revisited in Topic 1.9, verbatim)

1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.

## Follow-up prompts

Follow-up 1 (deployment unit): Repeat the check with a
school-mean predictor: predict each student by the training
mean of their own school under row-wise folds, and by the
overall training mean under the grouped outer folds. Print
both pooled RMSE values and explain in two sentences why they
answer different deployment questions.
Follow-up 2 (preprocessing leak): With grouped folds and
alpha fixed at 10, print the pooled RMSE when median imputation
and scaling are fitted inside each fold, and again when they
are fitted once on all 200 rows. Explain why the second number
is not an honest deployment estimate even if it is barely
different, or even slightly worse, in this sample.
Follow-up 3 (time-aware design): Suppose a "cohort_year" column
is added and deployment is to next year's cohort in the same
schools. Explain which folds you would use instead, what an
embargo would mean here, and why grouped folds by school
would then answer the wrong question. Do not invent results.

## Prompt card

Prompt card: honest cross-validation
1. Name the deployment unit first: new rows, new groups, or
future rows. The folds must imitate that unit.
2. Give the file, rows, variables, types, units, missing codes
and the grouping or time column. Attach synthetic or approved
open data only (Copilot, CUHK account).
3. Record the fold assignment in the data, or state the seed
and the exact shuffling rule; R and Python shuffles differ.
4. Put every fitted step (imputation, scaling, encoding,
feature selection) inside the fold loop, fitted on training
rows only and applied frozen to test rows.
5. Tune inside inner folds; report the outer score, per fold
and mean, with the fold range. Never report the inner-best
score as expected performance.
6. Ask for R and Python code with packages named, counts and
missing values printed first, defaults stated, and results,
interpretation and assumptions kept separate.
7. Append the five-clause contract (Topic 1.4; revisited in Topic 1.9) word for word,
then audit the output with C.R.O.S.S. before believing it.

## Method-transfer prompt

I am a student learning cross-validation. Use Copilot with my
CUHK account and only the attached synthetic file
"clinics_transfer_synthetic.csv". It has 192 rows, one per
patient in 16 clinics, and 9 columns: "clinic" (group id,
text), "outer_fold" (recorded fold 1 to 4, integer, constant
within a clinic), "age" (numeric, years), "bmi" (numeric,
kg/m2, some values missing and shown as empty), "q1" to "q4"
(numeric questionnaire subscales), and "risk_score" (numeric,
the outcome). Deployment is to patients in NEW clinics, so no
clinic may appear on both sides of any split.
My question: what RMSE should we expect in new clinics from a
ridge regression of "risk_score" on the other six predictors,
when the ridge penalty alpha is tuned honestly?
Please write R code (base R only) and Python code (pandas and
numpy only) that: print rows, clinics and missing counts
first; use the recorded "outer_fold" column for 4 outer folds
with no shuffling; tune alpha over 0.1, 1, 10, 100, 1000 with
3 inner folds grouped by "clinic" (sort the training clinics
and deal them to inner folds 1, 2, 3, 1, ...); median-impute
and standardise inside every fit using training rows only
(standard deviation with denominator n - 1); print per outer
fold the test clinics, chosen alpha and outer RMSE, then the
outer mean, fold range, inner-best mean labelled "do not
report this", and the total number of fits. Keep results,
interpretation and assumptions separate, make no causal
claim, and state every default. Then follow the five-clause
contract that I paste immediately after this prompt.
