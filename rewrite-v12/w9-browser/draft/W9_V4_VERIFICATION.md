# Week 9 FINALISED v4 + Week 8 v3 — Targeted Verification of Changed Passages Only

**Date:** 16 December 2026. **Verifier:** Muse (targeted check; no Copilot involvement).
**Scope:** changed passages only — F1–F6 in W9 v4, the Part B study-time reconciliation, and the three Python Route panels in W8 v3. No full re-audit; no R execution was needed beyond the two independent panel-number checks in §4 (values already R-verified in earlier passes).

## Inputs (all SHA-256 verified against Copilot's stated values)

| File | Bytes | SHA-256 |
|---|---|---|
| `w9-browser/draft/W9_FINALISED_v4.md` | 138,170 | `e092cfbc39a21d2daed7eff36f294f1e05ad2f8bef652c2dea793841aeb78075` |
| `w9-browser/draft/W9_FINALISED_v3.md` | 134,295 | `da65b0e0c346429403ca9d6217799b132167f8da61a4d3850964d3153f2e3382` |
| `w9-browser/draft/W9_FINALISED_AUDIT.md` | 27,332 | `b335cd346fb130c4a3c2eb7144c53642ca4dda30b38a2f5070c8d4270ccbc3c9` |
| `w8-browser/draft/W8_v3.md` | 247,538 | `2d675c4a4acc68bc392ed77437f192c1e1cff63d93982560c3dfb20394f58e01` |
| `w8-browser/draft/W8_CORRECTED_v2.md` | 240,495 | `5b5c3dd0d0bbf259d6407c2e720ef8a7641bb50fdaf7c4e0e6f2d24ca328c316` |
| `w8-browser/draft/W8_PYTHON_ROUTE_PATCH.md` | 7,158 | `e6a4699aaaf0e889d376ae10ed194e831453a8fd15cc6ab6d2b270f1e360fcf0` |

**Verdict: W9 v4 — PASS, with one open item for Muse (the E-1 bank-count discrepancy, §5). W8 v3 — PASS.** No further Copilot round is needed. Remaining work is the two Muse-fixable annotations in §5.

## 1. F1–F6 — all PASS (6/6)

