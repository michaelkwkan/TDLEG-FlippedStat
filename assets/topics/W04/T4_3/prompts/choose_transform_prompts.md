# Topic 4.3 (4.3.2) - Prompts: Choosing a Transformation

Source copy only: students copy every prompt complete from the slides (body and Copy-ready prompts appendix). Synthetic teaching data only; Copilot on the CUHK account, after the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).

## Weak prompt (do not use)

> My counts have zeros. Just add 1 and log them, OK?

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data. The file returns_synthetic.csv has 24 rows: day (integer) and returns_per_day (count per day, ratio scale, zeros are real values, no missing-value code). Question: is a log transformation defensible with zeros present, and how sensitive is it to the added constant c in log10(x + c) for c = 0.1, 1, 10? Also check a doubling colony (3, 6, 12, 24, 48 thousand cells hourly) on a log2 scale. Method: count zeros first, compare sqrt(x) with log10(x + c), report the 0-vs-10 gap for each c. Please write R code (base R) and Python code (pandas, numpy) that prints rows, missing counts and valid n first; states the log base explicitly everywhere; checks the domain and the shape before and after transforming; and separates computed results, interpretation and assumptions. There is no randomness, so no seed is needed; say so. No causal language: these are synthetic teaching data. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Check assumptions: "What share of zeros would make you model the zeros separately instead of transforming?" A good answer names a threshold and a two-part analysis, rather than defending $\log_{10}(x+1)$ by habit.
2. Sensitivity: "Redo the analysis with c = 0.5 and c = 2. Which conclusions change, and which survive?" Conclusions that flip with $c$ must be reported as fragile.
3. Explain: "Why is log2 the natural base for a doubling colony, and what does a slope of 1 per hour mean in plain words?"

## Prompt card

See prompt_card.md in this folder (source copy); on the slides the card is complete in the body and the appendix.
