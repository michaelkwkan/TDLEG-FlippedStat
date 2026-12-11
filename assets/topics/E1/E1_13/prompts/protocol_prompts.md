# Topic E1.13 prompts (source only; students copy from the PDF appendix)

Paste the five-clause prompt contract (Topic 1.4) before the improved prompt, transfer prompt and prompt card. Synthetic or approved open data only.

## Prompt block 1

```text
I am a non-statistics major planning a synthetic teaching study: a randomised study-app trial with quiz score as the primary outcome and nine secondary outcomes (ten outcomes tested in total). No data have been collected and there are no results yet. The planning inputs, in 'protocol_inputs_synthetic.csv', are: a difference of 5 marks worth detecting, a standard deviation of 10 marks in each arm, equal group sizes, and a two-sided level of 0.05. Please critique and draft a pre-registration protocol for this study. Do not invent any results, data, thresholds, institutional rules or journal requirements; label anything you propose as PROPOSED.
```

## Prompt block 2

```text
Your draft must: (1) name the primary outcome and list the secondary outcomes as exploratory unless a multiplicity adjustment is pre-specified; (2) name the primary analysis and the intention-to-treat rule, with any per-protocol analysis labelled as a sensitivity analysis; (3) show the sample-size formula and code for every number; (4) include a deviations log with columns for when the deviation was found, what changed, the action taken and how it will be reported; (5) write R code (base R) and Python code (numpy, scipy) simulating selective reporting among 10 independent null outcomes and power at the planned sample size, with seed 20261210 stated, printing the primary-only, any-of-10 and Bonferroni rejection rates and the simulated power with its Monte Carlo standard error. Present the protocol, interpretation and assumptions in separate sections, use no causal language beyond random assignment, and follow the five-clause prompt contract pasted above.
```

## Prompt block 3

```text
I am a non-statistics major planning a synthetic teaching study: a randomised [context] trial with [primary outcome] as the primary outcome and [number] secondary outcomes ([total] outcomes tested in total). No data have been collected and there are no results yet. The planning inputs, in '[file]', are: a difference of [difference] [units] worth detecting, a standard deviation of [sd] [units] in each arm, equal group sizes, and a two-sided level of 0.05. Please critique and draft a pre-registration protocol for this study. Do not invent any results, data, thresholds, institutional rules or journal requirements; label anything you propose as PROPOSED.
```

## Prompt block 4

```text
Your draft must: (1) name the primary outcome and list the secondary outcomes as exploratory unless a multiplicity adjustment is pre-specified; (2) name the primary analysis and the intention-to-treat rule, with any per-protocol analysis labelled as a sensitivity analysis; (3) show the sample-size formula and code for every number; (4) include a deviations log with columns for when the deviation was found, what changed, the action taken and how it will be reported; (5) write R code (base R) and Python code (numpy, scipy) simulating selective reporting among the stated number of independent null outcomes and power at the planned sample size, with a stated seed, printing the primary-only, any-of-k and Bonferroni rejection rates and the simulated power with its Monte Carlo standard error. Present the protocol, interpretation and assumptions in separate sections, use no causal language beyond random assignment, and follow the five-clause prompt contract pasted above.
```

## Prompt block 5

```text
Write me a pre-registration for my study-app trial and tell me the sample size. The app opens result looks great, so make that the headline outcome.
```

## Prompt block 6

```text
1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether my outcome count or my seed changed.'
2. 'Explain each line of this code, and tell me what every default argument does - especially the random number generator and the critical value.'
3. 'Check the assumptions: the simulation assumes independent outcomes. What happens to the any-of-10 rate if the outcomes are positively correlated, and what sensitivity simulation should I also report? Keep the seed stated.'
4. 'Recompute the family-wise error rate, the Bonferroni adjusted p-value and the sample size from the formulas alone, and place them beside the simulated values.'
5. 'Read my draft protocol and list every decision that is still unspecified, every number without code or a formula, and every place where a secondary outcome could be promoted after the results. Label each suggested fix PROPOSED.'
6. 'Rewrite the protocol summary in one sentence that a sceptical reader would accept, naming the primary outcome, the analysis rule and the deviations log.'
```

## Prompt block 7

```text
I am a non-statistics major planning a synthetic teaching study with 6 outcomes tested in total, a best secondary outcome p-value of 0.02, and planning inputs in 'transfer_protocol_inputs_synthetic.csv': a difference of 4 marks worth detecting, a standard deviation of 10 marks in each arm, equal group sizes, and a two-sided level of 0.05. No data have been collected and there are no results yet. Please critique and draft a pre-registration protocol. Do not invent any results, data, thresholds, institutional rules or journal requirements; label anything you propose as PROPOSED.
```

## Prompt block 8

```text
Your draft must name the primary outcome, list secondary outcomes as exploratory unless a multiplicity adjustment is pre-specified, name the primary analysis and intention-to-treat rule, show the sample-size formula and code for every number, and include a deviations log. Also write R code (base R) and Python code (numpy, scipy), with seed 20261210 stated, that prints the family-wise error rate for 6 outcomes, the Bonferroni adjusted p-value, the sample size per group, and simulated any-of-6 and power rates over 20000 trials with Monte Carlo standard errors, naming one default that differs between R and Python. Present the protocol, interpretation and assumptions separately, finish with a one-sentence C.R.O.S.S. audit, use no causal language beyond random assignment, and follow the five-clause prompt contract pasted above.
```
