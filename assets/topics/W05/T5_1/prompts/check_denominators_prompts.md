# Topic 5.1 prompts: checking Item 7 denominators by code

Source only: students copy the prompts from the slides (main Part B
frames and the Copy-ready prompts appendix), not from this file.
Use Copilot with your CUHK account. Synthetic or approved open data only.
Attempt the pre-check without AI first; use this only after submission.
The plain-text listings on the slides are prompts/weak_prompt.txt,
prompts/improved_prompt.txt, prompts/followup_prompts.txt and
prompts/prompt_card.txt, reproduced verbatim below.

## Weak prompt (do not use)

The test is 90% accurate, so what is the chance a positive
person has the condition?

It repeats the advertisement's mistake in Item 9: it names no denominator, so
the tool can only swap the conditionals back at you.

## Improved prompt (paste after the five-clause prompt contract, Topic 1.4; revisited in Topic 1.9)

I am a FlippedStat student who has just submitted the Block B
pre-check and wants to check Item 7 by code. The file
screening_counts_synthetic.csv (synthetic data) has 4 rows and
3 columns: condition (text: yes/no), result (text:
positive/negative) and count (integer number of people; no
missing-value code, report any blanks). The four counts are
18, 2, 98 and 882, so n = 1,000 people. My question is: what
are the prevalence, P(positive | condition), the
false-positive rate and P(condition | positive), each shown as
a count over its denominator? Please write R code (base R) and
Python code (pandas) that: (1) prints the number of rows, the
missing count and the total n first; (2) extracts the four
cells by their labels, not by row position; (3) prints each
probability as numerator/denominator = value. Check the
assumption that the four cells are exhaustive and sum to n.
There is no randomness, so no seed is needed; say so. Present
computed results, interpretation and assumptions in separate
sections, and use no causal language, because these counts
describe one screened group. Follow the five-clause prompt
contract pasted above.

Shipped code: `code/check_denominators.R`, `code/check_denominators.py`.
Verbatim outputs: `outputs/check_denominators_r.txt`,
`outputs/check_denominators_python.txt` (versions printed in the outputs).

## Follow-up prompts

1. Explain the code: "Explain each line, and state in words
which group forms the denominator of each of the four
probabilities."
2. Check the assumption: "Verify that the four cells are
exhaustive, that they sum to n = 1,000, and that no cell was
selected by row position. What would change if one count were
blank?"
3. Cross-check and refuse: "An advertisement claims that a 90%
detection rate means a positive person has a 90% chance of
having the condition. Using only these counts, list what is
wrong with that sentence and what extra evidence a real claim
would need, without inventing numbers."

## Prompt card (fill in the blanks and reuse)

I am a [role] checking [item/claim] in [context]. The file
[file] (synthetic data) has [n rows]; [var1] is [type,
values], [var2] is [type, values] and [count] is [integer
people, missing code]. My question is [both conditionals, each
as count over denominator]. Please write R (base R) and Python
(pandas) code that prints rows, missing counts and total n
first, extracts cells by label, and checks that the cells sum
to n. There is no randomness, so no seed is needed; say so.
Separate results, interpretation and assumptions; no causal
language unless the design supports it. Follow the five-clause
prompt contract.
