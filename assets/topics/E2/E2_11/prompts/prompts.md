# Topic E2.11 prompts (source only)

## poisson_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/shuttle_synthetic.csv has 2 rows, one
for dry periods and one for rainy periods. Variables: count
(delay incidents, a count), trips_k (exposure in thousands of
trips, numeric), rainy (1 for rainy, 0 for dry). There are no
missing-value codes. The periods were observed, not assigned.
Question: compare the delay rate per 1000 trips in rainy and
dry periods, with exposure handled correctly.
Write R code (base R, glm) and Python code (pandas, numpy,
statsmodels) that first print the number of rows, the missing
cells and the data. Then fit Poisson regression of count on
rainy with an offset equal to the log of trips_k: in R put the
offset inside the formula, in Python pass it as the offset
argument. Print both coefficients and standard errors, the
rate ratio for rainy versus dry, and its 95 percent Wald
confidence interval. Also print the residual degrees of
freedom and the deviance, and state whether dispersion can
be estimated from 2 rows. Never compare the raw counts
without exposure. Keep results, interpretation and
assumptions separate. Use no causal language, because the
periods were observed. The five-clause prompt contract
(Topic 1.9) applies. There is no randomness, so no seed is
needed. Use synthetic or approved open data only.
```

## followups_offset

```text
Follow-up 1 (the trap): Refit the shuttle model in R and
Python without the offset. Report the exponentiated rainy
coefficient and explain in one sentence why it is not a
rate ratio.
Follow-up 2 (units): Refit with exposure measured in trips
instead of thousands of trips. Report which coefficient
changes, by how much, and confirm that the rate ratio is
unchanged.
Follow-up 3 (prediction): Using the offset model, predict
the expected number of incidents in 200 thousand dry trips
and in 200 thousand rainy trips, and state the assumption
that the rates stay the same.
```

## dispersion_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/stations_synthetic.csv has 10 rows,
one per station. Variables: station (ID 1 to 10), count
(incident count), exposure (the same exposure unit for every
station, so every value is 1). There are no missing-value
codes. The stations were observed, not assigned to anything.
Question: do these counts vary more than a Poisson model
allows, and what should replace the Poisson standard errors?
Write R code (base R glm, plus MASS for glm.nb) and Python
code (pandas, numpy, statsmodels) that first print the
number of rows, the missing cells and the counts. Then fit
an intercept-only Poisson model with an offset equal to the
log of exposure. Print the mean, the sample variance, the
Pearson chi-square statistic, its degrees of freedom, the
dispersion estimate phi, the deviance and deviance divided
by degrees of freedom. Refit as quasi-Poisson and print the
intercept, its standard error and the dispersion. Refit as
negative binomial and print the intercept, its standard
error and the dispersion parameter, naming whether it is
theta or alpha. Do not delete any station. Keep results,
interpretation and assumptions separate, and use no causal
language. The five-clause prompt contract (Topic 1.9)
applies. There is no randomness, so no seed is needed. Use
synthetic or approved open data only.
```

## followups_dispersion

```text
Follow-up 1 (sensitivity): Refit the station model without
the station whose count is 18. Report the new mean, Pearson
chi-square and phi, and say whether deleting that station
would be justified.
Follow-up 2 (tail check): Under a Poisson distribution with
mean 7, how many of 10 stations are expected to have a
count of exactly 12, and exactly 18? Also give the
probability of a count of 12 or more.
Follow-up 3 (remedy choice): Compare the quasi-Poisson and
negative binomial standard errors for the intercept, and
state one thing each model gives that the other does not.
```

## transfer_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/transfer_printers_synthetic.csv has
12 rows, one per building. Variables: building (ID 1 to 12),
count (printer jams, a count), pages_k (exposure in
thousands of pages printed, numeric), new_printer (1 for a
new printer, 0 for an old printer). There are no
missing-value codes. Buildings were observed with the
printers they already had, not assigned new printers.
Question: compare the jam rate per 1000 pages for new and
old printers, and check whether the counts are overdispersed.
Write R code (base R, glm) and Python code (pandas, numpy,
statsmodels) that first print the number of rows and the
missing cells. Then fit Poisson regression of count on
new_printer with an offset equal to the log of pages_k.
Print both coefficients and standard errors, the rate ratio
for new versus old, the Pearson chi-square statistic, its
degrees of freedom and phi. Refit as quasi-Poisson and
print the standard errors and the 95 percent Wald interval
for the rate ratio. Keep results, interpretation and
assumptions separate. Use no causal language, because
printers were not assigned. The five-clause prompt contract
(Topic 1.9) applies. There is no randomness, so no seed is
needed. Use synthetic or approved open data only.
```

## prompt_card

```text
Prompt card - Topic E2.11 Counts and rates
I am a non-statistics major using Copilot on my CUHK account,
analysing synthetic or approved open data in [file] with
[n] rows. Variables are [count name], [exposure name and
unit] and [group or predictor name]; missing codes are
[codes]; groups were [assigned / observed].
My question is the rate per [exposure unit] in each group,
the rate ratio, and whether the counts are overdispersed.
Write R code (base R glm, MASS for glm.nb) and Python code
(pandas, numpy, statsmodels) that first print rows and
missing cells, then fit Poisson regression of the count on
the predictor with an offset equal to the log of exposure
(inside the R formula, as the Python offset argument).
Print coefficients, standard errors, the exponentiated
coefficient as a rate ratio with a 95 percent Wald interval,
the residual degrees of freedom, the Pearson chi-square
statistic and phi. If phi is well above 1, refit as
quasi-Poisson and as negative binomial, naming theta in R
and alpha in Python. Never compare raw counts when exposure
differs, and never delete awkward rows silently. Separate
results, interpretation and assumptions. No causal language
unless groups were assigned. Five-clause contract
(Topic 1.9) applies. Seed only if randomness is used;
otherwise say no seed is needed.
```
