# Topic 3.6 - Prompts (Prompt -> Code -> Result)

Source file only: students copy every prompt directly from the slides,
where each prompt appears complete in a copy-ready block and is repeated
in the closing "Appendix: Copy-Ready Prompts". The fenced blocks below
match the slide prompt text exactly (plain ASCII text; the matching
prompts/prompt_*.txt files are the listing sources).

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

```text
Is the rainfall skewed? Analyse my data and tell me if it is normal.
```

## Improved prompt (use this)

```text
I am a non-statistics major analysing synthetic teaching data on daily
rainfall in Hong Kong; use only this synthetic data in Copilot (CUHK
account). The file data/rainfall_synthetic.csv has 13 rows and 2
columns: day (integer, 1-13) and rainfall_mm (numeric, millimetres, with
-99 meaning missing). My question is: how unusual is the wettest day,
and what is the shape of the distribution? Use these definitions: z = (x
- xbar)/s, where xbar is the sample mean and s is the sample standard
deviation (divisor n-1); central moments m_k = mean of (x - xbar)^k,
with divisor n; moment skewness g1 = m3 / m2^(3/2); kurtosis b2 = m4 /
m2^2 and excess kurtosis g2 = b2 - 3; also report the adjusted skewness
G1 and adjusted excess kurtosis G2 and state their formulas. Please
write R code (base R only, hand formulas - do not assume extra packages)
and Python code (pandas, numpy, scipy) that: (1) prints the number of
rows, the missing count and the valid n first, and prints the software
versions; (2) computes the mean, median, sample sd, all z-scores, g1,
G1, b2, g2 and G2; (3) checks shape and outliers (mean vs median,
largest z) and warns that a z-score does not imply normality. There is
no randomness, so no seed is needed; say so. Present computed results,
interpretation and assumptions in separate sections, with no causal
language. Follow the five-clause prompt contract pasted above (Topic
1.9).
```

## Follow-up prompts

1. Debugging:

```text
Here is the error message I got: [paste it]. Explain what it means and
give me corrected code, showing what changed.
```

2. Explain the code / defaults:

```text
Explain each line of this code, and tell me what every default does
- especially scale() and sd() in R, and ddof, bias and fisher in
Python. Which of my numbers would change if a default changed?
```

3. Check assumptions:

```text
Check the assumptions: one day has 68 mm. How much do g1 and g2 move if
that day is removed, and what should I report alongside them?
```

4. Cross-check:

```text
Produce a dot plot of the z-scores with 0 marked, in both R and Python
so I can cross-check.
```

## Prompt card (fill in the blanks)

```text
I am a non-statistics major analysing [context] (synthetic/approved open
data only, Copilot CUHK account). The file [file] has [n] rows; [var] is
[type, unit, missing code]. My question is [how unusual is ... / what
shape ...]. Use z = (x - xbar)/s, where xbar is the sample mean and s is
the sample sd (divisor n-1); central moments m_k = mean of (x - xbar)^k,
with divisor n; g1 = m3 / m2^(3/2); excess kurtosis g2 = m4 / m2^2 - 3;
and also report adjusted G1 and G2 with their formulas. Write R (base R,
hand formulas) and Python (pandas, numpy, scipy) code that prints rows,
missing count, valid n and versions first, then the statistics, and
checks shape/outliers (z does not imply normal). No randomness, so no
seed. Separate results, interpretation and assumptions; no causal
language. Follow the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).
```
