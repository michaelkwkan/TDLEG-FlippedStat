# Topic 7.10 prompts (synthetic data only, Copilot CUHK account)

## Weak prompt
How many people do I need for a survey?

## Improved prompt
I am a non-statistics major planning a survey (synthetic data) on my CUHK
Copilot account; synthetic or approved open data only. The file
`data/planning_inputs_synthetic.csv (scoped: T7_10/planning_inputs_synthetic.csv)` has 4 rows and variables `plan`,
`estimand`, `planning_value` (sigma in minutes for a mean, p for a
proportion), `E` (target margin, same units), `conf_level` and
`response_rate`; no missing-value codes. Question: plan n at 95% confidence
(z* = 1.96) for (1) mean commute, sigma = 12, E = 2; (2) proportion,
E = 0.03, conservative p = 0.5 and pilot p = 0.30; then invitations at 70%
response and dropout inflation at 85% retention. Please write R code (base R)
and Python code (pandas, scipy) that first print rows and missing cells,
show each raw value, round up with ceiling (never to nearest), check the
margin achieved at n - 1, iterate a t critical value for the small mean
(sigma = 4, E = 2), and name every method and default. There is no
randomness, so no seed is needed. Give results, interpretation and
assumptions separately, with no causal language. The five-clause prompt
contract (Topic 1.4; revisited in Topic 1.9) applies.

## Follow-ups
- Debugging: Here is the error message [paste it]. Explain the cause and fix
  only that line, then rerun and show rows/missing again.
- Assumptions: Recompute with sigma = 15 and with p at the pilot-interval
  end nearer 1/2; show how n changes.
- Cross-check: Write the same plan in the other language and diff the raw
  values; explain any default difference (rounding, z vs t, power function).

## Method-transfer prompt (exercise)
Same improved prompt with the shuttle inputs in
`data/transfer_inputs_synthetic.csv`: proportion, E = 0.04, pilot p = 0.65
and conservative p = 0.50, 95% confidence, 75% response rate; run both
languages, explain ceiling vs rounding and pilot vs conservative p, and
finish with a one-sentence C.R.O.S.S. audit.

## Prompt card
I am a non-statistics major planning a [synthetic/open] study in [file],
with [rows] planning inputs; [sigma or p] is the planning value in [units],
E is the target margin, confidence is [level], response/retention rate is
[rate], missing codes are [codes/none]. Please write R code (base R) and
Python code (pandas, scipy) that first prints rows and missing cells, shows
each raw n, rounds up with ceiling, checks the margin at n - 1, iterates t
for a small mean, compares conservative p = 1/2 with any pilot p, and
inflates by dividing by the response/retention rate. State whether a seed
is needed (only if randomness is used), name every method and default, and
give results, interpretation and assumptions separately, with no causal
language. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
