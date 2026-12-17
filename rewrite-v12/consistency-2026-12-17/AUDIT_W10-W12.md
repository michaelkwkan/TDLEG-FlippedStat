# FlippedStat W10–W12 Consistency Audit — Report

**Auditor:** Muse (consistency-audit subagent). **Date:** 2026-12-17 (HKT).
**Mode:** READ-ONLY audit. No file was modified. No Copilot contact, no publishing, no deploys, no spending.
**Scope:** Weeks 10, 11, 12 only. E5, C2, C3, C4 and all other units out of scope.
**Assigned by:** parent orchestrator, per Kan's instruction 2026-12-17 ~15:05 HKT.

## 1. Files checked

Base directory: `~/workspace/flippedstat/website_rebuild/rewrite/`. Hashes verified against
`consistency-2026-12-17/INVENTORY.md` — all three match exactly.

| File | Bytes | SHA-256 (first 12) | Hash match |
|---|---|---|---|
| `w10-browser/draft/W10_FINALISED_v2.md` | 159,942 | `a454e428c71b` | ✓ |
| `w11-browser/draft/W11_FINALISED_v2.md` | 139,227 | `8577833e2d79` | ✓ |
| `w12-browser/draft/W12_FINALISED_v2.md` | 134,036 | `f08d72f158d9` | ✓ |

Also read in full or in the relevant sections: each unit's draft audit
(`w10-browser/W10_DRAFT_AUDIT.md`, `w11-browser/W11_DRAFT_AUDIT.md`,
`w12-browser/W12_DRAFT_AUDIT.md`), each unit's v2 verification file
(`w10-browser/draft/W10_V2_VERIFICATION.md`, `w11-browser/draft/W11_V2_VERIFICATION.md`,
`w12-browser/draft/W12_V2_VERIFICATION.md`), the recorded R outputs
(`W10_R_OUTPUTS.txt`, `W10_FINALISED_R_OUTPUTS.txt`, `W11_R_OUTPUTS.txt`,
`w11-browser/draft/W11_FINALISED_R_OUTPUTS.txt`, `w12-browser/W12_R_OUTPUTS.txt`,
`w12-browser/draft/W12_126C_FRESH_RERUN.txt`, `w12-browser/runs/w12_126c_FIXED.R`),
the three chapter plans, and `w12-browser/W12_FROZEN_SOURCE_EXTRACT.txt`
(for the 12.8 draw check). Working scratch, per-block R scripts and re-run logs:
`consistency-2026-12-17/work/` (`W10_rerun.log`, `W11_rerun.log`, `W12_rerun.log`,
`run_w10/`, `run_w11/`, `run_w12/`, `rlib/`).

## 2. Method

