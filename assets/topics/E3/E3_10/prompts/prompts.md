# Topic E3.10 prompts (source only; students copy from the slides)

## weak_prompt

Find the best threshold for this early-alert model and tell me
whether the probabilities are accurate.

## improved_prompt

I am a student analysing a synthetic early-alert validation file.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is early_alert_validation_synthetic.csv (scoped: E3_10/early_alert_validation_synthetic.csv)
with 400 rows, one row per held-out student. Columns: student_id
(text ID), score (numeric ensemble score between 0 and 1, no
unit), need_support (0 or 1; 1 means the student later needed
support), and half (text: fit for rows 1 to 200, eval for rows
201 to 400). There are no missing-value codes; report any missing
values you find instead of dropping rows silently.
Decision structure, fixed before analysis: a false positive
costs 1 unit, a false negative costs 5 units, correct decisions
cost 0, and the support team can flag at most 120 students.
Question: at which threshold should students be flagged under
these costs and this capacity, and are the raw scores calibrated
enough to read as probabilities?
Please write R code (base R only) and Python code (pandas, numpy
and statsmodels) that first prints the number of rows, the
missing count and the number with need_support equal to 1.
Then, flagging a student when score is greater than or equal to
the threshold, report flagged, true positives, false positives,
false negatives, true negatives and total cost at thresholds
0.2, 0.3, 0.4 and 0.5, plus the capacity threshold given by the
120th largest score. Report counts, not only rates, and do not
choose a threshold by accuracy.
Then check calibration in the fixed bins [0, 0.2), [0.2, 0.3),
[0.3, 0.45), [0.45, 0.6) and [0.6, 1.01), printing the count,
mean score and observed rate in each bin. Fit Platt scaling
(logistic regression of need_support on the logit of score) and
isotonic regression on the fit rows only, and report the Brier
score of the raw, Platt and isotonic scores on the eval rows
only. State every default you rely on: greater-than-or-equal
versus greater-than at the threshold, which bin edge is closed,
how tied scores are handled, how scores of exactly 0 or 1 are
clipped before the logit, and how isotonic predictions outside
the fit range are extrapolated. The analysis has no randomness,
so no seed is needed. Check the assumptions you can check from
the file and say which you cannot, including that the cost ratio
and capacity are decisions, not quantities estimated from data.
Report computed results, interpretation and assumptions in
separate sections. Nothing was assigned or randomised, so do not
use causal language and do not claim the threshold or the
calibration holds for real students or future cohorts.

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

1. Threshold convention: rerun the sweep flagging only when score
is strictly greater than the threshold, and at the capacity
threshold report how many are flagged under each convention.
Explain why the four tabled thresholds do not move but the
capacity count does, naming how many scores equal each threshold.
2. Binning default: redo the reliability table with five
equal-count (quantile) bins instead of the fixed bins, printing
the bin edges, counts, mean scores and observed rates. Explain
what the equal counts hide about where scores are sparse, and
state which bin-edge convention your code uses.
3. Repair comparison: explain, line by line, how your isotonic
code predicts for an eval score below the smallest fit score and
above the largest, and how tied fit scores are pooled. Then
compare its eval Brier score with Platt scaling and say why the
isotonic AUC can differ slightly from the raw AUC while the
Platt AUC cannot.

## transfer_prompt

I am a student analysing a synthetic rainstorm warning file.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is flood_warning_synthetic.csv with 300
rows, one row per district-day. Columns: district_day (text ID),
score (numeric warning score between 0 and 1, no unit), flooded
(0 or 1; 1 means street flooding occurred), and half (text: fit
for rows 1 to 150, eval for rows 151 to 300). There are no
missing-value codes; report any missing values you find instead
of dropping rows silently.
Decision structure, fixed before analysis: a false alarm costs
1 unit, a missed flood costs 4 units, correct decisions cost 0,
and at most 60 warnings can be issued. Question: at which
threshold should warnings be issued under these costs and this
capacity, and are the raw scores calibrated enough to read as
probabilities?
Please write R code (base R only) and Python code (pandas, numpy
and statsmodels) that first prints the number of rows, the
missing count and the number with flooded equal to 1. Then,
warning when score is greater than or equal to the threshold,
report warned, true positives, false positives, false
negatives, true negatives and total cost at thresholds 0.2,
0.25, 0.3 and 0.5, plus the capacity threshold given by the
60th largest score. Report counts, not only rates, and do not
choose a threshold by accuracy.
Then check calibration in the fixed bins [0, 0.2), [0.2, 0.3),
[0.3, 0.45), [0.45, 0.6) and [0.6, 1.01), printing the count,
mean score and observed rate in each bin. Fit Platt scaling
(logistic regression of flooded on the logit of score) on the
fit rows only, and report the Brier score of the raw and Platt
scores on the eval rows only. State every default you rely on:
greater-than-or-equal versus greater-than at the threshold,
which bin edge is closed, how tied scores are handled, and how
scores of exactly 0 or 1 are clipped before the logit. The
analysis has no randomness, so no seed is needed. Check the
assumptions you can check from the file and say which you
cannot, including that the cost ratio and capacity are
decisions, not quantities estimated from data.
Report computed results, interpretation and assumptions in
separate sections. Nothing was assigned or randomised, so do
not use causal language and do not claim the threshold or the
calibration holds for real districts or future storms.

## prompt_card

PROMPT CARD: threshold from costs, calibration checked first
(fill in every bracket)
Role and file: I am [role]. Use only [file], synthetic or
approved open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [observation]; columns
[names, types, units]; missing-value code [code] means
[meaning], never data; [fit/eval split and row ranges].
Decision structure: false positive costs [C_FP], false
negative costs [C_FN], correct decisions cost [0 or stated];
capacity at most [K] flagged; costs set by [decision owner]
before seeing results.
Question and method: threshold sweep at [thresholds] flagging
when score >= threshold, counts and total cost reported, never
chosen by accuracy; calibration bins [fixed edges, closed side
stated]; Platt scaling and/or isotonic regression fitted on
[fit rows] only, Brier score judged on [eval rows] only.
Code: R ([packages]) and Python ([packages]); print rows,
missing and positives first; state every default (threshold
convention, bin edges, tie handling, logit clipping, isotonic
extrapolation outside the fit range).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [what the file allows]; state what cannot be
checked, including that costs and capacity are decisions.
Separate results, interpretation and assumptions.
Scope: no causal language unless the design assigned the
treatment; no claim beyond rows like those in the file.
Then append the five-clause contract, word for word.
