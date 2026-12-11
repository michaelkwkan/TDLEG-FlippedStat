# E3.2 prompts (source only; students copy from the slides)

## five_clause_contract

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

## weak_prompt

```text
Here is a commute file. Clean it and tell me the average
journey time for each mode of travel.
```

## improved_prompt

```text
Role and context: you are helping a CUHK statistics student
build an auditable data pipeline. Paste the five-clause prompt
contract from Topic 1.4 (revisited in Topic 1.9) above this request, word for word.
Data: use only the attached synthetic file
mtr_commute_synthetic.csv. It has 24 rows and 5 columns:
id (integer), mode (text: MTR, mtr, bus or walk),
journey_min (journey time in minutes, blank means missing),
fare_hkd (fare in Hong Kong dollars, blank means missing)
and transfers (count of interchanges).
Question and method: report the mean journey_min for each
mode. First print the rows and columns read and the missing
count in each column. Then show a row-count ledger: rows
after removing exact duplicate rows, after recoding mode to
lower case, and after excluding rows whose journey_min is
blank or not positive. List every exclusion with its reason
and count; do not delete any row silently.
Code: give runnable code in base R (no extra packages) and
in Python with pandas, and show the output of each. Print
the group size n and the group sum beside every mean, and
check that the size-weighted average of the group means
equals the overall mean. There is no randomness in this
task, so no seed is needed; say so.
Reporting: separate computed results, interpretation and
assumptions. Do not use causal language: these are observed
journeys, and nobody was assigned a mode of travel. State
the scope: one small synthetic file, not real commuters.
```

## followup_prompts

```text
Follow-up 1 (defaults): In your R and Python code, which
denominator does each standard deviation use, n or n - 1?
Print the sd of journey_min by mode both ways and explain
any difference.
Follow-up 2 (recoding and reshaping): Using the same cleaned
rows, count direct journeys against journeys with an
interchange, count the journey-time bands below 30 minutes,
30 to 45 minutes and above 45 minutes, and show how 18
students observed on 2 days reshape from wide to long form.
State the row count before and after reshaping.
Follow-up 3 (missing-value defaults): What does each
language return for the mean of 30, 40 and one missing
value, with no extra arguments? Explain which default
produced that answer and which behaviour you would rather
have in a pipeline.
```

## function_prompt

```text
Write a function mean_journey that returns the mean of the
observed values in a numeric vector, ignoring missing
values. Before writing the function, list test inputs
covering an ordinary input, an input with a missing value,
an all-missing input and an empty input, with the expected
output for each. State what the function should return when
no value is observed, and flag that as a design decision
for me to approve. Then write the function in R and in
Python, run the tests in both languages, and show the
output. Separate the code, the test results and any
assumptions.
```

## notebook_prompt

```text
Audit this notebook as a record of the analysis, not as
prose. Check: does it state the file name, the rows read,
the package versions and whether a seed is needed? Does
every number come from a cell that prints its row-count
ledger? Are raw and cleaned data kept in differently named
objects? Would restarting and running every cell from top
to bottom reproduce every quoted number? List each check
as pass or fail with the cell that shows it, and do not
quote any number whose ledger you cannot see.
```

## transfer_prompt

```text
Role and context: you are helping a CUHK statistics student
build an auditable data pipeline. Paste the five-clause
prompt contract from Topic 1.4 (revisited in Topic 1.9) above this request, word
for word.
Data: use only the attached synthetic file
canteen_queue_synthetic.csv (scoped: E3_2/canteen_queue_synthetic.csv). It has 14 rows and 3 columns:
id (integer), outlet (text: A, a, B, b, C or c) and
wait_min (queueing time in minutes, blank means missing).
Question and method: report the mean and sd of wait_min
for each outlet. First print the rows read and the missing
count. Then show a row-count ledger: rows after removing
exact duplicate rows, after recoding outlet to lower case,
and after excluding rows whose wait_min is blank or not
positive. List every exclusion with its reason and count.
Code: give runnable code in base R and in Python with
pandas, show both outputs, and state which denominator
each sd uses. Print n beside every mean and check that
the size-weighted average of the group means equals the
overall mean. No randomness is involved, so no seed is
needed; say so.
Reporting: separate results, interpretation and
assumptions, use no causal language, and state the scope:
one small synthetic file.
```

## prompt_card

```text
Prompt card: an auditable data pipeline
1. Paste the five-clause contract (Topic 1.4; revisited in Topic 1.9) first, word
   for word, and use synthetic or approved open data only.
2. Name the file, its rows, columns, types, units and
   missing-value codes before asking the question.
3. Demand the ledger before the answer: rows read, then
   rows after every filter, recode and reshape, with every
   exclusion listed by reason and count.
4. Ask for runnable R and Python code with the packages
   named, the output shown, and n beside every mean.
5. Require the reassembling check: the size-weighted
   average of the group means must equal the overall mean.
6. Ask which defaults the code relied on: missing-value
   handling, sd denominator, duplicate rule, label case.
7. Separate results, interpretation and assumptions; no
   causal language unless the design assigned treatment.
8. Audit with C.R.O.S.S. before quoting any number.
```
