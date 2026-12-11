# E2.2 prompts (source only; students copy from slides)

## Prompt 1

```text
I am a non-statistics major analysing a synthetic cross-sectional survey. The file e2_commute_synthetic.csv has 240 rows and variables residence (hall/home, nominal), mode (MTR/bus/walk, nominal), satisfaction (ordinal 1-5) and late (binary 0/1, 1 = late); there are no missing-value codes. Question: how should each response type be summarised? Please write R code (base R) and Python code (pandas) that first print the number of rows and missing cells, then give the proportion late with its denominator, the full satisfaction distribution with cumulative counts, median category and share scoring 4-5, any mean of satisfaction codes labelled as a mean of codes, and counts for mode with no mean of mode codes. Give computed results, interpretation and assumptions in separate sections, with no causal language. Name every default you use. There is no randomness, so no seed is needed. The five-clause prompt contract (Topic 1.4) applies.
```

## Prompt 2

```text
I am a non-statistics major analysing a synthetic cross-sectional survey. The file e2_commute_synthetic.csv has 240 rows and variables residence (hall/home, nominal), mode (MTR/bus/walk, nominal), satisfaction (ordinal 1-5) and late (binary 0/1); there are no missing-value codes, and neither margin was fixed by the design. Question: how does commute mode differ by residence? Please write R code (base R) and Python code (pandas) that first print the number of rows and missing cells, then give the residence-by-mode counts, the ROW percentages within residence, and separately the COLUMN percentages within mode, each labelled with its conditioning direction. Then show, for cells 30/170 versus 50/150, how doubling the event column changes the two risks and risk ratio but not the odds ratio. Give computed results, interpretation and assumptions in separate sections, with no causal language. Name every default you use. There is no randomness, so no seed is needed. The five-clause prompt contract (Topic 1.4) applies.
```

## Prompt 3

```text
I am a non-statistics major analysing [synthetic/open] data in [file], with [n] rows; [var1] is [binary/nominal/ordinal/count, unit], [var2] is [type/unit], missing codes are [codes/none], and the sampling scheme fixed [group sizes / outcome counts / only n]. My question is [question]. Please write R code (base R) and Python code (pandas) that first print rows and missing cells, then give counts and percentages conditioned on [rows/columns, named explicitly], summaries that respect each response type (no mean of nominal codes; ordinal distribution and median category before any mean of codes; counts divided by exposure), and only the summaries my sampling scheme can estimate (odds ratio only if outcome-sampled). Give results, interpretation and assumptions separately, with no causal language unless the design supports it. Name every default. There is no randomness, so no seed is needed [or: set seed ...]. The five-clause prompt contract (Topic 1.4) applies.
```
