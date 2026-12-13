# Brief — T6_4_video (Topic 6.4, deck v1.4) — pilot-v5 standard

Title: **Height Is Not Probability**. Archetype: concept (exact point ->
shrinking window -> shaded area -> tall-narrow heights -> triangular /
uniform / exponential areas -> memoryless tail reset) + workflow (deck
Prompt/Code/Result/C.R.O.S.S.).
Insight (ONE): probability for a continuous wait lives only in shaded
area under the curve over an interval (height x width exact only for a flat density, approximately for a narrow interval) — density height is per-unit crowding that may
exceed 1, an exact instant gets zero, flat and decaying curves differ
only in how the unit area is spread, and the exponential tail area
resets after elapsed time only under a constant-hazard assumption.
Why animation: misconception (illustrative AI answer F63: f(3)=0.11 read
as 11% exactly, mean read as median), motion (window shrinks to a line,
shade fills/slides/morphs, curve squeezes as rate rises, tail shade
shifts and rescales), centrality (W6.2 outcome), feasibility.
Static-slide test: deck density figures are static; only motion shows
area vanishing with width and a tail resetting.
Hook: illustrative AI answer F63, labelled illustrative/invented on
screen and in narration; Hong Kong platform models synthetic (F39-F44),
labelled synthetic on screen; repair/bus models illustrative (F7, F15).
Five-clause contract frames (F46-F47 prompt text) not reproduced
(Topic 1.4 HOLD); workflow shows generic prompt ingredients only.
Workflow: earns its place — the deck rate-vs-scale trap (R rate=0.30 vs
Python scale=3.3333, F49/F52/F60) is the same per-unit inversion as the
density trap, and diagnostics-first (2 rows, -99 once in each parameter
column, exact tail 0.1653, sim tails 0.1657/0.1651, MC SE 0.00083) is
the area claim checked on shipped synthetic inputs. Simulated generic
chat + console (no proprietary UI/logos), live typing, verbatim values.
Values: verify/compute.py -> values.json, asserted vs shipped figure
CSVs, synthetic CSV and verbatim R/Python outputs (read-only; deck's own
verify script rewrites figure CSVs so is not run). Deck maths audit:
all checked values correct (area 2-5 0.2858, f(3) 0.1116, P(T<=1)
0.3935, P(T>3) 0.2231, median 1.386, P(T<=2) 0.6321; triangular 0.10 /
0.25; bus 0.30, var 8.33, SD 2.89, conditional 0.40 vs 0.70; HK uniform
1/6, 0.2500, 0.8333, SD 1.7321; HK exponential 0.4512 / 0.1653 / 0.0329,
f(2) 0.1646, median 2.3105, memoryless 0.4066). No deck defect found;
nothing logged in DECK_ISSUES.md, deck not edited.
Gated exercise answers (F73-F78) not used or revealed; inverse-CDF
(F29-F30), follow-ups (F61) and appendix prompts (F81-F84) omitted by
design. B15 tenfold-narrower window EXTENSION posed unanswered (not
computed in values.json).
Target 180-300s, retimed to measured TTS. No website link. No publication.
