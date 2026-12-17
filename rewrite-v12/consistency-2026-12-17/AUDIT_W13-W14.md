# Consistency Audit — Weeks 13–14 (Muse-only, read-only)

**Auditor:** Muse (consistency-audit subagent). **Date:** 2026-12-17 HKT.
**Scope:** W13, W14 only. No Copilot contact, no publishing, no deploys, no spending.
**Mode:** read-only — no source file was modified. All findings were verified in the file
before recording. Scratch R extractions live in `/tmp/w13w14audit/` (ephemeral, not part
of the deliverable).

## Verdict

**PASS with 5 Minor defects, 0 Critical, 0 Major.** Every lesson number traces to a
re-run R block or to the delivered CSVs; all 17 R blocks re-run clean (17/17, exit 0,
no warnings); cross-unit figures agree between W13 and W14; both citations re-verified
online; no jamovi, no invented pool figures, no audit-note language in lesson text.
The defects are header staleness, one stale internal flag, one archiving gap, and one
lesson-text traceability gap — none changes any number a student sees.

## 1. Files checked (hashes verified first, against INVENTORY.md §1/§9)

| File | Bytes | SHA-256 | Match |
|---|---|---|---|
| `w13-browser/draft/W13_FINALISED_v2.md` | 105,680 | `cc81f73cbc805aa7c6a8c55f5d517c6ff180ec05338ac68f69c57221765142f4` | ✓ |
| `w14-browser/draft/W14_FINALISED_v2.md` | 89,392 | `2bf0c1d3d29a399607837c87167b3c3891d9bcad70e88953c7cbf2146c2221d7` | ✓ |
| `w13-browser/W13_DRAFT_AUDIT.md` | 20,109 | `89955ed68a953357454305c7f5103886535073c64b39533430a0a0cf1517b711` | ✓ (read) |
| `w13-browser/W13_R_OUTPUTS.txt` | 11,973 | `a180e95c40a0fcef9bdf9d2b8727f24175feb28c7b7d801e386c9ae0152f6c5e` | ✓ (read) |
| `w13-browser/draft/W13_V2_VERIFICATION.md` | 7,279 | `7ecce76b2a53978504ca478cb398135f43e9e993770b9aaa9484d9543326df8f` | ✓ (read) |
| `w14-browser/W14_DRAFT_AUDIT.md` | 25,953 | `b5cdb646bbc6fd5b7d2f7fcff0c9fc147937fc6902c009837e79a741eb26c539` | ✓ (read) |
| `w14-browser/W14_R_OUTPUTS.txt` | 10,299 | `e8f8b91c7d4729c7aaaa3e2fdf03e2e0b4ece12d9cc2eabd42d16f3e621ee01a` | ✓ (read) |
| `w14-browser/draft/W14_V2_VERIFICATION.md` | 6,392 | `137b7b511147b4cb3d02e6f0ca0bda0165799a4c56b6f68c31e0632cc02c7f4e` | ✓ (read) |
| `w13-browser/runs/satisfaction300.csv` | 7,028 | `4758606afa9dfc9966cb3dd92423da876b49c5981d7056eee845e80ffe504aa1` | ✓ |
| `w13-browser/runs/wellbeing300.csv` | 8,003 | `0d6ec4d5d55febbbb7cf763186bea1d4117a0ac54abfbd7d3f5cc6d73d4a6601` | ✓ |
| `w14-browser/runs/wellbeing300.csv` | 8,003 | `0d6ec4d5d55febbbb7cf763186bea1d4117a0ac54abfbd7d3f5cc6d73d4a6601` | ✓ (byte-identical to W13 copy) |
| `w13-browser/runs/video_minutes.csv` | 2,179 | `a92bda09cb9d05c28c72219a32d2585b1190d5412c3dac9dde70425a5b3e729f` | ✓ (present, needed by 13.3-a) |

Also read: `consistency-2026-12-17/INVENTORY.md` §9 (open questions Q3, Q6 apply here).

