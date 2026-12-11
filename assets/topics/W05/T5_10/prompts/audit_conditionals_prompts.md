# Topic 5.10 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
Timing: the audit prompt below may be used during the lab; the model code
and verbatim outputs in this deck are debrief material, shown after
submission, so they cannot substitute for your own audit.

## Weak prompt (do not use)

> Is this test accurate? What is the chance a positive person has the
> condition?

It names no file, no prevalence and no conditioning event, so the tool must
guess the very denominator this lab is auditing.

## Lab audit prompt (verbatim, for use during the lab)

> No file is attached. Audit this claim: "95% accurate, so a positive person
> has a 95% chance of the condition, in any population. Screening everyone
> is worthwhile." Use ONLY these synthetic inputs: sensitivity 0.95,
> specificity 0.90, prevalence 0.01 and 0.20, N=10000 each.
> 1) Build the 2x2 count table for each prevalence.
> 2) Report PPV, NPV and overall accuracy, naming the conditioning event
>    for every probability.
> 3) State which parts of the claim are supported, swapped or unsupported.
>    Do not recommend policy.

## Improved file-based prompt (debrief counterpart)

> I am a non-statistics major auditing a synthetic test claim. The file
> `audit_counts_synthetic.csv` has 4 rows (scenarios A, B, a plagiarism
> flag and a Hong Kong fare flag) and 9 columns: `scenario` (text),
> `population_n` (count), `prevalence`, `sensitivity`, `specificity`
> (proportions), and `tp`, `fn`, `fp`, `tn` (counts; no missing values and
> no missing-value code). My question is: what are PPV = P(D|+),
> NPV = P(D^c|-) and overall accuracy in each scenario, as exact count
> ratios? Please write R code (base R) and Python code (pandas) that:
> (1) prints the number of rows and missing cells first; (2) computes PPV,
> NPV and accuracy from the counts, naming the conditioning event;
> (3) checks that scenario A recovers sensitivity 0.95 and specificity
> 0.90; (4) reports LR+ for the main test and the prevalence at which
> PPV = 0.50. There is no randomness, so no seed is needed; say so. Present
> computed results, interpretation and assumptions in separate sections,
> with no causal language and no policy recommendation. Follow the
> five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it
   means and give me corrected code, showing what changed."
2. Explain the code: "Explain each line, and state the conditioning event for every division."
3. Check assumptions: "What would have to be true for these row-wise rates to transport to a
   real population, and what evidence would you request?"
4. Cross-check: "Recompute the PPV for Population A by the theorem of
   Bayes and by the odds form, and show all three routes agree."

## Prompt card (fill in the blanks)

> I am a non-statistics major auditing [claim]. The file [file] has [n]
> rows; [scenario] is text, [population_n] is a count, [prevalence,
> sensitivity, specificity] are proportions, and [tp, fn, fp, tn] are counts
> with [missing-value code / no missing values]. My question is: what are
> PPV = P(D|+), NPV = P(D^c|-) and overall accuracy in each scenario, as
> exact count ratios? Please write R (base R) and Python (pandas) code that
> prints rows and missing cells first, computes the predictive values from
> the counts naming each conditioning event, checks that the counts recover
> the stated sensitivity and specificity, and reports LR+ and the
> prevalence at which PPV = 0.50. There is no randomness, so no seed is
> needed; say so. Separate results, interpretation and assumptions; no
> causal language and no policy recommendation. Follow the five-clause
> prompt contract.
