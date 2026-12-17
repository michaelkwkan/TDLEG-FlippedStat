# Week 11 finalised v2 — verification (Muse, 2026-12-16 HKT)

**Finalised file:** `w11-browser/draft/W11_FINALISED_v2.md` — 139,227 bytes,
SHA-256 `8577833e2d792a8819368c57333f09f36c12cea6d9303962b59c8c533485b2f8`.
**Verbatim record:** `w11-browser/draft/W11_FINALISED_R_OUTPUTS.txt` — 36,467 bytes,
SHA-256 `664ded0ffc9751a6e492e2d1408200532842490afaf3fede80c172b60a2669ca`
(= `W11_R_OUTPUTS.txt` + the re-seeded 11.2-ext run; see note at the end).
**Inputs:** `draft_W11_v1.md` (136,121 bytes, `af5fb948…`),
`W11_DRAFT_AUDIT.md` (28,607 bytes, `bb6f98cf…`),
`W11_R_OUTPUTS.txt` (34,235 bytes, `e021f1a1…`).
**Method:** all fixes applied by script (`fix_w11_v2.py`, kept in `w11-browser/`);
study time recomputed by script (`recount_w11.py`, kept in `w11-browser/`).

## Verdict: PASS — all C1–C9 applied, all 43 placeholders filled, 0 live placeholders remain

### C1–C9

