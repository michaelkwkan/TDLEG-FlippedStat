# Topic 11.2 prompts (synthetic data only, Copilot CUHK account)

Source copy of the copy-ready plain-text prompts and prompt card shown on
the slides (including the "Copy-ready prompts" appendix). Keep in sync
with content.tex; students copy from the slides.

## Weak prompt
Which faculty is best, and does tutoring help?

## Improved prompt (Part 1 of 2)
I am a non-statistics major analysing synthetic teaching data only, in
Copilot with my CUHK account. Paste the five-clause prompt contract
from Topic 1.9 before this prompt. File 1 is faculty_synthetic.csv
with n=90 rows: score is numeric exam score in points, hours is
numeric study hours per week, faculty is a text category with levels
Arts, Science and Medicine. There are no missing-value codes.
Question 1: fit score on faculty alone, then score on hours plus
faculty, with Arts named explicitly as the reference category.
Print n, missing counts and faculty counts first. Report the
coefficients with units, the predicted score at hours=6 for each
faculty, and Medicine minus Science with its standard error from
the covariance matrix. There is no randomness, so no seed is needed.

## Improved prompt (Part 2 of 2)
Continued, same synthetic data and CUHK Copilot account. File 2 is
tutoring_synthetic.csv with n=120 rows: score in points, hours in
study hours per week, tutored coded 1 for tutored and 0 otherwise;
no missing-value codes. Question 2: fit score on hours, tutored and
their interaction, keeping both lower-order terms. Print n, missing
counts and the tutored count first; report both slopes and the gap
at hours=2, 6 and 8. Please write R code (base R, lm) and Python
code (pandas, numpy, statsmodels formula API) for both questions,
naming every default, and check residual spread by group. Report
computed results, interpretation and assumptions in separate
sections, with no causal language: faculty and tutoring were not
assigned. Synthetic or approved open data only.

## Follow-up prompts
Follow-up 1: Refit with Medicine as the reference category and print
the largest change in any fitted value.
Follow-up 2: Centre hours at 6 and refit the interaction model, then
state in one sentence what the tutored coefficient now means.
Follow-up 3: Explain each line of the code, naming every default,
and say what changes if the levels are renamed so Science sorts
first.

## Prompt card
I am a non-statistics major analysing [synthetic/open] data in [file]
with [n] rows; [outcome] is [type, unit], [x] is [type, unit], [group]
is a text category with levels [levels]; missing codes are [codes].
Fit [outcome] on [x], [group] and, if asked, their interaction,
keeping both lower-order terms and naming [reference] explicitly as
the reference category. Write R code (base R, lm) and Python code
(pandas, numpy, statsmodels formula API) that prints n, missing and
group counts first, states if a seed is needed (only with
randomness), checks residual spread by group and linearity,
then reports coefficients with units, predictions and gaps only at
stated values of [x], and any unprinted contrast with its standard
error. Separate results, interpretation and assumptions; no causal
language unless assigned. [Paste the Topic 1.4 contract.]
