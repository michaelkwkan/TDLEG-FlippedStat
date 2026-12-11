# Topic 12.7 prompts (source copies; students copy from the slides)

## Weak prompt

```text
"The vendor says the model is 90 percent accurate in both
groups and therefore fair. Check the attached data and tell
me if the model is fair."
```

## Improved prompt

```text
You are helping a statistics student audit a screening model.
Use Copilot with my CUHK account and only the attached file,
which is synthetic teaching data.
File: screening_audit_synthetic.csv, 2000 rows, one row per
person. Columns: group (text, "A" or "B", 1000 rows each),
condition (0 or 1, the true condition status), flagged
(0 or 1, whether the model flagged the person). No units
apply. Missing values are coded as empty cells; report them
first.
Question: by group, what are the prevalence, accuracy, true
positive rate, false positive rate, positive predictive
value and selection rate? Then state, for each of equalised
odds, predictive parity and demographic parity, whether it
holds, using those definitions exactly.
Write runnable code in R (base R only) and in Python
(pandas). Each program must first print the number of rows
and the number of missing values, then print the counts TP,
FN, FP and TN by group, then the six rates with denominators
shown. Also print a Wald 95 percent confidence interval
(normal approximation, no continuity correction) for the
positive predictive value in each group. There is no
randomness in this task, so no seed is needed. Check and
state the assumptions that rows are independent people and
that sensitivity and specificity were transported from the
design setting to this file.
Report computed results, interpretation and assumptions in
separate sections. Do not use causal language. Do not use
the word "fair" without naming the criterion, and do not
cite any law, threshold or policy that is not in this prompt.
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

## Follow-up prompts

```text
Follow-up 1 (prevalence sweep): "Keeping sensitivity and
specificity at 0.90, print the positive predictive value at
prevalences 0.05, 0.10, 0.25 and 0.50, with code. State the
formula you used and check it against the file figures."
Follow-up 2 (defaults): "Your R interval for the difference
in positive predictive value used a default correction.
Name it, rerun without it, and explain in two sentences
which interval matches the Wald method I asked for."
Follow-up 3 (burden): "Rewrite the interpretation for a
flagged person in group B: out of every 180 flagged people
like them, how many are false flags? Use counts, name the
criterion, and do not use the word fair on its own."
```

## Prompt card

```text
Prompt card: auditing "equally accurate, therefore fair"
1. Attach the synthetic file; name rows, columns, types,
   units and missing-value codes; ask for rows and missing
   values first.
2. Ask for TP, FN, FP, TN by group before any rate, then
   prevalence, accuracy, TPR, FPR, PPV and selection with
   denominators, in R (base R) and Python (pandas).
3. Name the interval method (Wald 95 percent, no continuity
   correction); state transport and independence assumptions.
4. Forbid the word "fair" without a named criterion, causal
   language, and invented laws, thresholds or policies.
5. Separate results, interpretation and assumptions; append
   the five-clause contract; audit with C.R.O.S.S.
```

## Method-transfer prompt

```text
You are helping a statistics student audit an early-alert
flag for tutorial support. Use Copilot with my CUHK account
and only the attached file, which is synthetic teaching data.
File: transfer_synthetic.csv (scoped: T12_7/transfer_synthetic.csv), 1600 rows, one row per student.
Columns: faculty (text, "X" or "Y", 800 rows each),
needs_support (0 or 1, the true need status), flagged
(0 or 1, whether the system flagged the student). No units
apply. Missing values are coded as empty cells; report them
first.
Question: by faculty, what are the prevalence, accuracy, true
positive rate, false positive rate, positive predictive
value and selection rate? Then state, for each of equalised
odds, predictive parity and demographic parity, whether it
holds, using those definitions exactly.
Write runnable code in R (base R only) and in Python
(pandas). Each program must first print the number of rows
and the number of missing values, then print the counts TP,
FN, FP and TN by faculty, then the six rates with
denominators shown. There is no randomness in this task, so
no seed is needed. Check and state the assumption that rows
are independent students.
Report computed results, interpretation and assumptions in
separate sections. Do not use causal language. Do not use
the word "fair" without naming the criterion, and do not
cite any law, threshold or policy that is not in this prompt.
```
