# Brief — T3_5_video (Topic 3.5 Measures of spread, deck v1.4) — v5 rebuild, batch_2

Title: **Deviations Cancel. Square Them.** Archetype B (concept build). M-codes M6, M5, M1.
Insight (ONE): signed deviations from the mean always cancel to zero, so spread
must square them and accumulate (52 for the deck's eight values), divide by
n-1 for a sample (s = 2.73, not the divide-by-n 2.55), and name the divisor
because software defaults differ. Range/IQR appear only as the deck's opening
contrast (fs35-3/4): range 6 vs 40, IQR 4 vs 30, neither hearing every distance.
Why animation: deviation segments must point both ways and cancel, then grow
into area squares accumulating to 52 while the divisor tokens compete; a static
formula hides the cancellation and the accumulation.
Candidates (misconception/motion/centrality/feasibility): deviations cancel ->
square/accumulate/divisor 8 — CHOSEN; same mean different spread 8 (hook);
range vs robust IQR 7 (supporting); software-default trap 7 (trap beat);
CV reversal 7 (omitted, candidate auxiliary).
Hook: two synthetic groups, both mean 65, huddle 62-68 vs sprawl 45-85.
Misconceptions: the mean alone describes a group; any software "standard
deviation" must be sample s (divisor unstated).
Values: values.json via verify/compute.py from deck CSVs (scores_synthetic,
eight_values), asserted against deck expected values; synthetic labels on
screen and in narration.
Omitted by design (crosswalk OMITTED rows): computational formula/proof/
caution, unbiasedness proof preview, shifting/scaling, 68/95 rule and loan50,
coefficient of variation/bus/commute, Prompt/Code/Result workflow (candidate
auxiliary), C.R.O.S.S. detail, exercises/gated answers, prompt card/appendix.
Target: 180-300s gate, retimed to measured TTS. No website link (Kan 2026-12-12).
Gated check: none revealed; B09 68->98 variant posed unanswered, not computed.
Note: tasking named this "Boxplots/outliers" with fences/whiskers; deck 3.5 on
disk is "Measures of spread" (boxplots/fences are Topic 3.4, already rebuilt
as T3_4_video v5). Built faithfully to deck 3.5; mismatch flagged to parent.
