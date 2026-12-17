# E2 FINALISED v2 — Verification Note (Muse's own fix pass; no Copilot round)

## Files

| File | Size | SHA-256 |
|---|---|---|
| `e2-browser/draft/E2_FINALISED_v2.md` | 170,053 bytes | `7faab7c55afaac806d5b383f9727533bb0c1fe2b4d87e5b524498b564cccfb20` |
| `e2-browser/draft_E2_v1.md` (input) | 162,911 bytes | `03d6a3036a046543b90e3ef380b2fe791f2780454386e1204299cef9cfc9de06` |
| `e2-browser/E2_DRAFT_AUDIT.md` | 43,390 bytes | `59fc9f306394658d48ba47f4fe40c9310d36e841e1029aaf243240cd155950e0` |
| `e2-browser/E2_R_OUTPUTS.txt` | 32,682 bytes | `85bcf19e22dcf898790afa17225255a1adf4b1670381eee98e0f3380962c66aa` |
| `e2-browser/E2_R_OUTPUTS_SEED2483.txt` | 31,190 bytes | `a0a3c832baa08c3ac8d59c766c27659b1c1126591fb2f544a6a41f7f821882e4` |
| `e2-browser/E2_R_OUTPUTS_V2.txt` (v2 re-run) | 31,197 bytes | `92665075456acfc865bdf7888189a88d2105d84d3eedca4c813ab3d751a0fc57` |
| `e2-browser/course_completion.csv` (promoted data file) | 3,442 bytes | `719f84d925df2e01ba8cfbd61163b3376f363440aba43e2aea4b913d6803371d` |
| `e2-browser/runs/course_completion_seed2483.csv` (generated file, kept) | 3,442 bytes | `719f84d925df2e01ba8cfbd61163b3376f363440aba43e2aea4b913d6803371d` |