| # | Correction | Result |
|---|---|---|
| C1 | AIC follows R: 654.9 → 588.8 everywhere the figures appear | **PASS.** All lesson-text, widget, memo and Part C/E pairs changed. The only surviving 652.9/586.8 figures are in Part 0 records with the convention stated: the Part 0.D Python cross-check row (Python's own output, annotated "R `AIC()` adds 2.0") and the Part 0.A note ("the plan stated 652.9/586.8, Python convention"). Difference −66.0 identical either way. |
| C2 | 11.4-d: column names + units bug | **PASS.** Code now `pop <- d$land_pop_000_2025; area <- d$land_area_km2_2025` and `pop * 1000 / area`; re-run from v2 code exit 0: R² = 0.9999997 → 1.000, max deviation 0.0014375. Prose sharpened to "differ by at most 0.14%". Region label confirmed "Hong Kong Island" (both `⟦VERIFY⟧` comments replaced with the confirmed label list). |
| C3 | 11.5-a: `data.frame` fails at k = 0 | **PASS.** Code now builds the frame first, then `if (k > 0) dat <- cbind(...)`; re-run from v2 code exit 0, identical seed-1151 results (R² 0.363 → 0.494; adjusted R² peaks 0.322 at k = 0, ends 0.046). |
| C4 | 11.5-ext: `openintro` + printed OIS figures do not all reproduce | **PASS.** Comment fixed (package installed). Loans Extensions updated to the block's values: n = 9,974 complete rows, residual df 9,964, R² = 0.2604, adjusted R² = 0.2597, without `issued` 0.2598, intercept 1.89, bankruptcy largest p 0.0031. The R² formula form is kept with recomputed SSE/SST (184.23/249.08, thousands — verified arithmetically consistent: 1 − 184.23/249.08 = 0.2604; × 9,973/9,964 = 0.2597). Full-model intercept 1.894 and bankruptcy p 0.0031 re-verified by an independent R run. Re-run from v2 code exit 0, values match. |
| C5 | 11.2-ext seed 1123 is unlucky (both CIs exclude the truth) | **PASS.** Re-seeded to **1131**: the nearest seed (search over 1100–1220) whose fitted slopes are close to the truth and whose intervals both cover it — slopes 0.662/0.208 vs truth 0.6/0.2; hours 95% CI (0.467, 0.857) covers 0.6; interaction 95% CI (−0.756, −0.151) covers −0.4. Re-run from v2 code exit 0. Code comment, OUTPUT note and Part C/E records updated to 1131. |
| C6 | Part 0.B screen expectation vs realised r | **PASS.** "expected r ≈ −0.6" → "realised r = −0.50" (R: −0.501). Record only. |
| C7 | 11.8 "7 reviewing the feedback for each item" | **PASS.** Now "7 reviewing the feedback" (7 minutes total; 35 + 7 + 3 = 45). |
| C8 | Study-time counting convention in Part B | **PASS.** Convention line added, plus a boundary note (see Study time below). |
| C9 | Mario Kart n | **PASS.** Text states n = 141 (after excluding total_pr ≥ 100); "(check the n used)" phrasing dropped. |

### Placeholders: 43 → 0

- Part A lesson text: **43 `⟦R…⟧` marks before, 0 after.** All 43 filled from the audit §8 table
  (38 numeric + the descriptive 11.5.2 conclusion wording + the 4 RMSE/degree values).
  One handling note: fill #2's table value is "p < 0.001" but the sentence already reads
  "(p = …)", so the sentence now reads "(p < 0.001)" — no duplicated "p".
- `⟦VERIFY⟧`: **5 in Part A before, 0 after** (2 region-label comments, 11.4-d columns,
  11.5-ext package comment). Whole-file total 0.
- Remaining `⟦R` strings in the file: **2, both historical record mentions**, not live
  placeholders — Part C ("43 ⟦R…⟧ marks in Part A — all filled in v2; 0 remain") and
  Part E E-1 ("all 43 ⟦R⟧ placeholders filled … 0 remain"). Part 0.D's two "⟦R⟧ in text"
  cells were updated to "Filled in v2: …".

### R re-runs from the v2 file itself (fresh sessions, R 4.3.3)

Extracted the code as printed in v2 and ran it. All exit 0, outputs match the recorded values:

| Block | Exit | Key values confirmed |
|---|---|---|
| 11.4-d (corrected) | 0 | R² = 0.9999997, max deviation 0.0014375 |
| 11.5-a (corrected) | 0 | R² 0.363 → 0.494; adjusted R² max 0.322 at k = 0, ends 0.046 |
| 11.5-ext (package installed) | 0 | n = 9,974, R² = 0.2604, adj 0.2597, without `issued` 0.2598; Mario Kart n = 141 |
| 11.2-ext (seed 1131) | 0 | slopes 0.662/0.208; hours CI (0.467, 0.857); interaction CI (−0.756, −0.151) |

### OUTPUT lines

- **21/21 R OUTPUT lines** now read "executed by Muse (R 4.3.3): …" with verified values
  (W9 v2/v3/v4 precedent: one-line summary in the file, full verbatim record in the
  companion file). **0 R OUTPUT lines** still say TO BE EXECUTED.
- The 2 remaining "TO BE EXECUTED" lines are the **Excel** counterparts (11.1-e, 11.6-a),
  which stay unexecuted per the W9 precedent (not part of the R audit).
- One typo caught in review and fixed: the 11.5.2 conclusion fill had produced a double
  period ("day..") — now single.

### Study time — 860 minutes, headers retained

- Recount script validated on v1 first: **20/20 subtopics reproduce Part B's minutes exactly**
  (counter: Part A only, Extensions removed, `*Answer:*` lines removed, topic-intro prose
  assigned to the first subtopic, title/module/nav lines counted, study-time line excluded).
- Recomputed from the v2 text: 18/20 match Part B. Two subtopics sit within 5 words of a
  rounding boundary and flip under this reconstruction — 11.4.1 (37.7 min exact → 40) and
  11.5.1 (37.3 min exact → 35). They offset exactly: the week total is **860 either way**.
  The audit itself named 11.4.1 and 11.5.1 as the boundary-sensitive pair and verified 860
  with no header change on v1. Per Kan's "do not force-fit numbers", the headers are
  **retained as stated** (11.4: 125, 11.5: 150, week 860) and the boundary is recorded in
  Part B. Part B's basis-words column was updated to the v2 recount.

### Other checks (all PASS)

- **No "jamovi" in Part A** (0 hits); **no parenthood printed number survives** in Part A
  (125.97, −8.95, 215.24: 0 hits). The three "0.816" hits are 0.8166 = 1 − r² in the
  Python Route box, a different quantity (audit-cleared).
- **No audit-note citations or irrelevant flags in Part A** (0 hits for "audit note",
  "Part E", "Muse to"). The "(check the n used)" flag is gone (C9).
- **Parenthood-replacement columns labelled synthetic** with seeds 1012/1111 (dataset banner,
  11.1.1) and in the 11.1-a code.
- **Decisions E-2/E-3/E-4/E-5/E-8 recorded as ACCEPTED by Muse** in Part E with the decided
  figures; E-6 reviewed (Try 5 + Try 6 are the two refusals); E-13 added for the v2 pass.
- **Diff v2 vs v1:** 218 changed lines, all within scope — the 43 fills, the OUTPUT summaries,
  C1–C9, the 11.2-ext re-seed, Part B basis-words update, and Part C/D/E record updates.
  No other lesson text changed.

### Notes

- The audit's own `W11_R_OUTPUTS.txt` appendix labels the three corrected blocks C4/C5/C6,
  but the audit document numbers them C2/C3/C4. The labels were corrected **in the finalised
  companion file only** (`W11_FINALISED_R_OUTPUTS.txt`); the audit's original file is untouched.
- The 11.2-ext seed search covered 1100–1220; 1131 was chosen for fitted slopes closest to
  the truth among seeds whose intervals both cover it, not merely the first working seed.
