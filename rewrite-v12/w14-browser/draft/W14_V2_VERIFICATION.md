# Week 14 v2 Verification — Capstone Completion (14.1–14.6)

**v1:** `w14-browser/draft_W14_v1.md` — 85,750 bytes, SHA-256 `ae4b0247099de4b268b7247706a29c348c72ef3f0dd11114b3fb19bc6e995911`
**v2:** `w14-browser/draft/W14_FINALISED_v2.md` — 89,392 bytes, SHA-256 `2bf0c1d3d29a399607837c87167b3c3891d9bcad70e88953c7cbf2146c2221d7`
**R outputs (regenerated from the v2 file itself):** `w14-browser/W14_R_OUTPUTS.txt` — 10,299 bytes, SHA-256 `e8f8b91c7d4729c7aaaa3e2fdf03e2e0b4ece12d9cc2eabd42d16f3e621ee01a`
**Audit:** `w14-browser/W14_DRAFT_AUDIT.md` — 25,953 bytes, SHA-256 `b5cdb646bbc6fd5b7d2f7fcff0c9fc147937fc6902c009837e79a741eb26c539`
**Fix script (reproducible, every replacement asserted exactly-once):** `w14-browser/fixpass_w14_v2.py` (63 replacements)
**R:** system install, `/usr/bin/Rscript`, R 4.3.3 (2024-02-29). No apt use; the local extraction at `~/workspace/r-local/` was not needed.
**Verdict: PASS, no Copilot round.**

## R pass: 7 blocks, 7 pass / 0 fail, 0 mismatches

All 7 blocks re-run verbatim from the v2 file (fresh `Rscript --vanilla` session per block, working directory `runs/`): 14.1-a, 14.1-b (fixed, C1), 14.2-a, 14.2-b (id line added, C7), 14.2-ext, 14.4-a, 14.6-a — all exit 0, no warnings. Every value matches the audit §8 table at display rounding. The 14.1-b fix was pre-verified in scratch R before the fix script ran (VIF 1.013984, id W139).

## Corrections C1–C8: 8/8 PASS

- **C1** — 14.1-b aux-model fix applied (`data = d` → complete-case rows of `w`); re-run exit 0, VIF = 1.014, lesson text fills 1.01. Recorded in Part D.
- **C2** — 14.1.1 step 1 rewritten: blanks faculty 15, exercise 16, sleep 15; the three counts add to exactly 46; each excluded student is blank on exactly one model variable (year has no blanks). Genuine content error, fixed.
- **C3** — 0.A updated to record the chapter-plan resend (Copilot confirmed it is processing it); governing-documents line and E-2 updated likewise. No drafting change follows.
- **C4** — 14.6.3 reworded: "E1 to E4 are described below; E5 appears only in the hours table above, with no description in the extract." E5 is no longer implied to be described.
- **C5** — 14.6.2 clarified: the six checks cover the six reject-type statements; the two Accept statements are quoted verbatim from W13 v2 13.6.2 ("Each extra hour is associated with 0.61 more points (n = 120)"; "Scores were about 5 marks higher (95% CI 1 to 9), randomised trial") and need no fix.
- **C6** — Fence basis recorded in Part D: the 14.0625 cap is the W13 13.7 fence from all 284 non-missing exercise values (Q1 2, Q3 6.825, IQR 4.825; 5 values above); the 254-row fence would be 14.4625, but no value falls between, so row 3 is unchanged. No number changes.
- **C7** — id added to the printout in both blocks (one line each: `c(id_max_D = w$id[as.integer(rownames(d)[kD])])`); both print **W139**. Note: the naive `w$id[kD]` would give W114 (kD = 114 is the position within the model frame; the file row is 139) — the row-name route is the correct one, verified in scratch R before the fix.
- **C8** — Overlap sentence added at the end of 14.2.2 step 1: rows 2 and 6 overlap in one student (W195, sleep 10.5, one of the three out-of-range values), so they are not independent evidence. The §8 fill for mark 21 is rendered without its parenthetical — the same facts now stand as this sentence.

## Placeholders: 40 filled, 0 remain

Before: 40 marks in Part A (21 bare + 19 labelled); 53 whole-file (the audit's "52" undercounts by one — the Part C/E count is 6, not 5: the placeholder-count row itself carries a ⟦R…⟧ mark). After: 0 in Part A; only 2 `⟦R` occurrences left in the whole file, both record rows stating "all filled in v2; 0 remain" (Part C placeholder-count row, Part E E-1) — the W12/W13 v2 convention. No TODO/XXX/TBD anywhere.

## Checks (a)–(g): all PASS

(a) Diff v2 vs v1 = 18 hunks, all reviewed — every hunk is one of the audit's corrections, a placeholder fill, an OUTPUT fill, the C1 code fix, or a Part 0/C/D/E record update. (b) 7/7 R OUTPUT lines now read "executed by Muse (R 4.3.3)" with verified summaries; the only remaining "TO BE EXECUTED" markers are the 2 Excel instruction lines, left as-is exactly as in W11–W13 v2 (the audit's "3 Excel" is a count slip — the script finds 2 `EXCEL OUTPUT` lines). (c) Headers 95/130/70/70/50/100 = 515 min. (d) Zero "jamovi", zero parenthood numbers (125.75, −8.90, 125.97) in the whole file. (e) Zero "Muse to" / "Part E" / "audit note" in Part A (the single "C2" hit is the Excel formula `COUNTIFS(C2:C301,…)`). (f) The 14.6.3 "E1 to E5" wording no longer implies E5 is described. (g) The 241/268 example numbers occur only inside the fabricated-example banners and Part 0.D/E records, never near the capstone's 300/254.

## Decisions applied

E-1 fill (all 40, §8); E-2 F-2 (W139 ≠ W195, rows 1 and 2 separate, both n = 253); E-3 F-3 (RSQ trap, 0.063 vs 0.089); E-4 nested (F(1, 245) = 15.08, p = 0.0001, R² 0.033 → 0.089, added 0.056; 9 parameters); E-5 sensitivity (all eight rows positive, all intervals exclude 0; largest move row 6, 0.113; same-unit range 0.113–0.149); E-6 rubric (single 0–4 set; 100; 50; 18.75; 12.5); E-7 F-4/E5 (no description invented); E-8 F-5 session plans (totals kept; 14.6 split 10/15/5); E-9 F-7 carryover (n = 254, 0.138; W195 is one of the three out-of-range sleep rows); E-10 file mismatch (one file's numbers throughout; 14-column warning kept in 14.1); E-11 length (14.2 core 2,854 recorded, not trimmed); E-12 study time (515 min; 14.6.3 boundary 32.68 retained per W9 F3 precedent); E-13 handovers (all honoured; 12.8 honoured via 14.3 — no 12.8 mention in 14.1, substance satisfied, recorded as a note); E-14 citations (Thabane 2013 VERIFIED; OpenIntro 4e CC BY-SA 3.0 VERIFIED); E-15 tiers (all at source tier; single Extension 14.2-ext); E-16 no quiz (14.6.3 is the exit survey); E-17 IMRaD (2 pages, 1,200 words); E-18 hours (115.82 + 50.00 = 165.82, labelled estimates).

## Notes / open items

- Nothing was sent to Copilot; live site and GitHub untouched. No correction could not be applied.
- The only item carried forward is the already-open Weeks 10–14 draw-pool decision (Part E E-4 in W13; no pool in Week 14).
- Week 14 closes Module 8 and the core course; next are the electives E1–E5 (then C2–C4 as applicable).
