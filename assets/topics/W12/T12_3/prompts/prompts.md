# Topic 12.3 prompts (source file; students copy from the slides)

## Weak fraud prompt (do not use)

```text
Is my fraud model good? It is 93 percent accurate. Tell me
whether the bank should deploy it.
```

## Improved fraud prompt

```text
You are a statistics tutor helping me check a classification
model. Use Copilot with my CUHK account and only the attached
synthetic file fraud_synthetic.csv. Do not use any real data.
The file has 1000 rows, one per synthetic transaction, and
three columns: actual (1 = fraud, 0 = genuine; this is the
positive class), flagged_loose (1 = alert at a loose
threshold, 0 = no alert) and flagged_strict (1 = alert at a
stricter threshold, 0 = no alert). There are no missing-value
codes; report any missing values you find instead of dropping
rows silently.
First print the rows and columns you read, the missing values
in each column, and the number of actual frauds. Then, for
each threshold, report the four counts TP, FN, FP and TN and
the number of alerts, and check that they sum to 1000.
Then report accuracy, precision, recall, specificity,
balanced accuracy and F1, each with its denominator written
out in words, for example "of alerts" or "of actual fraud".
Also report the majority-class baseline that flags nobody:
its accuracy, recall and balanced accuracy, and say why its
precision is undefined. Do not call recall "accuracy".
Assume a missed fraud costs 20 times a false alarm, and
report the total cost of each threshold in false-alarm units.
Write runnable code in R (base R only) and in Python (pandas
and numpy), and show the actual output of each. There is no
randomness in this task, so no seed is needed. State how
missing values would be handled in each language.
Keep computed results, interpretation and assumptions in
separate sections. Do not use causal language, and do not
recommend deployment from these synthetic rows alone.
Append the five-clause contract from Topic 1.4 (revisited in Topic 1.9) after this
prompt and follow it.
```

## Weak delivery prompt (do not use)

```text
My delivery model has RMSE 14. Is that good? Predict how
long my next order will take.
```

## Improved delivery prompt

```text
You are a statistics tutor helping me check a prediction
model. Use Copilot with my CUHK account and only the two
attached synthetic files. Do not use any real data.
File 1 is delivery_train_synthetic.csv: 40 rows, one per
synthetic Sha Tin food-delivery order, one column called
minutes (delivery time in minutes, a number). File 2 is
delivery_test_synthetic.csv: 50 held-out rows with columns
actual_minutes and predicted_minutes, both in minutes.
There are no missing-value codes; report any missing values
you find instead of dropping rows silently.
First print the rows you read from each file and the missing
values in each column. Then compute the training mean and
the training median in minutes.
On the same 50 test rows, report for three predictors --
always the training mean, always the training median, and
the model predictions -- the SSE, the RMSE and the MAE, all
in minutes where the unit applies. Define RMSE with
denominator n, the number of test rows, and say so.
Report the skill score 1 minus SSE(model) divided by
SSE(mean baseline), and state in one sentence what it does
and does not mean. Do not call it a percentage of variance
explained.
Write runnable code in R (base R only) and in Python (pandas
and numpy), and show the actual output of each. State the
standard-deviation denominator each language uses by
default. There is no randomness in this task, so no seed is
needed.
Keep computed results, interpretation and assumptions in
separate sections. Do not use causal language, and do not
predict my next order from these synthetic rows.
Append the five-clause contract from Topic 1.4 (revisited in Topic 1.9) after this
prompt and follow it.
```

## Five-clause contract (Topic 1.4; revisited in Topic 1.9, verbatim)

```text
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
```

## Fraud follow-up prompts

```text
Follow-up 1: Repeat the loose-threshold calculation with
genuine transactions as the positive class. Which rate from
the first run does the new precision equal, and why?
Follow-up 2: The cost ratio was assumed, not measured.
Recompute both threshold costs if a missed fraud costs 5
times a false alarm, and state which threshold wins now.
Follow-up 3: Add 9000 genuine transactions that are all
correctly passed. Which of accuracy, precision, recall and
F1 change, and which stay exactly the same? Show the counts.
```

## Delivery follow-up prompts

```text
Follow-up 1: List the three largest model residuals in
minutes, with their signs. How much of the model SSE do
those three rows contribute?
Follow-up 2: Replace the mean baseline with the median
baseline everywhere. Which of RMSE and MAE change, and what
does that say about which baseline each metric rewards?
Follow-up 3: Recompute the RMSE with denominator n minus 1
instead of n. How much does the headline number move, and
which denominator should a test-set RMSE use? Explain.
```

## Method-transfer prompt (Exercise 5)

```text
You are a statistics tutor helping me check a classification
model. Use Copilot with my CUHK account and only the attached
synthetic file transfer_noshow_synthetic.csv. Do not use any
real data.
The file has 800 rows, one per synthetic library seat
booking, and two columns: actual (1 = the student did not
show up, 0 = the student showed up; no-show is the positive
class) and flagged (1 = the system flagged the booking as a
likely no-show, 0 = not flagged). There are no missing-value
codes; report any missing values you find instead of dropping
rows silently.
First print the rows and columns you read, the missing
values in each column, and the number of actual no-shows.
Then report the four counts TP, FN, FP and TN and the number
of flags, and check that they sum to 800.
Then report accuracy, precision, recall, specificity,
balanced accuracy and F1, each with its denominator written
out in words. Also report the majority-class baseline that
flags nobody, on the same rows.
Write runnable code in R (base R only) and in Python
(pandas), and show the actual output of each. State one
default or missing-value difference between the two
languages. There is no randomness in this task, so no seed
is needed.
Keep computed results, interpretation and assumptions in
separate sections. Do not use causal language. Finish with
a one-sentence C.R.O.S.S. audit of your own output.
Append the five-clause contract from Topic 1.4 (revisited in Topic 1.9) after this
prompt and follow it.
```

## Prompt card: baselines and metrics

```text
PROMPT CARD: BASELINES AND METRICS
Fill in every bracket before pasting into Copilot (CUHK
account), with a synthetic or approved open file attached.
1. Role and file: "You are a statistics tutor. Use only the
attached file [name], [n] rows, one row per [unit]. Columns:
[name, meaning, type, unit, missing codes]. The positive
class is [event], coded [value]."
2. Counts first: "Print rows read, missing per column, and
the number of actual positives. Report TP, FN, FP, TN and
check they sum to n before quoting any rate."
3. Denominators: "Report accuracy, precision, recall,
specificity, balanced accuracy and F1, each with its
denominator in words. Never call recall accuracy."
4. Baseline: "Report the majority-class baseline (or the
training-mean and training-median baselines for a numeric
outcome) on the same rows, next to the model score."
5. Costs and units: "Assume [cost ratio or unit] and report
the total cost, or RMSE and MAE in outcome units with
denominator n stated."
6. Code: "Give runnable R (base R) and Python (pandas,
numpy) code with actual output. State missing-value and
standard-deviation defaults. No randomness, so no seed is
needed [or: set seed ...]."
7. Scope: "Separate results, interpretation and assumptions.
No causal language. No deployment claim from synthetic rows.
End with a one-sentence C.R.O.S.S. audit."
Then append the five-clause contract from Topic 1.4 (revisited in Topic 1.9).
```
