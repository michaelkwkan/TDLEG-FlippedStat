# Topic 9.2 prompts (synthetic data only, Copilot CUHK account)

Source copy of the copy-ready plain-text prompts and prompt cards shown on
the slides (including the "Copy-ready prompts" appendix). Keep in sync with
content.tex; students copy from the slides. Paste the five-clause prompt
contract from Topic 1.4 (revisited in Topic 1.9) with each prompt, as stated in the prompt text.

## 9.2.1 Weak prompt (do not use)
Is the new treatment better? Analyse the recovery data.

## 9.2.1 Improved prompt
I am a non-statistics major auditing synthetic teaching data only. The
file is recovery_counts_synthetic.csv with 4 rows: age_group is text
(young/old), treatment is text (new/standard), recovered and n are
patient counts; there are no missing-value codes, so report any blanks.
Question: within each age group, and after direct standardisation to
weights 0.5 young and 0.5 old, how do recovery rates compare, and how
does that differ from the crude comparison? Write R code (base R) and
Python code (pandas, scipy) that first prints rows, total patients and
missing counts, then stratum rates, crude rates and each arm's age mix.
There is no randomness, so no seed is needed; say so. Compute stratum
differences and the standardised difference with Wald (unpooled)
standard errors, a two-sided p-value and a 95 percent Wald interval,
plus a Cochran-Mantel-Haenszel test naming any continuity correction.
Check the smallest cell count. Separate results, interpretation and
assumptions, name every method and default, and use no causal language
because randomisation was not stated. I paste the five-clause prompt
contract from Topic 1.4 (revisited in Topic 1.9) with this prompt.

## 9.2.1 Follow-up prompts
Follow-up 1: Repeat the standardisation with weights 0.25 young and
0.75 old, and explain why the adjusted difference does or does not
change.
Follow-up 2: Your Cochran-Mantel-Haenszel p-value differs between the
two languages. Explain which default argument causes the difference,
rerun both with the same setting, and show both p-values.
Follow-up 3: Check the smallest cell count. If a Wald approximation is
fragile, rerun that stratum with a Fisher exact test and a pooled score
test and report all three p-values with their method names.

## 9.2.1 Prompt card
I am a [role] auditing a claim about [synthetic/open] data in [file]
with [n] rows; [group] and [stratum] are text with levels [levels],
[events] and [denominator] are counts; missing codes are [codes].
Question: within each [stratum], and after direct standardisation to
weights [weights], how do the rates compare with the crude comparison?
Write R code (base R) and Python code (pandas, scipy) that first prints
rows, total n and missing counts, then stratum rates, crude rates and
the [stratum] mix of each group. State whether a seed is needed (only
if randomness is used). Compute differences with named standard errors,
intervals and tests, naming every default such as continuity
corrections, and check the smallest cell count. Separate results,
interpretation and assumptions; no causal language unless the design
randomised the groups. [Paste the five-clause contract.]

## 9.2.2 Weak prompt (do not use)
Which subgroup result is significant? Quote the best p-value.

## 9.2.2 Improved prompt
I am a non-statistics major auditing synthetic teaching data only. The
file is recovery_counts_synthetic.csv with 4 rows: age_group is text
(young/old), treatment is text (new/standard), recovered and n are
patient counts; there are no missing-value codes, so report any blanks.
Question: three two-proportion tests were run (young stratum, old
stratum and crude) and only the smallest p-value was quoted; what are
all three p-values, and what do Bonferroni and Holm adjustment give?
Write R code (base R) and Python code (pandas, scipy) that first prints
rows, total patients and missing counts. There is no randomness, so no
seed is needed; say so. Compute each difference with a Wald (unpooled)
standard error, z value and two-sided p-value, adjust the family of
three (show the Holm step-down explicitly in Python, as a teaching
choice, so I can check the multipliers against R), and report the
Bonferroni bound and independence benchmark for
the smallest p-value. Check the smallest cell count and rerun the young
stratum with a Fisher exact test and a chi-square test with and without
the Yates correction, naming each method and default. Separate results,
interpretation and assumptions, and use no causal language because
randomisation was not stated. I paste the five-clause prompt contract
from Topic 1.9 with this prompt.

## 9.2.2 Follow-up prompts
Follow-up 1: Explain each line of this code, naming every default
argument, and say which line would change if I wanted a pooled rather
than an unpooled standard error.
Follow-up 2: The quoted p-value is 0.0499 but the Fisher exact p-value
is about 0.148. Explain why the Wald approximation is fragile here,
using the smallest cell count, and say which value I should quote.
Follow-up 3: Add the age-standardised comparison as a fourth test.
Explain how the family definition changes the Holm adjustment, and why
the family must be defined before looking at the p-values.

## 9.2.2 Prompt card
I am a [role] auditing [m] tests run on [synthetic/open] data in
[file] with [n] rows; [variables, types, units and missing codes].
Question: what are all [m] p-values, not only the smallest, and what do
Bonferroni and Holm adjustment give for this family? Write R code (base
R) and Python code (pandas, scipy) that first prints rows, total n and
missing counts. State whether a seed is needed (only if randomness is
used). Name the method behind every p-value (Wald unpooled, pooled
score, Yates-corrected chi-square or Fisher exact), check the smallest
cell count, and report the Bonferroni bound for the smallest p-value.
Separate results, interpretation and assumptions; no causal language
unless the design supports it. [Paste the five-clause contract.]

## Method-transfer prompt (exercise; modify the 9.2.1 prompt)
Modify the 9.2.1 improved prompt for transfer_tutoring_synthetic.csv
(4 rows: prior_band high/low, programme tutoring/usual, passed count, n
count; no missing-value codes), standardising to weights 0.5 high and
0.5 low, and run it in both R and Python.