- **R re-run:** every labelled ` ```r ` block extracted and run separately in R 4.3.3
  (`/usr/bin/Rscript`, stdin redirect, `pdf(NULL)` device), each in its own run directory
  with the unit's `runs/` CSVs copied in. `~/workspace/r-local/bin/Rscript` hangs on startup
  (>70 s, killed) and was not used. No apt use.
- **Numbers:** every number named in the brief was located in the file and compared against
  the re-run output and/or the recorded R outputs, to the rounding stated in the lesson.
- **Citations:** each external citation was verified by web search (journal, volume/pages, DOI
  where applicable) against the publisher or an authoritative index.
- **Style/archiving:** grep scans for American spellings, `jamovi`, `TODO`/`FIXME`/`TBC`/`XXX`,
  `⟦` placeholders, audit-note language in Part A; header/status lines read directly;
  navigation footers spot-checked; Part B week totals compared with header sums.
- Every finding below was verified **in the file** before being recorded.

## 3. R re-run results

| Week | Blocks | Exit 0 as written (base R only) | After package install |
|---|---|---|---|
| W10 | 29 | **29/29** | — |
| W11 | 21 | **20/21** | **21/21** (see defect D5) |
| W12 | 16 | **16/16** | — |

W11 block 17 (11.5-ext) is the single exception: it calls `library(openintro)`, which is not
installed in this environment, so it exits 1 as written. The `openintro` package (v2.5.1)
was installed from CRAN into a side library (`work/rlib/`, with dependencies `airports`,
`cherryblossom`, `usdata`; install took ~8 min from source) and the block then ran verbatim,
exit 0, reproducing every recorded value exactly (see §4). This reproduces the original
audit's own C4 procedure exactly — the draft run also failed, then passed after a CRAN install.

## 4. Verification passes (no defect)

**Study times.** Header sums match the accepted totals in all three weeks:
W10 105+190+160+165+170+130+80+90 = **1,090**; W11 175+90+120+125+150+80+50+70 = **860**;
W12 120+155+135+70+130+175+80+75 = **940**. Part B week totals agree
(W10 1,090; W11 860; W12 940). The unit audits' recount discrepancies are within
counting-convention noise with no header change recommended — no defect recorded.

**W10 shared dataset (n = 120).** Re-run reproduced: ŷ = 60.15 + 0.610×hours
(intercept 60.15178, slope 0.61041, SE(b₁) 0.17408, t = 3.5065 on 118 df, p = 0.000643,
95% CI 0.2657–0.9551, s_e 7.3882); SST 7,112 / SSE 6,441 / SSR 671; R² 0.094.
30-hour student: leverage 0.31854, Cook's D 0.03141. District line: 34,283.47 − 0.12131×density,
R² 0.1414. Mean-response CI ±1.34 / PI ±14.69 at 6 h (lesson: ±1.3 / ±14.7). HC3 block:
slope 157.476, SE ordinary 1.9567, HC3 1.9266 (lesson: 157.48; 1.957; 1.927).
10.6-b diagnostics: Kwun Tong h 0.308 / D 0.045; Islands h 0.115; Central and Western h 0.056 / D 0.154.
Bootstrap (seed 1041): SD 0.16129 (lesson: 0.161; the frozen source's 0.162 correctly replaced).
**F-1 confirmed** in lesson text (line 1448): largest Cook's D is 0.057 (row 74: 0.8 hours,
score 45.4); top five rows 74 (0.05714), 82 (0.04458), 86 (0.04129), 5 (0.03470), 120 (0.03141)
— matches re-run exactly. **F-2 confirmed:** e^0.12 − 1 = 0.1275; lesson uses 12.7%
(1 d.p.), not the plan's 12.8%. Diary fit (10.2-d, line 363):
"ŷ = 112.83 − 8.71 × sleep (r = −0.876)" — re-run: intercept 112.832173, slope −8.709949,
r = −0.876, R² 0.7679. Header correctly reads "Status: FINALISED v2" (line 4).
No `⟦` placeholders, no TODO/FIXME/TBC.

**W11 lab file (`video_minutes.csv`).** Re-run (block 11.6-a) reproduced every figure:
160 students, 108 reporters (67.5%), 52 non-reporters; mean prior 65.185 / 53.212;
mean quiz 53.595 / 46.992; simple slope 0.31634 (SE 0.06010, p = 7.4e-07);
adjusted minutes 0.11591 (SE 0.04876, p = 0.01927, 95% CI 0.0192–0.2126);
prior 0.44094; r = 0.4282, VIF 1.2245; SSE 2,571.8 → 1,369.8; nested F = 92.137 on (1, 105);
**AIC 654.8747 → 588.8414 — the lesson text follows R (654.9 → 588.8)**; 652.9/586.8 appear
only in Part 0 tables as plan values with the Python-convention explanation (C1).
District plane: intercept 43,379.76, density −0.22979, Kowloon −5,126.80,
New Territories −10,981.87, R² 0.58734; region means 39,425 / 27,420 / 30,933.33;
reference-switch arithmetic checks (HK Island +5,127; NT −5,855). 11.1-b overall F = 160.9
on (2, 97) df, R² = 0.768 — reproduced. 11.4-d log-density identity: R² = 0.9999997,
max deviation 0.0014. 11.2-ext re-seed (1131) verified: hours CI (0.467, 0.857) covers 0.6;
interaction CI (−0.756, −0.151) covers −0.4; slopes 0.662/0.208 vs truth 0.6/0.2 (C5 fix confirmed).
11.5.4 (seed 1154) reproduced exactly: degree 1 train 4.483 / test 4.379; degree 5 test 3.241
(minimum); degree 12 train 1.918 / test 24.658.
**Loans / Mario Kart (11.5-ext), after CRAN install of `openintro`:** n = 9,974 complete rows,
R² = 0.2603605, adjusted R² = 0.2596924, without `issued` 0.2597878, bankruptcy 0.7367856,
verified income 1.416021 / 3.254289, Mario Kart 42.87110 + 10.89958, n = 141 — all match the
lesson Extension text and OUTPUT line. The SSE/SST decomposition in the lesson text was
independently recomputed from the fitted model: SSE = 184.2271, SST = 249.0769 (thousands),
so "R² = 1 − 184.23/249.08 = 0.2604" and adjusted R² = 0.2597 are verified from R;
full-model intercept 1.8938 (lesson: 1.89); bankruptcy p in the no-`issued` model 0.00307
(lesson: 0.0031). "0.2591" has 0 hits in the file.

**W12.** §12.1.2 uses exactly **4.48 / 4.38 / 3.24 / 1.92 / 24.66** (lines 181–183);
the plan's 3.53/4.01/2.73 appear only in Part 0 F-1 and Part E as the frozen source's
different simulation. Holdout (12.2-a): train 96 / test 24, train RMSE 7.2697, test 7.6098,
baseline 7.6772. CV (12.2-b): fold model RMSEs 8.48/7.23/7.38/7.11/6.70, mean 7.38;
baseline 9.31/6.90/8.08/7.16/6.87, mean 7.66. 12.3-a: baseline accuracy 0.98 / recall 0.00;
honest 0.98 / 0.25. 12.3-b threshold table: at 0.05, TP 82, FP 753, recall 0.932,
precision 0.098; at 0.50, FP 1 — so "752 extra false alarms" is exact. 12.4-a (five scores):
MAE 4.0, RMSE 4.2426, mean-baseline RMSE 8.6579, mean 67.2. 12.5-b: PPV 0.322 / 0.486 / 0.680 /
0.785 at base rates 0.053 / 0.10 / 0.20 / 0.30. 12.6-b: r = 0.330, proxy accuracy 0.6178
(lesson: 0.618). 12.6-c re-run reproduced the fixed values exactly: `gap_round10 22.30924`,
`gap_round10_explore 16.48942` (lesson: 22.31 / 16.49). 12.7-a: A TP 167, FP 74, FN 41,
TN 718, sensitivity 0.803, PPV 0.693, accuracy 0.885; B TP 45, FP 102, FN 9, TN 844,
sensitivity 0.833, PPV 0.306, accuracy 0.889; selection ratio 0.610 — all match the lesson.
12.8-a: n = 100, no missing, sleep 4.5–9.4; fit 112.832173 − 8.709949×sleep; reverse slope
−0.08816585; r² 0.76792007 — matches W10's fit. 12.8 uses the fixed sourced 10-item check
(Draw 1, seed 208, verbatim per W12 audit §4.2); the pool counts as **63, not 79**, and the
"79 items in 22 topics" claim is **not used** in the lesson. Q9/Q10 refusal items are
identical in W11 11.8 and W12 12.8.

**Style.** British English clean in lesson prose (only "Labor" hits are inside the verbatim
Bertrand &amp; Mullainathan article title; "programme", "labelled", "Practise" all correct).
All eight topic titles Title Case in each week. No TODO/FIXME/TBC/XXX/PLACEHOLDER markers in
any file. "Audit" hits in Part A are legitimate lesson vocabulary (audit labs 10.7/10.8, 11.6,
12.4/12.7; "Audit every verb"; H-codes; five-line memos). No "Muse to", "Part E" or
"audit note" in Part A. Navigation chains follow study order throughout
(W10 9.6→10.1→…→10.8→11.1; W11 10.8→11.1→…→11.8→12.1; W12 11.8→12.1→…→12.8→13.1).

**Referencing.** Every external citation verified real with correct details by web search:
WHI Writing Group, *JAMA* 2002;288(3):321–333, doi 10.1001/jama.288.3.321, N = 16,608,
CHD HR 1.29 (95% CI 1.02–1.63); Chouldechova 2017, *Big Data* 5(2):153–163,
doi 10.1089/big.2016.0047; Buolamwini &amp; Gebru 2018, PMLR 81:77–91;
Obermeyer et al. 2019, *Science* 366(6464):447–453, doi 10.1126/science.aax2342
(17.7%→46.5% Black share confirmed in the abstract); Bertrand &amp; Mullainathan 2004,
*AER* 94(4):991–1013 ("White names receive 50 percent more callbacks");
Kleinberg, Mullainathan &amp; Raghavan 2017, ITCS 2017, LIPIcs 67, doi 10.4230/LIPIcs.ITCS.2017.43;
Ensign et al. 2018, PMLR 81:160–171; Kaufman, Rosset, Perlich &amp; Stitelman 2012,
*ACM TKDD* 6(4), Article 15, pp. 1–21, doi 10.1145/2382577.2382579;
ProPublica COMPAS false-positive rates 44.9% Black vs 23.5% White (Angwin et al. 2016,
"Machine Bias") — the W12 lesson states the debate qualitatively without printing the numbers;
Bland &amp; Altman 1994, *BMJ* 308:1499, doi 10.1136/bmj.308.6942.1499.
OpenIntro Statistics 4e is CC BY-SA 3.0 — see Observation O1 below.
The internal "Reading:" lines (OIS/IMS/OSE/ISL/GUJ/SAB/LEV/COX/CASI/MAT/HOG sections) are
section references, not independently web-verified; no invented-looking entries spotted.

**Correction to an earlier inference (recorded for the record).** W12 Part 0.A line 42 and
Part C line 1515 attribute the diary fit "112.83 − 8.71 × sleep" to "W11 R-verified
(block 11.4-a)". My re-run of 11.4-a shows its output **does** print the intercept
(`(Intercept) 112.832173`, sleep −8.709949, F = 160.4998 on (2, 97)), so that attribution
is accurate at block level. Only W11's *prose* omits the intercept — that is defect D2,
not a referencing error.

## 5. Defect table

Severity: Critical = wrong number/claim taught to students, or file unusable;
Major = a number or claim that cannot be traced to R, or a cross-week contradiction;
Minor = omission, stale label, or dependency/naming issue with no wrong number taught.

| # | Location | Defect | Evidence (exact quotes / values) | Severity | Recommended fix |
|---|---|---|---|---|---|
| D1 | `W11_FINALISED_v2.md` lines 1, 4; `W12_FINALISED_v2.md` lines 1, 4 | Stale "DRAFT v1" header and title in files named FINALISED v2 (INVENTORY Q3). W10's header is correct, so this is inconsistent across the three finalised files. | W11 line 1: `# FlippedStat v12.x — Week 11 Draft v1: Multiple Regression and Adjustment`; line 4: `**Status:** DRAFT v1. Not for publication.` W12 line 1: `# FlippedStat v12.x — Week 12 Draft v1: Prediction, Validation and Fairness`; line 4: `**Status:** DRAFT v1. Not for publication.` Contrast W10 line 1: `# FlippedStat v12.x — Week 10 FINALISED v2: Simple Linear Regression`, line 4: `**Status:** FINALISED v2.` | Minor | Update the title and status line in both files to "FINALISED v2" (W11's Part C/E already describe the v2 finalisation; W12's do likewise). Archiving fix; no lesson content affected. |
| D2 | `W11_FINALISED_v2.md` lines 821–823 (11.4-a prose) and line 837 (OUTPUT 11.4-a) | The diary fit is stated without its intercept: W10 states the full fit, W11 states only the slope, so the two weeks do **not** state the fit identically as the brief required. | W10 line 363: `The diary line is ŷ = 112.83 − 8.71 × sleep (r = −0.876).` W11 line 822: `1. *Sleep alone:* slope −8.71 (SE 0.484).` — and `"112.83"` / `"112.8"` have 0 hits in the whole W11 file. W11 OUTPUT line 837 likewise omits the intercept, although the block's own R output prints `(Intercept) 112.832173` (verified in this audit's re-run). The slope, SE, F = 160.5 and R² = 0.768 all match. | Minor | Add the intercept to the 11.4-a prose ("Sleep alone: ŷ = 112.83 − 8.71 × sleep") and to the OUTPUT line, so W10/W11 state the same fit. No number changes. |
| D3 | `W10_FINALISED_v2.md` (10.2-d) and `W11_FINALISED_v2.md` (11.4-a) | The two-hour diary reading — 2 × 8.71 = **17.4 points** — is stated in **neither** week's lesson text, although the brief describes it as the reading reused in E1/E4. | `"17.4"` has 0 hits in both files (grep-verified). The underlying slope −8.71 is correct and consistent in both weeks, so nothing taught is wrong; the derived reading is simply never written down in W10 or W11. | Minor | Either state the two-hour reading once (e.g. in 10.2-d: "two hours less sleep ≈ 17.4 points more tiredness") so E1/E4 can cite it, or record a deliberate decision that the reading is introduced in E1/E4 rather than in W10/W11. |
| D4 | `W11_FINALISED_v2.md` lines 1207–1210 (11.5.4 prose) and line 1225 (OUTPUT 11.5-d) | Degree-1 **test** RMSE 4.38 is omitted from the lesson prose and the OUTPUT line, although it is the baseline the whole underfitting point is judged against. W12 §12.1.2 states it correctly, so the cross-week chain depends on a number W11 never prints in prose. | W11 lines 1208–1209: `1. Training RMSE falls steadily, from 4.48 at degree 1 to 1.92 at degree 12.` / `2. Test RMSE is smallest at degree 5 (3.24) and climbs to 24.66 at degree 12.` OUTPUT line 1225: `train RMSE 4.48 → 1.92; test RMSE smallest at degree 5 (3.24), 24.66 at degree 12`. R (seed 1154, re-run): degree-1 test RMSE **4.379** — present only in the R output, not in prose. W12 lines 181–183 correctly state `training RMSE **4.48**, test RMSE **4.38**`. No contradiction; an omission. | Minor | Add "test 4.38" to the degree-1 point in 11.5.4 prose and to the OUTPUT 11.5-d line. No number changes. |
| D5 | `W11_FINALISED_v2.md` block 11.5-ext (line ~1052 area; Extension in 11.5) | The block requires the non-base package `openintro` (`library(openintro)`), so it **fails as written in a base-R environment** and its figures cannot be reproduced without a CRAN install. This is the only block of the 66 across W10–W12 that is not base R. | Re-run in this audit: `Error in library(openintro): there is no package called 'openintro'` (exit 1). After `install.packages("openintro")` (v2.5.1, CRAN, into a side library) the block ran verbatim, exit 0, and reproduced every figure exactly (n = 9,974, R² = 0.2603605, adj 0.2596924, without `issued` 0.2597878, bankruptcy 0.7367856, verified income 1.416/3.254, Mario Kart 42.87 + 10.90, n = 141). Part D does disclose it: `Needs the openintro package | 11.5-ext (optional Extension; package installed from CRAN; ...)`. The original draft audit's C4 records the same failure-then-install sequence. | Minor | No content change needed — the figures are verified and the dependency is disclosed in Part D. If "base R only" is meant strictly, either vendor the recomputation (record the SSE/SST values verified here: 184.23/249.08 thousands) or keep the disclosed CRAN-install prerequisite. Record the choice in Part E. |
| D6 | `W10_FINALISED_v2.md` (7 mentions), `W11_FINALISED_v2.md` (1 mention); W12: 0 | The word "jamovi" occurs 8 times across W10/W11, against a briefed "ZERO jamovi" rule. **All** occurrences are in Part 0 / Part E provenance notes recording that jamovi-sourced material was *removed* — none is in Part A lesson text and none is jamovi usage. | W10 e.g.: `Parenthood (sleep–grumpiness) data are confirmed jamovi-sourced … so they are replaced`; `All jamovi-book material is removed`. W11: 1 mention in the same provenance class. Part A counts: W10 0, W11 0 (W11 audit §4: `No jamovi in lesson text: zero hits for "jamovi" in Part A`), W12 0 (W12 audit §4: `zero hits for 'jamovi' in Part A`). | Minor | Decide the rule's scope: if "ZERO jamovi" governs lesson text only, no action (already satisfied). If it is literal across the whole file, scrub or reword the 8 provenance mentions in Part 0/E (they are audit-trail records of removal, so rewording loses traceability — the scrub-or-keep choice is Kan/Muse's). |
| D7 | `w12-browser/` — no `W12_FINALISED_R_OUTPUTS.txt` (INVENTORY Q6) | W12 has no FINALISED R-outputs file, breaking the naming pattern W10 and W11 follow. Only `W12_R_OUTPUTS.txt` exists, plus `draft/W12_126C_FRESH_RERUN.txt` and `runs/w12_126c_FIXED.R`. | `ls w12-browser/` shows `W12_R_OUTPUTS.txt` only. Contrast: `w10-browser/` holds `W10_R_OUTPUTS.txt` **and** `W10_FINALISED_R_OUTPUTS.txt`; `w11-browser/draft/` holds `W11_FINALISED_R_OUTPUTS.txt`. W12 Part D (line 1524) cites the 12.6-c re-run as being in the appendix of `W12_R_OUTPUTS.txt`. The 12.6-c fix itself is verified (re-run reproduces gap_round10 22.30924 / gap_round10_explore 16.48942). | Minor | Create `W12_FINALISED_R_OUTPUTS.txt` (copy of `W12_R_OUTPUTS.txt` with the 12.6-c appendix, matching the W10/W11 pattern) or record the naming exception in Part E. No content change. |

