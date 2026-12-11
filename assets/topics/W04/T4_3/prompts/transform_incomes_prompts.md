# Topic 4.3 (4.3.1) - Prompts: Transforming Incomes

Source copy only: students copy every prompt complete from the slides (body and Copy-ready prompts appendix). Synthetic teaching data only; Copilot on the CUHK account, after the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).

## Weak prompt (do not use)

> Log my income data and tell me the average.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data. The file income_synthetic.csv has 40 rows: household (integer id) and monthly_income_hkd_thousand (numeric, HK$ thousand per month, ratio scale, no missing-value code; check for missing values anyway). Question: how do log10, square-root and reciprocal transformations change the shape and the summaries, and which order do they preserve? Method: summaries on each scale plus histogram counts (width 20 originally, width 0.2 on log10). Please write R code (base R) and Python code (pandas, numpy) that prints rows, missing counts and valid n first; states the log base explicitly everywhere; checks the domain and the shape before and after transforming; and separates computed results, interpretation and assumptions. There is no randomness, so no seed is needed; say so. No causal language: these are synthetic teaching data. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error or warning I got: [paste it]. Explain what it means and give corrected code, showing what changed." The output changes from a guess to an explained fix you can re-run.
2. Explain the defaults: "What base does log() use in R and np.log in Python, and where did the code override it?" This is how a base-$e$ answer labelled $\log_{10}$ surfaces.
3. Cross-check: "Draw both histograms in R and Python. Do the bin counts agree with the printed counts, and with each other?"

## Prompt card

See prompt_card.md in this folder (source copy); on the slides the card is complete in the body and the appendix.
