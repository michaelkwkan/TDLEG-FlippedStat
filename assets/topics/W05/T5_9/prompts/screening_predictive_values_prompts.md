# Topic 5.9 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> The test is 90% sensitive, so what is the chance a positive is real?
> Analyse my data.

It names no file, no specificity, no prevalence and no population size, so
the tool must guess — and the guess it reaches for is usually the
sensitivity itself, which swaps the conditional.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching scenarios about
> screening and flagging. The file `screening_scenarios_synthetic.csv` has
> 4 rows and 5 columns: `scenario` (text label), `sensitivity` (proportion,
> 0-1), `specificity` (proportion, 0-1), `prevalence` (proportion, 0-1,
> not a percentage) and `n_total` (count of people or transactions). There
> are no missing values and no missing-value code; check and report that.
> My question is: for each scenario, how many true positives, false
> negatives, false positives and true negatives are there, and what
> fraction of positive results are genuine? Please write R code (base R)
> and Python code (pandas, numpy) that: (1) prints the number of rows and
> the missing-cell count first; (2) builds the four natural-frequency
> counts TP, FN, FP, TN before any predictive value; (3) computes
> PPV = TP/(TP+FP), NPV = TN/(TN+FN) and false positives per true
> positive; (4) checks that the four counts sum to `n_total` and that, for
> the same test, PPV is higher at 10% prevalence than at 1%. There is no
> randomness, so no seed is needed; say so. Present computed results,
> interpretation and assumptions in separate sections. Do not report a
> single "accuracy" number, do not quote sensitivity as the probability
> that a positive is genuine, and use no causal language. Follow the
> five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it
   means and give me corrected code, showing what changed."
2. Explain the code: "Explain each line of this code, and tell me what every default does —
   especially how missing values are read in R `read.csv` versus pandas
   `read_csv`, and why prevalence must be a proportion, not a percentage."
3. Check assumptions: "What must be true for the same sensitivity and
   specificity to apply in a new population? What else should I report
   besides PPV?"
4. Cross-check: "Plot PPV against prevalence from 0.001 to 0.20 for the screening test,
   marking the 1% and 10% scenarios, in both R and Python so I can
   cross-check." (The curve in this topic is that figure, redrawn in TikZ
   from the CSV the Python code writes.)

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has [n]
> rows; `sensitivity`, `specificity` and `prevalence` are proportions
> (0-1, not percentages) and `n_total` is a count; missing values are
> [none / coded as ...]. My question is: what fraction of positive results
> are genuine? Please write R (base R) and Python (pandas, numpy) code
> that prints rows and missing counts first, builds TP, FN, FP, TN as
> natural frequencies, then computes PPV = TP/(TP+FP), NPV = TN/(TN+FN)
> and false positives per true positive, and checks that the counts sum
> to `n_total`. Separate results, interpretation and assumptions; no
> single "accuracy" number; never quote sensitivity as PPV; no causal
> language. Follow the five-clause prompt contract.
