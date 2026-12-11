# Topic E2.12 prompts (source only)

## contract

```text
Five-clause prompt contract (Topic 1.4), paste verbatim
before the task prompt:
1. Use only the attached file. Before any analysis,
report the rows and columns you read and the missing
values in each column.
2. Show the code or formula for every number. If you
did not execute code, say so.
3. Separate computed results, interpretation and
assumptions.
4. Do not use causal language unless the design
assigned the treatment. Do not introduce thresholds,
sources or figures that are not in the file or this
prompt.
5. End with three checks a human should perform
before trusting this output.
```

## ordinal_prompt

```text
I am a non-statistics major using Copilot on my CUHK
account. The synthetic file
data/satisfaction_synthetic.csv (scoped: E2_12/satisfaction_synthetic.csv) has 400 rows, one row
per respondent. Variables: y (ordered reply, text
labels SD, D, A, SA in that order from strongly
disagree to strongly agree) and group (text, A is the
current format, B is the redesigned format, 200 rows
each). There are no missing-value codes. The format
was not randomly assigned in this file.
Question: does group B shift satisfaction upward, in
a model that uses the full ordering of the replies?
Write R code (MASS, polr) and Python code (pandas,
statsmodels OrderedModel with logit link) that first
print the row count, the missing cells and the count
table by group and reply. Then fit a
proportional-odds model, group B versus group A.
State in words whether your software models the
probability of a reply at or below each cut or
above each cut, and what a positive coefficient
means. Print the coefficient, its standard
error, the common odds ratio with a Wald 95
percent confidence interval, the three
thresholds, and the predicted category
shares for groups A and B. Also print the three
hand-checkable cut-specific odds ratios, above SD,
above D and above A, and compare them with the common
odds ratio as a proportional-odds check. Keep results,
interpretation and assumptions separate. Use no causal
language, because assignment is not in the file. The
five-clause prompt contract (Topic 1.4) applies, and
it is quoted in full in the appendix of this deck.
There is no randomness, so no seed is
needed. Use synthetic or approved open data only.
```

## ordinal_followups

```text
Follow-up 1 (cross-check the sign): refit the same
proportional-odds model with group A compared with
group B instead. Print the coefficient and the common
odds ratio, and state in one sentence why the sign
changed while the fitted shares did not.
Follow-up 2 (assumption check): fit a separate binary
logistic regression at each of the three cuts, above
SD, above D and above A. Print the three slopes beside
the shared slope from the proportional-odds fit, and
say whether one common odds ratio looks defensible.
Follow-up 3 (interpretation): print the predicted
category shares for group A beside those for group B
and beside the observed shares. Explain why the
common odds ratio is not a ratio of probabilities of
being satisfied.
```

## multinomial_prompt

```text
I am a non-statistics major using Copilot on my CUHK
account. The synthetic file
data/commute_synthetic.csv (scoped: E2_12/commute_synthetic.csv) has 2000 rows, one row per
commuter. Variables: mode (nominal text label, MTR,
bus, walk or taxi, with no order among them) and
rainy (binary number, 1 means a rainy day, 0 means a
dry day, 1000 rows each). There are no missing-value
codes. The weather was observed, not assigned.
Question: how does the choice of mode differ between
rainy and dry days, relative to a named baseline?
Write R code (nnet, multinom) and Python code
(pandas, statsmodels MNLogit) that first print the
row count, the missing cells and the count table by
weather and mode. Then fit a multinomial logit model
with MTR as the baseline category and rainy as the
predictor. Print, for bus, walk and taxi, the rainy
coefficient and its exponential, labelled as a
relative risk ratio against MTR, and print the
predicted mode shares for dry days and for rainy
days. State how each package chooses its baseline
category and in what order it prints the other
categories. Flag the independence of irrelevant
alternatives assumption in one sentence. Keep
results, interpretation and assumptions separate.
Use no causal language about individual commuters
switching modes, because the file does not track the
same people across weather. The five-clause prompt
contract (Topic 1.4) applies, and it is quoted in
full in the appendix of this deck. There is no
randomness, so no seed is needed. Use synthetic or
approved open data only.
```

## multinomial_followups

```text
Follow-up 1 (change the baseline): refit the same
multinomial logit model with walk as the baseline
category instead of MTR. Print the rainy relative
risk ratios against walk and the predicted rainy-day
shares, and state what changed and what did not.
Follow-up 2 (read a ratio of one): the bus relative
risk ratio against MTR is one, yet the bus share
rises on rainy days. Print the dry and rainy shares
for bus and MTR and explain the apparent
contradiction in two sentences.
Follow-up 3 (assumption check): state the independence
of irrelevant alternatives assumption for these four
modes, name a pair of modes that might be close
substitutes, and say what extra data or model you
would want before forecasting a new mode.
```

## transfer_prompt

```text
I am a non-statistics major using Copilot on my CUHK
account. The synthetic file
data/transfer_sleep_synthetic.csv has 300 rows, one
row per student. Variables: y (ordered sleep quality,
text labels poor, fair, good, excellent in that
order) and residence (text, hall or home, 150 rows
each). There are no missing-value codes. Residence
was observed, not assigned.
Question: do students living at home report higher
sleep quality than students in a hall, in a model
that uses the full ordering?
Write R code (MASS, polr) and Python code (pandas,
statsmodels OrderedModel with logit link) that first
print the row count, the missing cells and the count
table by residence and sleep quality. Then fit a
proportional-odds model with home compared with
hall. State in words what a positive coefficient
means in each package. Print the coefficient, its
standard error, the common odds ratio with a Wald 95
percent confidence interval, the three cut-specific
odds ratios, and the predicted category shares for
hall and for home. Explain one default or sign
convention difference between the two languages.
Keep results, interpretation and assumptions
separate, and use no causal language, because
residence was not assigned. The five-clause prompt
contract (Topic 1.4) applies. There is no randomness,
so no seed is needed. Use synthetic or approved open
data only.
```

## prompt_card

```text
Prompt card - Topic E2.12 Ordinal and multinomial
outcomes. I am a non-statistics major using Copilot
on my CUHK account, analysing synthetic or approved
open data in [file] with [n] rows. Variables are
[outcome name, ordered labels in order, or nominal
labels with no order] and [predictor name, type and
coding]; missing codes are [codes or none]; the
predictor was [assigned or observed].
My question is [question]. If the outcome is ordered,
fit a proportional-odds model and state whether the
software models the probability at or below each cut
or above each cut, and what a positive coefficient
means. If the outcome is nominal, fit multinomial
logit with [baseline category] named as the baseline.
Write R code ([MASS polr or nnet multinom]) and
Python code ([statsmodels OrderedModel or MNLogit])
that first print rows, missing cells and the count
table, then print coefficients, odds ratios or
relative risk ratios against the named comparison,
predicted category shares, and the assumption check
that fits the model: cut-specific odds ratios for
proportional odds, or the independence of irrelevant
alternatives caveat for multinomial logit. Name every
default: factor order, baseline choice, threshold
parameterisation and print order. Separate results,
interpretation and assumptions. No causal language
unless the design assigned the predictor. The
five-clause contract (Topic 1.4) applies. Seed only
if randomness is used; otherwise say no seed is
needed.
```
