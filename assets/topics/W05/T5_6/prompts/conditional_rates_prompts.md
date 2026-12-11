# Topic 5.6 - Prompts (Prompt -> Code -> Result)

Source only: students copy the prompts from the slides (main Part B
frames and the Copy-ready prompts appendix), not from this file.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
The plain-text listings on the slides are prompts/weak_prompt.txt,
prompts/improved_prompt.txt, prompts/followup_prompts.txt and
prompts/prompt_card.txt, reproduced verbatim below.

## Weak prompt (do not use)

What is the probability of being late? Analyse my commute
data.

It names no file, no variables and no conditioning group, so the tool must
guess the denominator - and may report P(late | MTR) when you needed
P(MTR | late), or add a causal claim about travel mode.

## Improved prompt (use this)

I am a non-statistics major studying conditional probability
with synthetic teaching data about a rainy-morning commute.
The file cuhk_commute_synthetic.csv has 2 rows and 3 columns:
mode (categorical: MTR, Bus/minibus), late (count of students
arriving late) and on_time (count arriving on time); there are
no missing values and no missing-value code. My question is:
what are P(late | MTR), P(late | Bus/minibus), P(late) and
P(MTR | late), each as a count divided by its named
denominator? Please write R code (base R) and Python code
(pandas) that: (1) prints the number of rows and the missing
count first; (2) prints the table, row totals, column totals
and grand total; (3) computes the two row-conditional late
rates, the overall late rate, a total-probability check
(share-weighted average of the row rates), and the reversed
conditional P(MTR | late). There is no randomness, so no seed
is needed; say so. Present computed results, interpretation
and assumptions in separate sections, with no causal language:
do not claim that travel mode causes lateness, and do not
describe these synthetic counts as real CUHK or MTR figures.
Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it].
Explain what it means and give me corrected code, showing what
changed."
2. Explain the code: "Explain each line of this code, and tell
me what every default argument does, especially row/column
orientation in R matrices and axis in pandas. Which line
divides by the row total, and which by the column total?"
3. Check assumptions: "What would I need before claiming that
one mode makes students late, rather than describing this
table? What else should I report?"
4. Cross-check: "Produce a bar chart of the late rate in each
row, with the overall rate marked, in both R and Python so I
can cross-check the denominators."

## Prompt card (fill in the blanks)

I am a non-statistics major studying conditional probability
in [context]. The file [file] has [n] rows; [row variable] is
[type, levels] and [column counts] are [type, unit, missing
code]. My question is: what are P([event] | [group 1]),
P([event] | [group 2]), P([event]) and the reversed
conditional P([group 1] | [event]), each as a count divided by
its named denominator? Please write R (base R) and Python
(pandas) code that prints n and missing counts first, then the
table, row, column and grand totals, the row-conditional
rates, the overall rate, a total-probability check, and the
reversed conditional. No randomness, so no seed is needed (say
so if true). Separate results, interpretation and assumptions;
no causal language. Follow the five-clause prompt contract.