## 6. Defect counts

| Severity | Count |
|---|---|
| Critical | **0** |
| Major | **0** |
| Minor | **7** (D1–D7) |

No wrong number is taught in any of the three weeks. Every number named in the brief traces
to R output at the stated rounding, and the two flagged plan-vs-lesson discrepancies
(F-1, F-2 in W10; the polynomial figures in W11/W12; the loans figures in W11) resolve in
favour of the lesson text, with the plan error recorded in Part 0/Part E in each case.

## 7. Observations (not defects)

- **O1 — OpenIntro licence.** The repeated credits line reads "adapted … from OpenIntro
  Statistics 4e (CC BY-SA 3.0) … This adaptation: CC BY-SA 4.0". CC BY-SA 3.0 permits
  adaptation under a later BY-SA version, so this is licence-consistent. OpenIntro's own
  licence page asks derivatives to be licensed BY-SA 3.0, but that is guidance, not a
  licence term. No action.
- **O2 — Study-time recounts.** Each unit audit notes a small recount spread
  (W11: prose-only 850 / header-inclusive 870 vs Part B 860; W12: 935 / 945 vs Part B 940)
  with no header change recommended. The header sums are the accepted totals and agree
  with Part B. No action.
- **O3 — "184.23/249.08" provenance.** The loans SSE/SST values in the W11 Extension text
  are not printed by block 11.5-ext itself, but were independently recomputed from the
  fitted model in this audit (SSE 184.2271, SST 249.0769, thousands) and reproduce
  R² = 0.2604 / adjusted 0.2597 exactly. Verified, not a defect.
