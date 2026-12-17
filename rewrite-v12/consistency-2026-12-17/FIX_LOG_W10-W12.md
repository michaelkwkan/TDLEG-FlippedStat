# FlippedStat W10–W12 Fix Log

**Fix agent:** Muse (FIX subagent). **Date:** 2026-12-17 (HKT).
**Mode:** Muse-only fix job per Kan's instruction 2026-12-17 ~15:05 HKT (fixing errors and
minor amendments under Kan's standing delegation). No Copilot contact, no publishing,
no deploys, no spending.
**Scope:** Weeks 10, 11, 12 ONLY. E5, C2, C3, C4 and all other units untouched.
**Input:** `consistency-2026-12-17/AUDIT_W10-W12.md` (0 Critical, 0 Major, 7 Minor D1–D7).
Every finding was verified in the file before it was changed; exact before/after values
below are quoted from the files.

## 0. Pre-fix state (verified against INVENTORY.md)

| File | Bytes | SHA-256 |
|---|---|---|
| `w10-browser/draft/W10_FINALISED_v2.md` | 159,942 | `a454e428c71b33610c3563091ec89313477e59987937f99bfc4cfc27f3d3bdc6` |
| `w11-browser/draft/W11_FINALISED_v2.md` | 139,227 | `8577833e2d792a8819368c57333f09f36c12cea6d9303962b59c8c533485b2f8` |
| `w12-browser/draft/W12_FINALISED_v2.md` | 134,036 | `f08d72f158d9aff5edc5f3e1b7e5fd5dfbc60257e14bb970f87ffe0e9a360bb8` |

All three matched the inventory hashes exactly before any edit.

## 1. Fixes applied

### D1 — Stale "DRAFT v1" headers (W11, W12) — FIXED

