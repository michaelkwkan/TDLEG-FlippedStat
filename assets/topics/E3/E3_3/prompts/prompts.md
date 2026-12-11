# Topic E3.3 copy-ready prompts (source files; students copy from slides)

## weak_prompt
```text
Fit a polynomial to this temperature and demand data and
tell me the best degree for forecasting.
```

## improved_prompt
```text
You are helping a statistics student choose a polynomial
degree honestly. Use Copilot with my CUHK account and
only the attached file, which is synthetic teaching data.
File: temp_demand_synthetic.csv, 2036 rows, one row per
day. Columns: split (text, "train" for 36 rows or "test"
for 2000 rows), temp_c (number, daily mean temperature
in degrees Celsius), demand_index (number, electricity
demand index, no unit). Missing values are coded as
empty cells; report rows and missing values first.
Question: for polynomial degrees 1 to 10 fitted on the
training rows only, what are the training RMSE, the test
RMSE on the fresh test rows, and the training R squared?
Which degree would you ship for future days, and on what
evidence? Do not choose the degree by training R squared.
Write runnable code in R (base R only) and in Python
(numpy and pandas). Each program must first print the
number of rows, the missing values and the train and
test counts, then print one row per degree. State
whether your polynomial basis is orthogonal or raw
powers, and state the denominator used for any standard
deviation you print. There is no randomness in fitting,
so no seed is needed. Check and state the assumption
that days are independent. Report computed results,
interpretation and assumptions in separate sections.
Do not use causal language.
```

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

## followup_prompts
```text
Follow-up 1 (defaults): In R, poly() uses orthogonal
polynomials by default. Refit degree 2 with raw = TRUE,
print both sets of coefficients, the prediction at
30 degrees Celsius from each fit, and the test RMSE
from each fit. Explain what changed and what did not.
Follow-up 2 (scaler default): Print the standard
deviation of the training temperatures using numpy
with ddof = 0, pandas, and R sd(). State the
denominator each one uses and why two of them agree.
Follow-up 3 (explain): Explain in two sentences why the
training RMSE falls at every degree while the test
RMSE rises after degree 2. Use the words bias and
variance and our numbers.
```

## transfer_prompt
```text
Adapt the previous prompt to a new file,
humidity_occupancy_synthetic.csv, 1040 rows, one row
per day. Columns: split (text, "train" for 40 rows or
"test" for 1000 rows), humidity_pct (number, relative
humidity in percent), occupancy_pct (number, library
seat occupancy in percent). Missing values are empty
cells; report rows and missing values first. For
polynomial degrees 1 to 10 fitted on the training rows
only, report training RMSE and test RMSE in R (base R)
and Python (numpy and pandas), state whether the basis
is orthogonal or raw, and say which degree you would
ship and on what evidence. No randomness, so no seed
is needed. Keep results, interpretation and
assumptions separate, and use no causal language.
```

## prompt_card
```text
PROMPT CARD: choosing complexity honestly
1. Fix the evaluation design in the prompt: fit on
   training rows only, price on fresh rows.
2. Give the file, rows, columns, types, units and
   missing codes; demand rows and missing first.
3. Demand the whole curve: every degree, training
   and test error side by side, never one setting.
4. Ask for R and Python code, packages named, and
   state the polynomial basis and sd denominator.
5. Forbid choosing by training error or R squared,
   and forbid causal language.
6. Ship the simplest degree near the test minimum;
   then audit the output with C.R.O.S.S.
```