- **O4 — W12 attribution (see §4).** W12's "W11 R-verified (block 11.4-a)" for the diary
  fit is accurate at block level; only W11's prose omits the intercept (D2).

## 8. Open questions carried from INVENTORY.md §9

- **Q3 (stale "Draft v1" headers in W11–W14 FINALISED v2 files):** confirmed for W11 and W12
  (D1). W13/W14 out of scope for this audit.
- **Q6 (no `W12_FINALISED_R_OUTPUTS.txt`):** confirmed (D7).
- Q9/Q10 are out of scope (other units).

## 9. Limits of this audit

- The internal "Reading:" section references (OIS/IMS/OSE/ISL/GUJ/SAB/LEV/COX/CASI/MAT/HOG)
  were checked for plausibility, not verified title-by-title against the source books.
- Widget draw numbers (seeds 51, 5, 1, 3, 61) are labelled as draws in the text and were not
  re-run; they are illustrative by design and use different seeds from the R blocks.
- The `openintro` install used the CRAN mirror `https://cloud.r-project.org` and a side
  library under `consistency-2026-12-17/work/rlib/`; it does not alter the system R library.
- File hashes were verified at the start of the audit (2026-12-17); any later edit would
  invalidate the hash match stated in §1.

## 10. Three sharpest defects

1. **D2 — W11 states the diary fit without its intercept.** W10 prints
   "ŷ = 112.83 − 8.71 × sleep"; W11 prints only "slope −8.71 (SE 0.484)" and "112.83"
   occurs nowhere in W11, although the block's own R output prints the intercept 112.832.
   The brief required the two weeks to state the fit identically.
2. **D5 — W11 block 11.5-ext is the only non-base-R block in W10–W12.** It exits 1
   without the `openintro` package; the loans/Mario Kart figures (n = 9,974, R² = 0.2604, …)
   could only be reproduced after a CRAN install. The figures themselves are all correct
   and the dependency is disclosed in Part D.
3. **D1 — W11 and W12 FINALISED v2 files still read "Status: DRAFT v1"** (title line too),
   while W10's header is correct — a plain archiving inconsistency across the three finalised files.

---
*Report written to `consistency-2026-12-17/AUDIT_W10-W12.md`. No source file was modified.*
