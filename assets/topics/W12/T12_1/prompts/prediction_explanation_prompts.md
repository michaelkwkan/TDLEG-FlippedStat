# Topic 12.1 prompts (source only; students copy from slides)

Synthetic teaching data only. Use your CUHK Copilot account. Each improved
prompt below begins with the five-clause prompt contract verbatim (Topic 1.4; revisited in Topic 1.9).
Shipped code checked by running: code/loss_compare.R/.py,
code/complexity_compare.R/.py, code/umbrella_compare.R/.py.
Verbatim outputs in outputs/. No jamovi.

## weak_prompt_loss.txt

```text
Which shuttle model is better? Analyse my errors and tell me the winner.
```

## improved_prompt_loss.txt

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
   code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
   Do not introduce thresholds, sources or figures that are not in the
   file or this prompt.
5. End with three checks a human should perform before trusting this
   output.

You are helping a non-statistics major in a CUHK statistics course.
Use only the synthetic teaching file "shuttle_errors_synthetic.csv"
described here; do not invent rows. The file has 6 rows and 3
columns: "journey" (integer ID), "err_a_min" (model A error in
minutes, numeric, -99 means missing) and "err_b_min" (model B error
in minutes, numeric, -99 means missing). Question: which model is
preferred under RMSE and which under MAE, on these held-out
journeys? Write runnable R code (base R only) and runnable Python
code (pandas and numpy, manual formulas, no scikit-learn) that: (1)
print rows read, missing count and valid n first, removing -99 codes
explicitly; (2) report RMSE with denominator n and MAE for each
model, in minutes; (3) also print the n-1 divisor root and the
standard deviation of the errors, naming each denominator or ddof
value, so I can see they are not RMSE; (4) check that RMSE is at
least MAE. There is no randomness in this task, so no seed is
needed; say so. State the assumption that these journeys represent
the journeys we will predict. Separate results, interpretation and
assumptions. Do not declare an overall winner and do not use causal
language.
```

## weak_prompt_complexity.txt

```text
Fit the best polynomial to my data and tell me how accurate it is.
```

## improved_prompt_complexity.txt

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
   code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
   Do not introduce thresholds, sources or figures that are not in the
   file or this prompt.
5. End with three checks a human should perform before trusting this
   output.

You are helping a non-statistics major in a CUHK statistics course.
Use only the synthetic teaching files
"complexity_train_synthetic.csv" (60 rows) and
"complexity_test_synthetic.csv" (2000 rows) described here; do not
invent rows. Each file has columns "x" (numeric, no missing code)
and "y" (numeric, no missing code). The data were generated with
seed 121 from a known quadratic truth plus noise with standard
deviation 1, but your code must fit the files as given. Question:
how do training RMSE and test RMSE change as polynomial degree rises
through 0, 1, 2, 3, 5, 8, 12 and 20? Write runnable R code (base R,
lm and predict) and runnable Python code (pandas and numpy polyfit)
that: (1) print train rows, test rows and missing counts first; (2)
fit each degree on the training file only and report training RMSE
and test RMSE with denominator n; (3) in R also report summary sigma
and name its denominator. Fitting is deterministic, so no seed is
needed in the fitting code; say so, and state seed 121 only as the
generation seed. Warn me that choosing the degree by the test curve
would spend the test set. Separate results, interpretation and
assumptions. Do not use causal language.
```

## weak_prompt_umbrella.txt

```text
Umbrellas predict wet pavements, so do umbrellas cause wet pavements?
```

## improved_prompt_umbrella.txt

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
   code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
   Do not introduce thresholds, sources or figures that are not in the
   file or this prompt.
5. End with three checks a human should perform before trusting this
   output.

You are helping a non-statistics major in a CUHK statistics course.
Use only the synthetic teaching file "umbrella_model_synthetic.csv"
described here; do not invent rows. The file has 8 rows and 4
columns: "rain", "umbrella" and "wet" (each 0 or 1) and "prob"
(joint probability of that combination, numeric, no missing code).
The model assumes rain is a common cause of umbrella and wet
pavement, with no arrow from umbrella to wet pavement. Question: how
well do umbrellas predict wet pavements, and what would handing out
umbrellas do? Write runnable R code (base R only) and runnable
Python code (pandas and numpy) that: (1) print rows read, missing
count and the sum of prob first; (2) compute the probability of wet
given umbrella equals 1 and given umbrella equals 0, and their
difference, labelled the predictive contrast; (3) compute the
overall probability of wet and state the intervention probability
under the stated model, labelled the causal contrast. There is no
randomness in this task, so no seed is needed; say so. Separate
results, interpretation and assumptions, and name the no-arrow
assumption as an assumption, not a finding. Do not write that
umbrellas cause wet pavements.
```

## followup_prompts.txt

```text
Loss debug: "Here is the error message I got: [paste it]. Explain
what it means and give corrected code, showing what changed. Did the
-99 missing code reach the RMSE?"
Loss defaults: "Explain each line. Why is RMSE not the standard
deviation of the errors, and which denominator or ddof value did
each printed number use?"
Complexity assumptions: "For degrees 2 and 20, compare training
RMSE, test RMSE and R summary sigma. Which denominator does each
use, and why must I not choose the degree from the test curve?"
Umbrella wording: "Rewrite this claim in predictive language only:
umbrella sales cause wet pavements, contrast 0.48. Then state the
causal contrast under the model and the assumption it rests on."
Cross-check: "Recompute one RMSE by hand from the squared errors and
one conditional probability from the joint probabilities. Do the
hand values match the code output to four decimals?"
```

## transfer_prompt.txt

```text
Modify the improved loss prompt for the file
"transfer_ferry_errors_synthetic.csv": 8 synthetic held-out ferry
journeys, columns "journey", "err_e_min" and "err_f_min" (errors in
minutes, numeric, no missing-value code). Run the generated code in
both R and Python and report valid n, RMSE with denominator n and
MAE for each model, and the standard deviation of each error column
with its denominator or ddof named. State which model each loss
prefers and do not declare an overall winner. Name one default
difference between the languages, state one assumption about future
journeys, and finish with a one-sentence C.R.O.S.S. audit.
```

## prompt_card.txt

```text
You are helping a [course/context] student. Paste the five-clause
contract first, word for word. Use only the [synthetic or approved
open] file "[file]" with [N] rows: "[columns, types, units, missing
codes]". My question is [prediction / association / causal], and the
claim I want is [state it]. Write runnable R code (base R) and
Python code (pandas, numpy) that print rows, missing counts and
valid n first; compute [named loss or contrast] with every
denominator named; and check [RMSE at least MAE / probabilities sum
to 1 / training rows only used for fitting]. State whether a seed is
needed and why. Separate results, interpretation and assumptions. Do
not declare an overall winner without naming the loss, do not choose
complexity from the test set, and do not use causal language unless
the design assigned the treatment.
```
