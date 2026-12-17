# Week 10 FINALISED v2 — verification note (Muse, 2026-12-16)

**File:** `w10-browser/draft/W10_FINALISED_v2.md`
**Size:** 159,942 bytes
**SHA-256:** `a454e428c71b33610c3563091ec89313477e59987937f99bfc4cfc27f3d3bdc6`

**Inputs:** `draft_W10_v1.md` (155,465 bytes, `6e694106…cad8`); `W10_DRAFT_AUDIT.md`
(49,640 bytes, `f4351e1a…db79`); `W10_R_OUTPUTS.txt` (30,734 bytes, `695c6334…f84`,
29/29 blocks exit 0, 0 mismatches); `W10_FINALISED_R_OUTPUTS.txt` (2,242 bytes,
`ad6eac30…22f`, the 10.6-b re-run after the C2 fix, exit 0).

**Method:** 91 scripted replacements, each asserted to occur exactly once in v1
(`w10-browser/apply_v2_edits.py`); one further one-word strip by hand (see below).
Diff v2–v1 reviewed block by block (78 diff blocks, all within the expected set:
header/status, Part 0, placeholder fills, OUTPUT lines, C1–C17, Part B/C/D/E
records, finalisation record).

## Verdict: PASS — all corrections applied, zero placeholders remain

### Corrections C1–C17: 17/17 PASS

| # | Fix | Result |
|---|---|---|
| C1 | Block count 30/27 → 29/26 (Part D line 1911, Part B "27 core") | PASS — no "30 R blocks" / "27 core" remains |
| C2 | 10.6-b `d[[1]]` → `d$district_en`; block re-run in R 4.3.3 | PASS — re-run exit 0; table now prints names (Kwun Tong 0.308, Islands 0.115, Central and Western 0.056 / Cook 0.154); output in `W10_FINALISED_R_OUTPUTS.txt`; Part D note updated |
| C3 | Placeholder count 46 → 58 (E-1, Part C, Part 0 conventions) | PASS — no "46 ⟦R" remains; 58 in Part A + 6 meta-mentions outside Part A all resolved (see below) |
| C4 | 10.3.4: "r = 0.307 and 0.307² = 0.094" | PASS |
| C5 | 10.8.3: "0.610 × 0.155 ≈ 0.094 (unrounded: 0.6104 × 0.1546 = 0.0944)"; Part 0.C product corrected the same way | PASS |
| C6 | 10.7 intro 90 → 80 min (10 + 15 + 25 + 20 + 10) | PASS — header (80) and intro now agree |
| C7 | E-12: five → six Think Stats panels (10.2, 10.3.4, 10.4.1, 10.4.4, 10.5.3, 10.5.4) | PASS — no "five Python-route" remains |
| C8 | 10.5.2: two-draw sentence added at the head of the worked example | PASS |
| C9 | 10.8.1: "sevenfold" → "six-and-a-half-fold" | PASS |
| C10 | 10.4.3 step 3: "Quote 0.96…" sentence appended | PASS |
| C11 | 10.6.2 step 3: audit-trail parenthetical stripped | PASS |
| C12 | 10.5.1 step 3: "The draft does not pre-describe it" parenthetical stripped; QQ tails filled from Muse's plot | PASS |
| C13 | 10.5-ext step 1: "Muse's residual plot" → "The residual plot"; smoother fill (sqrt still wavy +4 → −7; capped flat around 0) | PASS |
| C14 | 10.6.3 step 1: "(Muse's 10.6-d …)" → "(block 10.6-d …)" | PASS |
| C15 | 10.4.1: source-widget attribution dropped; bootstrap SD filled 0.161 (R seed 1041) | PASS |
| C16 | OUTPUT-line parentheticals stripped (10.5-a, 10.6-b) | PASS |
| C17 | Python Route box header: ", run by Copilot" stripped | PASS |

**Extra strip (same family as C11–C17, found in verification):** 10.1 Credits line
"(Part 0.B)" pointer removed; the CC BY-SA attribution sentence itself is kept
(it is required licence attribution, not process language). No other internal
Part 0/B/C/D/E cross-reference remains in Part A.

### F-1 and F-2: both applied

