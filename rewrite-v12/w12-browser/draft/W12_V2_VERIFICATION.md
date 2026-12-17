# Week 12 FINALISED v2 — verification note (Muse, 2026-12-16 HKT)

**v2:** `w12-browser/draft/W12_FINALISED_v2.md` — **134,036 bytes, SHA-256 `f08d72f158d9aff5edc5f3e1b7e5fd5dfbc60257e14bb970f87ffe0e9a360bb8`**.
**v1:** `w12-browser/draft_W12_v1.md` — 130,608 bytes, SHA-256 `240525cc6499f0ccbbea448aec419ade6c9581fac5389512f5f3c9d368605e55`.
**Audit:** `W12_DRAFT_AUDIT.md` (30,957 bytes, `39a47186…`). **R outputs:** `W12_R_OUTPUTS.txt` (19,281 bytes, `adee09dc…`).
**Fix pass:** `w12-browser/fixpass_w12_v2.py` (all replacements asserted exactly-once; script aborts on any mismatch).

## Verdict: PASS — v2 finalised, no Copilot round

## C1–C6: 6/6 PASS

| # | Correction | Verdict |
|---|---|---|
| C1 | 12.6-c `pmin`/`pmax` name-dropping bug: `sapply(names(appr), ...)` → `sapply(seq_along(appr), ...)`; `round(with_exp, 3)` added so the printed block matches the executed fixed script | **PASS** — code block replaced; round-10 values filled from the fixed run (68.7% / 46.3% / gap 22.3 / exploration 16.5); OUTPUT line records the fix and points to Part D; Part D carries the fix note |
| C2 | 12.7.1 step 4: file accuracies are 0.89 vs 0.89; the AI's "0.90" is the **design** figure for B (0.897) quoted as if it were the file's | **PASS** — step 4 reworded as specified; secondary fix applied: "about 53" → "about 54" at-risk in B (habit 3 and Try 1, both file contexts, SE denominator 53 → 54; value ≈ 0.05 unchanged). Design-context "53" left untouched (12.5.2 worked example, 45/53 = 0.85; 12.7.2 model memo, explicitly design figures) |
| C3 | Six citation title completions (Chouldechova, Kleinberg, Buolamwini, Obermeyer, Bertrand, Kaufman) | **PASS** — applied in all three *Reading* lines (12.2, 12.5, 12.6) and the Part C record; Ensign and Angwin unchanged as specified |
| C4 | Part 0.B Python-mock figures (78% vs 37%) do not match the R fixed run (68.7% vs 46.3%) | **PASS** — mock sentence replaced with the R fixed-run values (68.7% vs 46.3%, gap 22.3 points) |
| C5 | Part C / Part E "not web-verified" notes out of date (all eight citations verified, audit §9) | **PASS** — Part C citations row and Part E E-11 updated to record verification (Muse, 2026-12-16, audit §9) |
| C6 | Study-time convention recorded in Part B; 12.2.2 on the 37.5 rounding boundary; total 940, no header change | **PASS** — convention line added (header lines included; 12.2.2 exact 37.68 vs Part B's implied 37.4, 7-word difference; header retained at 35; week total 940) |

## Placeholders

- **Before:** 79 `⟦R` occurrences in v1 — 68 fill-target marks in the lesson text (Part A, audit §8) + 10 descriptive references (7 in Part 0, 2 in Part C, 1 in Part E) + 1 ellipsis mark in the Part C count row. (The audit's "77 whole-file" counts 68 + 9 descriptive; a recount finds 10 descriptive references — the extra one is the Part E E-1 row. All 10 are resolved in v2.)
- **After:** **0 fill-target marks remain.** The only 2 `⟦R` occurrences left in v2 are the record rows themselves (Part C placeholder-count row: "68 ⟦R…⟧ marks in Part A — all filled in v2; 0 remain"; Part E E-1: "all 68 ⟦R⟧ placeholders filled … 0 remain") — the same convention as W11 v2.
- All 68 fills verified against audit §8 and `W12_R_OUTPUTS.txt`, including the 3 descriptive ones (12.7.1 "within", 12.3.3 "752 extra false alarms", 12.2.2 "gain 0.28"). No TODO / XXX / TBD anywhere in v2.

## R outputs

- **16/16 R OUTPUT lines** now read "executed by Muse (R 4.3.3)" with verified summaries. The only remaining "TO BE EXECUTED" markers are the **3 Excel lines** (12.2-b, 12.4-a, 12.7-a) — student instructions, not R outputs; left as-is, exactly as in W11 v2.
- **12.6-c re-run:** the audit's own re-run of the fixed script stands — exit 0, round 10 A 0.687 / B 0.463, gap **22.31**, with-exploration gap **16.49** (appendix of `W12_R_OUTPUTS.txt`). A fresh re-run on this VM was **not** possible: R is not installed (`Rscript` not found — lost on VM replacement) and the apt lock is held by the runtime's own OS-intent replay (installing font packages; two install attempts, lock held by PIDs 4755 then 5549; not forced, not killed). The v2 code block as printed was verified **byte-identical to the executed fixed script except for one trailing comment** (`# shrunk towards a cautious prior`, preserved from the draft), which cannot change execution.
- **12.7 audit file independently verified:** `runs/fairness_screen.csv` re-read from the CSV (2,000 rows): A TP 167 / FP 74 / FN 41 / TN 718, sens 0.803, acc 0.885; B TP 45 / FP 102 / FN 9 / TN 844, sens 0.833, acc 0.889 — exact match with audit §1.3.

## Checks (a)–(g)

| # | Check | Verdict |
|---|---|---|
| (a) | Diff v2 vs v1 lists ONLY the audit's corrections + placeholder fills + the 12.6-c fix + Part C/D/E record updates | **PASS** — 34 hunks, all reviewed; every hunk is one of those categories (Part 0.B/C/D, 16 OUTPUT lines, 68 fills, C2, C3 readings, Part B C6, Part C, Part D, Part E, final line) |
| (b) | Every R output block carries its verbatim executed output; no "TO BE EXECUTED" marker left without output | **PASS** — 16/16 R OUTPUT lines executed; remaining 3 markers are the Excel instruction lines (see above) |
| (c) | Study-time headers recompute on the confirmed basis and sum to 940 | **PASS** — headers 120 / 155 / 135 / 70 / 130 / 175 / 80 / 75 = **940**; basis and C6 convention recorded in Part B; audit's recount verified 24/25 subtopics, the one difference being the 12.2.2 boundary case (no header change) |
| (d) | No "jamovi" and no parenthood printed number (125.75, −8.90) in lesson text | **PASS** — 0 hits for "jamovi", "125.75", "−8.90" (also checked "125.97") in the whole file |
| (e) | No audit-note citations or irrelevant flags in lesson text | **PASS** — 0 hits for "Muse to", "Part E", "audit note" in Part A |
| (f) | 12.1.2 polynomial figures match the W11 finalised text exactly | **PASS** — 4.48 / 4.38 / 3.24 / 1.92 / 24.66 in 12.1.2 (F-1 accepted; plan's 3.53 / 4.01 / 2.73 are the frozen source's different simulation, a plan error) |
| (g) | "79 items, 22 topics" claim gone from the lesson text | **PASS** — the phrase occurs only in the Part 0 F-2 record and the Part E E-5 record, both stating it is NOT used (countable pool is 63, audit §4.2); the fixed sourced 10-item check (Draw 1, seed 208) is kept |

## Decisions applied (all made by Muse; none re-decided)

- F-1: W11 finalised polynomial figures accepted as printed. Four unified seeded runs accepted (CV seed 1; grouped split seed 1223; feedback loop seed 1264 with the C1 fix; threshold seed 1233). 12.7 audit file accepted (`fairness_screen.csv`, seed 1271). 12.8 pool claim dropped; fixed 10-item check kept. All eight citations accepted with C3 completions. E-1 fill per audit §8. E-5 12.8 check accepted. E-7 Python Route: single optional box (12.2.2), no further boxes. Kan's rulings applied: content judged on usefulness/effectiveness; HK focus a suggested direction, not compliance; no irrelevant flags and no audit-note citations in lesson text.

## Nothing left open

No correction could not be applied. No Copilot round needed. The only outstanding item carried forward is the Weeks 10–12 draw-pool decision (Part E E-5, Muse's / Kan's), which was already open before this pass.
