# Consistency Audit — Electives E3–E4

**Auditor:** Muse (妙思), consistency-audit subagent (Muse-only job)
**Date:** 2026-12-17 HKT
**Scope:** E3 and E4 only. No other units, no E5, no C2/C3/C4. Read-only audit — no file was modified.
**Method:** canonical files verified by SHA-256 against the task brief and `INVENTORY.md`; every finding checked in the lesson text itself; every R block re-extracted from the finalised files and re-run in system R 4.3.3; OUTPUT fences compared verbatim (whitespace-normalised) against the recorded runs; citations spot-verified by web search (highest-risk items re-verified independently; the remainder cross-checked against the unit audits' 2026-12-17 web verification — see §6).

## 1. Files checked

| File | Bytes | SHA-256 | Verdict |
|---|---|---|---|
| `e3-browser/draft/E3_FINALISED_v2.md` | 198,651 | `bb5c223c036ab16def5438b1f72687f65065cf0be4051396aff7efd8dfff6e6e` | Canonical E3, hash matches task + INVENTORY.md §1 |
| `e4-browser/draft/E4_FINALISED_v2.md` | 193,431 | `60dada57934da716968a47e9c9c99b796830ec027333d0dede015dc97cad4b22` | Canonical E4, hash matches task + INVENTORY.md §1 |
| `e3-browser/E3_DRAFT_AUDIT.md` | — | — | Read; carries `[PENDING]` at §2.3 (L75) and §8.2 (L277) — archiving gap, see D-5 |
| `e3-browser/E3_R_OUTPUTS.txt` | — | — | As-delivered run: 17/27 pass, 10 errors — **superseded**, see §2 |
| `e3-browser/E3_R_OUTPUTS_CORRECTED.txt` | — | — | **Authoritative E3 R record: 27/27 pass, exit 0** |
| `e3-browser/E3_V2_VERIFICATION.md` | — | — | Read; confirms corrected run |
| `e4-browser/E4_DRAFT_AUDIT.md` | — | — | Read; verdict PASS WITH CORRECTIONS |
| `e4-browser/E4_R_OUTPUTS.txt` | — | — | Read; 29/29 exit 0, 0 errors, 0 warnings |
| `e4-browser/E4_V2_VERIFICATION.md` | — | — | Read; **sits at `e4-browser/` level, not `draft/`** — archiving inconsistency, see D-6 |
| `e3-browser/runs/` (block files, `w11/11.5.4_polynomial.R`, CSVs) | — | — | Read/compared against v2 fences |
| `e4-browser/runs/` (blocks, `wellbeing_items.csv`, `engagement.csv`, `supp_diagnostics.R`) | — | — | Read/compared against v2 fences |

Reference only (not in scope, not modified): `w10-browser/draft/W10_FINALISED_v2.md`, `w11-browser/draft/W11_FINALISED_v2.md` — used solely to check the E4.1 draw items verbatim.

## 2. R-output variant resolution (E3)

`E3_R_OUTPUTS.txt` (17/27 pass, 10 errors) is the as-delivered run; all 10 errors come from audit fixes C1–C4 (`*apply` X-collision, E3.3-a `rmse_train` adapter, E3.7-c `i_1se`→`i_1se_tree`, `auc()` NA guard). `E3_R_OUTPUTS_CORRECTED.txt` (27/27 pass, exit 0) is the authoritative record, corroborated by `E3_V2_VERIFICATION.md`. The corrected run took ~53 min wall time; the dominant block is E3.4-a (568.6 s).

## 3. Defect table

| # | Location | Defect | Evidence (exact quotes/values) | Severity | Recommended fix |
|---|---|---|---|---|---|
| D-1 | E3.1 worked example, L156–160 | Plan figures survive as lesson numbers: AUC 0.978 → 0.785, fall "about 0.19". R values are 0.971 → 0.768, fall 0.203. The lesson contradicts its own E3.4-b prose and carries a "(plan figure; …)" annotation in student-facing text. | L156–160: "A dropout model scores AUC 0.978 in cross-validation… Remove it and re-run the same cross-validation. The AUC falls to 0.785 (plan figure; E3.4-b recomputes it)… About 0.19 of the headline was never predictive power." Counter-evidence in the same file, L852: "With `withdraw_form` the forest's grouped-CV AUC is 0.971"; L2630: "Leakage: with `withdraw_form` the AUC is 0.971; without it, 0.768… a fall of 0.203". | Major | Replace 0.978 → 0.971, 0.785 → 0.768, "about 0.19" → "0.203", and delete the "(plan figure; …)" parenthesis. |
| D-2 | E3.17 model answer, L2796 | Dangling cross-reference to a plan value: "E3.15.2's AUC 0.978". No 0.978 appears anywhere in the E3.15 lesson (0 occurrences in L2517–2745); E3.15.2 states logistic 0.784, forest 0.755, leakage 0.971 → 0.768. | L2796: "'Accuracy 1.00' is a different metric from E3.15.2's AUC 0.978, and a stronger claim: it says every student was classified correctly at one threshold." E3.15-a OUTPUT fence gives logistic mean 0.784 over seeds 1–5. | Major | Reword to the R value, e.g. "…different metric from E3.15.2's grouped-CV AUC (logistic 0.784; leaky 0.971, honest 0.768)". |
| D-3 | E3.11.3 Reading line, L2066 | Plan flag code leaks into student-facing text. | L2066: "**Reading:** Molnar, *Interpretable Machine Learning*, the \"Disadvantages\" sections of the \"Permutation Feature Importance\", \"Partial Dependence Plot\" and \"Individual Conditional Expectation\" chapters (see also F-60: there is no textbook source in the frozen page)." | Minor | Delete the "(see also F-60: …)" parenthesis. |
| D-4 | E4 header (Part 0 / header block) | Duplicated sentence "The live site (v11.33) stays frozen and untouched." appears twice (INVENTORY Q10). | Header contains the sentence twice in succession. | Minor | Delete one instance. |
| D-5 | `e3-browser/E3_DRAFT_AUDIT.md` §2.3 (L75) and §8.2 (L277) | Audit file still carries `[PENDING]` for the corrected run and its fill table. Archiving gap, not a lesson defect: the corrected-run record exists in `E3_R_OUTPUTS_CORRECTED.txt` + `E3_V2_VERIFICATION.md`, and the canonical lesson file is complete. | L75: §2.3 corrected-run section marked `[PENDING]`; L277: §8.2 corrected-run fill table marked `[PENDING]`. | Minor | Fill §2.3/§8.2 from the corrected run (27/27 pass, exit 0) and remove the `[PENDING]` markers. |
| D-6 | `e4-browser/E4_V2_VERIFICATION.md` | Verification file sits at `e4-browser/` level, not in `draft/` like the other verification/audit files. | Path `e4-browser/E4_V2_VERIFICATION.md` vs E3's `e3-browser/E3_V2_VERIFICATION.md` (also at unit level) and the draft files in `draft/`. | Minor | Move or copy into `e4-browser/draft/` for naming/location consistency, or record the location as the convention. |
| D-7 | `e4-browser/E4_DRAFT_AUDIT.md` C6/E-6 | Audit-file record error (not a lesson defect): the E4.1 Q5 VIF item is attributed to W11 11.1, but the verbatim source is W11 11.4. The E4 lesson text itself never names "11.1" for Q5. | Q5 text verbatim matches `W11_FINALISED_v2.md` L980 ("Check yourself. VIF = 9 multiplies the slope's SE by: (a) 1; (b) 3; (c) 9; (d) 81." Answer (b)), located in section 11.4 (after 11.4-d L950, before 11.5-a L1029). | Minor | Correct the audit record to W11 11.4. No lesson change needed. |
| D-8 | E4.14 footer, L2347 | Footer points to C2.1, a paused/out-of-scope unit. Flag only — do not fix C2, do not change the pointer without instruction. | L2347: "In the Module 9 numbering the next topic is C2.1 (Topic 47 of 56); in the study order you meet it after E5." Header nav L2346 also reads "◀ E4.13 · E5.1 Pre-Check ▶ (study order)". | Minor (flag) | Kan's call: leave, or reword once C2's status is decided. Recorded here only. |

**Counts: Critical 0 · Major 2 · Minor 6 (D-3–D-8, of which D-5/D-6/D-7 are archiving/record items and D-8 is a flag).**

## 4. Content verification — what passed

### 4.1 E3 spine (seed 3101) — plan values absent from lesson numbers

- 1,440 students in 48 classes (40 development + 8 sealed); development base rate 0.255 (306/1,200); sealed base rate 0.2125 (51/240) — stated as the proportion 0.255 in lesson (e.g. L1288, L1777); sealed 0.212 (L2721); "51/240" only in Part E (L3138). Plan's 18.8% appears 0 times as a lesson number.
- Grouped-CV logistic AUC 0.788 (folds 0.804/0.812/0.740/0.808/0.777); logistic 0.788 > forest 0.768 > boosting 0.773; leakage 0.971 → 0.768, fall 0.203; held-out logistic 0.745 > forest 0.743; logistic wins 5/5 seeds (E3.15.2: logistic 0.784, forest 0.755 across seeds 1–5).
- Lesson-region sweep (L142–2841) for plan values: 0.812 ×0, 18.8 ×0, 0.791 ×0, 0.831 ×0, 0.818 ×0, 0.771 ×0, 0.622 ×0, "65% of 149" ×0. Remaining hits are legitimate: "0.785" ×1 is the seed-3 logistic value in the E3.15-a OUTPUT fence (real R output); "3.53" ×1 is a substring of 3.534 in the verbatim W11 OUTPUT fence; "161" ×3 are the k-grid OUTPUT row and `set.seed(3161)` ×2. Spine values present throughout: 0.788 ×10, 0.768 ×13, 0.773 ×6, 0.971 ×4, 0.745 ×6, 0.743 ×2, 0.203 ×3, "57.6% of 198" ×1.
- W11 polynomial figures correct in prose: degree 1 train 4.483/test 4.379, degree 5 test 3.241, degree 12 train 1.918/test 24.658 (L568–584, L50).
- E3.2-a ledger: raw session records 47,965 rows (L282); the source's 48,210 → 1,206 → 900 ledger is retired and recorded in Part E only (L66, L2896, L3114). Per-student rows 1,452 including 12 session-only IDs, left join, 1,440 → 1,200 + 240.
- E3.11.1 C7 attribution (L~1955): the 0.215/0.076/0.000 values are correctly attributed as AUC drops in the source's bar chart ("minutes" missing), and the impossible R² drops (0.691/0.748 against baseline R² 0.678) as the seed-3 widget's; the lesson recomputes in AUC (attendance 0.123, quiz 0.089, ptjob 0.024, minutes 0.003, faculty 0.002, year −0.003).
- E3.17-a OUTPUT fence matches its model answer exactly: leaky accuracy 0.962, leaky AUC 0.966, honest accuracy 0.781, honest AUC 0.782, always-stay accuracy 0.745 (L2780–2790). (The 0.978 in the same model answer is D-2.)
- Structure: 17 topics, 40 subtopics; topic-header study times sum 1,185 assessed + 70 (E3.8, "Study time (optional)") + 45 (E3.9) = **1,300 min ✓**. All topic titles Title Case. Header navigation (◀ ▶) sequentially correct for all 17 topics; E3.7 header notes "core continues at E3.10" for the optional block. "Where this goes next" footers are thematic forward links (house pattern; audit F-45, no action).
- No "79 items"/"32 items" pool figures appear in the E3 lesson region (0 hits each).

### 4.2 E4 — all task-named values confirmed

- WSS k=1 is **1,596** ("(n − 1) × p = 399 × 4 = 1,596, not 400 × 4"); total SS 1,596 vs n×p 1,600 (E4.7-b fence). 89.5% hand check "(1 + 0.79)/2 = 0.895, i.e. 89.5%"; the frozen 89.7% appears nowhere in the lesson.
- Stability: 3 distinct k=3 partitions, modal 2/5 (tie A/B), least-similar pair ARI 0.930, mean pairwise ARI 0.9682 — the mean is not stated in lesson prose (Part E L2598 says "mean 0.97") but is confirmed from the E4.7-d pairwise matrix (10 pairs sum 9.68 → 0.968; unrounded 0.9682 per the audit). k=2 mean 0.9298 and k=4 mean 0.7467 (E4.9.2 Try 1 answer, "0.93"/"0.75") trace to the audit's supplementary diagnostics run (`runs/supp_diagnostics.R`), not to a lesson OUTPUT fence — recorded, not a defect (values round correctly).
- Bootstrap mean ARI 0.769, Jaccards 0.89/0.83/0.82; scaling ARI 0.454 (×11); silhouettes best k=2 at 0.358, k=3 0.286; WSS 968.165/752.562/622.32/549.135.
- Kaiser "miserable" label for 0.5–0.6 in 2 lesson places (L1000 labels list, L1034 Try 1 answer).
- All five C1 flips present: E-1a (E4.7.4 bullet 2), E-1b (E4.9.2 "Together", L1830), E-1c (E4.12.1 means bullet L2182, style sentence dropped), E-1d (E4.13.1 Try 1 answer, L2310), E-1e (E4.14.2 line 5). E4.7.2 Try 1 stem 0.36; E4.9.2 Try 1 0.75/0.93; E4.7.4 Try 1 "A, B, C, A, B with WSS 752.7, 752.7, 752.6, 752.7, 752.7" with tie answer.
- E4.14 Q4 is the new df item ("A three-factor maximum-likelihood factor analysis on six items has… 0 degrees of freedom", answer Q4 "0 degrees of freedom (E4.6.2)") ✓.
- E4 wellbeing items (n=300) never conflated with the W13/W14 wellbeing file: "254" ×0, "0.138" ×0 in the E4 lesson.
- Structure: 14 topics, 37 subtopics; headers 60, 120, 135, 80, 90, 115, 140, 95, 100, 65, 50, 80, 60, 80 sum **1,270 min ✓**. All topic titles Title Case. Header navigation sequentially correct for all 14 topics. No "68 items"/"33 items" pool figures in the lesson region (0 hits each).
- Prose number spot-checks all pass: eigenvalues 2.399/1.502, PVE 0.400/0.250, cum 0.650, α 0.697, KMO 0.7091, Bartlett 400.29, factanal 127.78/1.71, p 0.789, communality 2.882, varimax 22.4°, r₁₂ 0.588, PVE1 0.794, boot k2 0.846, k4 0.784, rare lift 6.00, 1,225 pairs, CV accuracy 0.993/0.975, noise silhouette 0.174, gain 4.93/6.93/2.00.
- E3 prose spot-checks all pass: 649 flagged, recall 0.827, precision 0.390, expected cost 661, Brier 0.1517/0.1574, 37-leaf best tree CV AUC 0.684, 1-SE α 1.64e-03, raw 0.783 vs scaled 0.778, peak k=181, selection demo 0.893/0.546.

### 4.3 Cross-unit handovers — all verified

- **E3.5.2 → E4.2.2:** E4 L274/L287 ("Income in Hong Kong dollars has SD about 8,000; age in years has SD about 5 (the same SDs as E3.5.2)"), L330; ratio 2,560,000:1 (Part E L2594). E3.5.2 states the SDs at L986 ("take SD(income) = HK$8,000 and SD(age) = 5 years") with scaled distances A–B 4.00, A–C 1.89 (L989) ✓.
- **E3.12.3 → E4.9.2:** E4 L1771 ("E3.12.3 showed that a 'top-ten features' list can reshuffle when the data are resampled"); E3.12.3 confirms at L2204/L2206/L2231–2232 ✓.
- **E3.17 → E4.1:** E4 L90 header "◀ E3.17 Post-Check" ✓.
- **E3 figures quoted in E4:** only held-out AUCs logistic 0.745 / forest 0.743 at L1863 (E4.9.3) — match E3 finalised ✓. W11 polynomial figures are NOT quoted anywhere in E4 (0 hits for 4.48/4.38/3.24/1.92/24.66 file-wide), so that sub-check is vacuous; grouped-CV 0.788 and leakage 0.971 appear in E4 only in Part 0 L20 (quoting E3 corrected outputs, matching) ✓.

### 4.4 E4.1 draw items — verbatim

- **Q3 funnel item:** verbatim match to `W10_FINALISED_v2.md` L1160 ("Check yourself. A funnel-shaped residual plot indicates: (a) non-linearity; (b) independence; (c) unequal variance; (d) non-normal residuals." Answer (c)), located in 10.5 (between 10.5-b L1140 and 10.5-c L1189) ✓. Q2 curved-residual item also verbatim vs W10 L1253 ✓.
- **Q5 VIF item:** text verbatim matches `W11_FINALISED_v2.md` L980 ("Check yourself. VIF = 9 multiplies the slope's SE by: (a) 1; (b) 3; (c) 9; (d) 81." Answer (b)) — but its location is section **11.4** (after 11.4-d L950, before 11.5-a L1029), **not W11 11.1** as the E4 audit's C6/E-6 claims. The E4 lesson text itself never names "11.1" for Q5, so this is a Minor audit-file record error (D-7), not a lesson defect.

## 5. Style / house checks — clean

- Zero `jamovi`, zero `[S]`, zero TODO/FIXME, zero "DRAFT v1"/"Draft v1", zero "TO BE EXECUTED", zero "(Muse: confirm" in both canonical files.
- Placeholders: E3 has 111 `⟦R:` marks, all outside the lesson region (L134 format example + Part D register/intro L2995+); **lesson region L142–2841 contains 0**. E4 has 3, all the `⟦R:block:name⟧` format example (L7, L83, L2537); **lesson region L80–2458 contains 0 fillable** (the 1 hit inside the region is the L83 format example). Zero fillable placeholders remain in lesson text.
- British English: zero American spellings (organize/center/analyze/behavior/standardize/customize/maximize/minimize/utilize all 0). E4's single "program" hit is computer-program usage ("Run the same PCA in two programs…"), fine in British English.
- E3 "(plan:" 4 hits, all outside the lesson (L107 Part 0, L135 Part A conventions, L3113/L3133 Part E) — except that L159's "(plan figure; …)" is the D-1 defect itself, counted once in the lesson region.
- E4 "PENDING" 1 hit at L19 (Part 0.A quoting the E3 audit's §2.3 "[PENDING]") — record only, not a lesson defect.
- The "��" seen in the E4.14 Answers line was a display artifact only: `cat -A` shows proper UTF-8 middle dots and em dashes — no encoding defect.
- "audit" mentions in the lesson regions are legitimate words (leakage audit, audit log, "audited"), not audit-note language; the single exception is D-3 (F-60).

## 6. Referencing

Independently re-verified by web search in this session: ESL (2e) §14.7.1 "Latent Variables and Factor Analysis" p. 558 (1e numbers it §14.6.1), §14.2, §14.2.1 Market Basket Analysis, §14.2.2 The Apriori Algorithm, §14.3.6 K-means, §14.3.12 Hierarchical Clustering, §14.5.1 Principal Components; ISL (2e) §12.2.1–12.2.4 (§12.2.3 "The Proportion of Variance Explained", §12.2.4 "More on PCA"), §4.7.6 exists as the KNN lab subsection (standardising variables — topically correct for the E3.5.1 citation at L1010); OIS (4e) §7.5.6 "Multiple comparisons and controlling Type 1 Error rate"; scikit-learn User Guide §3.3 "Tuning the decision threshold for class prediction"; Hennig (2007) *Comput. Stat. Data Anal.* 52(1), 258–271, including the 0.75 mean-Jaccard rule; Kaiser (1974) labels ".50s miserable" (marvellous/meritorious/middling/mediocre/miserable/unacceptable); Rousseeuw (1987) *J. Comput. Appl. Math.* 20, 53–65; Agrawal, Imieliński & Swami (1993) SIGMOD, 207–216; McInnes, Healy & Melville (2018) arXiv:1802.03426; Hubert & Arabie (1985) *J. Classification* 2, 193–218; Horn (1965) *Psychometrika* 30(2), 179–185. **No invented citations found.**

Remaining citations (Kaiser 1958, Kaufman & Rousseeuw 1990, Cronbach 1951, van der Maaten & Hinton 2008, Wattenberg et al. 2016, and all E3 journal/book refs — Wilson 2014/2017, Mitchell et al. 2019, Benjamini & Hochberg 1995, Meinshausen & Bühlmann 2010, Molnar chapters, Penn State STAT 506, Microsoft Excel limits, R for Data Science ch. "Data transformation", Hyndman & Athanasopoulos §5.10) were verified by the unit audits on 2026-12-17 and their in-file details checked for internal consistency here, but not independently re-searched — stated honestly rather than claimed as full independent re-verification.

## 7. Coding — R re-runs

- System R 4.3.3 at `/usr/bin/Rscript` for the first re-run; after a VM restart at ~16:14 HKT the system R was gone (`/usr/bin/Rscript` no longer exists) and the re-run was relaunched with the task-designated fallback `~/workspace/r-local/bin/Rscript` (a wrapper routing to the extracted R 4.3.3 binary at `~/workspace/r-local/usr/lib/R/bin/R --vanilla --slave`, program fed via stdin redirect — verified `R.version.string` = "R version 4.3.3 (2024-02-29)"). Scratch work first lived in `/tmp/audit_e3e4/` (extraction script, `e3/blocks/` + `driver.R`, `e4/blocks/` + `driver.R`; spine CSVs copied into scratch dirs so originals are never overwritten); after the restart wiped the tmpfs `/tmp`, the E3 re-run moved to durable `~/workspace/tmp-audit-e3e4/e3/` (same layout, blocks re-extracted from the v2 file and verified identical to the recorded run's block files). Driver shape mirrors the recorded runs: one shared session, `pdf(NULL)`, `run_block` with `###BLOCK-START/END###` markers, program fed via stdin redirect, blocks in lesson-file (document) order.
- **E4 re-run COMPLETE and clean:** 27→29 blocks extracted (29 labels E4.2-a…E4.14-a), exit 0, 29/29 BLOCK-ENDs, 0 errors, 6.2 s total. Regenerated CSVs byte-identical to the recorded spine files (`wellbeing_items.csv` `7f69c8cd…`, `engagement.csv` `eaef4a45…`). Per-block output verbatim identical to both `runs/v2_check/E4_R_RUN_V2.log` and the audit run `runs/E4_R_RUN.log`.
- **E3 re-run:** 27 blocks extracted (labels E3.2-a…E3.17-a), run in document order. First attempt reached 16/27 blocks clean before a VM restart killed it; second attempt reached 4/27 blocks clean (0 errors) before it was stopped for CPU starvation — see §7.1. The E3 coding verdict therefore rests on the corrected run plus the fence/code-identity checks and the partial fresh re-runs, stated explicitly in §7.1; it is not claimed as a completed fresh full re-run.
- **OUTPUT fences already compared (whitespace-normalised):** E3's 27 OUTPUT fences match `E3_R_OUTPUTS_CORRECTED.txt` exactly (NONE differ); E4's 29 OUTPUT fences match my fresh re-run log exactly (NONE differ).
- **Code identity:** my extracted E3 blocks are identical (minus the extractor's added header comment line) to `e3-browser/runs/block_*.R` for E3.2-a, E3.4-a, E3.4-b, E3.7-c, E3.8-a; E3.3-a differs only in a trailing comment (run file: "D-2: Muse to substitute the finalised script's path"; v2 fence: "block 11.5-d, seed 1154, from W11_FINALISED_v2.md (Week 11 round)"). E4 extracted blocks are identical to `e4-browser/runs/blocks/*.R` except the header comment line ("TO BE EXECUTED BY MUSE" in the run files vs the executed header in the lesson fences).
- **Base R only:** E3 toolkit implements AUC, grouped folds, kNN, CART-style tree, weakest-link pruning, random forest, gradient boosting and lasso in base R (Part 0 L109); optional cross-checks run only `if (requireNamespace(...))` for rpart, randomForest and glmnet (E3.6-a L1100). E4 prompts specify "In base R only (no psych package)"; the `psych`-dependent bfi panel was dropped (Part 0 L48, Part E L2580). Zero `jamovi` in either file.

### 7.1 E3 re-run status — PARTIAL (two interruptions; verdict rests on the checks below)

**First attempt (pre-restart):** 16/27 blocks completed cleanly (E3.2-a through E3.10-b, document order) with 0 new errors — the only `BLOCK-ERROR` lines were the 5 known E3.3-a harness-artifact lines (see below). Per-block timings on this VM were slower than the corrected run (E3.4-a 844.9 s vs 568.6 s; E3.4-b 1,197.8 s vs 501.1 s; E3.6-a 192.7 s vs 132.8 s; E3.8-a 538.9 s vs 649.6 s). The run was killed at 16/27 blocks by a **VM restart at ~16:14 HKT** (uptime showed 11 min afterwards), which also wiped the tmpfs `/tmp` scratch including the partial log. The E4 scratch log was lost in the same restart, but the E4 per-block comparison had already been completed and recorded before the restart, so the E4 finding stands.

**Second attempt:** relaunched ~16:30 HKT in durable `~/workspace/tmp-audit-e3e4/e3/` with the R 4.3.3 wrapper, blocks in document order, `w11/` present from the start. E3.2-a, E3.2-b, E3.2-c and E3.3-a all completed with **zero errors** (E3.3-a 0.527 s). E3.4-a then stalled: after 27:48 wall time the R process had accumulated only 1:57 CPU (~7%) because five parallel Manim video renders (E3_3, E3_4, E3_5, E3_13, E3_14) plus ffmpeg were sharing the VM's 1.5 CPUs (load average ~11). At that share the remaining ~3,150 s of compute would have taken many hours, so the run was **stopped deliberately at 4/27 blocks, 0 errors** (process 11257 killed and confirmed stopped; CPU freed for the video renders). It is not restarted: a full fresh E3 re-run is not achievable on this VM while the video renders run.

**What the E3 coding verdict rests on (stated plainly, no over-claim):** (i) all 27 OUTPUT fences in the v2 file match `E3_R_OUTPUTS_CORRECTED.txt` exactly (whitespace-normalised — the lesson's printed numbers equal the corrected run's numbers); (ii) the extracted block code is identical to the recorded run's block files (minus header comments); (iii) fresh partial re-runs completed 16/27 blocks (first attempt) and 4/27 blocks (second attempt) with 0 errors, including the three slowest forest blocks in the first attempt (E3.4-a, E3.4-b, E3.8-a); (iv) the corrected run itself is 27/27 pass, exit 0, corroborated by `E3_V2_VERIFICATION.md`. Blocks E3.11-a onwards were not fresh re-run in either attempt; their OUTPUT fences match the corrected run exactly, which is the evidence for their numbers. If a full fresh E3 re-run is required, it should be scheduled when the VM is not running parallel video renders.

One known harness artifact, already resolved: in the first attempt E3.3-a errored ("cannot open the connection", "object 'rmse' not found") because the block does `source("w11/11.5.4_polynomial.R")`, a path relative to `e3-browser/runs/`, and the scratch dir initially lacked `w11/`. After copying `w11/` in, E3.3-a re-run standalone exits 0 with the exact W11 figures (degree 1: 4.483/4.379; degree 5 test 3.241; degree 12: 1.918/24.658), and it now passes in-run. The error is a scratch-setup artifact, not a lesson-code defect; the remaining blocks do not depend on `rmse` objects. (A further false start on the relaunch — a lexicographic `sort()` ran E3.10-a first, erroring on missing objects — was stopped immediately and confirmed stopped before relaunching in document order; no results from that pass are used.)

## 8. Word counts

The 43,332 (E3) / 43,552 (E4) rendered-word figures are inherited from the frozen-extract headers (E3 Part 0 L32: "Header gives 43,332 words, which agrees with the plan"; E4 Part 0 L27: "Header states frozen build cc9072a1…, 43,552 words, 37 subtopics — agrees with the manifest and plan"). They were not recomputed from the finalised files in this audit; the finalised files are rewritten text, so a recomputed count would not be expected to equal the extract figure. Recorded as plan-confirmed, not re-verified.

## 9. Summary

- **Critical: 0 · Major: 2 · Minor: 6.**
- The two Major defects are the same family and the same fix shape: **plan figures surviving as lesson numbers in E3** — the E3.1 worked example (0.978 → 0.785, fall "about 0.19"; R says 0.971 → 0.768, fall 0.203) and the E3.17 model answer ("E3.15.2's AUC 0.978", a value that appears nowhere in E3.15). Both are contradicted by the R values stated elsewhere in the same files.
- Everything else checked passes: all other E3 spine values are the seed-3101 R values with plan values absent; all E4 task-named values confirmed; all three cross-unit handovers verified; draw items verbatim (with one audit-record location error, D-7); study times 1,300 / 1,270 min reconcile; style/house checks clean; no invented citations; E4 R re-run clean (29/29).
- Archiving items to close: E3 audit `[PENDING]` §2.3/§8.2 (D-5), E4 verification-file location (D-6), E3 R-output variant now resolved in favour of the corrected run (§2).
- Nothing was fixed, as instructed. D-1 and D-2 are the only lesson-text changes required; D-3 is a one-parenthesis deletion.
