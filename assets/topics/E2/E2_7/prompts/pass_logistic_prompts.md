# Topic E2.7 prompts (source only; students copy from the PDF appendix)

Paste the five-clause prompt contract (Topic 1.4) first, then the improved
prompt. Synthetic or approved open data only; Copilot CUHK account.

## Weak prompt (do not use)

Does attending tutorials help students pass? Analyse this data and tell me
how much more likely they are to pass.

## Improved prompt (copy-ready, parts 1 and 2 as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset about
passing a university module. The file 'pass_synthetic.csv' has 240 rows and
3 columns: 'hours' (study hours per week, numeric), 'tutorial' (1 if the
student attends tutorials, 0 if not, so 0 is the reference level) and
'pass' (1 if the student passes, 0 if not); there are no missing-value
codes. Tutorial attendance was chosen by the students, not assigned, so
this is observational. My question is: how is the probability of passing
associated with study hours and tutorial attendance?

Please write R code (base R, MASS for profile intervals) and Python code
(pandas, statsmodels) that fits a logistic regression of pass on hours and
tutorial and: (1) prints the number of rows, missing cells and the
tutorial-by-pass counts first; (2) prints coefficients, standard errors, z
statistics, p-values and AIC; (3) prints odds ratios with 95 percent
confidence intervals, naming the method each time - Wald intervals in both
languages and profile-likelihood intervals in R; (4) prints predicted
probabilities at hours 2, 6 and 10 for both tutorial values, and a 95
percent interval for the predicted probability at hours 6 built on the
log-odds scale and then transformed. State the reference level, state
whether the intercept is added automatically or explicitly, and state what
type of prediction each function returns. There is no randomness, so no
seed is needed. Present computed results, interpretation and assumptions in
separate sections. Never convert an odds ratio into a probability or
'likelihood' statement, and use no causal language, because attendance was
not assigned. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it
means and give me corrected code, showing what changed - and check whether
the intercept was included and whether the tutorial reference level is 0.'
2. 'Explain each line of this code, and tell me what every default argument
does - especially R confint versus confint.default, the statsmodels
intercept, and predict type link versus response.'
3. 'Check the assumptions: is there any sign of separation, are the Wald and
profile-likelihood intervals close, and what would a large gap between them
warn about? Set and state a seed if any check uses randomness.'
4. 'Plot the fitted probability against hours for both tutorial values, in
both R and Python so I can cross-check, and mark the predicted
probabilities at hours 2, 6 and 10.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader
would accept, reporting odds ratios as odds, giving predicted
probabilities, and using no causal verb.'

## Method-transfer prompt (copy-ready, parts 1 and 2 as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset about
submitting coursework on time. The file 'transfer_ontime_synthetic.csv' has
200 rows and 3 columns: 'planning' (planning hours per week, numeric),
'reminder' (1 if the student uses deadline reminders, 0 if not, so 0 is the
reference level) and 'ontime' (1 if the coursework is submitted on time, 0
if not); there are no missing-value codes. Reminder use was chosen by the
students, not assigned, so this is observational. My question is: how is
the probability of submitting on time associated with planning hours and
reminder use?

Please write R code (base R, MASS for profile intervals) and Python code
(pandas, statsmodels) that fits a logistic regression of ontime on planning
and reminder and: (1) prints the number of rows, missing cells and the
reminder-by-ontime counts first; (2) prints coefficients, standard errors,
z statistics, p-values and AIC; (3) prints odds ratios with 95 percent
confidence intervals, naming the method each time - Wald intervals in both
languages and profile-likelihood intervals in R - and names one default
that differs between R and Python; (4) prints predicted probabilities at
planning 1, 3 and 5 for both reminder values. State the reference level and
whether the intercept is added automatically or explicitly. There is no
randomness, so no seed is needed. Present computed results, interpretation
and assumptions in separate sections, finish with a one-sentence C.R.O.S.S.
audit, never convert an odds ratio into a probability statement, and use no
causal language. Follow the five-clause prompt contract pasted above.

## Prompt card (copy-ready, parts 1 and 2 as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset about
[outcome context]. The file '[file]' has [rows] rows and [columns] columns:
'[continuous]' ([definition and units], numeric), '[binary]' (1 if
[condition], 0 if not, so 0 is the reference level) and '[outcome]' (1 if
[event], 0 if not); missing codes are [codes/none]. [State whether the
binary variable was assigned or chosen, so the design is experimental or
observational.] My question is: how is the probability of [event]
associated with [continuous] and [binary]?

Please write R code (base R, MASS for profile intervals) and Python code
(pandas, statsmodels) that fits a logistic regression of [outcome] on
[continuous] and [binary] and: (1) prints the number of rows, missing cells
and the [binary]-by-[outcome] counts first; (2) prints coefficients,
standard errors, z statistics, p-values and AIC; (3) prints odds ratios
with 95 percent confidence intervals, naming the method each time - Wald
intervals in both languages and profile-likelihood intervals in R; (4)
prints predicted probabilities at [grid values] for both [binary] values,
and a 95 percent interval for one predicted probability built on the
log-odds scale and then transformed. State the reference level, state
whether the intercept is added automatically or explicitly, and state what
type of prediction each function returns. State whether randomness is used,
and set a seed if it is. Present computed results, interpretation and
assumptions in separate sections. Never convert an odds ratio into a
probability or 'likelihood' statement, and use causal language only if the
design assigned the treatment. Follow the five-clause prompt contract
pasted above.
