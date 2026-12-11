# Topic 3.5 - Prompts (Prompt -> Code -> Result)

Source file only: students copy every prompt directly from the slides,
where each prompt appears complete in a copy-ready block and is repeated
in the closing "Appendix: Copy-Ready Prompts". The fenced blocks below
match the slide prompt text exactly (plain ASCII text; the matching
prompts/prompt_*.txt files are the listing sources).

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

```text
Which bus route is more reliable? Work out the spread of my data.
```

## Improved prompt (use this)

```text
I am a non-statistics major analysing synthetic teaching data about
spread. The file bus_routes_synthetic.csv has 22 rows and 2 columns:
route (categorical: A, B) and trip_min (numeric, minutes, ratio scale,
with -99 meaning missing). The file eight_values.csv has 8 rows: id
(integer) and value (numeric, unitless). The file scores_synthetic.csv
has 10 rows: group (categorical: group1, group2) and score_marks
(numeric, marks). My questions are: (1) for the eight values, what are
the range, IQR, sample variance and sample standard deviation, and how
do they differ from the divide-by-n versions? (2) Which bus route is
more variable in absolute terms, and which in relative terms? (3) Do the
two score groups, which share a mean, differ in spread? Please write R
code (base R) and Python code (pandas, numpy, statistics) that: (1)
prints the number of rows, the missing count and the valid n first,
before any statistic; (2) computes, for each dataset or group, the mean,
median, range, IQR with the quartile definition stated explicitly,
sample variance and standard deviation dividing by n-1, the divide-by-n
standard deviation for comparison, and the coefficient of variation; (3)
for each bus route also computes mean + 2s as a planning buffer; (4)
checks shape by comparing mean and median, and states whether the
coefficient of variation is legitimate (ratio scale, mean well away from
zero). There is no randomness, so no seed is needed; say so. Present
computed results, interpretation and assumptions in separate sections,
with no causal language: these are synthetic, non-randomised trips, so
nothing here shows that a route causes delay. Follow the five-clause
prompt contract pasted above.
```

## Follow-up prompts

1. Debugging:

```text
Here is the error message I got: [paste it]. Explain what it means and
give me corrected code, showing what changed.
```

2. Explain the code / defaults:

```text
Explain each line of this code, and tell me what every default argument
does - especially the divisor in R var()/sd(), ddof in numpy std()
versus pandas .std(), and the quartile type in R quantile() versus
method = "exclusive" in Python statistics.quantiles().
```

3. Check assumptions:

```text
Check the assumptions: is the 68%/95% rule of thumb fair for these
distributions, and is the coefficient of variation legitimate for each
variable? What else should I report if the data are skewed?
```

4. Cross-check:

```text
Produce a dot plot of trip_min by route with the mean and mean +/- s
marked, in both R and Python so I can cross-check.
```

## Prompt card (fill in the blanks)

```text
I am a non-statistics major analysing [context]. The file [file] has [n]
rows; [var1] is [type, unit, missing code] and [group var] is
[categories]. My question is [absolute spread / relative spread / which
group is more variable]. Please write R (base R) and Python (pandas,
numpy, statistics) code that prints rows, missing counts and valid n
first, then computes mean, median, range, IQR (quartile definition
stated), sample variance and SD dividing by n-1, the divide-by-n SD for
comparison, and CV, and checks shape (mean vs median) and whether CV is
legitimate (ratio scale, mean away from zero). No randomness, so no seed
is needed; say so. Separate results, interpretation and assumptions; no
causal language. Follow the five-clause prompt contract.
```
