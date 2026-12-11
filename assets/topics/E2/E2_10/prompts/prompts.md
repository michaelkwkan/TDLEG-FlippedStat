# Topic E2.10 prompts (source only; students copy from the slides)

## weak_prompt_inbox

My spam filter has AUC 0.864. Is it good? Tell me the best
threshold and whether I can quote its probabilities to users.

## improved_prompt_inbox

You are a statistics tutor helping me check a scored spam
filter. Use Copilot with my CUHK account and only the
attached synthetic file inbox_synthetic.csv. Do not use
any real data.
The file has 1000 rows, one per synthetic message, and two
columns: phat (the predicted spam probability, a number
between 0 and 1, taking only the six values 0.92, 0.78,
0.58, 0.38, 0.18 and 0.04) and spam (1 = truly spam,
0 = truly good; spam is the positive class). There are no
missing-value codes; report any missing values you find
instead of dropping rows silently.
First print the rows and columns you read, the missing
values in each column, the number of spam messages, the
prevalence, and the count of rows at each of the six
scores.
Then, at thresholds 0.9, 0.7, 0.5, 0.3 and 0.1, using
"quarantine when phat is at least the threshold", report
TP, FP, FN, TN, sensitivity, specificity, precision and
accuracy, each rate with its denominator in words. Also
report the majority-class baseline that delivers
everything, and its accuracy.
Compute the ROC AUC as a pairwise ranking probability,
stating that tied scores count one half and that a higher
score must mean more likely spam. Do not call the AUC an
accuracy.
For calibration, use the six score values as the bins:
report each bin size, mean phat and observed spam rate,
plus the Brier score and the Brier score of always
predicting the prevalence.
Report total cost at each threshold under two regimes:
a false alarm costs 2 and a miss costs 1; then a false
alarm costs 1 and a miss costs 20. Do not recommend a
threshold without naming the cost regime.
Write runnable code in R (base R only) and in Python
(pandas and numpy), and show the actual output of each.
State what changes if "at least" becomes "strictly above"
at a threshold equal to a score value. There is no
randomness in this task, so no seed is needed.
Keep computed results, interpretation and assumptions in
separate sections. Do not use causal language, and do not
recommend deploying this filter from synthetic rows alone.
Append the five-clause contract from Topic 1.9 after this
prompt and follow it.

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

## followup_prompts_inbox

Follow-up 1: Repeat the threshold 0.5 calculation with
good mail as the positive class. Which rate from the
first run does the new precision equal, and why?
Follow-up 2: Recompute the AUC using 1 minus phat as the
score. What value do you get, and what does that tell
you about checking the direction of a score before
trusting an AUC?
Follow-up 3: A miss now costs 5 false alarms. Recompute
the total cost at each listed threshold, state which
listed threshold is cheapest, and explain why the
formula value 1/6 still cannot be applied to the raw
scores without a calibration check.

## transfer_prompt

You are a statistics tutor helping me check a scored
at-risk student flagging model. Use Copilot with my CUHK
account and only the attached synthetic file
transfer_atrisk_synthetic.csv. Do not use any real data.
The file has 600 rows, one per synthetic student, and two
columns: phat (the predicted probability of being at
risk, a number between 0 and 1, taking only the five
values 0.85, 0.65, 0.45, 0.25 and 0.10) and atrisk
(1 = truly at risk, 0 = not at risk; at risk is the
positive class). There are no missing-value codes;
report any missing values you find instead of dropping
rows silently.
First print the rows and columns you read, the missing
values in each column, the number of at-risk students,
the prevalence, and the count of rows at each score.
Then, at thresholds 0.7, 0.5, 0.3 and 0.15, using "flag
when phat is at least the threshold", report TP, FP, FN,
TN, sensitivity, specificity, precision and accuracy,
each rate with its denominator in words, plus the
majority-class baseline that flags nobody.
Compute the ROC AUC as a pairwise ranking probability
with ties counting one half, and check calibration using
the five score values as bins: bin size, mean phat and
observed at-risk rate, plus the Brier score against the
prevalence baseline.
Assume a missed at-risk student costs 5 false alarms,
and report the total cost at each listed threshold and
which listed threshold is cheapest.
Write runnable code in R (base R only) and in Python
(pandas and numpy), and show the actual output of each.
State one default or coding difference between the two
languages. There is no randomness in this task, so no
seed is needed.
Keep computed results, interpretation and assumptions in
separate sections. Do not use causal language. Finish
with a one-sentence C.R.O.S.S. audit of your own output.
Append the five-clause contract from Topic 1.9 after this
prompt and follow it.

## prompt_card

PROMPT CARD: CLASSIFICATION (THRESHOLD, ROC, CALIBRATION)
Fill in every bracket before pasting into Copilot (CUHK
account), with a synthetic or approved open file attached.
1. Role and file: "You are a statistics tutor. Use only
the attached file [name], [n] rows, one row per [unit].
Columns: [score, meaning, range] and [outcome, coding].
The positive class is [event], coded [value], and a
higher score means [more likely event]."
2. Counts first: "Print rows read, missing per column,
the number of actual positives, the prevalence, and the
count at each distinct score before quoting any rate."
3. Thresholds: "At thresholds [list], using at-least
[or strictly-above, state which], report TP, FP, FN, TN,
sensitivity, specificity, precision and accuracy, each
with its denominator in words, plus the majority-class
baseline on the same rows."
4. Ranking: "Compute the ROC AUC as a pairwise ranking
probability with ties counting one half. Never call the
AUC an accuracy or a precision."
5. Calibration: "Group by [score values or stated bins];
report bin size, mean score and observed rate, plus the
Brier score against the prevalence baseline."
6. Costs: "Assume [false-alarm cost] and [miss cost];
report total cost at each threshold. Do not recommend a
threshold without naming the cost regime and the
calibration status of the scores."
7. Code and scope: "Give runnable R (base R) and Python
(pandas, numpy) code with actual output. State the
at-least versus strictly-above rule and the positive
class coding. No randomness, so no seed is needed [or:
set seed ...]. Separate results, interpretation and
assumptions. No causal language. End with a one-sentence
C.R.O.S.S. audit."
Then append the five-clause contract from Topic 1.9.