## 2. Coding — R re-run (system R 4.3.3, `/usr/bin/Rscript --vanilla -` via stdin)

Every ` ```r ` block was extracted verbatim from the two FINALISED files (10 in W13,
7 in W14; the 14.2-ext block's `> ` blockquote prefixes stripped for extraction only,
code unchanged) and run in a fresh session from the unit's `runs/` directory.
Base R only; zero "jamovi" in either file (0 hits); no invented values.

| Block | Exit | Key values (this re-run) | Recorded outputs file |
|---|---|---|---|
| 13.1-a | 0 | seed1 run1 = run2 (0.6 after 10, 0.4953 after 10,000); seed2 (0.6, 0.5061) | match |
| 13.2-a | 0 | 300 / 289 / 228; missing 11 / 41 / 39; means 3.968858 / 4.100877; medians 4 / 4 | match |
| 13.2-b | 0 | 61 dropped, mean 3.4754098; shares ≤3: 0.5901639 / 0.2149123; tables 9/21/55/89/115 and 4/14/31/85/94 | match |
| 13.3-a | 0 | MD5 `8745b7c6…`; seed 1331; n = 108; slope 0.116 (date printed 2026-12-17 — see N1) | match except date |
| 13.4-a | 0 | X 20.0 (16.5–23.5); Y 30.0 (21.4–38.6) | match |
| 13.5-a | 0 | MD5 `3b3ab88e…`; 300 × 5; 0 dup; missing 15 / 16 / 15; sentinels 0; complete 254 / dropped 46; sleep 0.413–10.975, 3 above 10; top-5 exercise 21.0, 14.5 × 4; smallest cell 5 | match |
| 13.5-b | 0 | n = 254; 0.1380004, CI 0.06800064–0.20800021; R² 0.08907017 | match |
| 13.6-a | 0 | n = 100, base rate 0.02, accuracy 0.98, baseline 0.98, recall 0 | match |
| 13.7-a | 0 | sleep n 285, median 5.615, mean 5.565, SD 1.908, fences 0.500 / 10.640, 2 flagged; exercise n 284, median 4.0, mean 4.811, upper fence 14.062, 5 flagged; smallest cell 5 | match |
| 13.7-b | 0 | n pairs 269; Pearson r 0.2327236 | match |
| 14.1-a | 0 | 300 / 254 / 46; blanks sleep 15, exercise 16, year 0, faculty 15; each excluded row exactly 1 blank (table "1: 46"); n = 254; 0.1380004, CI 0.06800064–0.20800021; R² 0.08907017 | match |
| 14.1-b | 0 | 21-h student h 0.12040488 (3.398× mean 0.03543307), D 0.02501992; max-D row 139 = **W139**, D 0.0352; id_max_D "W139"; VIF 1.013984 | match |
| 14.2-a | 0 | n 254; 0.13800042, CI 0.06800064–0.20800021, df 245; whole-model R² 0.08907017; one-predictor r² 0.06300258 | match |
| 14.2-b | 0 | 8 rows: 254/0.138 (0.068–0.208); 253/0.149 (0.080–0.219); 253/0.124 (0.051–0.197); 254/0.136 (0.063–0.209); 254/0.145 (0.076–0.215); 254/0.496 (0.216–0.776) per doubling; 251/0.113 (0.041–0.185); 269/0.124 (0.057–0.192); id_max_D "W139" | match |
| 14.2-ext | 0 | F(1, 245) = 15.079, p = 0.0001327; n 254; 9 parameters; R² 0.03300622 → 0.08907017; added 0.05606395 | match |
| 14.4-a | 0 | weights sum 100; all-twos 50; verification 3 → 18.75; 2 → 12.5 | match |
| 14.6-a | 0 | core 115.82; electives 50.00; total 165.82 | match |

**17/17 exit 0, 0 errors, 0 warnings.** All four wellbeing blocks in W13
(13.5-a/b, 13.7-a/b) and all five in W14 carry `read.csv("wellbeing300.csv",
na.strings = c("NA", ""))` — the C5 fix is in the code, and the lesson uses the
fixed values (n = 254, 0.138), not the unfixed run's n = 269 / 0.124. The wrong
values 0.124 / 269 appear only where they belong: sensitivity row 7 (a different
missing-data rule, labelled as such) and the Part D C5 record explaining the fix.
"0.075" and "0.192" (unfixed-run CI) occur nowhere.

## 3. Content — CSV-level verification (independent of the lesson text)

Checked directly against `wellbeing300.csv` and `satisfaction300.csv` with Python:

- Sleep > 10: exactly 3 — **W050 10.015, W098 10.975, W195 10.500** — and all three
  are in the 254 complete rows (ids W050, W098, W195).
- **W195**: year 1, Science, exercise 21.0 h/week, sleep 10.5 — the 21.0-h student
  IS one of the three out-of-range sleep rows. W14 14.2.2 step 1 states the
  rows-2/6 overlap in W195; correct.
- **W139**: year 1, Arts, exercise 11.7, sleep 1.792 — the max-Cook's-D student.
  "W114" occurs nowhere in either file (the naive `w$id[kD]` trap is avoided;
  both blocks print W139 via the row-name route).
- Blank counts: faculty 15, exercise 16, sleep 15, year 0 — sum exactly 46, and
  all 46 excluded rows have exactly one blank model variable. W14 14.1.1 step 1
  states this exactly ("the three counts add to exactly 46, so each excluded
  student is blank on exactly one model variable (year has no blanks)").
- satisfaction300.csv: 300 / 289 / 228; missing 11 / 41 / 39; means 3.97 / 4.10;
  29.4% (85/289) ≤ 3; dropped-61 mean 3.48, 59.0% ≤ 3 vs kept 21.5% — all as in
  W13 13.2.2 lesson text.
- W14 nested comparison: F(1, 245) = 15.08, p = 0.0001 (R: 15.079, p = 0.0001327),
  R² 0.033 → 0.089, added 0.056, 9 parameters (intercept + 3 year + 4 faculty +
  exercise; residual df 245) — stated in the 14.2-ext OUTPUT line, the Extension
  text ("The fuller model has nine parameters…"), and Part E E-6. Consistent.
- W14 14.2-a RSQ trap: one-predictor r² 0.063 vs whole-model R² 0.089, both printed
  side by side; lesson names the trap correctly.
- W14 14.1-b VIF: R 1.013984; lesson text 1.01, Part D 1.014 — both correct at
  their stated rounding.
- W14 hours ledger: blocks A–E 43.29 + 18.65 + 26.33 + 20.65 + 6.90 = 115.82;
  E1–E5 11.55 + 9.77 + 10.45 + 9.40 + 8.83 = 50.00; total 165.82 — table in
  14.6.3 matches block 14.6-a, labelled "course-register estimates, not measured
  learner hours".

## 4. Cross-unit consistency (W13 → W14)

- W14 carries the audited W13 figures throughout: n = 254, 0.138 (95% CI
  0.068–0.208), R² 0.089 — Part 0.B, 14.1.1, 14.2-a/b, Part C. No drift.
- W14 14.6.2 quotes the two W13 13.6.2 Accept statements verbatim:
  "Each extra hour is associated with 0.61 more points (n = 120)" and
  "Scores were about 5 marks higher (95% CI 1 to 9), randomised trial" — both
  match the W13 13.6.2 key table exactly, and the six checks cover the six
  Reject statements (C5 fix present in lesson text).
- W11 figures kept distinct: 0.316 (n = 108) and 0.116 (CI 0.019–0.213) appear in
  W13 (13.1.2, 13.3.1) and in W14 only as the 14.6.2 reflection example, kept
  distinct from the capstone's 0.138.
- Forward pointers: W14 14.6.3 lesson text reads "E1 to E4 are described below;
  E5 appears only in the hours table above, with no description in the extract"
  (C4 fix present). E5 occurs 13 times in W14, all in the hours table, Part 0.D
  F-4, or Part C/E records — no lesson text depends on E5. See defect D3 for the
  one stale F-4 sentence.
- W14 closes Module 8 and the core course: navigation "14.1 ◀ 13.7, 14.6 ▶ Module 8
  post-check ▶ E1.1" is present; no footer jumps. No E5 description invented.

## 5. Study time — headers match the accepted recounts

- W13 headers: 140 / 95 / 95 / 100 / 85 / 100 / 75 = **690 min**. Subtotals
  re-added: 55+40+35+10 = 140; 50+35+10 = 95; 50+35+10 = 95; 45+45+10 = 100;
  75+10 = 85; 35+40+10+15 = 100; 65+10 = 75. Part B result line agrees
  ("140 / 95 / 95 / 100 / 85 / 100 / 75 = 690 minutes").
- W14 headers: 95 / 130 / 70 / 70 / 50 / 100 = **515 min**. Subtotals re-added:
  85+10 = 95; 55+65+10 = 130; 60+10 = 70; 60+10 = 70; 40+10 = 50;
  25+30+35+10 = 100. Part B result line agrees
  ("95 / 130 / 70 / 70 / 50 / 100 = 515 minutes").
- Word counts in Part B match the audit's accepted tables (W13 core 13,601 /
  Extension 352 / total 13,953; W14 core 10,700 / Extension 379 / total 11,079).

## 6. Style

- One author voice; British English throughout (randomised, modelling, labelled,
  organised; no American spellings found — the only "program" hits are the prefix
  of "programme").
- Title Case topic titles (e.g. "13.1 How Generative AI Fails at Statistics",
  "14.2 Capstone: Verification and Sensitivity"); minor words ("or", "per") lower
  case per standard Title Case.
- HK contexts first: District A/X/Y, MTR commute peaks, Observatory forecast,
  CUHK AI guidance, Hong Kong Education Bureau, Hong Kong university committee.
  No non-HK case study introduced in either week.
- No audit-note language in lesson text: 0 "Part E", 0 "audit note", 0 "Muse to"
  in Part A of either file (the 45 "audit" hits in W13 Part A and 13 in W14 Part A
  are legitimate lesson vocabulary — the weeks teach auditing). The "audit" word
  in W14 Part A is the course's own C.R.O.S.S. / data-audit language, not
  process leakage.
- Placeholders: 0 remain in Part A of either file. The only 2 `⟦R` occurrences
  per file are the Part C placeholder-count row and Part E E-1, both record rows
  stating "all filled in v2; 0 remain" (the W12/W13 v2 convention). No TODO/XXX/TBD.
- "TO BE EXECUTED" markers: 3 in W13, 2 in W14 — all Excel instruction lines,
  left as-is exactly as in W11–W13 v2 (see N5).
- Draw items verbatim: the "8 items from 26 in 15 topics" pool claim is not used
  ("79 items": 0 hits; "8 items from 26": only in Part 0/E records stating it is
  not used). The 13.6 check is the fixed sourced 10-item check (Draw 1, seed 200).
- 92% / 38% tallies in 13.1.3 are labelled illustrative and invented in the same
  sentence ("Illustrative tallies, invented for this picture… They are not
  measured rates from any real tool"). The EDB "64%" figure is kept only as a
  claim to reject (H5), never as a fact. The 241/268 example numbers in W14 occur
  only inside fabricated-example banners and Part 0.D/E records, never near the
  capstone's 300/254.

## 7. Referencing — re-verified by web search / live fetch in this audit

- **Wilson et al. 2017** (W13 13.3.2 Reading line + Part C): VERIFIED.
  Wilson G, Bryan J, Cranston K, Kitzes J, Nederbragt L, Teal TK (2017),
  "Good enough practices in scientific computing", *PLOS Computational Biology*
  13(6): e1005510, DOI 10.1371/journal.pcbi.1005510, PMID 28640806,
  PMCID PMC5480810, published 22 June 2017. (PLOS / PMC / PubMed records agree.)
- **Thabane et al. 2013** (W14 14.2 Reading line + Part C): VERIFIED.
  Thabane L et al. (2013), "A tutorial on sensitivity analyses in clinical
  trials: the what, why, when and how", *BMC Medical Research Methodology*
  13:92, DOI 10.1186/1471-2288-13-92, PMID 23855337, published 16 July 2013.
  (PubMed / Springer records agree.)
- **CUHK AI guidance** (W13 13.3.2 Reading line): VERIFIED by live fetch.
  The linked PDF at `math.cuhk.edu.hk` is the genuine CUHK *Guidelines on the
  Use of Artificial Intelligence Tools in Teaching, Learning and Assessments —
  A Guide for Students*, 2nd version May 2025, superseding March 2023.
- **CUHK academic-honesty guide** (W13 13.3.2 Reading line): VERIFIED by live
  fetch. The linked PDF at `socsc.cuhk.edu.hk` is *Honesty in Academic Work*,
  Version Aug 2025.
- **OpenIntro Statistics 4e** (W14 14.6.3 revision shelf): VERIFIED.
  Diez, Çetinkaya-Rundel & Barr (2019), OpenIntro Statistics, 4th ed.,
  CC BY-SA 3.0; the file's "This adaptation: CC BY-SA 4.0" label applies to
  FlippedStat's own adaptation, as stated.
- No invented citations found. Course-internal shorthand codes (GUJ, BRU, GRÄ,
  MDSR, MAT, LEV, LOD, COX, OIS, IMS, FS-M1, FS-M8) are course references, not
  external citations.
- Licence attributions correct (OpenIntro CC BY-SA 3.0 source; FlippedStat
  adaptation CC BY-SA 4.0).

## 8. Defect table

| # | Location | Defect | Evidence (exact quotes / values) | Severity | Recommended fix |
|---|---|---|---|---|---|
| D1 | `w13-browser/draft/W13_FINALISED_v2.md`, title line 1 + status line 3 | Internal header still reads **"Draft v1"** although the file is the finalised v2 (same staleness as INVENTORY Q3 for W11–W14) | `# FlippedStat v12.x — Week 13 Draft v1: Responsible Practice and Capstone Analysis` and `**Status:** DRAFT v1. Not for publication.` — filename is `W13_FINALISED_v2.md` (105,680 bytes, hash `cc81f73c…` matches the verification note) | Minor | Retitle to "Week 13 Finalised v2" and set status to "FINALISED v2" (keep "Not for publication" / Kan-owns-release line) |
| D2 | `w14-browser/draft/W14_FINALISED_v2.md`, title line 1 + status line 3 | Same stale header as D1 | `# FlippedStat v12.x — Week 14 Draft v1: Capstone Completion` and `**Status:** DRAFT v1. Not for publication.` — filename is `W14_FINALISED_v2.md` (89,392 bytes, hash `2bf0c1d3…`) | Minor | As D1, for Week 14 |
| D3 | `w14-browser/draft/W14_FINALISED_v2.md`, Part 0.D, F-4 row | Stale open instruction in a FINALISED file: the flag still asks Muse to supply an E5 one-liner, although Part E E-7 records the decision DONE (no E5 description invented) | `**F-4 (electives).** The extract describes E1–E4 but **not E5**; the hours chart lists E5 (8.83 h). E5 appears in the hours table with no description invented. **Muse to supply the E5 one-liner** if one exists.` — the file's only "Muse to" hit; Part E E-7 reads "**DONE in v2 — F-4/E5 accepted:** no E5 description invented; E5 appears only in the hours table" | Minor | Reword the F-4 flag as a closed record, e.g. "E5 one-liner: none exists in the extract; none invented (E-7)" |
| D4 | `w13-browser/`, `w14-browser/` (archiving) | No `*_FINAL*ISED_R_OUTPUTS.txt` for W13 or W14 (INVENTORY Q6) — breaks the W10/W11 convention of a dedicated finalised-R-outputs file | Directory listings show only `W13_R_OUTPUTS.txt` (11,973 bytes) and `W14_R_OUTPUTS.txt` (10,299 bytes). Their contents were regenerated from the v2 files themselves (per the verification notes) and this audit's re-run reproduces them exactly, so the record is authoritative — only the name is draft-stage | Minor | Copy/rename the verified outputs files to `W13_FINALISED_R_OUTPUTS.txt` / `W14_FINALISED_R_OUTPUTS.txt` (or record the draft-stage files as the authoritative record) |
| D5 | `w13-browser/draft/W13_FINALISED_v2.md` 13.5.1 check 5; `w14-browser/draft/W14_FINALISED_v2.md` 14.2.2 row 6 | The three out-of-range sleep values are never named in Part A lesson text: only the count and range are given, so sensitivity row 6 ("without the three sleep values above the scale") is not directly reproducible from the lesson text alone | 13.5.1 check 5: `Sleep quality **0.4** to **11.0**, against a codebook scale of 0–10: **3** value(s) above the scale maximum.` The values **10.015, 10.5, 10.975** (ids W050, W098, W195 — CSV-verified, all in the 254 complete rows) appear only in Part 0/E records (W13 E-2) and the 13.5-a OUTPUT range `sleep 0.413–10.975, 3 above 10`. W14 names W195 only in the rows-2/6 overlap sentence; W050/W098 occur nowhere in either file | Minor | Name the three values (and ids) in 13.5.1 check 5, e.g. "3 values above the scale maximum (10.015, 10.5, 10.975)" |

