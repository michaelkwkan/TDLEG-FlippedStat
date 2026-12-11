# Topic 10.6 prompts (source only; students copy from slides)

## Weak prompt (do not use)

Fit a line to my data, remove any outliers so the
R-squared looks better, and tell me the slope.

## Improved prompt

You are a statistics tutor helping me check influence
diagnostics in simple linear regression. I am using
Copilot with my CUHK account, and the data are synthetic.

Data: the file data/influence_synthetic.csv has 10 rows
and columns id, x and y. Both x and y are numeric with
no units and no missing-value code. Nine x values lie
between 1 and 5, and one x value equals 12.

Question: fit y on x by least squares and measure how
much each single point influences the fit. Do not delete,
winsorise or downweight any row in the headline fit.

Write runnable code in R (base R only) and in Python
(numpy and pandas only) that does all of the following:
1. Prints the number of rows read and the number of rows
   with missing x or y, before any statistic.
2. Fits the line with an intercept and prints the slope,
   the residual standard deviation s with the n minus 2
   divisor, and R-squared.
3. Prints each row's leverage, internally standardised
   residual and Cook's distance, and checks that the
   leverages sum to 2.
4. Names the most influential row and prints its residual
   and its deletion residual, defined as the residual
   divided by 1 minus its leverage.
5. Refits without that one row as a sensitivity analysis
   only, and tabulates both fits with n, slope, s and
   R-squared side by side.
6. Prints the screening flags 2p/n for leverage and
   4/(n-p) for Cook's distance, with p = 2.

There is no randomness in this calculation, so no seed
is needed; state that in a comment. Keep results,
interpretation and assumptions in separate sections.
Do not use causal language. End by stating what
provenance question would decide whether the flagged
point should be kept, scoped to a subpopulation, or
fixed as a data error, and say clearly that a larger
R-squared after removal is not by itself a reason
to delete the point.

## Follow-up prompts

Follow-up 1 (debug): Here is the error message I got:
[paste it]. Explain what it means, give corrected code,
and show exactly what changed. Did any row get dropped
silently on the way to the headline fit?

Follow-up 2 (explain the defaults): Explain each line of
the R and Python code. In R, what is the difference
between rstandard and rstudent, and which one did you
use? In Python, where did you write the n minus 2
divisor and the leverage formula by hand, and what
would go wrong if I used numpy std with its default
ddof = 0 for s?

Follow-up 3 (check assumptions): Plot the data with both
fitted lines, with and without the most influential
point, and draw an index plot of Cook's distance.
Which point dominates, is any bar truncated or off
scale, and what can these plots not tell me about
whether the point is an error?

Follow-up 4 (cross-check): Recompute Cook's distance for
the most influential row by hand from its standardised
residual and leverage, using D = (r^2 / 2) * h / (1 - h).
Do R and Python agree to three decimals, and do the
leverages sum to 2 in both languages?

## Method-transfer prompt

You are a statistics tutor helping me check influence
diagnostics in simple linear regression. I am using
Copilot with my CUHK account, and the data are synthetic.

Data: the file data/housing_transfer_synthetic.csv has
10 rows and columns id, area_m2 (floor area in square
metres) and price_hkd_million (price in millions of
Hong Kong dollars). There is no missing-value code.
Nine flats have areas between 35 and 92 square metres,
and one penthouse has an area of 240 square metres.

Question: fit price on area by least squares and measure
how much the penthouse influences the fit. Do not delete
any row in the headline fit. Print the row count and
missing count first, then both fits (with and without
the most influential row) with n, slope in HKD million
per square metre, s and R-squared. Print the penthouse
leverage, internally standardised residual, Cook's
distance and deletion residual, check that the leverages
sum to 2, and compare against the flags 2p/n and
4/(n-p) with p = 2. Give runnable R (base R) and Python
(numpy and pandas) code. There is no randomness, so no
seed is needed. Keep results, interpretation and
assumptions separate, use no causal language, and end
with the provenance question that would decide keep,
scope or fix for the penthouse.

## Prompt card

PROMPT CARD: OUTLIERS, LEVERAGE AND INFLUENCE
1. Name the file, rows, variables, units and any
   missing-value code. Print n and missing first.
2. Say: fit with an intercept; do NOT delete, winsorise
   or downweight any row in the headline fit.
3. Ask for leverage, internally standardised residuals
   and Cook's distance for every row; check leverages
   sum to p (= 2 here).
4. Ask for the deletion residual of the most
   influential row: residual / (1 - leverage).
5. Ask for a sensitivity refit without that row, and a
   table of both fits: n, slope, s, R-squared.
6. Ask for the flags 2p/n and 4/(n-p), labelled as
   screening rules, not tests and not verdicts.
7. Require runnable R and Python code, results /
   interpretation / assumptions kept separate, and no
   causal language.
8. End with provenance: error (fix and document),
   different population (scope the claim), or genuine
   extreme (keep and report sensitivity). A bigger
   R-squared after removal never justifies deletion.
