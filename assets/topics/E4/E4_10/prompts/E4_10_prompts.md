# Topic E4.10 prompts (source files; students copy from the slides)

## Five-clause prompt contract (Topic 1.4, verbatim)

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.
```

## Weak prompt (do not use)

```text
Find the best product bundles in this basket data and tell me
which promotion will raise sales the most.
```

## Improved prompt

```text
You are helping with a FlippedStat lab on association rules.
Use Copilot on my CUHK account. The attached file is synthetic
teaching data, which is the only data you may use.
First paste and follow the five-clause contract from Topic 1.4
exactly as written; do not paraphrase it.
File: baskets_synthetic.csv, 200 rows, 5 columns, in
transaction (time) order. One row is one basket.
Variables, all 0/1 indicators with no missing-value codes:
milk_tea, pineapple_bun, egg_tart, instant_noodles, xo_sauce.
Missing values are empty cells. Print the number of rows and
the missing count in each column before any mining, and print
the item count of every column.
Question: which directed single-item rules pass my thresholds?
Method: count every directed rule A -> B by hand from the 0/1
columns. Support is the count of both items divided by 200.
Confidence is the count of both divided by the count of A.
Lift is support divided by the product of the two item rates.
My thresholds, chosen before seeing output: support at least
0.05 and confidence at least 0.5, both inclusive. Flag any
rule whose both-count is under 20. Sort kept rules by lift,
then support, then rule name, and report the raw both-count
beside every proportion so I can recompute it.
Write runnable code in R (base R only) and in Python (pandas
only). Do not assume arules or mlxtend is installed; if you
use a package, name it and state its default thresholds.
There is no randomness, so no seed is needed. Keep results,
interpretation and assumptions in separate sections. Do not
call any rule causal and do not price a promotion: these are
observational baskets. End with three checks I should do.
```

## Follow-up 1

```text
Follow-up: rerun the same counting with the support
threshold lowered to 0.04, confidence still at least 0.5.
Which extra rule appears, what is its both-count, and why
did my original threshold exclude it? Do not recommend it
for a promotion without discussing its support count.
```

## Follow-up 2

```text
Follow-up: one kept rule is pineapple_bun -> instant_noodles
with confidence 0.50. Compare that confidence with the
overall instant_noodles base rate and with its lift. Explain
why a rule can pass a confidence threshold and still show
no association, and state both directions of tea and bun.
```

## Follow-up 3 (holdout)

```text
Follow-up: the file is in transaction order. Split it into
the first 100 rows and the second 100 rows, and recompute
milk_tea -> pineapple_bun in each half: item counts,
both-count, support, confidence and lift. Does the rule
survive the split, and what range should I quote instead
of the pooled confidence? Use no causal language.
```

## Method-transfer prompt

```text
You are helping with a FlippedStat lab on association rules.
Use Copilot on my CUHK account. The attached file is synthetic
teaching data, which is the only data you may use.
First paste and follow the five-clause contract from Topic 1.4
exactly as written; do not paraphrase it.
File: library_synthetic.csv (scoped: E4_10/library_synthetic.csv), 120 rows, 3 columns. One row is
one library loan basket.
Variables, all 0/1 indicators with no missing-value codes:
statistics_textbook, highlighter, notebook. Missing values
are empty cells. Print the number of rows and the missing
count in each column before any mining, and print the item
count of every column.
Question: which directed single-item rules pass my thresholds
in this new setting, and which of them show no association?
Method: count every directed rule A -> B by hand from the 0/1
columns, with support, confidence and lift defined as in the
basket lab. My thresholds, chosen before seeing output:
support at least 0.10 and confidence at least 0.5, both
inclusive. Sort kept rules by lift, then support, then rule
name, and report the raw both-count beside every proportion.
Write runnable code in R (base R only) and in Python (pandas
only). Do not assume arules or mlxtend is installed; if you
use a package, name it and state its default thresholds.
There is no randomness, so no seed is needed. Explain any
difference between the R and Python outputs, including the
inclusive threshold boundary. Keep results, interpretation
and assumptions separate, use no causal language, and end
with a one-sentence C.R.O.S.S. audit of your own output.
```

## Prompt card

```text
Prompt card: association rules
1. Paste the five-clause contract (Topic 1.4) word for word.
2. Name the file, n, basket definition, items, 0/1 coding,
   missing codes; print rows, missing counts, item counts.
3. State support and confidence thresholds before mining,
   inclusive or not: they are your decisions, not defaults.
4. Demand raw both-counts beside support, confidence, lift,
   and both directions of every rule you quote.
5. Flag small both-counts; report lift with support, always.
6. Name packages and their default thresholds, or count by
   hand in base R and pandas. No randomness, no seed needed.
7. Validate on holdout baskets; quote a range, not a point.
8. Forbid causal and promotion-effect language; separate
   results, interpretation and assumptions (C.R.O.S.S.).
```
