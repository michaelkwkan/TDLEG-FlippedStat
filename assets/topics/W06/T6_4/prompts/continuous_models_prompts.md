# Topic 6.4 — Prompts (Prompt → Code → Result)

Synthetic teaching inputs only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> What is the probability of waiting 2 minutes? Analyse my data.

It names no model, no rate or scale, no file and no event (exactly 2, at
most 2, or more than 2?), so the tool must guess — and its guess cannot be
checked. Worse, it invites the density trap: reading f(2) as a probability.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching inputs about
> waiting times. The file `wait_models_synthetic.csv` has 2 rows and
> 6 columns: `model` (label: W, T), `distribution` (uniform or
> exponential), `lower_min`, `upper_min`, `rate_per_min` and `mean_min`
> (all numeric, minutes or per minute, with -99 meaning not applicable).
> Model W is Uniform(0, 6) minutes; model T is exponential with rate
> 0.30 per minute, so its mean is 10/3, about 3.33 minutes. My question is: what are
> P(1<W<2.5), P(W<=5), P(T<=2), P(T>6), the two medians, the densities
> f_W(3) and f_T(2) labelled per minute, and the memoryless check
> P(T>8|T>5) versus P(T>3)? Please write R code (base R: dunif, punif,
> qunif, dexp, pexp, qexp) and Python code (numpy, pandas, scipy.stats
> uniform and expon) that: (1) prints the number of rows and the missing
> (-99) count in each column first; (2) computes those exact values,
> stating rate and scale separately; (3) checks the exponential
> fingerprint (mean = SD) and the memoryless equality; (4) simulates
> both models with seed 6404 and B = 200000 replications because
> randomness is used, and reports the Monte Carlo standard error.
> Present computed results, interpretation and assumptions in separate
> sections, with no causal language and no claim about any real service.
> Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what
   it means and give me corrected code, showing what changed."
2. "Explain each line of this code, and tell me what every default
   argument does — especially `rate` in R `pexp`, `scale` in scipy
   `expon`, and `loc`/`scale` in scipy `uniform`."
3. "Check the assumptions: what would the remaining-wait data have to
   look like for the memoryless exponential model to be wrong, and what
   else should I report if it is?"
4. "Redraw both densities with the shaded areas P(1<W<2.5) and P(T>6)
   marked, in both R and Python so I can cross-check the areas."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has
> [n] rows; [model] is [distribution, parameters with units, missing
> code]. My question is [event probabilities / medians / density values
> with units / memoryless check]. Please write R (base R d/p/q functions)
> and Python (numpy, pandas, scipy.stats) code that prints n and missing
> counts first, states rate and scale separately, computes the exact
> values, checks [fingerprint / memoryless / area = 1], and simulates
> with seed [seed] and B = [replications] if randomness is used.
> Separate results, interpretation and assumptions; no causal language.
> Follow the five-clause prompt contract.
