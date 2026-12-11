# Topic E2.1 prompts (source only; students copy from the slides)

## weak_prompt

```text
Do reminders work? Analyse the appointments file and tell me
how much they cut missed appointments.
```

## improved_prompt

```text
I am a student checking my submitted E2 pre-check in the
debrief, after submission. Use Copilot with my CUHK account
and only the attached synthetic teaching file. The file is
reminder_trial_synthetic.csv (scoped: E2_1/reminder_trial_synthetic.csv) with 400 rows, one row per
appointment. Columns: group (text: reminder or control) and
missed (integer: 1 means missed, 0 means attended). The
value -999 would mean missing; report how many occur.
Question: what is the missed-appointment risk in each group,
the risk difference in percentage points, the risk ratio,
the odds ratio labelled as odds, and the number needed to
treat with its rounding explained? Please write R code (base
R only) and Python code (pandas, numpy, scipy) that first
prints the row count, the missing count and the two-by-two
table. Name every method: Wald unpooled interval for the
risk difference, Wald log intervals for the risk ratio and
odds ratio, Pearson chi-square test with and without the
Yates correction, and Fisher exact test. There is no
randomness, so no seed is needed. Check the expected counts
and say what you cannot check, including how treatment was
assigned. Report computed results, interpretation and
assumptions in separate sections. Never read an odds ratio
as "times as likely", and use no causal language unless
random assignment is confirmed.
```

## five_clause_contract

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## followup_prompts

```text
1. Debugging: Here is the error message [paste it]. Explain
the cause and fix only that line, then rerun and show the
row count, missing count and two-by-two table again.
2. Explain each line of this code, naming every default,
especially the Yates correction in the chi-square test and
which odds ratio each Fisher exact function reports.
3. Plot the two group risks as bars with the denominators
in the labels, and mark the risk difference. Do not plot
an odds ratio on a risk axis.
4. Write the same analysis in the other language (R if you
used Python, Python if you used R) so I can cross-check
every number, and list any default that differs.
5. Rewrite your interpretation with the absolute and
relative statements side by side, the odds ratio labelled
as odds, and no causal claim beyond the stated design.
```

## transfer_prompt

```text
I am a student checking a new synthetic dataset in the
debrief, after submission. Use Copilot with my CUHK account
and only the attached synthetic teaching file. The file is
transfer_mtr_synthetic.csv (scoped: E2_1/transfer_mtr_synthetic.csv) with 400 rows, one row per rider.
Columns: period (text: peak or offpeak) and could_not_board
(integer: 1 means could not board the first train, 0 means
boarded). The value -999 would mean missing; report how
many occur. Question: what is the could-not-board risk in
each period, the risk difference in percentage points, the
risk ratio, and the odds ratio labelled as odds? Please
write R code (base R only) and Python code (pandas, numpy,
scipy) that first prints the row count, the missing count
and the two-by-two table. Name every method: Wald unpooled
interval for the risk difference, Wald log intervals for
the risk ratio and odds ratio, Pearson chi-square test
with and without the Yates correction, and Fisher exact
test. There is no randomness, so no seed is needed. Check
the expected counts and say what you cannot check. Report
computed results, interpretation and assumptions in
separate sections. Never read an odds ratio as "times as
likely", and make no causal claim about the time of day.
```

## prompt_card

```text
PROMPT CARD: checking a two-group risk table (fill brackets)
Role and file: I am [role]. Use only [file], synthetic or
approved open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [unit]; columns
[names, types, units, group labels]; missing-value code
[code] means [meaning], never data.
Question and method: each group risk with its denominator,
risk difference in percentage points, risk ratio, odds
ratio labelled as odds, and NNT with rounding if relevant.
Name every method: Wald unpooled, Wald log, Pearson
chi-square with or without Yates, Fisher exact, as used.
Code: R ([packages]) and Python ([packages]); print row
count, missing count and the table first; state defaults.
Seed: [seed value if random; otherwise: no randomness].
Assumptions: check expected counts; state what cannot be
checked, e.g. assignment. Separate results, interpretation
and assumptions. No causal language unless the design
assigned treatment; never read odds as "times as likely".
Then append the five-clause contract, word for word.
```
