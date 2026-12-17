# Fix Log — Weeks 13–14 (Muse-only fix pass)

**Fixer:** Muse (FIX subagent). **Date:** 2026-12-17 HKT.
**Scope:** W13, W14 ONLY. No other unit, E5, C2, C3, C4 touched. No Copilot contact,
no publishing, no deploys, no spending.
**Input:** `AUDIT_W13-W14.md` (PASS with 5 Minor defects D1–D5, 0 Critical, 0 Major),
`INVENTORY.md` §1/§9.
**Method:** exact text verified in the file before every edit; R blocks re-run from
the edited v2 files (system R 4.3.3, `/usr/bin/Rscript --vanilla -` via stdin,
fresh session per block, working directory the unit's `runs/`).

## Before / after — canonical files

| File | Before (bytes / SHA-256) | After (bytes / SHA-256) |
|---|---|---|
| `w13-browser/draft/W13_FINALISED_v2.md` | 105,680 / `cc81f73cbc805aa7c6a8c55f5d517c6ff180ec05338ac68f69c57221765142f4` | **105,720** / `bb10fecb8b03094e71b9055b5d2e8798b4cd00d6628689e0ffdd8e1e31612841` |
| `w14-browser/draft/W14_FINALISED_v2.md` | 89,392 / `2bf0c1d3d29a399607837c87167b3c3891d9bcad70e88953c7cbf2146c2221d7` | **89,404** / `a89bbd8e72fd827c889b738d3f7b00360984efcaa2e7fd31d0f0e13e1b85f990` |

Pre-fix hashes matched `AUDIT_W13-W14.md` §1 and `INVENTORY.md` §1 exactly.

## D1 — W13 stale header (Minor) — FIXED

- **Location:** `w13-browser/draft/W13_FINALISED_v2.md`, lines 1 and 4.
- **Before (verified in file):**
  - Line 1: `# FlippedStat v12.x — Week 13 Draft v1: Responsible Practice and Capstone Analysis`
  - Line 4: `**Status:** DRAFT v1. Not for publication. The live site (v11.33) stays frozen and untouched. Kan is Director; publishing and release decisions are his alone.`
- **After:**
  - Line 1: `# FlippedStat v12.x — Week 13 FINAL v2: Responsible Practice and Capstone Analysis`
  - Line 4: `**Status:** FINAL v2. Not for publication. The live site (v11.33) stays frozen and untouched. Kan is Director; publishing and release decisions are his alone.`
- **Evidence:** wording follows the E1 precedent (`e1-browser/draft/E1_FINALISED_v2.md`
  lines 1/4: "Elective E1 FINAL v2" / "**Status:** FINAL v2."). No lesson content changed.
  Byte delta for the file overall: +40 (D1 + D5 combined).

## D2 — W14 stale header (Minor) — FIXED

- **Location:** `w14-browser/draft/W14_FINALISED_v2.md`, lines 1 and 4.
- **Before (verified in file):**
  - Line 1: `# FlippedStat v12.x — Week 14 Draft v1: Capstone Completion`
  - Line 4: `**Status:** DRAFT v1. Not for publication. …` (same status sentence as W13)
- **After:**
  - Line 1: `# FlippedStat v12.x — Week 14 FINAL v2: Capstone Completion`
  - Line 4: `**Status:** FINAL v2. Not for publication. …` (rest of sentence unchanged)
- **Evidence:** same E1 precedent as D1. Byte delta: +12 (D2 + D3 combined).

## D3 — W14 stale E5 instruction, Part 0.D F-4 (Minor) — FIXED

- **Location:** `w14-browser/draft/W14_FINALISED_v2.md`, line 100 (Part 0.D).
- **Before (verified in file, the file's only "Muse to" hit):**
  - `- **F-4 (electives).** The extract describes E1–E4 but **not E5**; the hours chart lists E5 (8.83 h). E5 appears in the hours table with no description invented. **Muse to supply the E5 one-liner** if one exists.`
- **After:**
  - `- **F-4 (electives).** The extract describes E1–E4 but **not E5**; the hours chart lists E5 (8.83 h). E5 appears in the hours table with no description invented. E5 one-liner: none exists in the extract; none invented (E-7).`
- **Evidence:** the stale instruction is removed and the row is now a closed record,
  consistent with Part E E-7 (line 999): "**DONE in v2 — F-4/E5 accepted:** no E5
  description invented; E5 appears only in the hours table". No E5 one-liner or E5
  description was invented. Post-fix "Muse to" hits in W14: 0.

## D4 — Missing finalised R-outputs files (Minor) — FIXED

- **New files (draft/ directory, W11 precedent):**
  - `w13-browser/draft/W13_FINALISED_R_OUTPUTS.txt` — 11,973 bytes,
    SHA-256 `4e795e198cc066be337b6b198a0de4ff5dfb29a5696d49b960ec6e08cf17e250`
  - `w14-browser/draft/W14_FINALISED_R_OUTPUTS.txt` — 10,299 bytes,
    SHA-256 `15597ef386886c2db16afa3f11652a5c028de55315a51044ce165bb6c161419f`
- **Method:** generated fresh by extracting the ` ```r ` blocks verbatim from the
  edited v2 files and running them in R 4.3.3 (`/usr/bin/Rscript --vanilla -`,
  stdin redirect, fresh session per block, `runs/` as working directory), using
  the units' own runner scripts `w13-browser/run_w13_blocks.py` and
  `w14-browser/run_w14_blocks.py` (the 14.2-ext block's `> ` blockquote prefixes
  stripped for extraction only, code unchanged). No code was edited; each block
  was preceded only by `pdf(NULL)`.
- **Run result:** W13 10/10 blocks exit 0, W14 7/7 blocks exit 0 — 17/17, 0 errors,
  0 warnings, 0 stderr output. All key values reproduce the audit's recorded
  outputs (seed draws, 300/289/228 ledgers, n = 254, 0.1380004, CI 0.068–0.208,
  R² 0.08907017, W139 max Cook's D, F(1, 245) = 15.079, weights sum 100,
  hours ledger 115.82 + 50.00 = 165.82).
- **Diff vs the recorded draft-stage files** (`w13-browser/W13_R_OUTPUTS.txt`,
  `w14-browser/W14_R_OUTPUTS.txt`), ignoring elapsed-time lines:
  - W14: **no differences** (diff exit 0).
  - W13: exactly **one** differing line — block 13.3-a prints
    `1 2026-12-17 R version 4.3.3 (2024-02-29) video_minutes.csv` where the
    recorded file has `2026-12-16`. Expected: the block calls `Sys.Date()`
    (audit N1, snapshot behaviour); every other field reproduces exactly
    (MD5 `8745b7c6…`, seed 1331, n = 108, slope 0.116).
- **Note:** the new files were generated from the edited v2 files, but no R code
  changed (see "R-code integrity" below), so they are the finalised record of the
  same code the audit verified.

## D5 — Sleep values unnamed in W13 lesson text (Minor) — FIXED

- **Location:** `w13-browser/draft/W13_FINALISED_v2.md`, line 731 (13.5.1 check 5).
- **Before (verified in file):**
  - `| 5. Ranges | Sleep quality **0.4** to **11.0**, against a codebook scale of 0–10: **3** value(s) above the scale maximum. Exercise **0.1** to **21.0** hours per week | …`
- **After:**
  - `| 5. Ranges | Sleep quality **0.4** to **11.0**, against a codebook scale of 0–10: **3** value(s) above the scale maximum (W050 10.015, W098 10.975, W195 10.500). Exercise **0.1** to **21.0** hours per week | …`
- **Evidence — values re-verified independently from the CSV (not copied from the audit):**
  `w13-browser/runs/wellbeing300.csv` (SHA-256 `0d6ec4d5…`, byte-identical to the
  W14 copy): sleep > 10 gives exactly three rows — W050 10.015, W098 10.975,
  W195 10.500 — and all three are in the 254 complete rows (no blank in
  sleep_quality / exercise_h_week / year / faculty). The W14 14.2.2 row-6
  sensitivity ("without the three sleep values above the scale") is now directly
  reproducible from the W13 lesson text.
- **Consequence flagged (not silently fixed):** the insertion adds 6 whitespace-delimited
  tokens to the Part A lesson text, so the Part B word-count record at line 1034
  (core 13,601) is now stale by that amount. Part B was **not** edited: no recount
  script exists for W13 and the exact counting method is not on record, so the
  count was left for a recount pass rather than guessed. Parent to decide.

## Post-fix verification (both canonical files)

| Check | W13 | W14 |
|---|---|---|
| New bytes / SHA-256 | 105,720 / `bb10fecb…` (see table above) | 89,404 / `a89bbd8e…` |
| "DRAFT v1" / "Draft v1" hits | 0 | 0 |
| "jamovi" hits | 0 | 0 |
| "Muse to" hits | 0 | 0 |
| "FINAL v2" in title (line 1) + status (line 4) | yes / yes | yes / yes |
| `⟦R` occurrences | 2 | 2 |
| TODO / XXX / TBD | 0 | 0 |

- The 2 `⟦R` hits per file are the pre-existing Part C placeholder-count row and
  Part E E-1, both record rows stating "all filled in v2; 0 remain" (the W12/W13 v2
  convention noted in audit §6) — **0 live placeholders remain in Part A**.
- **R-code integrity:** no fix text appears inside any ` ```r ` block (0 of 10 W13
  blocks, 0 of 7 W14 blocks contain "FINAL v2", "W050", or "E5 one-liner"); the
  only edits were header lines (1, 4), the F-4 record (W14 line 100), and the
  13.5.1 table row (W13 line 731). No R block was touched. The R blocks were
  nonetheless re-run in full as part of D4: 17/17 exit 0 (see D4).
- No other file was modified. The draft-stage `W13_R_OUTPUTS.txt` /
  `W14_R_OUTPUTS.txt` were read only, never overwritten.

## Defect counts after this fix pass

| Severity | Before | After |
|---|---|---|
| Critical | 0 | 0 |
| Major | 0 | 0 |
| Minor | 5 (D1–D5) | **0** |
| **Total** | **5** | **0** |

## Open item for the parent (not a defect)

- W13 Part B core word count (13,601, line 1034) is stale by +6 tokens after the
  D5 insertion; a recount pass is needed if the recorded count must stay exact.
