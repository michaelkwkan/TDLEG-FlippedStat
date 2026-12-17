# E1 Finalised v2 — Verification Note

- **v1:** `e1-browser/draft_E1_v1.md` — 191,888 bytes, SHA-256 `debc3b7760c7779e2a3eea0dd1ae541bbaba5b6f250788de2b9eaf7eb7c147cd`
- **v2:** `e1-browser/draft/E1_FINALISED_v2.md` — **196,036 bytes, SHA-256 `2f8e6a93b9ea5f68a58f33d43e359ca8ce1534486e8a2038e8d6b115672dc382`**
- **R outputs:** `e1-browser/E1_R_OUTPUTS.txt` — 27,533 bytes, SHA-256 `696ef6848fff452bb873f499c0f9d4379c8db7c1294aecc9ec14d47faad4092e` (unchanged from the audit)
- **Fix script:** `e1-browser/fixpass_e1_v2.py` (every replacement asserted exactly-once)
- **Method:** Muse's own fix pass, no Copilot round (Kan, 2026-12-16 ~16:50 HKT).

## R pass

- **24 blocks, 24 pass / 0 fail, 0 mismatches.** All 24 verbatim console outputs re-run in this pass are **identical** to the audit's `E1_R_OUTPUTS.txt` (compared block-by-block).
- **R used:** system R had vanished again (VM replacement); the run used the local extraction at `~/workspace/r-local/` (same version 4.3.3, same RNG). The extracted `Rscript` front-end looks for R at `/usr/lib/R`, so a wrapper at `~/workspace/r-local/bin/Rscript` routes calls to the extracted `R` binary reading the program from stdin; RNG verified identical (`set.seed(1)` gives the classic R values). Nothing was forced through apt; the runtime replay was not touched. When system R is restored, it governs future runs and the local copy can be removed.

## Corrections C1–C8: 8/8 PASS

- **C1 — PASS.** "jamovi" 5 hits → 0 in the whole file (Part 0 lines 41, 45 ×2, 58 reworded to "excluded textbook").
- **C2 — PASS.** Effective n tightened to **6.1** at lines 2041 (note) and 2089 (E1.15.1), and the Part 0 F-1 record now reads "Confirmed: 6.1". Both paths round to 6.1 (rounded ICC 0.62 → 6.58/6.08; unrounded 6.06).
- **C3 — PASS.** r unstable filled **−0.49** (R −0.4949); plan's 0.18 recorded as non-reproducing in new Part E row E-12, not in lesson text.
- **C4 — PASS.** Signed-rank label added beside V = 6, p = 0.032: "(normal approximation; an exact p is not available with ties)".
- **C5 — PASS.** Stent question restored as a one-line "Check yourself" in E1.2.6 with its answer (randomised trial, double-blind; patients and treating doctors did not know who received a stent vs the sham procedure), verified against the source extract's E1.2.6 "Check yourself" lines.
- **C6 — PASS.** Lesson uses R values: simulated power **79.1% / 80.3% / 50.7%** (n = 99/100/50); peeking **5.5% vs 18.9%** (2,000 studies, seed 1603). Source figures (79.2%/81.8%; 5%/18.7%) recorded as non-reproducing in Part E E-12.
- **C7 — PASS (no action).** E1.2 core 2,780 words over the guideline stays recorded in Part B, not trimmed.
- **C8 — PASS (no action).** Citations 7/7 VERIFIED; no correction.

## E-2 restoration: PASS

- Short Extension panel restored in E1.4.2 ("Recompute: a contrast from a fitted line") on the W11 E-2 diary fit, verified against the finalised texts before writing: W10 block 10.2-d OUTPUT gives intercept **112.83**, slope **−8.71** (SE 0.484, t −18.01), r = −0.876, R² 0.7679, 95% CI slope (−9.67, −7.75); W11 block 11.4-a re-confirms slope −8.71 (SE 0.484) on the regenerated diary. Panel's derived number (2 × 8.71 = **17.4** tiredness points) is arithmetic from the verified fit. Screen fade figures (0.188, p = 1.7e-06 → 0.010, p = 0.66) are the W11 E-2 record. Panel sits inside the E1.4.2 Extension block, labelled as an Extension panel. Parenthood numbers 125.75 / −8.90: **0 hits** in the whole file. Part 0.C table row, Part 0 E-2 paragraph and Part E E-2 row all updated to record the decision.

## Placeholders: 52 filled, 0 remain

- Before: 57 `⟦R` substrings whole-file = 52 lesson-text marks + 1 Part 0 conventions line + 3 Part C/E record rows + 1 "⟦R…⟧" ellipsis form in the Part C count row. (The audit's "56" counted placeholder marks only; the ellipsis form is descriptive, not a mark.)
- After: **0 in Part A** (verified by script). The only remaining `⟦R` substring is the Part C placeholder-count row, which now reads "52 ⟦R…⟧ marks in Part A — all filled in v2; 0 remain" — the W12/W13 v2 convention. No TODO/XXX/TBD/FIXME anywhere.

## Checks (a)–(g): all PASS

- **(a)** Diff v2 vs v1 = **56 hunks**, all reviewed: only the audit's corrections (C1–C5), the 52 fills, the 24 OUTPUT fills, the E-2 panel restoration, and Part C/D/E record updates. No other change.
- **(b)** 24/24 R OUTPUT lines now read "executed by Muse (R 4.3.3)" with verified summaries; 0 R OUTPUT lines left unexecuted. The only remaining "TO BE EXECUTED" markers are the **6 Excel instruction lines** (E1.4-a, E1.5-a, E1.6-a, E1.11-a, E1.12-c, E1.15-b), left as-is per the W11/W12/W13 convention. (Note: the audit's "3 Excel" count was off; the file has 6.)
- **(c)** Study-time headers 60/140/100/55/120/100/65/120/105/65/65/115/70/65/70/80 = **1,395 min** (recomputed from the v2 file); register **693 min** recorded in Part B (line 2301 and Part E E-10), both figures stated side by side, no force-fitting.
- **(d)** Zero "jamovi" and zero parenthood numbers (125.75, −8.90) in the whole file (verified by grep).
- **(e)** Zero "Muse to" / "Part E" / "audit note" / "Part 0" in Part A.
- **(f)** "90 items in 23 topics" and "39 items in 14 topics" occur only in the Part 0.E record line (line 77), which states neither is used; both checks are fixed sourced 10-item checks (Draw 1, seeds 213 and 267). No live claim anywhere.
- **(g)** The invented "WHO 2023, 64%" stays labelled as invented (H5) in the E1.14.2 coding task; never stated as fact.

## Decisions applied

E-1 fill; E-2 (Chico deletion accepted, AFL deletions accepted, parenthood panel restored); E-3..E-12 as recorded in Part E (E-12 added in v2 for the C3/C6 non-reproducing figures). Study time 1,395 min accepted with the 693-min register recorded.

## Notes / open items

- Nothing was sent to Copilot; live site and GitHub untouched. No correction could not be applied.
- The only item carried forward is the already-open Weeks 10–13 draw-pool decision (Part E E-6, Muse's/Kan's); E1's two fixed sourced checks (seeds 213, 267) are unaffected.
- The local-R wrapper (`~/workspace/r-local/bin/Rscript`) exists only because system R was still being restored; when the replay installs system R, that install governs future runs.
