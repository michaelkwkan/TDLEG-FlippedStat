# Fix Log — Electives E1–E2 (Muse-only, Kan's instruction 2026-12-17 ~15:05 HKT)

**Date:** 2026-12-17 ~15:24 HKT. **Fixer:** FIX subagent (Muse-only job).
**Scope:** E1 and E2 ONLY. No other unit touched (E5, C2, C3, C4 untouched; no other file in `e1-browser/` or `e2-browser/` modified — only the two canonical files below).
**Basis:** `AUDIT_E1-E2.md` (0 Critical, 0 Major, 7 Minor). Fixes M1–M6 applied. **M7 NOT applied — OPEN, Kan's call** (see §M7).
**Method:** every target string was verified in the file before changing it; replacements asserted to occur exactly once. R re-run in `/tmp/fix_e1e2/` against a copy of `course_completion.csv`; no workspace data file touched.

## Files changed

| File | Before | After |
|---|---|---|
| `e1-browser/draft/E1_FINALISED_v2.md` | 196,443 bytes, SHA-256 `9d5dbcc20de5b7ffcd90e741d4f6fc64cf7161a54dd9cd7d438e0399f4528325` | **196,447 bytes, SHA-256 `4793a17b52c2012ae51e438888ad639feeb251724161689aee0a06001ff43588`** |
| `e2-browser/draft/E2_FINALISED_v2.md` | 170,053 bytes, SHA-256 `7faab7c55afaac806d5b383f9727533bb0c1fe2b4d87e5b524498b564cccfb20` | **170,393 bytes, SHA-256 `c457b6f588e6fbf0081f031b18ad9926e90194a212d439de47b1bfedcaafb7c1`** |

E1 byte delta +4 is fully explained by the M6 edit alone (M1 edits are length-neutral); verified by recomputation from the replacement pairs.

## M1 — E1 Part B word count stale (E1.4 Extension) — APPLIED

**Evidence (verified in file before fixing).** EXT block lines 620–657, whitespace split excluding the `<!-- EXT START -->` / `<!-- EXT END -->` marker lines = **755 words** (raw split 763, markers 8). Line 650 ("Recompute" panel) alone = **142 words**; 755 − 142 = 613 ≈ the recorded 612 (pre-restoration figure, ±1 method noise). The auditor's recount (Extension 2,196) is confirmed, not taken on trust: all 16 Part B topic rows re-summed from the file — core 25,232, Extension **2,196**, total **27,428**, source 60,194; every row satisfies core + Extension = total.

**Before** (Part B, lines 2226 and 2239):

- `| E1.4 ANOVA for Designed Experiments | 969 | 612 | 1,581 | 3,306 | 39 | 55 |`
- `| **E1** | **25,232** | **2,053** | **27,285** | **60,194** | **693** | **1,395** |`

**After:**

- `| E1.4 ANOVA for Designed Experiments | 969 | 755 | 1,724 | 3,306 | 39 | 55 |`
- `| **E1** | **25,232** | **2,196** | **27,428** | **60,194** | **693** | **1,395** |`

Extension total 2,053 → 2,196 (+143); E1 total 27,285 → 27,428 (+143); E1.4 total 1,581 → 1,724. Core unchanged. Study-time headers unaffected (Extensions carry 0 min). Note: the auditor's "~2,195 / ~27,427" was approximate; the exact recomputed figures are 2,196 / 27,428.

## M2 — E2.15 Q6/Q7 not verbatim — APPLIED

