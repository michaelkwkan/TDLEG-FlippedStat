# Topic 6.5 The normal distribution - prompts and prompt card (source)

Source file only; students copy the prompts from the slides (Part B and
the Copy-Ready Prompts appendix). Paste the five-clause prompt contract
(Spec. v3.5 section 3.3, shown on the "Prompting Skill: Contract First"
slides) into Copilot (CUHK account) first, word for word, then append the
improved prompt. Synthetic or approved open data only.

Code: code/normal_calculations.R, code/normal_calculations.py
(AI-generated code, checked by running; R 4.3.3, Python 3.12.3 /
scipy 1.11.4 / numpy 1.26.4). Verbatim outputs:
outputs/normal_calculations_r.txt, outputs/normal_calculations_python.txt.
Data: data/exam_scores_synthetic.csv (13 rows, -99 = missing).

## Weak prompt (prompts/weak_prompt.txt)

What is the probability of scoring over 78? Analyse my data.

## Improved prompt (prompts/improved_prompt.txt)

I am a non-statistics major analysing synthetic teaching data
about exam scores. The file exam_scores_synthetic.csv has 13
rows and 2 columns: student_id (integer) and score_marks
(numeric, marks, with -99 meaning missing).
My questions are: (1) under the model X ~ N(65, 8^2) marks,
what are P(X > 78) (upper tail), P(57 < X < 73), and the
top-10% cutoff (the 90th percentile, in marks)? (2) For
Binomial(100, 0.5), what are the exact P(X >= 60) and the
normal approximations with the continuity correction at 59.5
and without it? (3) Do the valid scores look normal on a QQ
plot of standardised scores against Phi^-1((i - 0.5)/n)?
Please write R code (base R: pnorm, qnorm, pbinom) and Python
code (pandas, numpy, scipy.stats norm and binom) that prints
the rows read and the missing count first, then the mean, the
standard deviation and every quantity above, stating the tail
direction beside every probability.
There is no randomness, so no seed is needed; say so. Check
the assumptions: state that the normal probabilities are
statements about the model, and report any bend in the QQ
plot. Present computed results, interpretation and
assumptions in separate sections, with no causal language.
Follow the five-clause prompt contract pasted above.

## Follow-up prompts (prompts/followup_prompts.txt)

Debugging: "Here is the error message I got: [paste it].
Explain what it means and give me corrected code, showing
what changed."
Explain the code: "Explain each line, and tell me what every
default argument does - especially lower.tail in R, sf versus
cdf in scipy, and ddof in numpy."
Check assumptions: "The QQ plot bends upwards at the right.
Which of these normal probabilities should I distrust, and
what should I report instead?"
Cross-check: "Plot the shaded upper tail above 78 and the QQ
plot in both R and Python so I can cross-check."

## Prompt card (prompts/prompt_card.txt)

I am a non-statistics major analysing [context]. The file
[file] has [n] rows; [var] is [type, unit, missing code].
Under the model N([mu], [sigma]^2) [unit], what are
P(X > [boundary]) (state the tail), P([a] < X < [b]) and the
[q]th percentile in [unit]? [If discrete: for
Binomial([n], [p]), give the exact probability and the normal
approximation with the continuity correction at
[boundary +/- 0.5].]
Please write R (base R: pnorm, qnorm, pbinom) and Python
(pandas, numpy, scipy.stats norm/binom) code that prints n
and missing counts first, states the tail direction beside
every probability, and checks the shape with a QQ plot.
There is no randomness, so no seed is needed; say so.
Separate results, interpretation and assumptions; no causal
language. Follow the five-clause prompt contract.
