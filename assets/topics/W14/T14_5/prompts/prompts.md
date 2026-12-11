# Topic 14.5 prompts — Oral briefing

Use in Copilot Chat with your CUHK account. Synthetic or approved open
data only; never upload personal or confidential data. The five-clause
prompt contract (Topic 1.4; revisited in Topic 1.9) applies to every prompt below.

## Weak prompt (do not use)

> Write a punchy five-minute script proving revision works and telling
> students what to do.

It names no file, no denominator, no interval, no word budget and no
refusal, and "proving" invites causal language the design cannot support.

## Improved prompt, in full

```text
I am a student using Copilot on my CUHK account to prepare a
five-minute recorded briefing for a non-specialist. Use synthetic
data only. The file data/capstone_synthetic.csv (scoped: T14_5/capstone_synthetic.csv) has 240 rows.
Variables: id (ID), hours (revision hours, numeric, blank means
missing), prior (starting score in points, numeric), tutor
(tutoring status, 0 or 1), score (final score in points, numeric,
blank means missing), holdout (train/test label, blank where the
model variables are incomplete). Nobody was assigned revision
time; this is an observational design.
First recompute the headline numbers. Write R code (base R) and
Python code (pandas, numpy, scipy) that first print the number of
rows, the missing count in each model column, and the complete-
case n for hours, prior, tutor and score. Then fit score on
hours, prior and tutor by least squares on those complete cases
and print the hours slope, its standard error, t, degrees of
freedom, and the 95 percent t interval, naming how each language
handles incomplete rows by default. There is no randomness, so no
seed is needed; say so.
Then draft a spoken script of at most 650 words (130 words per
minute for five minutes). Keep these exactly: the denominator
"205 had complete information" out of 240, the interval "roughly
0.9 to 1.9" points, and this refusal sentence verbatim: "But
nobody was assigned revision time, so this does not show
requiring the hour would raise anyone's score." List every number
you use and where it came from. Keep computed results,
interpretation and assumptions in separate sections, use no
causal language, and do not promise any individual student a
score gain. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
```

## Follow-up prompts

```text
Follow-up 1 (debug): "Here is the exact error I got: [paste it].
Explain which default or missing-value rule caused it, give
corrected R and Python code, and show exactly what changed. Do not
change any number that was already correct."
Follow-up 2 (explain defaults): "Explain each line of the code and
every default: na.omit in R lm, dropna in pandas, and why numpy
lstsq gives no standard error. Which printed numbers would change
if incomplete rows were kept or blanks were treated as zero?"
Follow-up 3 (assumptions and scope): "Check the assumptions behind
the interval: linearity, residual spread, and whether the 35
incomplete records could shift the slope. Then shorten the script
by 100 words without removing the denominator, the interval, or
the refusal sentence, and list every number that remains."
```

## Method-transfer prompt

```text
I am a student using Copilot on my CUHK account to prepare a
five-minute recorded briefing for a non-specialist. Use synthetic
data only. The file data/library_transfer_synthetic.csv has 48
rows. Variables: student_id (ID), hours (library workshop hours,
numeric, blank means missing), prior (starting reading score in
points, numeric, blank means missing), score (final reading score
in points, numeric). Nobody was assigned workshop hours; students
chose how long to attend, so this is an observational design.
Write R code (base R) and Python code (pandas, numpy, scipy) that
first print the number of rows, the missing count in each column,
and the complete-case n. Then fit score on hours and prior by
least squares on complete cases and print the hours slope, its
standard error, t, degrees of freedom, and the 95 percent t
interval, naming how each language handles incomplete rows by
default. There is no randomness, so no seed is needed; say so.
Then give one spoken sentence for a non-specialist that keeps the
denominator, the spoken interval, and the refusal that no
requirement effect is shown. Keep computed results, interpretation
and assumptions in separate sections and use no causal language.
The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
```

## Prompt card

```text
Prompt card - Topic 14.5 Oral briefing
I am [role] using Copilot on my CUHK account; synthetic or approved
open data only. The file [file] has [n] rows. Variables are [names,
types, units]; missing codes are [codes]. The design is [who was or
was not assigned what], so causal language is [allowed / not
allowed]. First write R code ([packages]) and Python code
([packages]) that print rows, missing counts and complete-case n,
then recompute [headline estimate, method, interval] and name every
default. Seed only if randomness is used; otherwise say none is
needed. Then draft a spoken script of at most [word budget] words
for a non-specialist, keeping exactly: the denominator [x of n],
the interval [spoken rounding], and this refusal sentence verbatim:
"[refusal]". List every number used. Keep results, interpretation
and assumptions separate. The five-clause prompt contract (Topic
1.9) applies. Audit with C.R.O.S.S. before recording.
```
