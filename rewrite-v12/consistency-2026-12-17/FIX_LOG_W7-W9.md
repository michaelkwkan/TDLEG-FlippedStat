# Fix Log — Weeks 7–9 (Muse-only fix pass)

**Date:** 17 December 2026 (~15:26–15:51 HKT). **Fixer:** FIX subagent (no Copilot contact,
no publishing, no deploys, no spending). **Scope:** W7, W8, W9 ONLY.
**Basis:** `AUDIT_W7-W9.md` (0 Critical, 3 Major, 8 Minor) and `INVENTORY.md`, both in
`consistency-2026-12-17/`. **Authority:** Kan's standing delegation — fixing errors and minor
amendments are Muse's own work (2026-12-16, 2026-12-17 ~15:05 HKT).
Every finding was verified in the file before it was changed. No R code block was changed;
no lesson number was changed. A pre-fix copy of W9 v4 is held at `/tmp/w79fix/W9_FINALISED_v4.pre-fix.md`
(ephemeral; this log is the durable record).

## 0. File hashes — before → after

| File | Before (bytes / SHA-256) | After (bytes / SHA-256) |
|---|---|---|
| `w7-browser/draft/W7_CORRECTED_v3.md` | 299,854 / `ff8fc17b36371bb6196b97077a8ba4cf215b4f4558f87f2acc0cb53350231b22` | **299,871 / `638608aba3464ca04cda59c8c918d42f36bf34670b4f8105bf3da1af847d7492`** |
| `w8-browser/draft/W8_v3.md` | 247,538 / `2d675c4a4acc68bc392ed77437f192c1e1cff63d93982560c3dfb20394f58e01` | **247,532 / `9db18341543f9da74d24796c1ee9d3e594ef34bdcc60c5d37e9b9bf532a2a2c4`** |
| `w9-browser/draft/W9_FINALISED_v4.md` | 138,405 / `f143e97741509f57fb6c4265f9d28338b6ab96096f1629d8386031e619b1534f` | **140,214 / `a36cdba582b8f4fdb9ff3c4796daf8dabf24172de12d413c512e6e51fcf685e0`** |
| `w8-browser/draft/W8_CORRECTED_v2.md` (superseded) | 240,495 / `5b5c3dd0d0bbf259d6407c2e720ef8a7641bb50fdaf7c4e0e6f2d24ca328c316` | 240,898 / `7655a7eb06a3c17653965c026d961369f9c79f5a0bd8c55a376c185e2c18ee19` |
| `w7-browser/draft/W7_FINALISED_v2.md` (superseded) | 294,897 / `fbcb0a295bbaf59c37703d94a9dc71ce4fa4c9331f6e6fddf99e5b805beffb07` | 295,313 / `5b9e2991c5d8c8ec9a06ff2d16465b1c2ae00cd614f4edaa908ae3b66a2c5a81` |
| `w9-browser/draft/W9_FINALISED_v2.md` (superseded) | 128,180 / `822d835d2d3dc3b7afe3989471c625139c46e16da0a1f83ee6d39c33526e8879` | 128,623 / `6a27f0eab5831de23f477767c3cbea40b0a6276efdfe7efab5256e9a22177cf6` |
| `w9-browser/draft/W9_FINALISED_v3.md` (superseded) | 134,295 / `da65b0e0c346429403ca9d6217799b132167f8da61a4d3850964d3153f2e3382` | 134,738 / `55fe27c430a4fae03652f259d10b867140053184d74f00fad80d6fd427ba8e7e` |
| `w9-browser/draft/make_paired_95.R` | 1,124 / `d12a35c481e8dd54f9ea40e51d8898866074a2018819f34b36cf8a7ddf189eb3` | 1,507 / `6ded54e0c435239ce98d244df77453b8597f042bc06f5e0fc6e690788ab64886` |
| `w9-browser/draft/W9_V4_VERIFICATION_ADDENDUM.md` | — (new file) | 5,831 / `79b886f32975d023a6fea99d20c19adc16b29405c0ef4c9ef3f587240685169b` |

`W9_V4_VERIFICATION.md` was **not** edited; its recorded hash `e092cfbc…` stands.
`QUIZ_BANK_CANDIDATE.md` was **not** edited (32,179 bytes, `d2176565…ef67`, verified by re-hash).

