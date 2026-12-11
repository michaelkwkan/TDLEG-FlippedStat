# Topic 5.3 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Every prompt
below is reproduced copy-ready on the slides and in the appendix at the end
of the deck; students copy from the slides, not from this file.

## Weak prompt (do not use)

Is the 30% rain forecast right? Analyse my data and prove it.

It names no file, no variable, no coding and no method, and it asks for a
proof that no finite record can give — so the tool must guess, and its
guess cannot be checked.

## Five-clause contract (paste first, from Topic 1.4 (revisited in Topic 1.9))

1. Use only the attached file. Before any analysis, report the
rows and columns you read and the missing values in each
column.
2. Show the code or formula for every number. If you did not
execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the
treatment. Do not introduce thresholds, sources or figures
that are not in the file or this prompt.
5. End with three checks a human should perform before
trusting this output.

## Improved prompt (use this, after the contract)

I am a non-statistics major analysing a synthetic teaching
record of Hong Kong rain forecasts. The file
t5_3_forecast_synthetic.csv has 200 rows and 2 columns:
forecast_pct (numeric, percent, 30 on every row) and rained
(integer code, 1 = rain fell, 0 = no rain; missing values
would be blank or NA, and none are expected). My question is:
how often did it rain on these 30%-forecast days, what is the
complementary proportion, and do the numbers obey the
probability axioms? Please write R code (base R) and Python
code (pandas) that: (1) prints the number of rows and the
missing count first; (2) checks that the forecast is constant
and that rained takes only the values 0 and 1; (3) computes
the rainy and dry counts and proportions (the proportion is
the mean of the 0/1 indicator), checks that they sum to 1, and
computes the complement of 0.30 and the reciprocal 1/0.30 for
comparison; (4) checks three quoted assignments against the
axioms: a die with probabilities 0.1, 0.1, 0.1, 0.1, 0.1, 0.5,
four exhaustive outcomes quoted at 0.3 each, and two-sided
quotes of 0.6 for rain and 0.6 for no rain. There is no
randomness, so no seed is needed; say so. Present computed
results, interpretation and assumptions in separate sections.
Do not claim that the forecast is proved or refuted, and use
no causal language: calibration is a claim about many similar
days under stable conditions. Follow the five-clause prompt
contract pasted above.

## Follow-up prompts

1. Debugging: "The mean came back as NA in R. Here is my code
and the output: [paste them]. Explain what NA means here and
give me corrected code, showing what changed."
2. Explain the code: "Explain each line of this code, and tell
me what every default argument does, especially how R mean()
and pandas .mean() treat missing values, and why the rained ==
0 average works in R."
3. Check assumptions: "Does an observed frequency of 0.27 show
that the 30% forecasts were well calibrated? What else would
you need to know, and what plot would you draw to
cross-check?"

The debugging follow-up changes the output from a silent failure to an
explained missing-value check you can re-run. The explain-the-code
follow-up is how the na.rm versus skipna difference surfaces. A good
answer to the check-assumptions follow-up asks for many more forecast
days at several forecast values and refuses the word "proved".

## Prompt card (fill in the blanks)

I am a non-statistics major analysing [context]. The file
[file] has [n] rows; [event_var] is coded [1 = event, 0 = no
event, missing code] and [forecast_var] is [type, unit]. My
question is [how often did the event occur, and what is the
complementary proportion?]. Please write R (base R) and Python
(pandas) code that prints n and missing counts first, checks
the coding, then computes the event and complement counts and
proportions, checks that they sum to 1, and tests any quoted
probabilities against the axioms (non-negative, summing to 1).
There is no randomness, so no seed is needed. Separate
results, interpretation and assumptions; no causal or proof
language. Follow the five-clause prompt contract.
