# Topic 12.4 prompts (source files; students copy from slides)

## weak_prompt

```text
Here is a fraud file. How accurate is the model, and should we deploy it?
```

## improved_prompt

```text
You are helping me audit a vendor claim, not sell the model. I am a
statistics student checking the claim "98% accurate and ready to deploy"
on the attached file payments_synthetic.csv (synthetic teaching data,
10000 rows). Columns: transaction_id (integer id), amount_hkd (numeric,
Hong Kong dollars), hour (integer 0-23), actual_fraud (0/1 outcome),
flagged (0/1 vendor alert), flagged_low (0/1 alert at a lower
threshold), refund_issued (0/1). No missing-value codes are used; report
any missing values you find.
First print the number of rows, the column names and types, and the
missing count in each column. Then, for the flagged column, compute the
confusion matrix and, with every denominator written out, the accuracy,
recall, precision, specificity and balanced accuracy. Also compute the
majority-baseline accuracy of flagging no one, and the number of alerts.
Give runnable code in R (base R only) and in Python (pandas), and show
the output of each. There is no randomness in these counts, so no seed
is needed. Check and state these assumptions: each row is one
transaction, the outcome is known for every row, and no column is used
before it could exist at decision time. List any column that could only
be known after the outcome, and say why.
Keep computed results, interpretation and assumptions in separate
sections. Do not recommend deployment, and do not use causal language.
Then append the five-clause contract below and follow it.
```

## five_clause_contract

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

## followup_prompts

```text
Follow-up 1 (leakage hunt): Repeat the same metrics using refund_issued
as if it were the alert column, then using flagged again. Explain in
two sentences why the first set of numbers must not be quoted as model
performance, referring to when a refund can be issued.
Follow-up 2 (threshold and cost): Repeat the metrics for flagged_low.
Then price three rules - flag no one, flagged, flagged_low - when a
missed fraud costs 50 times one false alarm. Report alerts and cost
beside accuracy, and state which ranking changes.
Follow-up 3 (explain the baseline): Explain, using the prevalence in
this file, how a model can be 98% accurate yet worse than flagging no
one. Show the arithmetic with the counts, not only percentages.
```

## transfer_prompt

```text
You are helping me audit a screening claim. The attached file
hk_parcel_screening_synthetic.csv is synthetic teaching data with 5000
rows, one per parcel. Columns: parcel_id (integer id), weight_kg
(numeric, kilograms), damaged (0/1 outcome), flagged (0/1 screening
alert), claim_paid (0/1). No missing-value codes are used; report any
missing values you find.
First print the number of rows, the column names and types, and the
missing count in each column. Then compute the confusion matrix for
flagged and, with every denominator written out, the accuracy, recall,
precision, specificity and balanced accuracy, plus the
majority-baseline accuracy of flagging no parcel and the number of
alerts. Also repeat the metrics using claim_paid as if it were the
alert, and state whether claim_paid could exist at screening time.
Give runnable code in R (base R only) and in Python (pandas), and show
the output of each. There is no randomness in these counts, so no seed
is needed. Keep computed results, interpretation and assumptions in
separate sections. Do not recommend adoption, and do not use causal
language. Then append the five-clause contract and follow it.
```

## prompt_card

```text
Audit any "x% accurate" claim. Fill in every bracket, then append the
five-clause contract.
You are helping me audit a claim, not sell the model. File: [file name],
[synthetic / approved open] data, [n] rows, one row per [unit].
Columns: [name (type, unit or coding), ...]. Missing codes: [none /
list]. Outcome: [column]. Alert column: [column].
First print rows, columns, types and missing counts. Then compute the
confusion matrix and, denominators written out: accuracy, recall,
precision, specificity, balanced accuracy, majority-baseline accuracy,
and the number of alerts. List any column that could only be known
after the outcome, and say why. If a second threshold or a cost ratio
is given, price every rule and report alerts beside accuracy.
Give runnable R (base R) and Python (pandas) code with its output.
No randomness in counts, so no seed is needed [or: set seed ...].
Separate results, interpretation and assumptions. No deployment
recommendation. No causal language unless the design supports it.
```