**Evidence (verified in file before fixing).** Source Quick Checks: line 931 `**Quick check.** Mantel–Haenszel assumes… equal stratum sizes · …`; line 795 `**Quick check.** McNemar uses… only discordant pairs · all four cells · …`. Post-check lines 2184–2185 differed in exactly the two options named by the audit. Q1–Q5, Q8 were already verbatim (not re-checked here beyond the audit's verification).

**Before** (lines 2184–2185):

- `**Q6.** Mantel–Haenszel assumes… equal sizes of the strata · no confounding · similar ORs across strata · a rare outcome in every stratum`
- `**Q7.** McNemar uses… only discordant pairs · all four cells of the table · the row and column totals · expected counts`

**After:**

- `**Q6.** Mantel–Haenszel assumes… equal stratum sizes · no confounding · similar ORs across strata · a rare outcome in every stratum`
- `**Q7.** McNemar uses… only discordant pairs · all four cells · the row and column totals · expected counts`

Both options are now byte-identical to the source Quick Check options (lines 931, 795). The post-check intro (line 2173) and the F-9/F-10 record (line 62) claiming "Q1–Q8 are all verbatim E2 Quick Checks" are now accurate as written; no change to either was needed. Post-fix grep: `equal sizes of the strata` 0 hits; `all four cells of the table` 0 hits.

## M3 — "from" vs "From" title capitalisation — APPLIED

**Evidence (verified in file before fixing).** E1 uses lowercase throughout: header line 131 `## E1.1 Pre-Check: Readiness from the Core (Formative)`, nav line 188, nav line 2111 (`▶ E2.1 Pre-Check: Readiness from the Core`), Part B row line 2223 — all "from". E2 header line 128 was the sole "From": `# E2.1 Pre-Check: Readiness From the Core`. Standard title case lowercases the preposition "from" (Chicago); the E1 form is also the majority form (4 uses vs 1). Title Case governs, so E2 was aligned to E1, not the reverse.

**Before** (E2 line 128): `# E2.1 Pre-Check: Readiness From the Core`
**After** (E2 line 128): `# E2.1 Pre-Check: Readiness from the Core`

No change to E1 (already correct). Post-fix grep: `Readiness From` 0 hits in both files; all five occurrences of the title now read "Readiness from the Core".

## M4 — Stale MASS-absent record (E2.7-a profile CIs) — APPLIED, C6 closed

**Evidence — my own re-run, not the auditor's values on trust.** System R 4.3.3 (`/usr/bin/Rscript`, MASS present — `requireNamespace("MASS")` TRUE). The E2.7-a code block (lines 951–960) was extracted verbatim and run with stdin redirect (`Rscript --vanilla -`) in `/tmp/fix_e1e2/` against a copy of `course_completion.csv`. Exit 0, no errors. Output:

```
(Intercept) -3.17780077 0.34309319
sessions     0.25047833 0.02545106
groupB       0.09409771 0.25020197
Wald 95% CIs:  intercept (0.0213, 0.0816); sessions (1.2221, 1.3503); groupB (0.6728, 1.7941)
Profile CIs (exp(confint(fit))):
(Intercept) 0.02057097 0.07921386
sessions    1.22461118 1.35341878
groupB      0.67264476 1.79745605
OR for 10 sessions 12.24091
```

My run **reproduces the auditor's values exactly**: sessions (1.225, 1.353), group B (0.673, 1.797), intercept (0.021, 0.079). The block was re-run a second time after the edit (same verbatim lines 951–960); identical profile CIs, exit 0. The code block itself was not changed — only its OUTPUT record.

**Before** (OUTPUT line 964): `… OR for 10 sessions 12.24. Profile CIs (exp(confint(fit))) NOT run — MASS absent in this environment (C6); Wald CIs govern the lesson`

**After** (OUTPUT line 964): `… OR for 10 sessions 12.24. Profile CIs (exp(confint(fit))): intercept (0.021, 0.079); sessions (1.225, 1.353); group B (0.673, 1.797) — agree with the Wald CIs to 2 dp; Wald CIs govern the lesson`

Part C (line 2354) updated to close the same stale record:
**Before:** `Base R only, except the guarded optional MASS/nnet cross-checks (D-3). Profile-likelihood CIs in E2.7-a (\`exp(confint(fit))\`) need MASS, which is absent from the local R extraction; the line is kept and the lesson uses the Wald CIs (C6).`
**After:** `Base R only, except the guarded optional MASS/nnet cross-checks (D-3). Profile-likelihood CIs in E2.7-a (\`exp(confint(fit))\`) need MASS; re-run 2026-12-17 on system R 4.3.3 (MASS present) gives intercept (0.021, 0.079), sessions (1.225, 1.353), group B (0.673, 1.797), agreeing with the Wald CIs to 2 dp; the lesson uses the Wald CIs (C6 closed).`

No lesson number changes (Wald CIs still govern the lesson). Post-fix grep: `MASS absent` 0 hits in both files. Note on the "agree to 2 dp" wording: profile vs Wald differ by ≤0.003 on every bound (sessions 1.225/1.353 vs 1.222/1.350; group B 0.673/1.797 vs 0.673/1.794), i.e. agreement within 0.01, as the audit stated.

## M5 — Line-1539 AUC comparison — NO CHANGE (verified accurate, kept)

**Evidence.** Full passage read (E2.10.3, lines 1529–1545): `1. AUC = 0.833 (the source stated 0.836, to be compared).` The old-spine value 0.836 appears only as a labelled comparison, never as a lesson number — the lesson figure is the seed-2483 R value 0.833. Accuracy verified against the frozen source: `E2_FROZEN_SOURCE_EXTRACT.txt` line 4280 states `AUC = 0.836 for the course model` (also lines 4305, 4308). The comparison is therefore accurate, and per the task's rule (keep the labelled comparison only if it is accurate) it stays as written. The audit's recommendation was "leave as is … or move the comparison to Part E. Kan's call; no number changes either way" — no number changes either way, and the comparison is verified true, so no edit was made. Line 1539 is byte-identical before and after this fix pass.

## M6 — E1 end line — APPLIED

**Evidence (verified in file before fixing).** E1 line 2363: `**Draft complete: all sixteen topics, E1.1 to E1.16, in study order. Not cut off.**` — carried over verbatim from v1 (identical line in `draft_E1_v1.md`). E2 line 2483 form: `*End of FINAL v2. All fifteen topics finalised, E2.1 to E2.15. Output was not cut off.*`

**Before** (E1 line 2363): `**Draft complete: all sixteen topics, E1.1 to E1.16, in study order. Not cut off.**`
**After** (E1 line 2363, E2's form with E1's topic count): `*End of FINAL v2. All sixteen topics finalised, E1.1 to E1.16. Output was not cut off.*`

Post-fix grep: `Draft complete` 0 hits in both files.

## Authority note — E2 R-outputs variants — ADDED (Part C)

Per audit §9.3 ("one-line authority note in Part C or the E2 folder"), added to the Part C intro (line 2339), appended to the existing sentence naming `E2_R_OUTPUTS_V2.txt`:

**Added:** `Authority note: \`E2_R_OUTPUTS_V2.txt\` is authoritative; \`E2_R_OUTPUTS.txt\` is superseded v1 history (19/27 blocks, the 8 D-1 errors); \`E2_R_OUTPUTS_SEED2483.txt\` is value-identical to V2.`

The 19/27 + 8 D-1-errors figures are the audit's §6 finding. No change to any R-outputs file.

## M7 — LSJ attribution note in Part E — OPEN (Kan's call, NOT decided)

No edit made. As the audit records (M7): no LSJ/Navarro/"Learning Statistics" attribution note exists in Part E or chapter notes of either file; the recorded handling is Decision C, "replaced, not credited" (E1 line 41; E2 line 55); the audits assert no excluded-textbook material remains, but whether Decision C also covers any residual LSJ-derived *structure* (e.g. E2.5's Fisher/McNemar sections mirroring LSJ §10.6/§10.7 in placement, though rewritten from scratch) is undecided. **Kan to confirm whether Decision C's "replaced, not credited" stands for structure as well as text/data; if not, add a Part E attribution note (never in lesson text). No attribution was invented in the meantime.**

## Post-fix verification (2026-12-17 ~15:24 HKT)

- New hashes/sizes: E1 196,447 bytes `4793a17b52c2012ae51e438888ad639feeb251724161689aee0a06001ff43588`; E2 170,393 bytes `c457b6f588e6fbf0081f031b18ad9926e90194a212d439de47b1bfedcaafb7c1`.
- `jamovi`: 0 hits in both files. Placeholders (TODO/XXX/TBD/FIXME): 0 hits in both files.
- `DRAFT v1` / `Draft v1`: **1 hit in E1, 0 in E2** — the single E1 hit is inside the Part E row E-13 (line 2360), the historical record that the "Draft v1" title and "DRAFT v1" status were corrected to FINAL v2. It is a record of the correction, not a live status; removing it would destroy the audit trail, so it was left in place. Zero live occurrences remain in either file.
- `Draft complete`: 0 hits in both files. `MASS absent`: 0 hits in both files.
- E1 Part B re-summed from the file: 16 topic rows, core 25,232, Extension 2,196, total 27,428, source 60,194; every row satisfies core + Extension = total.
- E2.7-a block re-run twice (before and after the edit) on system R 4.3.3 with MASS present; exit 0 both times; profile CIs identical and equal to the values now recorded in OUTPUT line 964.
- No other file modified: only the two canonical files carry a 2026-12-17 mtime; the `*_V2_VERIFICATION.md` files and all other files in `e1-browser/` and `e2-browser/` are untouched.
- Work files for this pass: `/tmp/fix_e1e2/` (R script `e27a.R`, `apply_fixes.py`, copy of `course_completion.csv`) — scratch only, not part of the deliverable.