Fix script: `e2-browser/fix_e2_v2.py` — 156 replacements, each asserted exactly-once (or the stated count); the script aborts on any mismatch. One replacement was repaired mid-pass (the #28 `n_extreme` fill was dropped by an edit; caught by the post-pass placeholder count, restored, and the script re-run from a fresh v1 copy).

## Environment

System R 4.3.3 (`/usr/bin/Rscript`) was **absent again** (VM replacement). The v2 verification re-run used the local extraction at `~/workspace/r-local/` (R 4.3.3, same RNG; wrapper reads the program from stdin). MASS and nnet are absent from that extraction (see C6). No apt use.

## Placeholder count

- Before (v1 Part A): **65 marks** — 63 number occurrences (61 unique names; `RR_offset` and `RR_CI` each twice) + 1 instruction mark (line 517) + 1 format example (line 121).
- After (v2 Part A): **0 unfilled**. The single remaining `⟦R:…⟧` string in Part A is the line-121 format example (`⟦R:block:name⟧`), kept exactly as the audit instructed ("leave as is"). The line-517 instruction mark was deleted after the baseline table was confirmed row by row against the E2.3-a output (5% → 9.5%, 10% → 18.2%, 30% → 46.2%, 41.4% → 58.6%, 50% → 66.7%, 70% → 82.4%).
- Part D register rows (63, one per unique mark) are retained as a record, with the header corrected to 65 and annotated "all filled in v2 from the R output; 0 remain". Whole-file `⟦R:` count is 64 = 1 format example + 63 register rows.

## R pass counts (v2 verification re-run, from the v2 file, against the promoted file)

- 27 blocks extracted and run in study order, one session, R exit 0.
- **26/27 OK. 1 ERROR: E2.7-a, and only on the `exp(confint(fit))` profile-CI line** (MASS absent — see C6). Every other E2.7-a line executed (coefficients, Wald CIs, OR for 10 sessions = 12.24).
- Verbatim console output is **identical to `E2_R_OUTPUTS_SEED2483.txt` for all 27 blocks** (0 differing blocks).
- Expected warnings only: the two χ²-approximation warnings (E2.5-b Salem, E2.5-c widget table — the lesson text mentions them) and the E2.9-b separation warnings (`glm.fit: algorithm did not converge`, fitted probabilities 0/1 — the lesson).

## Corrections C1–C11

| # | Result | What was done |
|---|---|---|
| C1 | **PASS** | Part D header "63" → 65 with the full breakdown (63 numbers, 61 unique, RR_offset/RR_CI ×2, + instruction + format example). Part 0 D-1 "blocking for 9 R blocks" → 8, and the block list corrected to name all eight (E2.9-c was missing from the list). |
| C2 | **PASS** | Part 0.E McNemar CI (0.022, 0.178) → R Wald CI (0.0146, 0.1854); block label E2.5-c → E2.5-d in Part 0.E and in the F-24 record row. Lesson follows R. |
| C3 | **PASS** | E2.13 contract reframed on the house five-clause contract from 1.9.1 (data check / show code / separate sections / limits / handover checks), with the seven old rules' content preserved and the E2-specific rules (SEs + 95% intervals with method named; reference categories named; odds-as-odds, no "more likely" without a stated-baseline conversion; in-sample vs cross-validated separation) as topic additions. One sentence in E2.13.1 names the house form. |
| C4 | **PASS** | E2.15 closing line "on predictive modelling and validation" → "on Predictive Modelling and Machine Learning" (actual E3 title). |
| C5 | **PASS** | Citations all VERIFIED (audit §2); no correction. |
| C6 | **PASS (recorded, not re-runnable)** | E2.7-a profile-CI line kept; lesson uses the Wald CIs. MASS is absent from the local R extraction and system R is absent, so the profile CIs could not be re-run in this environment. Recorded in Part C and in the E2.7-a OUTPUT summary. No profile-CI value was invented. |
| C7 | **PASS** | E2.3 over guideline (2,659 words) and five short topics recorded in Part B.3; no trim/pad. |
| C8 | **PASS** | Part B.1 "roughly 70 practice items" → "80 practice items (plus 10 pre-check items)". Totals unaffected. |
| C9/C10 | **PASS** | E2.6.2 and E2.11-c source figures recorded in Part E as non-reproducing/superseded; lesson follows R (crude 4.267 / MH 4.4375; mean 1.82, var 10.378, φ 3.825). |
| C11 | **PASS** | Part 0 résumé attribution "from W12 12.6.3" → "experiment framing from W12 12.6.3; fitted figures from the published model via the frozen source". |

## Decisions applied (E-1–E-6, as decided — not re-decided)

- **E-1/D-1 (a) — regenerated, seed 2483.** `course_completion.csv` promoted as the unit's data file (generator `runs/gen_seed2483.R` documented in Part C and Part E; generated file kept at `runs/course_completion_seed2483.csv`). The E2.7-a code comment and the dataset banner now name the seed-2483 file. All 17 ★ placeholders filled from the seed-2483 outputs; all hard-coded spine lines updated (audit §5 + every recurrence found by full-file sweep).
- **E-2/D-2 — AGPP draft accepted** (table governs; χ² 12.03, p = 0.0005226).
- **E-3/D-3 — post-check accepted as a labelled recall check** (Q1–Q8 all verbatim Quick Checks; gain comparison cancelled).
- **E-4/D-4 — contract reframed** (see C3). First full writing since 1.9.1; recorded in Part E.
- **E-5 — study time 1,175 min accepted; register 586 min recorded, not reconciled.** Topic headers sum to 1,175 (60/60/145/60/70/75/110/50/95/125/75/75/55/45/75); subtopic headers match Part B row for row (subtopics 1,025 + 10/topic × 15 = 1,175).
- **E-6 — R values stand** where source figures don't reproduce (E2.6.2, E2.11-c).
- **Module 9 numbering corrected.** All 15 topic headers now read Topic 1–15 of 56 (was 17–31). The wrong "E2 = Topics 17–31 of 56" is recorded in Part E with the arithmetic and breadcrumb evidence.

## Spine changes (seed-2483 regenerated fit; every deviation recorded in Part E)

Intercept −3.11 → −3.18; sessions 0.251 → 0.250 (OR 1.29 → 1.28, CI 1.22–1.35 unchanged); group B 0.108 → 0.094 (OR 1.11 → 1.10, CI 0.68–1.82 → 0.67–1.79); residual deviance 389.8 → 392.6; LR χ² 147.8 → 145.0; McFadden 0.27 unchanged; confusion FP 47 → 46, TN 194 → 195 (specificity 0.80 → 0.81, PPV 0.70 unchanged); AUC 0.836 → 0.833; t = 0.2 sens 0.91/spec 0.54 → 0.918/0.560; profiles at 5 sessions 0.14/0.15 → 0.127/0.138, at 12 sessions 0.48 → 0.457/0.481; η_A at 5 sessions −1.855 → −1.925, at 12 sessions −0.098 → −0.172. No lesson conclusion changes.

## Verification checks (a)–(h)

- (a) **Diff v1 → v2 reviewed in full (317 changed lines):** only the audit's corrections + placeholder fills + the E-4 reframe + the seed-2483 spine changes + Part C/D/E record updates. No other lesson prose changed.
- (b) **Every R output block carries its executed output:** 27/27 OUTPUT lines replaced with one-line executed summaries (E1 v2 convention; full verbatim output in `E2_R_OUTPUTS_V2.txt`). Zero "TO BE EXECUTED" markers remain. The E2.7-a line records the MASS/profile-CI exception explicitly.
- (c) **Study time:** headers sum to 1,175 min; register 586 min recorded in Part B as not reconciled (W9 F3 precedent).
- (d) **Zero "jamovi"** in the whole file.
- (e) **No audit-note citations or irrelevant flags in lesson text.** The "68 items in 20 topics" / "38 items in 13 topics" claims appear only in records (Part 0.C F-8/F-9/F-10, Part B.2.1, Part E), each marked "not used" / "removed".
- (f) **Draw-pool claims:** as (e) — nowhere as live claims.
- (g) **Title/status read FINAL v2** (title line and Status line); end marker reads "End of FINAL v2". Zero "Draft v1" / "DRAFT v1" occurrences. The Part 0.A row for E1_FINALISED_v2.md updated to 196,443 bytes / `9d5dbcc2…` (the header-patched v2).
- (h) **Module 9 numbering correct** (E2 = Topics 1–15 of 56) wherever it appears as a live claim.

## Deliberate deviations from a literal fill (documented, not silent)

1. **Fills #3 (RR), #4 (odds_new), #8 (NNT):** the mark duplicated a value already stated in the same sentence and R-verified (0.60, 0.136, 12.5). The redundant parenthetical was removed rather than printing the number twice ("0.60 (0.60)"). The values stand in the sentences, R-verified.
2. **Fill #5 (OR):** the draft's rounded "0.55" in that line was replaced by the R value 0.545 (the sentence's earlier "about 0.55" is unchanged and still correct as a rounding).
3. **Part D register rows retained** (63 rows) as a record with the "all filled in v2; 0 remain" annotation, rather than deleted as in E1 v2 — per the task's permission. The audit §4 remains the fill table.

## Not applied / open

- Nothing from the audit's §5 list was left unapplied. The only item that could not be executed is the C6 profile-CI re-run (MASS absent; recorded, not invented).
- Line 1132's hand exercise (0.5 ± 0.392, OR 1.65) was deliberately **not** changed — it is a separate made-up-numbers exercise, not the spine model.
- The E2.3/E2.14 OR = 2 conversion thread was deliberately **not** changed — independent arithmetic, unaffected by the regeneration.
- Source figures in Part E records are kept as records, with the regeneration noted — they are not live claims.