| # | Check | Result | Evidence (v4 line numbers) |
|---|---|---|---|
| F1 | 9.1-c / 9.7-c OUTPUT lines cite `W9_FINALISED_R_OUTPUTS.txt` `41f05240…7999`, exit 0; "re-run before publication" notes deleted | **PASS** | 9.1-c line 152, 9.7-c line 806: both read "executed as written by Muse (R 4.3.3, W9_FINALISED_R_OUTPUTS.txt, SHA-256 41f05240…7999; exit 0)". Part C rows (lines 1259, 1274) and Part D rows (lines 1301–1302) updated the same way. Part E "R re-run" row deleted (present in v3, absent in v4). Grep for "re-run"/"rerun" in v4 finds only the lesson instruction "Rerun the whole analysis…" (line 112, 9.1.1 — legitimate teaching text) and the Part H F1 change-log row (line 1384, describing the deletion). |
| F2 | Bold restored on "Selecting on the outcome is worse." in the Extension box, OR Part G "word for word" claim amended | **PASS** (both done) | Line 867: `**Selecting on the outcome is worse.**` in the Extension box. Part G (line 1356) no longer says "word for word"; it names the lead-in and its consequential "Selection" → "Selecting" change. Grep for "word for word" in v4 finds only the Part H F2 row describing the change. |
| F3 | Headers regenerated on the Kan-literal basis; Part B exclusion list corrected to Kan's wording | **PASS** | Headers in lesson text: 135 (line 43), 105 (191), 90 (367), 80 (473), 210 (580), 115 (996, +15 check), 50 (1149, +15 check). Part B basis (lines 1238–1236): "excluded … are **only** practice answers and hints, Extension boxes, and further-practice/Practise sets"; "code, output lines, equations, tables and Excel/Python/WebR counterpart lines **stay** in the count". Recomputation in §3 confirms every header. |
| F4 | "90 items in 23 topics" deleted from 9.5.2/9.6.1; both use fixed sourced 10-item checks (displayed draws unchanged); E-1/E-8 reworded; Part E records discrepancies; no topic count in lesson text | **PASS** | 9.5.2 (line 1121): "fixed set of 10 items, the same for every learner" — no topic count, no pool, no draw mechanic. 9.6.1 (line 1157): "10 fixed items, the same for everyone" — no topic count. "Draw 1, seed …" labels deleted (only occurrence of "Draw 1" in v4 is the Part H F4 row describing the deletion). Both 10-item tables verified row-for-row identical to v3 (10 Q-rows each, byte-identical). Widget labels renamed ("fixed 10-item quiz check", "fixed 10-item pre-check"). E-1/E-8 reworded (lines 1309–1311). Part E records the two count discrepancies (see §5). Grep for "18 topics"/"21 topics" in v4: zero hits. |
| F5 | "jamovi" removed from the three Part A credit lines; line-118 widget line reworded; line-5 header SHA is the extract's own `d407b13f…f367` | **PASS** | Credit lines reworded: 9.2 (line 359, "The source's earlier framing…"), 9.7.5 Ext (line 963, "The earlier quiz items…"), 9.7 close (line 987, "The source's earlier ten-student example…"). Widget line 118: "the retired widget readout is not used". Line 5: `W9_FROZEN_SOURCE_EXTRACT.txt (v11.33 frozen standalone, SHA-256 d407b13f…f367, the extract's own hash as given by Muse; corrected in v4, F5)`. Grep for `cc9072a1` in v4: zero hits. "jamovi" remains only in Part E (line 1309, the database note "the jamovi book (0 exercises)") and Part H (line 1388, the F5 change-log row) — both are change records, not lesson text or credits; no fix needed. |
| F6 | Part 0 row 0.13 annotated | **PASS** | Line 28: `**District r = −0.38.** *(v1 history: mark removed in v2, C7 — see Part C.)*` |

## 2. Part B reconciliation table (785 vs 800) — arithmetically correct; no contradictions

- Table row (line 1215): `16,382 | 16,280 | 2,978 | 19,258 | 750 (780) | 785 (815 with the two fixed checks)`.
  - Core v4 column sums: 2,753 + 2,197 + 1,904 + 1,657 + 4,341 + 2,455 + 973 = **16,280** ✓. Extension v4: 0 + 713 + 0 + 0 + 2,265 + 0 + 0 = **2,978** ✓. Totals: 2,753 + 2,910 + 1,904 + 1,657 + 6,606 + 2,455 + 973 = **19,258** ✓.
  - Core v4 independently recounted from the file (topic text minus EXT blocks, whitespace split): 9.1 **2,753**, 9.2 **2,197**, 9.3 **1,904**, 9.4 **1,657**, 9.7 **4,341**, 9.5 **2,455**, 9.6 **973** — exact match on all seven topics.
  - Core v3 column (2,767/2,197/1,904/1,657/4,341/2,474/1,042 = 16,382) matches v3's Part B ✓. Study-time v3 column (120/100/90/80/200/110/50) matches v3's headers ✓.
  - Headers sum: 135 + 105 + 90 + 80 + 210 + 115 + 50 = **785** ✓; 785 + 15 + 15 = **815** ✓.
- Reconciliation text (lines 1259–1265): "9.1, 9.4, 9.7 and 9.6 agree exactly. 9.2, 9.3 and 9.5 are each 5 minutes lower here, 15 minutes in all." Checked against Muse's estimate 135/110/95/80/210/120/50: 9.1 135=135 ✓, 9.2 105 vs 110 (−5) ✓, 9.3 90 vs 95 (−5) ✓, 9.4 80=80 ✓, 9.7 210=210 ✓, 9.5 115 vs 120 (−5) ✓, 9.6 50=50 ✓; total gap 15 ✓.
  - "Rounding once per topic instead of per subtopic gives 110 for 9.2 (790 in total), but still 90 for 9.3 and 115 for 9.5": 9.2 unrounded 50.76 + 46.84 = 97.60 + 10 = 107.60 → 110 ✓ (790 = 785 + 5 ✓); 9.3: 50.36 + 31.68 = 82.04 + 10 = 92.04 → 90 ✓; 9.5: 79.52 + 25.56 = 105.08 + 10 = 115.08 → 115 ✓.
  - The rounding-level question Copilot raises ("Muse to confirm the rounding level (per subtopic as in W8, or per topic)") is **already answered by the task decision: per-subtopic rounding, W8 precedent** — see the Muse-fixable annotation in §5.
- No other study-time figure contradicts 785 (815): grep for 785/815/800/830 in v4 finds only the Part B table, the result/reconciliation lines (1257, 1259) and the Part H F3 row (1386) — all consistent. The "750 (780)" appears only in the labelled v3 column of the table. The 3,255 figure remains discarded (stated as such in Part B).

## 3. Study-time recomputation from the v4 text (Kan-literal basis)

Basis: core words at 25 wpm + 2 min per core practice item + 3 min per core R block, each subtopic rounded to the nearest 5, + 10 min per topic for AI/workbench. Code and output lines COUNTED; excluded are only practice answers/hints, Extension boxes and further-practice/Practise sets.

| Subtopic | Basis words | Items | R blocks | Minutes (calc.) | Header |
|---|---|---|---|---|---|
| 9.1.1 | 953 | 3 | 0 | 953/25=38.12+6=44.12→45 | 45 ✓ |
| 9.1.2 | 1,610 | 3 | 3 | 64.40+6+9=79.40→80 | 80 ✓ |
| 9.2.1 | 1,094 | 2 | 1 | 43.76+4+3=50.76→50 | 50 ✓ |
| 9.2.2 | 996 | 2 | 1 | 39.84+4+3=46.84→45 | 45 ✓ |
| 9.3.1 | 1,109 | 3 | 0 | 44.36+6=50.36→50 | 50 ✓ |
| 9.3.2 | 692 | 2 | 0 | 27.68+4=31.68→30 | 30 ✓ |
| 9.4.1 | 931 | 2 | 0 | 37.24+4=41.24→40 | 40 ✓ |
| 9.4.2 | 628 | 2 | 0 | 25.12+4=29.12→30 | 30 ✓ |
| 9.7.1 | 1,272 | 2 | 1 | 50.88+4+3=57.88→60 | 60 ✓ |
| 9.7.2 | 774 | 3 | 1 | 30.96+6+3=39.96→40 | 40 ✓ |
| 9.7.3 | 460 | 2 | 0 | 18.40+4=22.40→20 | 20 ✓ |
| 9.7.4 | 654 | 2 | 1 | 26.16+4+3=33.16→35 | 35 ✓ |
| 9.7.5 | 942 | 3 | 1 | 37.68+6+3=46.68→45 | 45 ✓ |
| 9.5.1 | 1,538 | 6 | 2 | 61.52+12+6=79.52→80 | 80 ✓ |
| 9.5.2 | 639 | 0 | 0 | 25.56→25 | 25 ✓ |
| 9.6.1 | 914 | 1 | 0 | 36.56+2=38.56→40 | 40 ✓ |

Topic totals: 9.1 45+80+10=**135** ✓; 9.2 50+45+10=**105** ✓; 9.3 50+30+10=**90** ✓; 9.4 40+30+10=**80** ✓; 9.7 60+40+20+35+45+10=**210** ✓; 9.5 80+25+10=**115** ✓ (+15 check); 9.6 40+10=**50** ✓ (+15 check). **Total 785 (815 with the two fixed checks) — all 16 subtopics and all 7 headers recompute exactly from the stated basis words.**

Basis-word spot checks (independent recount from the v4 text, EXT blocks and Answer/Hint lines removed):
- 9.7.3: full subtopic 501 words (EXT removed) − 41 Answer/Hint words = **460** ✓ exact.
- 9.3.2: full subtopic 743 words − 41 Answer/Hint words − 10 words of `<!-- TOPIC … -->` markers = **692** ✓ exact.
- Basis words total 15,206 vs core v4 16,280 → 1,074 words excluded as answers/hints/markers, which is plausible for the file. The 15-minute gap vs the v3 audit's 800 estimate is explained by this line-level exclusion of inline hints/answers (the v3 estimate used Part B core counts, which include them), exactly as Copilot's reconciliation states. The accepted total is **785 (815)**.

## 4. Week 8 v3 — three Python Route panels: PASS

The v3-vs-v2 diff contains ONLY: the status line, the three panel insertions, the three Part B count rows, the v3 count-update note, Part E item 10, the G7 line, and the Part I v3 entry. No other W8 text changed ✓.

### Anchors (all at the DECIDED locations)

| Panel | Inserted at | Check |
|---|---|---|
| A — One-Sample t Test on the Hall-Sleep File (8.4.1) | v3 line 1380, immediately after the [R 8.4-B] verbatim output and the Excel `T.TEST` line (v3 line 1378), immediately before `:::extension{title="Extension — When the Pooled Test Misleads"` (v2 line 1380) | **PASS** — does not split the R blocks; the R 8.4-B block is at v2 line 1328 with its output following, then the Excel line, then the panel. |
| B — Goodness of Fit for the Canteen Stalls (8.5.1) | v3 line 1733, after the [R 8.5-A] verbatim output (chi-squared output ends v3 line 1731), immediately before `#### Practice` (v3 line 1757) | **PASS** — not between two worked examples. |
| C — Welch ANOVA and Spread Checks for the Revision Trial (8.6.3) | v3 line 2436, as a standalone `:::extension{…}` immediately after the closing `:::` of "Formal Checks of Equal Spread" (v3 line 2434), before `#### Practice` (v3 line 2471) | **PASS** — standalone, not merged into the Formal Checks box. |

### Panel numbers (independently verified, not just read off the page)

- **Panel A:** the 25 listed hall-sleep values were run through SciPy here: n = 25, mean = 6.5000, sd = 0.9996, t = −2.5010, df = 24, p = 0.0196, 95% CI = (6.087, 6.913) — **exactly** as printed. The "Try" duality claim (6.05 lies outside the interval, so p < 0.05) is correct.
- **Panel B:** contributions recomputed from obs [37, 44, 66, 53] vs expected 50: 3.38 / 0.72 / 5.12 / 0.18, χ² = 9.40, df = 3, p = 0.0244 — **exactly** as printed.
- **Panel C:** run in R 4.3.3 from `w8_revision_trial.csv` here: classical ANOVA F = 3.8262, p = 0.0344; Welch ANOVA F = 3.4582, df = (2, 16.69), p = 0.0554; Levene (mean) F = 2.422, p = 0.108; Brown–Forsythe (median) F = 1.448, p = 0.253; Kruskal–Wallis p = 0.0491 — **all exactly** as printed.
- All three panels carry the correct framing ("Optional, not counted in core hours. A Python cross-check only… New FlippedStat code; no Think Stats code or datasets are reproduced.").

### Part B counts and headers

- Extension words: 8.4 370 + 234 = **604** ✓; 8.5 123 + 190 = **313** ✓; 8.6 241 + 374 = **615** ✓. Panel contents recounted here (box contents, opening tag line excluded): A **234**, B **190**, C **374** — exact match.
- Totals: 8.4 3,718 + 234 = **3,952** ✓; 8.5 3,529 + 190 = **3,719** ✓; 8.6 3,023 + 374 = **3,397** ✓.
- Study-time headers unchanged: 8.4 = 100, 8.5 = 135, 8.6 = 120 in both v2 and v3 ✓ (Extensions excluded from the basis).
- Part I v3 entry correctly records the patch source (`W8_PYTHON_ROUTE_PATCH.md`, SHA-256 `e6a4699a…fcf0`), the verbatim insertion, the anchor decisions, and "Not changed: any other text, R block, output, widget or number" — confirmed by the diff ✓. Part E item 10 and G7 correctly updated/closed ✓.

## 5. Remaining items (no Copilot round needed)

1. **E-1 bank-count discrepancy — OPEN, for Muse to resolve before the bank is cited anywhere.** Copilot correctly flagged it in Part E and stated no topic count in the lesson text, so v4 itself is clean. The two discrepancies: (a) the candidate bank's own tally puts the 48 pooled items in **21** non-empty topics (9.1 and 9.4 have none), not the **18** in Kan's decision; (b) thin topics: the candidate lists 8.7 with **1** item (C-8.7-1, DERIVED answer) and 8.8 with **2** (A-9.5-7, displayed with answer; C-8.8-1, DERIVED), whereas the instruction given to Copilot said 8.7 = 2 items, 0 answered, and 8.8 = 1 item, 0 answered. Resolution requires recounting `QUIZ_BANK_CANDIDATE.md` against `QUIZ_BANK_COVERAGE.md` (which reported 8.7: 2 items, 0 answered; 8.8: 1 item, 0 answered) and deciding which tally is right — do not let the bank be cited until this is settled.
2. **Muse-fixable annotation (one line, direct file edit — no Copilot round):** Part B's reconciliation ends with Copilot's open question, "Muse to confirm the rounding level (per subtopic as in W8, or per topic)". The rounding level is already decided (per-subtopic, W8 precedent). Annotate that line in `W9_FINALISED_v4.md` to record "per-subtopic rounding confirmed" so the question does not read as open.
3. **Observations, no fix needed:** "jamovi" appears twice outside lesson text — Part E line 1309 (the database note) and Part H line 1388 (the F5 change-log row). Both are change records; F5's scope (the three Part A credit lines) is fully done. The v3 column "750 (780)" in the Part B table is the labelled superseded figure, not a contradiction.

## Verdict

**Week 9 FINALISED v4: PASS.** F1–F6 all applied and verified; study time 785 (815) recomputes exactly on the Kan-literal basis; quiz-bank cut applied with the displayed draws unchanged and no topic count stated in lesson text; live marks and word counts clean.
**Week 8 v3: PASS.** All three Python Route panels at the decided anchors only, all numbers independently verified, Part B counts exact, study-time headers unchanged, no other text changed.
