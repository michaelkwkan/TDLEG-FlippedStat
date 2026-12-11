# Topic 12.5 copy-ready prompts (source files; students copy from slides)

## weak_prompt
```text
Is this shortlisting tool fair? Analyse the data and tell me
whether it discriminates against Group B.
```

## improved_prompt
```text
You are helping a statistics student audit a shortlisting tool.
Use Copilot with my CUHK account and only the attached file,
which is synthetic teaching data.
File: shortlist_synthetic.csv, 2000 rows, one row per applicant.
Columns: group (text, "A" or "B", 1000 rows each), qualified
(0 or 1, the true qualification status), flagged (0 or 1,
whether the tool shortlisted the applicant). No units apply.
Missing values are coded as empty cells; report them first.
Question: by group, what are the base rate, sensitivity,
false positive rate, precision and selection rate, and which
of equalised odds, predictive parity and selection-rate parity
hold? Use these definitions exactly; do not substitute others.
Write runnable code in R (base R only) and in Python (pandas).
Each program must first print the number of rows and the
number of missing values, then print the counts TP, FN, FP
and TN by group, then the five rates with denominators shown.
Also print a Wald 95 percent confidence interval (normal
approximation, no continuity correction) for the sensitivity
and the precision in each group. There is no randomness in
this task, so no seed is needed. Check and state the
assumption that rows are independent applicants.
Report computed results, interpretation and assumptions in
separate sections. Do not use causal language. Do not use
the word "fair" without naming the definition, and do not
cite any law or threshold that is not in this prompt.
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
Follow-up 1 (price the alternatives): Holding Group B
sensitivity at 80 percent, compute the false positive rate
and precision if selection-rate parity is forced, and the
selection rate if predictive parity is forced. Show the
arithmetic, not just the answers.
Follow-up 2 (defaults): In R, prop.test applies a Yates
continuity correction by default. Recompute the interval
for the sensitivity difference with and without that
correction, and state which interval you are reporting.
Follow-up 3 (explain): Explain in two sentences why equal
sensitivity and equal false positive rates do not imply
equal precision when base rates differ. Use the posterior
odds formula and our numbers.
```

## transfer_prompt
```text
Adapt the previous prompt to a new file,
screening_transfer_synthetic.csv, 2000 rows, one row per
person screened. Columns: district (text, "X" or "Y", 1000
rows each), case (0 or 1, true case status), referred (0 or
1, whether the programme referred the person). Missing
values are empty cells; report rows and missing first.
By district, report the base rate, sensitivity, false
positive rate, precision and selection rate with
denominators, in R (base R) and Python (pandas), then state
separately whether equalised odds, predictive parity and
selection-rate parity hold. No randomness, so no seed is
needed. Keep results, interpretation and assumptions
separate, use no causal language, and never write "fair"
without naming the definition.
```

## prompt_card
```text
PROMPT CARD: auditing a classifier for fairness
1. Name the definitions yourself: equalised odds,
   predictive parity, selection-rate parity.
2. Give the file, rows, columns, types and missing codes;
   demand rows and missing values first.
3. Demand counts (TP, FN, FP, TN) before rates, and every
   rate with its denominator, by group.
4. Ask for R and Python code, packages named, and a named
   interval method (for example Wald, no correction).
5. Forbid the unqualified word "fair", causal language,
   and any law or threshold not in your prompt.
6. Price each parity before choosing one; then audit the
   output with C.R.O.S.S. before you believe it.
```
