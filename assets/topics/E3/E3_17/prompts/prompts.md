# Topic E3.17 prompts (source file; students copy from the slides)

## Weak prompt

```text
Check my post-check answers and tell me whether the shuttle
model is good. Give me the right answers and explain the
concepts I got wrong.
```

## Improved prompt

```text
You are a statistics tutor helping me recheck a post-check
after I have submitted my own answers. Use Copilot on my
CUHK account with the attached synthetic files only:
postcheck_counts_synthetic.csv (3 rows: scenario, tp, fp, fn,
tn; blank cells mean the item did not state that count),
postcheck_inputs_synthetic.csv (10 rows: quantity, value) and
seed_accuracies_synthetic.csv (8 rows: seed, accuracy).
There are no missing-value codes; blanks are the only missing
values. First print the rows, columns and missing count in
each column of the counts file. Then write base R code and
Python 3 standard-library code (csv, math, statistics) that
recompute, showing each denominator: the always-no baseline
accuracy at prevalence 0.08 against the model accuracy 0.90;
sensitivity and precision for tp 85, fp 58, fn 25, tn 133;
the theory threshold when a false negative costs 4 times a
false positive, assuming calibrated probabilities; the
standard error of a proportion near 0.5 with n 400; the
weighted and unweighted overall rates for 180000 rows at
rate 0.25 and 60000 rows at rate 0.49; the total costs of
threshold A (fp 30, fn 10) and threshold B (fp 55, fn 4)
when a false negative costs twice a false positive; and the
mean, range, median, third quartile and standard deviation
of the 8 seed accuracies. Name the standard-deviation
denominator and the quartile method in each language. There
is no randomness in this task, so no seed is needed. Separate
computed results, interpretation and assumptions. Do not use
causal language and do not claim the model works beyond the
departures in these files. Paste the five-clause contract
from Topic 1.4 (revisited in Topic 1.9) before this prompt, word for word.
```

## Five-clause contract (Topic 1.4; revisited in Topic 1.9, verbatim)

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.
```

## Tutor prompt

```text
Here is a post-check item and my answer with reasoning.
Identify the first step where my reasoning departs from a
correct solution, using only the numbers in the item.
Do not give the final answer until I ask. Separate the
concept I missed from any arithmetic slip. End with one
similar practice item, without its solution.
```

## Follow-up prompts

```text
Follow-up 1 (scope): Using subgroup_synthetic.csv (2 rows:
subgroup, n, prevalence, sensitivity; peak n 123,
sensitivity 0.740; off-peak n 178, sensitivity 0.182), print
the table, compute the sensitivity gap, and rewrite the
claim "the model works well all day" so that it states the
subgroup, the n and the threshold scope. Do not extend the
claim to other campuses.
Follow-up 2 (denominators): Explain in two sentences why
sensitivity 85/110 and precision 85/143 answer different
questions, naming the group in each denominator. Then give
one spreadsheet formula that recomputes each value.
Follow-up 3 (cross-check): Recompute the seed mean, range
and standard deviation in the other language. State whether
the standard deviation divides by n or by n minus 1, and
whether the two languages now agree to four decimal places.
```

## Method-transfer prompt

```text
You are a statistics tutor. Use Copilot on my CUHK account
with the attached synthetic files only:
transfer_library_synthetic.csv (scoped: E3_17/transfer_library_synthetic.csv) (1 row: scenario, tp, fp, fn,
tn; library_evening tp 42, fp 18, fn 8, tn 132) and
transfer_seed_accuracies_synthetic.csv (5 rows: seed,
accuracy). There are no missing values and no missing-value
codes. First print the rows, columns and missing count.
Then write base R code and Python 3 standard-library code
that compute n, the prevalence, the never-flagging baseline
accuracy, sensitivity, precision, accuracy, the total cost
when a false negative costs twice a false positive, and the
mean and standard deviation of the 5 seed accuracies, naming
the standard-deviation denominator in each language. There
is no randomness in this task, so no seed is needed.
Separate computed results, interpretation and assumptions,
and do not claim the library model works at other times or
in other libraries. Paste the five-clause contract from
Topic 1.4 (revisited in Topic 1.9) before this prompt, word for word.
```

## Prompt card

```text
Prompt card: rechecking a post-check after submission.
1. Submit your own answers first; AI help starts after the
   gate, never during the items.
2. Paste the five-clause contract from Topic 1.4 (revisited in Topic 1.9) word for
   word, then attach the synthetic counts, inputs and seed
   files and state rows, columns, blanks and units.
3. Ask for rows, columns and missing counts first, then base
   R and Python code that shows every denominator.
4. Name the method each time: baseline, sensitivity,
   precision, theory threshold under calibrated
   probabilities, weighted rate, cost ratio, seed spread.
5. State the standard-deviation denominator and the
   quartile method; there is no randomness, so no seed is
   needed.
6. Separate results, interpretation and assumptions; no
   causal language; no claim beyond the rows in the files.
7. Run the code yourself, compare with your hand answers,
   then audit with C.R.O.S.S. before trusting any sentence.
```

