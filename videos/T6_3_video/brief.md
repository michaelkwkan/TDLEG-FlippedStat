# Brief — T6_3_video (Topic 6.3, deck v1.4) — pilot-v5 standard

Title: **One Rate, Two Jobs**. Archetype: concept (hour window -> pmf bars ->
tail -> lambda morph -> window shrink -> slicing limit -> paired bars ->
overdispersion bins -> two-rate days) + workflow (deck Prompt/Code/Result/
C.R.O.S.S.).
Insight (ONE): lambda is the expected count in a stated window and that one
number fixes centre AND variance together (E(X)=Var(X)=lambda, SD=sqrt(lambda))
— so the clinic tail P(X>=6)=0.1054 at lambda=3.2/hour, halving the window
halves lambda, the binomial limit keeps np=lambda, and variance far above the
mean (daily ratio 4.42) fingerprints a wandering rate, not a bigger lambda.
Why animation: misconception (illustrative AI answer F59: lambda=0.01 and
1-P(X<=6), two slips), motion (dots drop into hour window, bars grow/morph
lambda 2->4, window shrinks, slicing subdivides, both bin ends overflow),
centrality (W6.2 outcome), feasibility. Static-slide test: deck pmf figures
are static; only motion shows one parameter moving centre and spread together
and a window rescaling lambda.
Hook: illustrative AI answer F59, labelled illustrative/invented on screen and
in narration; clinic rate illustrative (F2), daily/hourly data synthetic
(F30, F40), labelled synthetic on screen.
Conditions first (F5): steady pace / independence / no simultaneous events as
three locks; lambda always carries its window (3.2/hour vs 3.2/day).
Five-clause contract frames (F41-F42 prompt text) not reproduced (Topic 1.4
HOLD); workflow shows generic prompt ingredients only.
Workflow: earns its place — deck endpoint trap sf(5)=P(X>=6)=0.1092 vs sf(6)
(F45, F48, F52) is the same endpoint slip as the hook, and diagnostics-first
(63 rows, 3 missing, n=60, lambda-hat 3.2333, var/mean 0.8950, D=52.80,
p=0.7018) is the mean=variance fingerprint checked on data. Simulated generic
chat + console (no proprietary UI/logos), live typing, verbatim output values.
Values: verify/compute.py -> values.json, asserted vs shipped figure CSVs,
synthetic CSVs and verbatim R/Python outputs. Deck maths audit: all checked
values correct (clinic 0.0408/0.3799/0.8946/0.1054, SD 1.79; half-hour
0.2019/0.0788; limit 0.1216/0.1340/0.1352 -> 0.1353; approx P(X>=5) exact/Poisson
0.0517/0.0527, 0.5688/0.5595, 0.5852/0.5595; daily mean 6.1 var 26.94 ratio
4.42 D 83.9; two-rate var 13 ratio 3.25; workflow values above).
Deck defect logged (DECK_ISSUES.md): data/T6_3_v14_expected_values.txt summary
line "daily: mean=6.1000 var=0.3499 ratio=0.0574 D=1.09" is wrong — verify
script variable v overwritten by the N.items() loop before writing that line;
deck frames and PASS lines carry correct 26.94/4.42/83.9. Deck not edited.
Gated exercise/transfer answers (F69-F73) not used or revealed; seedlings
(F13-F15), Hong Kong help desk (F38-F39), checklist diagram (F36-F37) and
appendix prompts (F78-F86) omitted by design. B14 two-hour threshold-doubled
variant EXTENSION posed unanswered (not computed in values.json).
Target 180-300s, retimed to measured TTS. No website link. No publication.
