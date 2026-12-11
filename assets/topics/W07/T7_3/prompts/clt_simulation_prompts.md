# Topic 7.3 — Prompts (Prompt → Code → Result)

Synthetic teaching model only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> n is more than 30, so use the CLT and tell me the probability.

It names no file, no model, no threshold and no check, and it assumes
the very thing that needs auditing — that n alone makes the normal
approximation accurate enough for the probability requested.

## Improved prompt (use this)

> I am a non-statistics major analysing a synthetic teaching model of
> help-desk service times. The file `clt_scenarios_synthetic.csv` has
> 3 rows and 5 columns: `scenario_id` (label A/B/C), `n` (sample size:
> 5, 30, 100), `mu_min` and `sigma_min` (population mean and SD, minutes,
> both 10) and `replicates` (B = 20,000 simulated samples); there are no
> missing-value codes. Individual service times are exponential with
> mean mu, so the exact distribution of the sample mean is gamma. My
> question is: how do the centre, spread, skewness and tails of the
> sample mean compare with the central limit theorem approximation at
> each n? Please write R code (base R) and Python code (numpy, pandas,
> scipy) that: (1) prints the number of rows and missing cells first;
> (2) sets seed 7303, because the simulation uses randomness; (3)
> simulates B sample means at each n and prints the simulated mean, SD
> and moment skewness beside the theory values mu, sigma/sqrt(n) and
> 2/sqrt(n); (4) prints simulated, exact gamma and CLT normal values of
> P(xbar > 12), P(xbar > 15) and the 99th percentile; (5) checks the
> assumptions (independence, finite variance, skewness) before
> interpreting. Present computed results, interpretation and assumptions
> in separate sections, with no causal language. Follow the five-clause
> prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what
   it means and give me corrected code, showing what changed — and check
   whether I confused R `rexp(rate = 1/mu)` with Python
   `rng.exponential(scale = mu)`."
2. "Explain each line of this code, and tell me what every default
   argument does — especially `sd` in R versus `numpy.std(ddof=...)`,
   the skewness definition, and the quantile definition."
3. "Check the assumptions: is the CLT approximation accurate enough for
   the far tail at n = 30? Suggest what else I should report, and
   quantify the Monte Carlo error of the simulated tail probability."
4. "Produce a publication-quality plot of the exact densities of xbar
   for n = 1, 5, 30 with the CLT curve at n = 30, in both R and Python
   so I can cross-check." (In the slides this figure is redrawn in TikZ
   from the same numbers.)
5. "Increase B and show how the simulated P(xbar > 15) at n = 30 moves
   towards the exact value; state the Monte Carlo standard error."

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context/model]. The file [file]
> has [rows] rows; [n] is the sample size, [mu] and [sigma] are the
> population mean and SD in [units], and [B] is the number of simulated
> samples; missing codes are [codes/none]. My question is how the
> centre, spread, skewness and tails of the sample mean compare with
> the CLT approximation. Please write R (base R) and Python (numpy,
> pandas, scipy) code that prints rows and missing cells first, sets a
> seed because simulation uses randomness, simulates B sample means,
> compares simulated mean/SD/skewness with mu, sigma/sqrt(n) and
> gamma1/sqrt(n), and compares simulated, exact (if available) and CLT
> tail probabilities and quantiles. Check independence, finite variance
> and skewness first. Separate results, interpretation and assumptions;
> no causal language. Follow the five-clause prompt contract.

## Method-transfer prompt (ferry waiting times)

> I am a non-statistics major analysing a synthetic teaching model of
> ferry waiting times. The file `transfer_ferry_synthetic.csv (scoped: T7_3/transfer_ferry_synthetic.csv)` has 1 row
> and 6 columns: `scenario_id` (label T), `n` (sample size 40), `mu_min`
> and `sigma_min` (population mean and SD, minutes, both 6),
> `threshold_min` (9 minutes) and `replicates` (B = 20,000 simulated
> samples); there are no missing-value codes. Individual waiting times
> are exponential with mean mu, so the exact distribution of the sample
> mean xbar is gamma. My question is: how do the centre, spread,
> skewness and upper tail of xbar compare with the central limit theorem
> approximation? Please write R code (base R) and Python code (numpy,
> pandas, scipy) that: (1) prints the number of rows and missing cells
> first; (2) sets a seed, because the simulation uses randomness, and
> states the seed; (3) simulates B sample means and prints the simulated
> mean, SD and moment skewness beside the theory values mu, sigma/sqrt(n)
> and 2/sqrt(n); (4) prints simulated, exact gamma and CLT normal values
> of P(xbar > 9); (5) checks the assumptions (independence, finite
> variance, skewness) before interpreting, and names one default that
> differs between R and Python. Present computed results, interpretation
> and assumptions in separate sections, with no causal language, and
> finish with a one-sentence C.R.O.S.S. audit. Follow the five-clause
> prompt contract pasted above.
