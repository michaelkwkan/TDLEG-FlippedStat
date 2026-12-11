# Topic 5.5 Addition law - prompts (style v1.4)

Source only: students copy the prompts from the slides (main Part B
frames and the Copy-ready prompts appendix), not from this file.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
The plain-text listings on the slides are prompts/weak_prompt.txt,
prompts/improved_prompt.txt, prompts/followup_prompts.txt and
prompts/prompt_card.txt, reproduced verbatim below.

## Weak prompt (do not use)

What percentage of students joined a club? Analyse my data.

It names no file, no variables, no missing-value code and no method, so the
tool must guess - and adding 40% + 35% + 30% is exactly the guess that
produces the impossible 105%.

## Improved prompt (use this)

I am a non-statistics major analysing synthetic teaching data
about student club membership. The file clubs_synthetic.csv
has 100 rows and 4 columns: student_id (integer), and club_a,
club_b, club_c (each 0/1, where 1 means the student joined
that club; missing values would be coded -99). My question is:
what proportion of students joined at least one club, and what
proportion joined none? Please write R code (base R) and
Python code (pandas) that: (1) prints the number of rows and
the missing count first; (2) computes the three single counts,
the three pairwise overlap counts and the triple count; (3)
applies inclusion-exclusion for three events and cross-checks
it with a direct row count; (4) reports the naive sum of the
single proportions and the union bounds. There is no
randomness, so no seed is needed; say so. Present computed
results, interpretation and assumptions in separate sections,
with no causal language. Follow the five-clause prompt
contract pasted above.

Shipped code: `code/clubs_union.R`, `code/clubs_union.py` (AI-generated code,
checked by running: R 4.3.3, Python 3.12.3). Verbatim outputs:
`outputs/clubs_union_r.txt`, `outputs/clubs_union_python.txt`.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it].
Explain what it means and give me corrected code, showing what
changed."
2. Explain the code: "Explain each line of this code, and tell
me what every default argument does, especially na.strings in
R and na_values in pandas, and how each language sums a 0/1
column."
3. Check assumptions: "Are these three events mutually
exclusive? What would go wrong if I simply added the three
proportions?"
4. Cross-check: "Draw a bar chart of the eight Venn-region
counts in both R and Python so I can cross-check that they sum
to 100."

## Prompt card (fill in the blanks and reuse)

I am a non-statistics major analysing [context]. The file
[file] has [n] rows; [event A], [event B] and [event C] are
0/1 columns (1 = event occurred; missing coded [code]). My
question is: what proportion had at least one of these events,
and what proportion had none? Please write R (base R) and
Python (pandas) code that prints n and the missing count
first, then computes the single, pairwise and triple counts,
applies inclusion-exclusion, cross-checks with a direct row
count, and reports the naive sum and the union bounds.
Separate results, interpretation and assumptions; no causal
language. Follow the five-clause prompt contract.