## 9. Notes (not defects)

- **N1 — 13.3-a OUTPUT date is a snapshot.** The recorded OUTPUT line says
  "date 2026-12-16"; this audit's re-run prints 2026-12-17 because the block
  calls `Sys.Date()`. Expected behaviour; every other field (MD5 `8745b7c6…`,
  seed 1331, n = 108, slope 0.116) reproduces exactly.
- **N2 — Length over guideline, recorded not trimmed.** 13.1 core 2,894 and
  14.2 core 2,854 exceed the ~2,500-word guideline; both are recorded in Part B
  and accepted by decision (W13 E-7, W14 E-11). No substance was moved to
  Extension to force a fit.
- **N3 — 14.6.3 rounding boundary.** Exact 32.68 min rounds to 35, 0.18 from the
  32.5 boundary; retained per the W9 F3 precedent and recorded in Part B.
- **N4 — Excel counterparts unexecuted.** 3 Excel lines in W13, 2 in W14 remain
  "TO BE EXECUTED" — the W11–W13 v2 convention; Excel is not installed on this
  VM, and the R routes print the same quantities (count 254, slope/CI, R² 0.089,
  one-predictor r² 0.063).
- **N5 — W13 13.6.1 does not name "Draw 1, seed 200" in Part A.** The draw
  identity is recorded in Part 0 (F-8) and Part E E-4; the ten items are
  presented directly in the lesson. Not a defect.
- **N6 — W14 Part 0.A chapter-plan note.** The plan file was resent after the
  draft and Copilot confirmed processing; the update is recorded in 0.A and
  E-2. No drafting change follows. Closed, not a defect.

## 10. Method note

- Hashes: `sha256sum` on the canonical files before reading (both match
  INVENTORY.md §1).
- R: system `/usr/bin/Rscript`, R 4.3.3 (2024-02-29), `--vanilla`, fresh session
  per block, stdin redirect (`Rscript --vanilla - < block.R`), working directory
  the unit's `runs/`; no apt use; the local extraction at `~/workspace/r-local/`
  was not needed.
- CSVs: independent Python recomputation from the delivered files (not from the
  lesson text).
- Citations: web search (PLOS/PMC/PubMed; PubMed/Springer) plus live fetch of
  both CUHK PDFs and a search check of the OpenIntro 4e licence, all on
  2026-12-17.
- Nothing was modified. The only new file is this report.

## Defect counts

| Severity | Count |
|---|---|
| Critical | 0 |
| Major | 0 |
| Minor | 5 (D1–D5) |
| **Total** | **5** |
