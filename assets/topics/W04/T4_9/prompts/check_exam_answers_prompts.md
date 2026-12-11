# Topic 4.9 - Prompts (Prompt to Code to Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
AI is used only after the hand-worked attempt, to check the arithmetic.

## Weak prompt (do not use)

> Check my exam answers and tell me the mean gain.

It names no file, no variable, no missing-value code and no method, so
the tool must guess the denominator in Item 3, the quartile convention
in Item 4 and the treatment of the three blank gains. Its guesses
cannot be checked, and a matching answer would prove nothing.

## Improved prompt (use this; Parts 1 to 3 on the slides, pasted together)

> I am a student who has finished a hand-worked practice examination and
> now wants AI only to check the arithmetic, using synthetic teaching
> data. The files are: item3_counts.csv (2 rows: group categorical, joint
> and total integer counts, no missing values); item4_values.csv (5 rows:
> x numeric, no missing values); groups_synthetic.csv (45 rows: group
> categorical A/B/C, study_hours numeric hours, score numeric points, no
> missing values); income_synthetic.csv (40 rows: household integer,
> monthly_income_hkd_thousand numeric, HK$ thousand, no missing values);
> postcheck_gains_synthetic.csv (scoped: T4_9/postcheck_gains_synthetic.csv) (43 rows: id integer, gain_points numeric
> points out of 100, blank for 3 non-completers). My question is:
> recompute the Item 3 within-group proportions and their difference in
> percentage points, the Item 4 mean, sample standard deviation and type-7
> quartiles, the Item 5 approximate 95% margin of error for 30% in n =
> 400, the Item 8 correlation and income mean, median and geometric mean,
> and the mean gain with its normal-approximation interval. Please write R
> code (base R) and Python code (pandas and numpy) that: (1) prints the
> row count of every file and the missing count in the gains column first;
> (2) conditions Item 3 within each group; (3) makes every default
> explicit - sample standard deviation with divisor n - 1 (ddof=1 in
> Python) and type-7 linear-interpolation quartiles; (4) excludes the
> blank gains explicitly and states that the gain describes completers
> only. There is no randomness, so no seed is needed; say so. State the
> assumptions behind each quantity, present computed results,
> interpretation and assumptions in separate sections, and use no causal
> language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Explain the defaults: "Explain each line of this code, and tell me what every default argument does - especially ddof, the quartile interpolation type, skipna and how each tool reads a blank cell." The output changes from bare numbers to an auditable list of
   decisions.
2. Debugging the scope: "What happens to the mean gain if the three blank gains are filled with zeros instead of excluded?" The output changes from 11.00 points on n = 40 completers to 10.23 points on
   n = 43 rows - a different quantity answering a different question.
3. Cross-check: "Recompute Item 4 and the gain interval in Excel formulas (AVERAGE, STDEV.S, QUARTILE.INC) on the same ranges, and compare the sample sizes." Agreement at s = 3.5355 and n = 40
   locates any disagreement in a default, not in the arithmetic.

## Prompt card (fill in the blanks)

> I am [role] who has finished [hand-worked task] and now wants AI only to
> check the arithmetic, using synthetic or approved open data. The files
> are [file: n rows; variables with types, units and missing codes]. My
> question is [quantities and methods, item by item]. Please write R (base
> R) and Python (pandas, numpy) code that prints row counts and missing
> counts first, conditions on the stated denominator, states every default
> (n - 1 divisor / ddof=1, quartile type, missing-value handling and
> scope), and checks [assumptions]. There is no randomness, so no seed is
> needed [or: set seed ...]. Separate results, interpretation and
> assumptions; no causal language. Follow the five-clause prompt contract.