W10's header was already correct and was not touched. W11/W12 were changed to
"FINAL v2", following the E1 / W13 / W14 precedent
(E1 line 1: `# FlippedStat v12.x — Elective E1 FINAL v2: …`, line 4: `**Status:** FINAL v2.`;
W13/W14 headers read identically). Note the W12 status line used a semicolon
("Kan is Director; publishing…") where W11 used a comma ("Kan is Director, and
publishing…"); each file's own punctuation was preserved — only "DRAFT v1" → "FINAL v2"
and "Draft v1" → "FINAL v2" changed.

**W11, line 1 — before:**
`# FlippedStat v12.x — Week 11 Draft v1: Multiple Regression and Adjustment`
**after:**
`# FlippedStat v12.x — Week 11 FINAL v2: Multiple Regression and Adjustment`

**W11, line 4 — before:**
`**Status:** DRAFT v1. Not for publication. The live site (v11.33) stays frozen and untouched. Kan is Director, and publishing and release decisions are his alone.`
**after:**
`**Status:** FINAL v2. Not for publication. The live site (v11.33) stays frozen and untouched. Kan is Director, and publishing and release decisions are his alone.`

**W12, line 1 — before:**
`# FlippedStat v12.x — Week 12 Draft v1: Prediction, Validation and Fairness`
**after:**
`# FlippedStat v12.x — Week 12 FINAL v2: Prediction, Validation and Fairness`

**W12, line 4 — before:**
`**Status:** DRAFT v1. Not for publication. The live site (v11.33) stays frozen and untouched. Kan is Director; publishing and release decisions are his alone.`
**after:**
`**Status:** FINAL v2. Not for publication. The live site (v11.33) stays frozen and untouched. Kan is Director; publishing and release decisions are his alone.`

### D2 — Diary-fit intercept missing from W11 11.4-a prose — FIXED

Verified first: W10 line 363 states the full fit; W11 had 0 hits for "112.83"
before the fix; the block's own recorded R output prints the intercept
(`W11_FINALISED_R_OUTPUTS.txt`, block 11.4-a: `(Intercept) 112.832173`,
`sleep -8.709949`). No number changed — the intercept was already in R; it is
now also in the prose and the OUTPUT line, so W10/W11 state the fit identically.

**W11 line 822 (11.4-a prose, item 1) — before:**
`1. *Sleep alone:* slope −8.71 (SE 0.484).`
**after:**
`1. *Sleep alone:* ŷ = 112.83 − 8.71 × sleep (slope −8.71, SE 0.484). Two hours less sleep predicts about 2 × 8.71 = 17.4 points more tiredness.`
(The second sentence is the D3 addition; see D3.)

**W11 line 837 (OUTPUT 11.4-a) — before:**
`` `OUTPUT 11.4-a — executed by Muse (R 4.3.3): r = 0.966; sleep alone −8.71 (SE 0.484); + bed: sleep −8.89 (SE 1.88), bed 0.178 (SE 1.84); F = 160.5, R² 0.768; SE ratio 3.89; hours/minutes gives NA` ``
**after:**
`` `OUTPUT 11.4-a — executed by Muse (R 4.3.3): r = 0.966; sleep alone ŷ = 112.83 − 8.71 × sleep (slope −8.71, SE 0.484); + bed: sleep −8.89 (SE 1.88), bed 0.178 (SE 1.84); F = 160.5, R² 0.768; SE ratio 3.89; hours/minutes gives NA` ``

### D3 — "17.4 points" two-hour reading stated nowhere in W10/W11 — FIXED

Verified first: "17.4" had 0 hits in both W10 and W11 before the fix. The reading
is the one reused in E1/E4 (E1 line 650: "the fitted difference between an 8-hour
night and a 6-hour night is 2 × 8.71 = 17.4 tiredness points"). Added in the same
words to the diary-fit passage in W10 (where the fit is fully stated) and to
W11 11.4-a. Arithmetic: 2 × 8.71 = 17.42 → 17.4 at the lesson's rounding, matching E1.

**W10 line 363 (10.2-d) — before:**
`The diary line is ŷ = 112.83 − 8.71 × sleep (r = −0.876). It is a much tighter cloud than the lab file, which is useful contrast for 10.3.4.`
**after:**
`The diary line is ŷ = 112.83 − 8.71 × sleep (r = −0.876). Two hours less sleep predicts about 2 × 8.71 = 17.4 points more tiredness. It is a much tighter cloud than the lab file, which is useful contrast for 10.3.4.`

**W11 line 822 (11.4-a)** — the sentence `Two hours less sleep predicts about 2 × 8.71 = 17.4 points more tiredness.` was added as part of the D2 edit above.

### D4 — Degree-1 test RMSE 4.38 omitted from W11 11.5.4 — FIXED

Verified first by re-reading the recorded R output (`W11_FINALISED_R_OUTPUTS.txt`,
block 11.5-d, seed 1154): degree 1 `train 4.483, test 4.379` → 4.48 / 4.38 at the
lesson's rounding; degree 5 test 3.241 (minimum); degree 12 train 1.918 / test 24.658.
W12 §12.1.2 already states 4.48 / 4.38 / 3.24 / 1.92 / 24.66; W11 now prints the
same baseline. No number changed.

**W11 line 1208 (11.5.4 prose, item 1) — before:**
`1. Training RMSE falls steadily, from 4.48 at degree 1 to 1.92 at degree 12.`
**after:**
`1. Training RMSE falls steadily, from 4.48 at degree 1 to 1.92 at degree 12; test RMSE at degree 1 is 4.38.`

**W11 line 1225 (OUTPUT 11.5-d) — before:**
`` `OUTPUT 11.5-d — executed by Muse (R 4.3.3): train RMSE 4.48 → 1.92; test RMSE smallest at degree 5 (3.24), 24.66 at degree 12` ``
**after:**
`` `OUTPUT 11.5-d — executed by Muse (R 4.3.3): train RMSE 4.48 → 1.92; test RMSE 4.38 at degree 1, smallest at degree 5 (3.24), 24.66 at degree 12` ``

### D7 — Missing `W12_FINALISED_R_OUTPUTS.txt` — FIXED

Generated by extracting all 16 labelled ` ```r ` blocks from
`w12-browser/draft/W12_FINALISED_v2.md` and running each verbatim in a fresh
`/usr/bin/Rscript --vanilla` session (R 4.3.3), preceded only by `pdf(NULL)`,
using the existing `w12-browser/run_w12_blocks.py` runner, working directory
`consistency-2026-12-17/work/fix_w12_run/` with the `w12-browser/runs/` CSVs
copied in. No apt use; `~/workspace/r-local/bin/Rscript` not used.

**Result: 16/16 exit 0, 0 failures** — labels 12.1-a, 12.2-a, 12.2-b, 12.2-c,
12.2-d, 12.3-a, 12.3-b, 12.3-c, 12.4-a, 12.5-a, 12.5-b, 12.6-a, 12.6-b, 12.6-c,
12.7-a, 12.8-a (full per-block exit list in the run output; run script:
`w12-browser/run_w12_blocks.py`).

**Verification against the recorded outputs:** the fresh run was diffed against
`w12-browser/W12_R_OUTPUTS.txt` (SHA-256 `adee09dc…`). The only differences are
inside the 12.6-c block — exactly as expected: the recorded file holds the old
verbatim draft code (exit 1, `Error in est - mean(est)`) plus a FIXED appendix,
while the fresh run holds the fixed code as printed in v2, exit 0, with
`gap_round10 = 22.30924`, `gap_round10_explore = 16.48942` (lesson: 22.31 / 16.49),
matching both the appendix and `draft/W12_126C_FRESH_RERUN.txt`. All other 15
blocks reproduce the recorded output byte-for-byte (ignoring elapsed-time stamps).

**File placed:** `w12-browser/draft/W12_FINALISED_R_OUTPUTS.txt`
(18,472 bytes, SHA-256 `107e00929a04f8b8995729ef6e9fdfec0fd130be9a5ba781e4d788ee4951e032`),
headered as the FINALISED record for `W12_FINALISED_v2.md` (post-fix SHA-256
`ba056efb…`, see §3), following the W11 precedent. This closes the naming-pattern
gap (W10 and W11 already had FINALISED R-outputs files).

## 2. Open items (not fixed — need a ruling)

### D5 — `openintro` dependency in W11 block 11.5-ext — OPEN

**Investigation (no CSV exists; block left exactly as is; nothing installed):**
- `w11-browser/data/` does not exist.
- `fixpass/data/` does not exist (`~/workspace/flippedstat/website_rebuild/fixpass/`
  has no `data/` subdirectory).
- No `loans*` / `mario*` / `kart*` CSV in `w10-browser/`, `w11-browser/` or
  `w12-browser/` — the only CSVs there are the course files
  (`sleep_diary.csv`, `sleep_diary_plus.csv`, `video_minutes.csv`,
  `hk_district_profile_2016_2025.csv`, `revision_quiz.csv`, `fairness_screen.csv`,
  `bursary50.csv`, `hall_heights.csv`, `household_rent.csv`, `power_weekly.csv`,
  `lab_rows_from_build.csv`).
- No loans/Mario Kart CSV in the audit working directory
  (`consistency-2026-12-17/work/` — only block scripts, rerun logs and `rlib/`).
- The frozen standalone (`w7-browser/whole-build/FlippedStat_v11.33_standalone.part*.txt`)
  is prose text, not a data file; `w11-browser/W11_FROZEN_SOURCE_EXTRACT.txt`
  contains no `loans_full_schema` / `mariokart` data object, only lesson prose.
- The block itself is untouched: line 1062 still reads
  `library(openintro)` and its figures (n = 9,974, R² = 0.2604, adjusted 0.2597,
  Mario Kart 42.87 + 10.90, n = 141) were already verified by the audit after a
  CRAN install into the audit's side library `consistency-2026-12-17/work/rlib/`
  (pre-existing; this fix job installed nothing and did not re-run the block).
- The dependency is already disclosed in W11 Part D (line ~1616):
  "Needs the `openintro` package | 11.5-ext (optional Extension; package installed
  from CRAN; …)".

**Decision needed (Kan's call):** base-R-only rule vs the disclosed `openintro`
dependency. Options: (a) keep the disclosed CRAN-install prerequisite (figures
verified, no change); (b) authorise vendoring the data — export
`loans_full_schema` / `mariokart` from the already-installed `openintro` package
in the audit side library into CSVs and rewrite 11.5-ext to `read.csv` — this was
NOT done here because the task's condition was "if a CSV exists", and none does.

### D6 — "jamovi" in Part 0 / Part E provenance notes — OPEN (left unchanged)

Verified counts after the fix: **8 occurrences total** — W10: 7 (lines 43, 44 ×2,
45, 47, 56, 1931), W11: 1 (line 43), W12: 0. All are in Part 0 / Part E provenance
notes recording removed jamovi-sourced material (e.g. W10 line 44: "The parenthood
(sleep–grumpiness) data are confirmed jamovi-sourced… so they are replaced";
W11 line 43: "Parenthood (jamovi) → replaced…"). **Part A lesson text is clean
in all three weeks (0 hits).** No change was made: whether "ZERO jamovi" governs
lesson text only (already satisfied) or the whole file (would require scrubbing
audit-trail records of removal, losing traceability) needs a ruling.

## 3. Post-fix verification

| File | Bytes | SHA-256 |
|---|---|---|
| `w10-browser/draft/W10_FINALISED_v2.md` | 160,018 (+76) | `59e703568b666745860628b53b138dbdbff00a73199ad998171ecd4bb38ee4f5` |
| `w11-browser/draft/W11_FINALISED_v2.md` | 139,420 (+193) | `c7c55802144b4ccce19a697c4b389fe53ed56e9b2db9a9d03b3675195d0f3946` |
| `w12-browser/draft/W12_FINALISED_v2.md` | 134,036 (unchanged size; header-only text swap) | `ba056efb31af24e94989d457dadc7cd8138af0c49cc935a05abb8e2bbd8213c1` |
| `w12-browser/draft/W12_FINALISED_R_OUTPUTS.txt` | 18,472 (new) | `107e00929a04f8b8995729ef6e9fdfec0fd130be9a5ba781e4d788ee4951e032` |

Checks after the fix:
- "DRAFT v1" / "Draft v1": **0 hits** in all three files (grep exit 1).
- Headers now read: W10 `FINALISED v2` (unchanged), W11 `FINAL v2`, W12 `FINAL v2`.
- "17.4": 1 hit in W10, 1 hit in W11 (was 0 in both).
- "112.83": 2 hits in W11 (prose + OUTPUT line; was 0).
- "4.38": 2 hits in W11 (prose + OUTPUT line; W12 §12.1.2 already had it).
- Live placeholders: **0** `⟦` characters in W10. W11 and W12 each contain 2
  occurrences of the `⟦` character, both inside Part E audit-trail rows that
  record the v2 placeholder fill ("43 ⟦R…⟧ marks in Part A — all filled in v2;
  0 remain", W11 line 1602 / W12 line 1518, and the matching E-1 rows) — these
  are historical records stating 0 remain, not live placeholders; no change made.
  No TODO / FIXME / TBC / XXX / PLACEHOLDER markers in any file.
- "jamovi": 8 occurrences, all Part 0/E provenance notes (see D6 above).
- No R code fence was changed in W10 or W11 — D2/D3/D4 edits touch prose and
  OUTPUT summary lines only. The only R re-run in this job is the W12 full
  re-run for D7 (16/16 exit 0, §1 D7). W11 block 11.5-ext was not re-run and
  not edited (D5 OPEN).
- Note: `W11_V2_VERIFICATION.md` and `W12_V2_VERIFICATION.md` still record the
  pre-fix hashes (`8577833e…`, `f08d72f1…`); they are historical verification
  records and were not edited — this fix log is the record of the post-verification
  changes. W10's verification file is unaffected in substance (W10's only change
  is the one D3 sentence; its hash changed accordingly, see §3).

## 4. Summary

- **Fixed:** D1 (headers), D2 (intercept), D3 (17.4 reading), D4 (test 4.38), D7
  (W12 finalised R outputs) — 5 of 7.
- **Open:** D5 (openintro dependency — no CSV exists; needs Kan's call),
  D6 (jamovi provenance notes — needs a ruling on the rule's scope).
- No wrong number was taught before or after; all added numbers were verified
  against recorded R output before being written.
