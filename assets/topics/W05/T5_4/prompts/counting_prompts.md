# Topic 5.4 Counting — prompts and prompt card (v1.4)

Use Copilot with your CUHK account. Upload only synthetic or approved open
data; the society file here is synthetic teaching data. Every prompt below
is reproduced copy-ready on the slides and in the appendix at the end of
the deck; students copy from the slides, not from this file.

## Weak prompt (do not use)

How many 3-person teams with a senior can we make from 12
people? Give me the probability.

Why it is weak: it never says how many seniors there are, whether order
within a team matters, or what file to use, so the assistant must guess the
object being counted — exactly where ordered/unordered errors enter.

## Improved prompt (full, as shown on slides)

You are helping a statistics student check a counting
calculation. Use only the attached file
t5_4_society_synthetic.csv (12 rows; columns: member = ID
1-12, senior = 1 if senior, 0 otherwise; exactly two 1s; no
missing values, missing would be blank). This is synthetic
teaching data. Question: a 3-person team is chosen uniformly
at random, and order within a team does not matter. Count (a)
all unordered teams, (b) teams with no senior, (c) teams with
at least one senior, and (d) P(at least one senior). Method:
use combinations and the complement rule; also enumerate all
teams in code as a cross-check. Give runnable R code (base R:
choose, combn) and Python code (standard library math.comb,
itertools.combinations; pandas only to read the CSV). First
print the number of rows and the number of missing values in
senior. There is no randomness, so no seed is needed. State
the assumption check explicitly: every 3-person subset is
equally likely only under uniform selection. Separate computed
results, interpretation and assumptions. Do not use causal
language; nothing was assigned. Show the code or formula for
every number, and say so if you did not execute code. End with
three checks a human should perform before trusting this
output.

## Follow-up prompts

1. Debug: "Your count used ordered triples. Recompute with
unordered teams and explain what changed and by what factor."
2. Explain: "Explain in two sentences why the complement count
is easier here, and when that trick would not help."
3. Cross-check: "Enumerate every team in code and confirm the
formula counts; report any disagreement instead of averaging
the answers."
4. Assumptions: "What selection mechanism would make 100/220
not a probability? Name one realistic mechanism."

## Prompt card (final slide)

- Name the object first: ordered arrangement or unordered
  selection?
- Give the file, n, variables, types, units and missing-value
  codes.
- State the method (or ask the assistant to propose one and
  justify it).
- Ask for runnable R and Python, named packages, n/missing
  printed first.
- No randomness here, so no seed; seed whenever simulation is
  used.
- Separate results, interpretation and assumptions; no causal
  language unless the design assigned the treatment.
- Demand an independent cross-check (enumeration or symmetry)
  and three human checks before trusting the output.
