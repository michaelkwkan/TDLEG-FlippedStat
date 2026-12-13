# Brief — T6_1_video (Topic 6.1, deck v1.4) — pilot-v5 standard

Title: **Where the Mass Balances**. Archetype: concept (pmf bars -> CDF
steps -> balance beam -> squared-distance squares) + workflow (deck
Prompt/Code/Result/C.R.O.S.S.).
Insight (ONE): a discrete value counts only in proportion to its
probability mass p(x) — that single weighting makes the CDF jump at
endpoints, pulls the balance point to E(X)=1.95 (not the mode 2, not the
unweighted 2.00), and, squared, gives Var=1.2475 / SD=1.117; the same
mean with mass pushed to the extremes (Z) nearly doubles the SD.
Why animation: misconception (illustrative AI answer F53: unweighted
2.00, variance mislabelled as SD), motion (bars grow, steps climb,
fulcrum slides and settles, distance squares grow, bars morph to
all-or-nothing), centrality (W6.1 outcome), feasibility. Static-slide
test: deck balance figure is static; only motion shows the beam tilt
until mass, not labels, balances it.
Hook: illustrative AI answer F53, labelled illustrative/invented on
screen and in narration; running example synthetic (F3, F6).
Workflow: earns its place — deck Prompt/Code/Result pins the pmf check
before weighting and warns sample-variance defaults ignore p(x)
(F35-F51). Simulated generic chat + console (no proprietary UI/logos),
live typing, verbatim output values (14 rows, 0 missing, sum_p=1,
E=1.95, Var=1.2475, SD=1.116915). Five-clause contract frames not
reproduced (Topic 1.4 HOLD).
Values: verify/compute.py -> values.json, asserted vs shipped synthetic
CSV, expected-values file, verbatim Python/R outputs. Deck maths audit:
all checked values correct (pmf sum 1; CDF .10/.35/.70/.90/1;
P(X>=3)=.30; P(1<X<=3)=.55; E=1.95; E(X^2)=5.05; Var=1.2475;
SD=1.116915; profit 89/499/22.338; insurance 120/1002.796;
Z 1.95/3.9975/1.999375; journey 1.85/2.554897). No deck defect found.
Gated check: exercises/transfer answers F62-F66 not used or revealed;
B14 mass-move variant EXTENSION posed unanswered. Target 180-300s,
retimed to measured TTS. No website link. No publication.