- **F-1 PASS:** 10.6.2 step 3 rewritten — largest D is 0.057 (row 74: 0.8 hours,
  score 45.4); top five listed (rows 74 = 0.057, 82 = 0.045, 86 = 0.041,
  5 = 0.035, 120 = 0.031); the 30-hour student ranks only fifth. OUTPUT 10.6-c
  carries the same top-5 list. Part 0.C / Part C / E-5 updated to confirmed.
- **F-2 PASS:** log-rent 12.7% already in the draft; confirmed by R (10.5-d:
  1.21, 12.75, 34.99). E-6 marked CONFIRMED.

### Placeholders: 58 in Part A before → 0 in the file after

- v1: 64 `⟦R` occurrences in total (58 in Part A + 6 meta-mentions outside Part A).
- v2: **0** `⟦R` occurrences anywhere in the file.
- The 58 Part A fills: 54 numeric + 4 descriptive, all from `W10_R_OUTPUTS.txt`
  §1.2/§1.5 realised values — never generator parameters (power-weekly realised
  slope 2.652 / lag-1 r 0.170, not AR(1) 0.6; bursary CI (−0.3083, −0.1961) with
  truth −0.35 "outside"; bootstrap SD 0.1613 → 0.161; diary R² 0.7679 → 0.768).
- The 6 outside Part A: 3 convention mentions reworded to plain words
  ("R placeholders"), Part 0.C F-1 quote updated to the filled value,
  Part C F-1 row filled (0.057, row 74), E-1 rewritten as filled.

### R OUTPUT lines: 29/29 filled

- 28 lines read "`OUTPUT … — executed by Muse (R 4.3.3): <verified values>`",
  citing `W10_R_OUTPUTS.txt` (SHA-256 695c6334…f84) in the Part 0 conventions line.
- 1 line (10.6-b) reads "`OUTPUT 10.6-b — executed as fixed by Muse (R 4.3.3,
  W10_FINALISED_R_OUTPUTS.txt; exit 0): …`".
- Remaining "TO BE EXECUTED BY MUSE": 6 hits — 1 conventions line + 5 Excel
  counterparts, exactly as in W9 v4 (Excel/Python counterparts stay unexecuted
  by design; the Python Route box already carries Copilot's verified run).

### Checks (a)–(f)

- (a) Diff v2–v1: 78 blocks, all audit corrections + fills + 10.6-b fix + Part C/D/E
  record updates + finalisation record. No other text changed.
- (b) Every R output block carries its executed output (29/29). No R "TO BE
  EXECUTED" marker remains.
- (c) Study-time headers: 105 / 190 / 160 / 165 / 170 / 130 / 80 / 90 = **1,090 min**,
  unchanged from v1 and matching the audit's verified total; Part B table untouched.
- (d) "jamovi": 0 in lesson text (Part A). 7 hits in the whole file, all in
  Part 0 (pre-drafting record) and E-3 (decision record).
- (e) No irrelevant flags or audit-note citations in lesson text: no "Part 0/B/C/D/E"
  cross-reference, no "audit file/note", no "Muse's R/plot", no "Muse to",
  no "Copilot's run/cross-check", no "pre-drafting" in Part A. Remaining "Muse"
  mentions in Part A are only the "executed by Muse" OUTPUT lines and the
  "[WIDGET … — Muse fix pass]" production markers (both kept per the audit's
  C16 note, as in W9 v4). Remaining "Copilot" mentions are all in 10.7, where
  Copilot is the lab's subject matter. Remaining "audit" mentions are the
  10.7 verb-audit and 10.8 Audit Lab lesson content.
- (f) Five synthetic datasets: each banner-labelled synthetic with its seed at
  its point of use — hall_heights (1011), sleep_diary (1012), bursary50 (1022),
  power_weekly (1043), household_rent (1054). No synthetic figure is presented
  as real data.

### Decisions recorded in Part E (as instructed, not re-decided)

- E-2: ACCEPT all five synthetic datasets.
- E-7: ACCEPT core/Extension levels (10.6.2/10.6.3 and 10.5.4 core; 10.4.5 Extension).
- E-12: ACCEPT the single 10.4 Python Route box; do NOT add the other four.

### Nothing that could not be applied

Nothing. Every correction, fill and decision in the task was applied.
R was present (4.3.3, `/usr/bin/Rscript`); no reinstall was needed.
No message was sent to Copilot; the live site and GitHub were not touched.