## 1. M1 (Major, W9) — six unexecuted Excel/Python counterpart placeholders: ALL FILLED

Each value was computed by my own run and matches the R value for the same quantity.
Tools: R 4.3.3 (`/usr/bin/Rscript --vanilla`), Python 3 with SciPy 1.11.4 / NumPy 1.26.4,
and LibreOffice Calc 24.2.7.2 running the actual Excel formulas (legacy names `FDIST`/`FINV`/
`TDIST`, which are the same functions as `F.DIST.RT`/`F.INV.RT`/`T.DIST.2T`). The spreadsheet
values agree with R to 4 decimals on every quantity. No value was invented.

Evidence runs (all in `/tmp/w79fix`, workspace untouched):
- Python: `scipy.stats.f_oneway` on `w8_revision_trial.csv` — all 30: F = 3.8262, p = 0.0344;
  without the 99: F = 2.6005, p = 0.0934. `pearsonr`/`spearmanr` on the six students:
  Pearson 0.9280, Spearman 1.0000, Pearson on ranks 1.0000.
- R re-run of the file's own blocks 9.1-c, 9.2-a, 9.7-a, 9.7-b, 9.5-a as written:
  9.1-c all 30: SS 509.4/1,797.3, F = 3.826, p = 0.0344; without row 21 (the 99):
  SS 268.8/1,343.9, F = 2.601, p = 0.0934. 9.2-a: weights 0.3375/0.2375/0.425,
  crude 66.975/57.675, standardised 62.875/61.775. 9.7-a: t = 2.1788, p = 0.0343,
  atanh(0.30) = 0.3095, CI (0.0236, 0.5338). 9.7-b: Pearson 0.9280, Spearman 1.0000.
  9.5-a: p = 0.0465 for t = 2.138 on 18 df.
- Spreadsheet: all-30 ANOVA SS 509.4/1,797.3, MS 254.7/66.57, F = 3.8262, p = 0.0344,
  F crit 3.354; without-99 SS 268.8/1,343.9, MS 134.42/51.69, F = 2.6005, p = 0.0934,
  F crit 3.369; SUMPRODUCT crude 66.975/57.675, standardised 62.875/61.775;
  t = 2.1788, `T.DIST.2T` = 0.0343, `FISHER(0.30)` = 0.3095, interval (0.0236, 0.5338);
  `T.DIST.2T(2.138,18)` = 0.0465.
