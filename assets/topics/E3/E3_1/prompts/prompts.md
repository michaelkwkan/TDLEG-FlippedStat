# Topic E3.1 prompts (source only; students copy from the slides)

## weak_prompt

Is k=1 or k=25 better? Analyse the journey file and tell me the
accuracy.

## improved_prompt

I am a student checking my submitted E3.1 pre-check in the debrief.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is journey_late_synthetic.csv with 200
rows, one row per journey. Columns: trip_id (text ID), split (text:
train or test, given in the file), distance_km (numeric, in
kilometres), wait_min (numeric waiting time, in minutes), and late
(0 or 1; 1 means the journey was late). The value -999 in wait_min
means missing; it is not a real wait. Question: does a
k-nearest-neighbour classifier with k=25 predict late journeys on
held-out data better than k=1, and better than always predicting
the majority class? Please write R code (base R only) and Python
code (pandas and numpy) that first prints the number of rows, the
missing count, and the analysed train and test counts, then prints
the test prevalence of late and the majority-class baseline test
accuracy. Standardise distance_km and wait_min using the training
rows only, then apply that centre and scale to the test rows; do
not use test rows to set the centre or scale. For k=1 and k=25,
report training accuracy and test accuracy, where accuracy is the
proportion of rows classified correctly. State every default you
rely on, especially the standard-deviation denominator, how
distance ties are broken, and the majority-vote rule. The split is
given and there is no randomness, so no seed is needed. Check the
assumptions you can check from the file and say which you cannot.
Report computed results, interpretation and assumptions in
separate sections. These are observational journeys and nothing
was assigned, so do not use causal language and do not claim the
result holds for journeys outside this file.

## five_clause_contract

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

## followup_prompts

1. Debugging: Here is the error message [paste it]. Explain the
cause and fix only that line, then rerun and show the row,
missing, train and test counts again before any accuracy.
2. Explain each line of this code, naming every default argument,
especially the standard-deviation denominator and the tie rule.
Then rerun a clearly labelled leaky version that standardises
using all analysed rows, and report whether the test accuracies
change; explain why the leaky estimate is not honest even if the
numbers happen not to move.
3. For k=25 on the test rows, print the confusion counts (true
positives, false negatives, false positives, true negatives for
late=1), sensitivity and specificity with their definitions, and
rewrite your interpretation so it compares test accuracy with the
majority baseline, names the missing count, and makes no causal
claim.

## transfer_prompt

I am a student checking my new synthetic study in the debrief.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is shuttle_late_synthetic.csv with 180
rows, one row per campus shuttle trip. Columns: trip_id
(text ID), split (text:
train or test, given in the file), distance_km (numeric, in
kilometres), wait_min (numeric waiting time, in minutes), and late
(0 or 1; 1 means the shuttle trip was late). The value -999 in wait_min
means missing; it is not a real wait. Question: does a
k-nearest-neighbour classifier with k=25 predict late shuttle trips on
held-out data better than k=1, and better than always predicting
the majority class? Please write R code (base R only) and Python
code (pandas and numpy) that first prints the number of rows, the
missing count, and the analysed train and test counts, then prints
the test prevalence of late and the majority-class baseline test
accuracy. Standardise distance_km and wait_min using the training
rows only, then apply that centre and scale to the test rows; do
not use test rows to set the centre or scale. For k=1 and k=25,
report training accuracy and test accuracy, where accuracy is the
proportion of rows classified correctly. State every default you
rely on, especially the standard-deviation denominator, how
distance ties are broken, and the majority-vote rule. The split is
given and there is no randomness, so no seed is needed. Check the
assumptions you can check from the file and say which you cannot.
Report computed results, interpretation and assumptions in
separate sections. These are observational shuttle trips and nothing
was assigned, so do not use causal language and do not claim the
result holds for shuttle trips outside this file.

## prompt_card

PROMPT CARD: honest held-out evaluation (fill in every bracket)
Role and file: I am [role]. Use only [file], synthetic or approved
open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [observation]; columns
[names, types, units]; missing-value code [code] means [meaning],
never data; split column [name] gives [train/test counts].
Question and method: [prediction question], answered by [named
method and tuning values] fitted on training rows only, with all
preprocessing (centre, scale, imputation) fitted on training rows
only and then applied to test rows.
Baseline: report the outcome prevalence and the majority-class or
training-mean baseline on the test rows beside every accuracy or
error measure.
Code: R ([packages]) and Python ([packages]); print rows, missing
and analysed train/test counts first; state every default
(standard-deviation denominator, tie rules, vote or threshold).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [what the file allows]; state what cannot be
checked. Separate results, interpretation and assumptions.
Scope: no causal language unless the design assigned the
treatment; no claim beyond rows like those in the file.
Then append the five-clause contract, word for word.
