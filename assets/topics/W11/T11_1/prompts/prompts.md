# Topic 11.1 prompts (source only; students copy from the PDF appendix)

## contract

```text
Paste this five-clause contract first, then your task prompt.
1. Use only the attached file. Before any analysis, report the
rows and columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not
execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the
treatment. Do not introduce thresholds, sources or figures
that are not in the file or this prompt.
5. End with three checks a human should perform before
trusting this output.
```

## adjusted_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/revision_seed111_synthetic.csv has 60
rows, one per student. Variables: student_id (ID), hours
(revision hours per week), prior (prior score in marks), score
(final score in marks). Missing values are blank cells.
Question: how does the hours slope change when prior is added
to the model? Write R code (base R, lm) and Python code
(pandas, statsmodels formula API) that first print the rows in
the file and the missing count in each column, then fit score
on hours alone and score on hours plus prior on the SAME
complete rows. Print n, every coefficient with its standard
error, the 95 percent confidence interval for the hours slope
in both models, and R-squared for both models. Name every
default you rely on. Check linearity and residual spread.
Keep results, interpretation and assumptions in separate
sections. Use no causal verbs, because nobody assigned the
hours. The five-clause prompt contract applies; paste it
first. There is no randomness, so no seed is needed. Use
only this synthetic file; upload nothing personal.
```

## fwl_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/revision_seed111_synthetic.csv has 60
rows: student_id (ID), hours (revision hours per week), prior
(prior score in marks), score (final score in marks). Missing
values are blank cells; use the complete rows only and say
how many they are.
Question: show what "holding prior fixed" does, by
partialling out. Write R code (base R, lm) and Python code
(pandas, statsmodels formula API) that first print rows and
missing counts, then regress hours on prior and score on
prior, save both sets of residuals, and regress the score
residuals on the hours residuals. Print that slope, both
residual standard deviations, their correlation, and the
adjusted hours coefficient from the full model, so I can see
they match. Also print fitted scores at prior 60 for 4 and 5
hours. State the standard deviation divisor each language
uses. Keep results, interpretation and assumptions separate.
Use no causal verbs; this is a comparison across rows, not an
intervention. The five-clause prompt contract applies; paste
it first. No randomness, so no seed is needed. Use only this
synthetic file; upload nothing personal.
```

## rows_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/revision_seed111_synthetic.csv has 60
rows: student_id (ID), hours (revision hours per week), prior
(prior score in marks), score (final score in marks). Missing
values are blank cells.
Question: exactly which rows does each model use? Write R
code (base R, lm) and Python code (pandas, statsmodels
formula API) that first print the rows in the file, the
missing count in each column, and how many rows are missing
both hours and prior. Then fit score on hours and score on
hours plus prior twice: once on the full file, relying on
each package default for missing rows, and once on the same
complete rows for both models. Print n and the hours slope
for all four fits, and state each package default for
missing rows by name. Explain in plain words why only the
same-rows comparison is fair. Keep results, interpretation
and assumptions separate. Use no causal verbs, because the
design is observational. The five-clause prompt contract
applies; paste it first. No randomness, so no seed is
needed. Use only this synthetic file; upload nothing
personal.
```

## transfer_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/rent_transfer_synthetic.csv has 48
rows, one per flat: flat_id (ID), area_sqft (floor area in
square feet), district (Hong Kong Island, Kowloon or New
Territories), rent_hkd (monthly rent in Hong Kong dollars).
There are no missing values.
Question: how does the area slope change when district is
added to the model? Write R code (base R, lm) and Python code
(pandas, statsmodels formula API) that first print rows and
missing cells, then fit rent on area alone and rent on area
plus district on the same rows. Print n, every coefficient
with its standard error, R-squared for both models, and say
which district is the reference level in each language and
why. Keep results, interpretation and assumptions separate.
Use no causal verbs; flats were not assigned to districts.
The five-clause prompt contract applies; paste it first. No
randomness, so no seed is needed. Use only this synthetic
file; upload nothing personal.
```

## followups

```text
Follow-up 1 (debug): "Here is the exact error message and the
line that caused it. Explain the cause and fix only that
line; do not change the rows, the method or any number."
Follow-up 2 (assumptions): "Check linearity, residual spread
and influential rows for the adjusted model. If a check
fails, name the problem, say what you would change, and
rerun on the same rows."
Follow-up 3 (defaults): "Which defaults did your code use for
missing rows, the intercept and the reference level, in R and
in Python? Rerun with the other choice where one exists and
show how each number changes."
Follow-up 4 (cross-check): "Repeat the analysis in the other
language on exactly the same rows, matching every default,
and explain any difference that remains."
Follow-up 5 (verbs): "Rewrite your interpretation with no
causal verbs. Keep every number, and state the rows and the
scope in the first sentence."
```

## prompt_card

```text
Prompt card: multiple regression and adjustment (Topic 11.1)
1. Paste the five-clause contract first.
2. Name the file, rows, variables, types, units, missing
   codes, and which rows will be analysed.
3. Name both models: crude and adjusted, same rows for both.
4. Ask for R (base R lm) and Python (pandas, statsmodels).
5. Print rows and missing counts per column first.
6. Print n, coefficients, standard errors, intervals with
   the method named, and R-squared for both models.
7. Name defaults: missing-row handling, intercept, reference
   level, standard deviation divisor.
8. Check linearity and residual spread; report what fails.
9. Keep results, interpretation and assumptions separate.
10. No causal verbs unless the design assigned treatment.
11. No randomness, so no seed is needed. Audit with
    C.R.O.S.S. before quoting any number.
```