- Caught error (before any file edit): my first spreadsheet run of the without-99 ANOVA
  excluded the wrong C value (C11 = 83 instead of C2 = 99, the file's row 21) and gave
  F = 3.127 — the mismatch against R exposed it; the range was corrected to C3:C11 and the
  rerun matches R exactly. The first (wrong) run was never written into the file.

### M1-1 — line 154, 9.1-c Excel counterpart
- Before: `*Excel counterpart:* Data Analysis → Anova: Single Factor on the three arm columns, once with all values and once without the 99. Compare SS, df, MS, F and p with R, number by number. \`EXCEL OUTPUT — TO BE EXECUTED BY MUSE\``
- After: same lead-in, then `` `EXCEL OUTPUT — executed by Muse (spreadsheet cross-check, LibreOffice Calc 24.2, Excel-compatible formulas, 17 Dec 2026): all 30 — SS 509.4 / 1,797.3, F(2, 27) = 3.826, p = 0.0344; without the 99 — SS 268.8 / 1,343.9, F(2, 26) = 2.601, p = 0.0934` ``
- Evidence: spreadsheet + R agree (see above); matches R 9.1-b/c and the 9.1.2 sorting table ("Excel gives F = 3.83").

### M1-2 — line 155, 9.1-c Python counterpart
- Before: `*Python counterpart:* \`scipy.stats.f_oneway(a, b, c)\`, run on both versions. \`PYTHON OUTPUT — TO BE EXECUTED BY MUSE\``
- After: same lead-in, then `` `PYTHON OUTPUT — executed by Muse (Python 3, SciPy 1.11.4, 17 Dec 2026): all 30 — F = 3.8262, p = 0.0344; without the 99 — F = 2.6005, p = 0.0934` ``
- Evidence: SciPy run above; matches R 9.1-b/c.

### M1-3 — line 277, 9.2-a Excel counterpart
- Before: `*Excel counterpart:* \`=SUMPRODUCT(n_range, mean_range)/SUM(n_range)\` for each crude mean; \`=SUMPRODUCT(weight_range, mean_range)\` for each standardised mean. \`EXCEL OUTPUT — TO BE EXECUTED BY MUSE\``
- After: same lead-in, then `` `EXCEL OUTPUT — executed by Muse (spreadsheet cross-check, LibreOffice Calc 24.2, Excel-compatible formulas, 17 Dec 2026): weights 0.3375 / 0.2375 / 0.425; crude 66.975 vs 57.675 (gap 9.3); standardised 62.875 vs 61.775 (gap 1.1)` ``
- Evidence: spreadsheet SUMPRODUCT + R 9.2-a agree exactly.

### M1-4 — line 639, 9.7-a Excel counterpart
- Before: `*Excel counterpart:* \`=CORREL(x, y)\`; t by the formula above; \`=T.DIST.2T(t, n-2)\`; \`=FISHER(r)\`, \`=FISHERINV(...)\` for the interval. \`EXCEL OUTPUT — TO BE EXECUTED BY MUSE\``
- After: same lead-in, then `` `EXCEL OUTPUT — executed by Muse (spreadsheet cross-check, LibreOffice Calc 24.2, Excel-compatible formulas, 17 Dec 2026): t = 2.179; p = T.DIST.2T(2.179, 48) = 0.0343; FISHER(0.30) = 0.310; 95% interval (0.024, 0.534). (CORREL takes the raw pairs; this worked example gives r = 0.30 as a summary value.)` ``
- Evidence: spreadsheet + R 9.7-a agree (t = 2.1788, p = 0.0343, CI (0.0236, 0.5338)). The
  CORREL note is honest: the worked example uses summary values only ("no data file is
  needed"), so CORREL has no raw pairs to run on; r = 0.30 is the given input, not a computed output.

### M1-5 — line 728, 9.7-b Python counterpart
- Before: `*Python:* \`scipy.stats.pearsonr\`, \`scipy.stats.spearmanr\` (average ranks for ties). \`PYTHON OUTPUT — TO BE EXECUTED BY MUSE\``
- After: same lead-in, then `` `PYTHON OUTPUT — executed by Muse (Python 3, SciPy 1.11.4, 17 Dec 2026): Pearson r = 0.9280; Spearman ρ_s = 1.0000; Pearson on ranks = 1.0000` ``
- Evidence: SciPy run above; matches R 9.7-b (Pearson 0.928, Spearman 1.000) and the
  9.7.2 Python Route Extension box values.

### M1-6 — line 1042, 9.5-a Excel counterpart
- Before: `*Excel:* \`=T.DIST.2T(2.138, 18)\`. \`EXCEL OUTPUT — TO BE EXECUTED BY MUSE\` (hand: 0.046)`
- After: `*Excel:* \`=T.DIST.2T(2.138, 18)\`. \`EXCEL OUTPUT — executed by Muse (spreadsheet cross-check, LibreOffice Calc 24.2, Excel-compatible formulas, 17 Dec 2026): 0.0465\` (hand: 0.046)`
- Evidence: spreadsheet 0.0465; R `2*pt(-2.138,18)` = 0.0465; hand 0.046 agrees to 2 decimals.

### M1 knock-ons in the same file
- Line 32 (Conventions): "Excel and Python counterparts remain **TO BE EXECUTED BY MUSE**."
  → "Excel and Python counterparts are executed by Muse (fix pass, 17 Dec 2026); each value
  matches the R output for the same quantity."
- Part D row (line 1303): "Still TO BE EXECUTED BY MUSE (not part of the R audit)."
  → "**Executed by Muse (fix pass, 17 Dec 2026):** the six counterpart outputs in Part A
  (9.1-c Excel and Python, 9.2-a Excel, 9.7-a Excel, 9.7-b Python, 9.5-a Excel) now carry
  verified values matching R; spreadsheet cross-check in LibreOffice Calc 24.2, Python
  cross-check in SciPy 1.11.4."
- Part B recount (counterpart lines stay in the count, per the file's own rule): the six
  fills add 154 core words (9.1 +61, 9.2 +26, 9.7 +58, 9.5 +9). Updated: basis words
  9.1.2 1,610→1,671; 9.2.1 1,094→1,120; 9.7.1 1,272→1,312; 9.7.2 774→792;
  9.5.1 1,538→1,547. Core v4: 9.1 2,753→2,814; 9.2 2,197→2,223; 9.7 4,341→4,399;
  9.5 2,455→2,464; Week 9 core 16,280→16,434; total 19,258→19,412. Minutes recomputed
  and **all headers stand**: 9.1.2 81.84→80; 9.2.1 51.80→50; 9.7.1 59.48→60;
  9.7.2 40.68→40; 9.5.1 79.88→80; total stays **785 (815)**. Core recount from the edited
  file (topic text minus EXT blocks, whitespace split) reproduces the new totals exactly
  (9.1 2,814; 9.2 2,223; 9.3 1,904; 9.4 1,657; 9.7 4,399; 9.5 2,464; 9.6 974 by this
  script's count vs the table's 973 — a 1-word boundary artefact in the script, present
  identically before and after; the table's 973 is unchanged and no edit touched 9.6).
  A note recording the fix-pass word change was added to "v4 changes to the counts".

## 2. M2 (Major, W9) — v4 on disk differs from the verified bytes: ADDENDUM WRITTEN

- New file: `w9-browser/draft/W9_V4_VERIFICATION_ADDENDUM.md` (5,831 bytes, `79b886f3…`).
- It names the current hash (140,214 bytes, `a36cdba5…`), describes the two identified
  post-verification edits, and confirms the F1–F6 evidence still holds (all cited lines
  re-checked in the current file: 28, 43, 152, 191, 367, 473, 580, 806, 867, 996, 1149,
  1215, 1257, 1259, 1274, 1301–1302, 1356, 1384, 1386, 1388 — all match; line count still 1,394).
- Findings: (1) Part B line 1264 — the open rounding question quoted in verification §2
  ("Muse to confirm the rounding level (per subtopic as in W8, or per topic)") is gone,
  replaced by the "**Resolved by Muse (16 Dec 2026): per-subtopic rounding confirmed…**"
  annotation (141 chars / 143 bytes); (2) Part E row E-1 (line 1309) — the bank-count
  discrepancy was OPEN per verification §5.1 and is now recorded as "**Discrepancies resolved
  by Muse (16 Dec 2026, no Copilot round needed)**" with the resolution reasoning.
  No copy of the verified 138,170-byte version survives (only copy on disk is the current
  file; `e092cfbc` appears only in the verification file and the audit), so the precise
  byte split cannot be closed. The residual (~91 bytes under the append reading) is recorded
  in the addendum as an **open item**, not papered over. Knock-on noted: the verification's
  F4 whole-file claim 'Grep for "18 topics"/"21 topics": zero hits' is now stale — the phrases
  occur in Part E line 1309 (appendix); the lesson-text claim still holds (zero hits in Part A).
- The verification file's recorded hash was **not** edited.

## 3. M3 (Major, W8) — superseded file with no marker: MARKED (plus same treatment for the other retained superseded files)

- `W8_CORRECTED_v2.md` (file **not** deleted): top-line note added after the title —
  "**SUPERSEDED — do not use as canonical.** Superseded by `W8_v3.md` (247,532 bytes,
  SHA-256 `9db18341…`, 16 December 2026), which adds the three Python Route Extension panels
  (8.4.1, 8.5.1, 8.6.3) and the C1/C2 audit corrections. Retained as history only.
  (Marker added by Muse, 17 Dec 2026.)" — and its status line now reads "**Status of this
  file:** SUPERSEDED by W8_v3.md (see note above). Originally: corrected finalised draft,
  16 December 2026. …" (audit history preserved).
- Same treatment (audit M3's own recommendation, "if they are kept as history" — they are):
  `W7_FINALISED_v2.md` → superseded by `W7_CORRECTED_v3.md` (299,871 bytes, `638608ab…`);
  `W9_FINALISED_v2.md` and `W9_FINALISED_v3.md` → superseded by `W9_FINALISED_v4.md`
  (140,214 bytes, `a36cdba5…`). Each carries the same top-line note and an amended status line.
  Hashes after marking are in §0.

## 4. Minors

### m1 — stale "draft for audit" status lines (W7/W8, line 7): FIXED
- W7 line 7: "**Status:** draft for audit. Not for deployment. …" → "**Status:** corrected
  finalised draft. Not for deployment. …"
- W8 line 7: "**Status:** draft for audit. Not for deployment. …" → "**Status:** v3. Not for
  deployment. …"
- The line-5 "**Complete first draft of Topics …**" wording was left alone (the audit's fix
  covers only the line-7 status).

### m2 — false audit-language scan claims (W7 line 4069, W8 line 3763): FIXED
- Verified first: all listed terms have **zero** hits in the lesson text (W7 lines 19–3692,
  W8 lines 17–3463, i.e. before the "Change Notes" appendix where the counterexamples sit:
  W7 line 3994 "jamovi-book content", W8 line 3568 "Jamovi-book examples").
- W7 line 4069: "The body contains no …" → "The lesson text contains no "frozen", "the source",
  "not in the source", "to keep", "jamovi" or "Navarro"."
- W8 line 3763: "The body contains no …" → "The lesson text contains no "frozen", "jamovi",
  "Navarro", ESP, Chapek, Zeppo, Harpo, Chico, Anxifree, Rosling or New York."
- Wording note: the files have no "Part A" heading (that is W9's structure), so "the lesson
  text" is used instead of the audit's suggested "the lesson text (Part A)".

### m3 — stale Part 0 rows 0.2/0.8/0.12 (W9, lines 17/23/27): FIXED
- Annotated in the F6 style of row 0.13 ("v1 history: … — see Part C"):
  - 0.2: appended "*(v1 history: executed — see Part C, 9.1-c.)*" (Part C: 9.1-c verified R).
  - 0.8: appended "*(v1 history: simulation executed with seed 9704 — see Part C, 9.7-d.)*"
    (Part C: 9.7-d verified R, seed 9704).
  - 0.12: appended "*(v1 history: passage logged verbatim in 9.3.2 — see Part C.)*"
    (Part C: Hershner GPA sentence verified verbatim by Muse, PMC4075951).
- The historical sentences themselves were kept (Part 0 is a v1 record); only the
  superseded-annotation was added. The Part 0 head note already points 0.2/0.8/0.12/0.13/0.15
  to Part C.

### m4 — stale conditional, 9.3.1 mock-library table (W9 line 407): FIXED
- Before: "Exists and supports (once the passage is logged, see 9.3.2)"
- After: "Exists and supports (passage logged in 9.3.2)"
- Verified: 9.3.2 does quote the GPA sentence verbatim (audit §4 re-verified it against PMC4075951).

### m5 — 7.1 random-draw mechanic (W7 lines 38–44): NOT EDITED — open item for Kan/parent
- Verified the audit's facts: the 63-item/16-topic pool figure is verbatim from the frozen
  extract, and `QUIZ_BANK_COVERAGE.md` §3 carves 7.1 out as a separate Block B pool.
  The audit's fix is a **decision** (keep the random draw with the carve-out recorded, or
  convert 7.1 to a fixed sourced check like 9.5/9.6), explicitly "Do not edit silently".
  No edit was made. **Open item: Kan/parent to decide.**

### m6 — stale quiz-bank candidate size/hash (W9 lines 1309, 1377): FIXED
- Disk verified by re-hash: `QUIZ_BANK_CANDIDATE.md`, 32,179 bytes,
  SHA-256 `d21765651c6c8da12f6b1e8e8e97e7230b5a41f0a2a50f9b64fd38a9d501ef67`.
- Line 1309 (Part E, live status): "(32,015 bytes, SHA-256 15cd7ed8…1316)" →
  "(32,179 bytes, SHA-256 d2176565…ef67)".
- Line 1377 (Part H input table, historical record of what Copilot received): the received
  values (32,015 / `15cd7ed8…`) were kept and a note appended: "(re-saved after v4: now
  32,179 bytes, SHA-256 d2176565…ef67)" — rewriting the received values would falsify the
  record; the audit allowed either updating or noting the re-save.

### m7 — `make_paired_95.R` cannot reproduce the file it documents: FIXED (note added)
- Verified by my own runs in `/tmp` (workspace file untouched by the runs):
  - `make_paired_95.R` (loose window, Welch p 0.28–0.34) stops at **seed 9503**
    (Welch p 0.3245, mean diff 3.1) and writes a different CSV (`08193b41…`).
  - `make_paired_95b.R` (tight window, 0.305–0.315) finds **seed 9507** (Welch p 0.3126,
    paired t = 6.103, p = 7.2×10⁻⁶, mean diff 2.9) and reproduces
    `paired_before_after_95.csv` byte-identically (`b1e9fdf5…`); `set.seed(9507)` alone
    does the same.
- Note added to `make_paired_95.R` (after the header comment): the loose-window search stops
  at 9503, not 9507; the seed 9507 comes from `make_paired_95b.R`; run that script, or
  `set.seed(9507)` alone, to reproduce the file byte-identically. The lesson's seed-9507
  claim is correct and unchanged.

### m8 — district CSV sums 0.1k above C&SD totals: NO LESSON CHANGE (as the audit states)
- No file edited. Recorded: the CSV (`hk_district_profile_2016_2025.csv`) sums to 7,497.9k /
  4,092.8k vs the cited C&SD totals 7,497.8k / 4,092.7k; the lesson text cites the C&SD table,
  not the CSV sums, and the share rounds to 54.6% either way. If the CSV is ever regenerated,
  reconcile its district figures to sum exactly to the published totals.

## 5. Re-verification after fixing

- **Hashes/bytes:** §0 (all three canonical files re-hashed after the last edit).
- **"TO BE EXECUTED":** W7 0 hits, W8 0 hits anywhere in the files. W9: 0 in Part A
  (lesson text); the only remaining hits are Part 0 history rows 0.2 (line 17) and 0.8
  (line 23), each now annotated as executed (m3). Header line 32 and Part D row 1303 no
  longer say "TO BE EXECUTED".
- **jamovi:** 0 hits in the lesson text of all three files (W9 Part A; W7 lines 19–3692;
  W8 lines 17–3463). Remaining hits are in audit/change-note appendices only.
- **Live placeholders:** 0 `⟦VERIFY⟧` and 0 `⟦R …⟧` in W9 Part A; 0 `⟦VERIFY⟧` in W7/W8 lesson text.
- **R re-run (R 4.3.3, `/usr/bin/Rscript --vanilla`, all blocks extracted from the edited
  canonical files, `/tmp` workdir with symlinks to the data CSVs): W7 43/43, W8 38/38,
  W9 14/14 — 95/95 exit 0, no warnings.** (Raw extractor output showed 14/17 for W9 because
  the plain-fence pattern also matched the three `> `-quoted Extension blocks
  9.2-ext/9.7-c/9.7-ext-a without stripping the `>` prefixes; the properly stripped versions
  are identical and pass, so the true count is 14/14.)
- **No R block was changed** in this pass (M1 fills are output lines only). The five
  M1-related R blocks (9.1-c, 9.2-a, 9.7-a, 9.7-b, 9.5-a) were re-run as written and their
  values are the evidence in §1. No other R block needed re-running for a content change;
  the full 95-block re-run above covers the edited files as a guard.
- **F1–F6 evidence** re-checked at the cited lines in the current W9 v4 (§2 of the addendum).
- **Scope kept:** no file outside W7/W8/W9 was touched. (Sibling subagents worked in parallel
  on other units; their files are not covered by this log.)

## 6. Open items (for parent / Kan)

1. **m5 — 7.1 random draw vs fixed check.** Kan/parent decision needed: keep 7.1 as a random
   draw (record the Block B carve-out in the file) or convert it to a fixed sourced 10-item
   check like 9.5.2/9.6.1. Not edited.
2. **M2 residual bytes.** The addendum records ~91 bytes (append reading) of the +235
   post-verification delta that cannot be attributed to a specific string, because no copy
   of the verified 138,170-byte version survives. The F1–F6 evidence holds and no lesson-text
   number changed; closable only if a copy of that version is found.
3. **m8 (carried):** reconcile the district CSV to the published C&SD totals if it is ever
   regenerated.
