# Topic 4.3 (4.3.3) - Prompts: Back-Transforming

Source copy only: students copy every prompt complete from the slides (body and Copy-ready prompts appendix). Synthetic teaching data only; Copilot on the CUHK account, after the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).

## Weak prompt (do not use)

> Average the logs and convert back to get the average income.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data. The file income_synthetic.csv has 40 rows: household (integer id) and monthly_income_hkd_thousand (numeric, HK$ thousand per month, ratio scale, no missing-value code). Question: what exactly do I get when I average on the log10 scale and back-transform, how does it compare with the arithmetic mean and the median, and how is a 0.1 log10 difference reported on the original scale? Method: geometric mean, back-transformed medians, AM/GM ratio, and the standard deviation of ln x with its divisor stated. Please write R code (base R) and Python code (pandas, numpy) that prints rows, missing counts and valid n first; states the log base explicitly everywhere; checks the domain and the shape before and after transforming; and separates computed results, interpretation and assumptions. There is no randomness, so no seed is needed; say so. No causal language: these are synthetic teaching data. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Explain: "Why is the back-transformed mean a geometric mean? Answer in one paragraph, with the formula." If the tool cannot derive it, do not trust its label for the number.
2. Explain the defaults: "Where do R sd() and numpy std() differ, and which divisor did the exp(sigma^2/2) check use?" This surfaces the $0.6340$ versus $0.6260$ trap.
3. Reporting: "Rewrite my results paragraph naming every centre and keeping the units attached to every number." Compare the rewrite against the rules in ``Rules for Reporting a Transformed Analysis''.

## Prompt card

See prompt_card.md in this folder (source copy); on the slides the card is complete in the body and the appendix.
