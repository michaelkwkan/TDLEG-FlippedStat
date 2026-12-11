# Topic E2.3 prompts (source file; students copy from the slides)

Synthetic or approved open data only, on your CUHK Copilot account. Paste the five-clause prompt contract (Topic 1.4) first; each prompt below also restates it.

## Weak prompt (do not use)

> Is there a relationship? Give me the p-value and how many times as likely.

It names no file, no counts, no measure and no method, and it invites an odds ratio to be read as a risk ratio.

## Improved prompt: risk difference and risk ratio

```text
I am a non-statistics major analysing a synthetic randomised trial.
The file reminder_trial_synthetic.csv (scoped: E2_3/reminder_trial_synthetic.csv) has 2 rows (Reminder, Control)
and variables group (category), missed and attended (counts of
patients, 200 per row, total n=400, no missing-value codes).
Question: how much do reminders change the risk of missing an
appointment? Please write R code (base R) and Python code (pandas,
scipy) that first print the number of rows, missing cells and total
n, then report both risks with denominators, the risk difference in
percentage points with an unpooled Wald 95 percent confidence
interval and a Newcombe interval, the risk ratio with a Wald
interval on the log scale, and a two-proportion test stating
whether Yates correction is on or off and whether the standard
error is pooled. Name every method and default. Give computed
results, interpretation and assumptions in separate sections. Do
not describe any odds ratio as "times as likely". There is no
randomness, so no seed is needed. The five-clause prompt contract
(Topic 1.4) applies: use only the attached file and report rows,
columns and missing values first; show the code for every number;
separate results, interpretation and assumptions; no causal
language beyond the randomised design and no introduced sources;
end with three checks a human should perform.
```

## Improved prompt: odds and odds ratio

```text
I am a non-statistics major analysing a synthetic randomised trial.
The file reminder_trial_synthetic.csv (scoped: E2_3/reminder_trial_synthetic.csv) has 2 rows (Reminder, Control)
and variables group (category), missed and attended (counts 30/170
versus 50/150, total n=400, no missing-value codes). Question: what
are the odds of missing in each group, and what is the odds ratio?
Please write R code (base R) and Python code (pandas, scipy) that
first print the number of rows, missing cells and total n, then
report both odds, the sample odds ratio with a Wald 95 percent
confidence interval on the log scale, and Fisher exact test with
its two-sided definition. In R also report the exact conditional
odds-ratio estimate and interval from fisher.test, labelled as
such, and explain how it differs from the sample odds ratio. Give
computed results, interpretation and assumptions in separate
sections, and never call the odds ratio a risk ratio or "times as
likely". There is no randomness, so no seed is needed. The
five-clause prompt contract (Topic 1.4) applies: use only the
attached file and report rows, columns and missing values first;
show the code for every number; separate results, interpretation
and assumptions; no causal language beyond the randomised design
and no introduced sources; end with three checks a human should
perform.
```

## Improved prompt: NNT and OR approximates RR

```text
I am a non-statistics major analysing two 2 by 2 tables. The file
reminder_trial_synthetic.csv (scoped: E2_3/reminder_trial_synthetic.csv) has 2 rows (Reminder, Control) with
missed/attended counts 30/170 versus 50/150 (n=400, no missing
codes), and stent_trial_counts.csv has 2 rows (Stent, Control) with
stroke/no-stroke counts 45/179 versus 28/199 (n=451, no missing
codes). Questions: what are the number needed to treat and number
needed to harm, with baseline risks stated, and how far does the
odds ratio drift from a fixed risk ratio of 2 as baseline risk
grows? Please write R code (base R) and Python code (pandas, scipy)
that first print rows, missing cells and total n for each file,
then compute the risk difference, invert its unpooled Wald 95
percent interval for the NNT interval, tabulate the odds ratio at
risk ratio 2 for baseline risks 0.01, 0.05, 0.10, 0.25 and 0.40,
and run Fisher exact test on the stent table. Name every method.
Give results, interpretation and assumptions separately. There is
no randomness, so no seed is needed. The five-clause prompt
contract (Topic 1.4) applies: use only the attached files and
report rows, columns and missing values first; show the code for
every number; separate results, interpretation and assumptions; no
causal language beyond the randomised designs and no introduced
sources; end with three checks a human should perform.
```

## Follow-up prompts

1. Debug: "Here is the exact error message: [paste it]. Explain what it means and give corrected code, showing what changed."
2. Assumptions/defaults: Follow-up prompt: "Now switch Yates correction off, add a
Newcombe interval for the risk difference, and show me exactly
which numbers changed and why."
3. Cross-check: "Repeat the same analysis in the other language with Yates off in both, and list any number that differs."

## Prompt card

```text
I am a non-statistics major analysing [synthetic/open] data in
[file], with [n] rows; [group] is [category], [event] and
[non-event] are counts [a/b versus c/d], and missing codes are
[codes/none]. My question is [question]. Please write R code (base
R) and Python code (pandas, scipy) that first print rows, missing
cells and total n, then report both risks with denominators, the
risk difference in percentage points, the risk ratio, the odds in
each group, the odds ratio labelled as an odds ratio, and the
number needed to treat or harm with its baseline risk. Name the
method for every interval and test (unpooled Wald, Newcombe, Wald
on the log scale, exact conditional, pooled or unpooled, Yates on
or off). State that no seed is needed unless simulation is used.
Give results, interpretation and assumptions separately, with no
causal language unless the design supports it, and never call an
odds ratio "times as likely". The five-clause prompt contract
(Topic 1.4) applies.
```
