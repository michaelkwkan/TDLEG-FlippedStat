# Brief — T6_5_video (Topic 6.5, deck v1.4) — pilot-v5 standard

Title: **Standardising Is Not Normalising**. Archetype: concept
(AI SD=50 hook -> predict percentile -> bell slide/squeeze -> z morph +
tail shade -> empirical bands -> quantile backwards -> bolts/returns ->
two tests -> binomial bars + half-bar -> exact/corrected/uncorrected ->
workflow -> model-vs-data -> QQ bend -> C.R.O.S.S. audit) + workflow
(deck Prompt/Code/Result/C.R.O.S.S.).
Insight (ONE): standardising only relabels distance on an assumed bell —
probability is shaded area read forwards (Phi) or backwards (quantile),
and none of it creates normality, so every answer stands only as far as
spread/tail/QQ shape checks support the bell.
Why animation: misconception (illustrative AI answer F63: SD=50, tail
0.42; standardised = normal), motion (curve slides/squeezes, axis morphs
marks->z, shade fills/mirrors, bands expand, boundary slides, bars grow
under curve, QQ points bend), centrality (W6.2 outcome), feasibility.
Static-slide test: deck figures are static; only motion shows area
preserved under rescaling and points bending off the diagonal.
Hook: illustrative AI answer F63, labelled illustrative/invented on
screen and in narration; exam model illustrative (F2/F13), bolts/returns
illustrative (F20/F22), two tests synthetic/invented numbers in an IMS-adapted comparison (F25-F26, deck credits F87), shipped
scores synthetic (F54-F56/F71). Heights example F27 (also IMS-adapted, deck
credits F87) omitted by design, but the B08 two-tests comparison IS
adapted material: deck F87 credits both items to Introduction to Modern
Statistics (IMS2), Çetinkaya-Rundel & Hardin, OpenIntro, Ch. 13
"Normal Distribution", CC BY-SA 3.0, with the deck's adaptations shared
under the same licence. Attribution + share-alike therefore carried in
description.txt and on-screen B17 credits (added 2026-12-13 after
independent QA S1; earlier "no adapted material" claim was wrong).
Five-clause contract frames (F39-F40 prompt text) not reproduced
(Topic 1.4 HOLD); workflow shows generic prompt ingredients only.
Workflow: earns its place — tail-direction defaults (R pnorm lower tail
vs scipy norm.sf upper, Excel NORM.DIST TRUE/FALSE density trap, F57-F58)
are the same direction error as the quantile trap, and diagnostics-first
(13 rows, 1 missing -99, valid n=12, mean 64.67, s=15.85 vs numpy
ddof=0 15.17) is what exposes the model-versus-data mismatch. Simulated
generic chat + console (no proprietary UI/logos), live typing, verbatim
output lines only.
Values: verify/compute.py -> values.json, asserted vs shipped synthetic
CSV, figure CSVs, expected-values file and verbatim R/Python outputs
(read-only; deck's own verify script rewrites figure CSVs so is not
run). Deck maths audit: all checked values correct (z=1.625, tail
0.0521, Phi 0.9479, phi(0) 0.3989, empirical 68.27/95.45/99.73, x90
75.25, bottom decile 54.75, bolts 0.0455, returns 0.3085, Mei 0.8849,
Jun 0.8159, binomial exact 0.0284 / corrected 0.0287 / uncorrected
0.0228, skewed 0.0805 vs 0.0938, model-vs-data 41.7/16.7/33.3 vs
68.3/5.2/15.9, s/sigma 1.98, P(>=2 above) 0.127, QQ top z 2.10 vs theo
1.73). Shaded-area check: numeric tail integral matches 1-Phi(1.625)
to <1e-6; symmetry Phi(-z)=1-Phi(z) asserted; quantile inverts Phi.
Deck defects logged in DECK_ISSUES.md (F16 landmark-derivation wording,
F21 intermediate rounding, F81 duplicated scoped phrase); deck not edited.
Gated exercise answers (F83-F86) not used or revealed; follow-ups
(F59-F60) and appendix prompts (F92-F99) omitted by design. B15
sigma-doubling EXTENSION posed unanswered with grow/shrink/stay options
(correct option present; not computed in values.json).
Target 180-300s, retimed to measured TTS. No website link. No publication.
