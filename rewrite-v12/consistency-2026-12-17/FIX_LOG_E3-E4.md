# Fix Log — Electives E3–E4 (consistency audit AUDIT_E3-E4.md)

**Fixer:** Muse (妙思), FIX subagent (Muse-only job)
**Date:** 2026-12-17 HKT
**Scope:** E3, E4 ONLY. No other unit, no E5, no C2/C3/C4 touched. No Copilot contact, no publishing, no deploys, no spending.
**Authority:** Kan's instruction 2026-12-17 ~15:05 HKT; fixing errors and minor amendments are under Kan's standing delegation.
**Source audit:** `AUDIT_E3-E4.md` (0 Critical, 2 Major, 6 Minor). Canonical files verified by SHA-256 against the task brief and `INVENTORY.md` before any edit (E3 `bb5c223c…`, 198,651 bytes; E4 `60dada57…`, 193,431 bytes — both matched).

## Result summary

| # | Severity | Status |
|---|---|---|
| D-1 | Major (E3.1 plan figures) | **Fixed** — lesson text |
| D-2 | Major (E3.17 cross-reference) | **Fixed** — lesson text (+ Part 0 register row, same cross-reference) |
| D-3 | Minor (E3.11.3 flag code) | **Fixed** — lesson text |
| D-4 | Minor (E4 duplicated header sentence) | **Fixed** — lesson text |
| D-5 | Minor (E3 audit [PENDING] §2.3/§8.2) | **Fixed** — audit file + authority note in E3 Part E |
| D-6 | Minor (E4 verification-file location) | **Fixed** — copy into `draft/` (original kept) |
| D-7 | Minor (E4 audit VIF misattribution) | **Fixed** — audit file only |
| D-8 | Minor flag (E4.14 footer → paused C2.1) | **Flag only — NOT changed** (see §Open items) |
| E3 full fresh R re-run | — | **Not attempted — VM busy** (see §Open items) |

No R block was changed by any fix (D-1/D-2/D-3 are prose; D-4 is a header line; D-5/D-6/D-7 are record/archiving items). No R re-run of a changed block was therefore needed.

## New hashes (post-fix)

| File | Bytes | SHA-256 |
|---|---|---|
| `e3-browser/draft/E3_FINALISED_v2.md` | 198,879 | `c4e5768e137de820f0e6e6764880faab1da4d129b8b2779a296bf3eb0d346d96` |
| `e4-browser/draft/E4_FINALISED_v2.md` | 193,380 | `357c59724b247aa7033246f5e13a959ba27932690b980aec50c34209d634dff4` |
| `e4-browser/draft/E4_V2_VERIFICATION.md` (new copy) | 4,937 | `c06159db8c4096b84ea1646ff74a9276ffe33f3c4aca4c01a2b9c1b1e2dc972b` (identical to original at `e4-browser/E4_V2_VERIFICATION.md`) |

E3 grew by 228 bytes (D-1/D-2/D-3 prose + Part 0 register-row update + Part E authority note). E4 shrank by 51 bytes (one duplicate sentence removed — exactly the 51 characters of "The live site (v11.33) stays frozen and untouched. ").

## D-1 — E3.1 worked example: plan figures replaced by R values (Major)

**Verified before editing:** `E3_R_OUTPUTS_CORRECTED.txt` (authoritative, 27/27 pass, exit 0), E3.4-b block: leaky 0.971, honest 0.768, fall 0.203. Lesson E3.4-b prose L852–854 and E3.15.2 prose L2630 state the same three values. The worked example at L156–160 contradicted them.

| Location | Before | After |
|---|---|---|
| E3.1 L156 | "A dropout model scores AUC **0.978** in cross-validation." | "A dropout model scores AUC **0.971** in cross-validation." |
| E3.1 L159 | "The AUC falls to **0.785 (plan figure; E3.4-b recomputes it)**." | "The AUC falls to **0.768**." |
| E3.1 L160 | "About **0.19** of the headline was never predictive power." | "The fall of **0.203** was never predictive power." |

The "(plan figure; …)" annotation is gone from student-facing text. The worked example now agrees with E3.4-b prose ("With `withdraw_form` the forest's grouped-CV AUC is 0.971… Without it… 0.768… The fall, 0.203, was never predictive power.") and with E3.15.2 L2630 ("Leakage: with `withdraw_form` the AUC is 0.971; without it, 0.768… a fall of 0.203").

**Deliberately NOT changed:** the remaining `0.978` hits are all outside the lesson region and are records of the superseded plan value, not lesson numbers — Part 0 register L101 (D-1 spine-data-file row, states the plan figures "are adopted instead (resolved in v2, E-1)") and Part E L3115/L3135/L3147 (deviation table, plan vs R columns). L2550's "an AUC near 0.98 (E3.4-b's leaky 0.971)" is a rounded description that names the R value — left as is.

## D-2 — E3.17 model answer: dangling cross-reference corrected (Major)

**Verified before editing:** E3.15.2 (L2590–2632) states logistic 0.784 (SD 0.004), forest 0.755 (SD 0.002), leakage 0.971 → 0.768, fall 0.203; the E3.15-a OUTPUT fence gives logistic mean 0.784 over seeds 1–5. No 0.978 appears anywhere in E3.15.

| Location | Before | After |
|---|---|---|
| E3.17 L2796 | "\"Accuracy 1.00\" is a different metric from E3.15.2's AUC **0.978**, and a stronger claim…" | "\"Accuracy 1.00\" is a different metric from E3.15.2's grouped-CV AUC **(logistic 0.784; leaky 0.971, honest 0.768)**, and a stronger claim…" |

**Same cross-reference in the Part 0 register (L87, F-44 row):** the register described the model answer as explaining accuracy 1.00 "than AUC 0.978". Updated to the same corrected wording ("than E3.15.2's grouped-CV AUC (logistic 0.784; leaky 0.971, honest 0.768)") so the file's own record of the model answer stays true. No other `E3.15.2` reference in the file carries an AUC value (checked: all other hits are navigation/section links or the Part E deviation row).

## D-3 — E3.11.3 Reading line: flag code removed (Minor)

**Verified before editing:** L2066 Reading line; the reading itself (Molnar, *Interpretable Machine Learning*, "Disadvantages" sections of the Permutation Feature Importance, Partial Dependence Plot and Individual Conditional Expectation chapters) is a real reading — kept in full.

| Location | Before | After |
|---|---|---|
| E3.11.3 L2066 | "…Individual Conditional Expectation\" chapters **(see also F-60: there is no textbook source in the frozen page)**." | "…Individual Conditional Expectation\" chapters." |

## D-4 — E4 header: duplicated sentence removed (Minor)

**Verified before editing:** L3 contained "The live site (v11.33) stays frozen and untouched." twice in succession.

| Location | Before | After |
|---|---|---|
| E4 header L3 | "…The live site (v11.33) stays frozen and untouched. **The live site (v11.33) stays frozen and untouched.** Kan is Director…" | "…The live site (v11.33) stays frozen and untouched. Kan is Director…" |

One instance deleted; the sentence now appears exactly once in the file (verified by grep count = 1).

## D-5 — E3 audit [PENDING] §2.3/§8.2 filled; authority note added (Minor)

**Files changed (audit/record only — canonical lesson file NOT edited for the [PENDING] itself):**

1. `e3-browser/E3_DRAFT_AUDIT.md` §2.3 (L75): "Results: [PENDING]." replaced with the filled record — 27/27 pass, exit 0, 27 BLOCK-ENDs, 0 BLOCK-ERRORs; record `E3_R_OUTPUTS_CORRECTED.txt` (11,936 bytes, SHA-256 `396e9fefb9f4f72c2a1e510691fe575dc38aa9c21991c98b98bf66943763be96`), corroborated by `draft/E3_V2_VERIFICATION.md`; wall time ~53 min (sum of per-block times 3,168.5 s; dominant blocks E3.11-a 698.3 s, E3.8-a 649.6 s, E3.4-a 568.6 s, E3.4-b 501.1 s); corrected run declared the authoritative E3 R record, as-delivered run superseded. The "[PENDING] marker is closed" is noted in the text.
2. `e3-browser/E3_DRAFT_AUDIT.md` §8 intro: the "[Fill table to be completed from the corrected run — see §2.3…]" bracket replaced with a completion note (§8.1 and §8.2 both complete as of the 2026-12-17 fix pass).
3. `e3-browser/E3_DRAFT_AUDIT.md` §8.2 (L277): the [PENDING] bracket replaced with the full corrected-run fill table (12 blocks), values transcribed from `E3_R_OUTPUTS_CORRECTED.txt` and cross-checked against the v2 lesson OUTPUT fences (which the consistency audit already verified match the corrected run exactly):
   - E3.3-a: 4.483 / 4.379; 3.241 (min, degree 5); 1.918 / 24.658 (degree 12)
   - E3.4-a: mean 0.788 / 0.768 / 0.773; sd 0.030 / 0.026 / 0.026; gaps 0.020 / 0.016 / 0.005
   - E3.4-b: 0.971 / 0.768 / 0.203
   - E3.8-a: 9 / 3 / 300 / 0.368 / 0.762 / 0.768
   - E3.10-a: 0.167 / 649 / 253 / 396 / 53 / 498 / 0.827 / 0.390 / 0.255 / 661; t_at_CFN_9 0.1
   - E3.10-b: Brier 0.1517 / 0.1574 / 0.1592; AUC 0.7608 / 0.7542 (+ two calibration tables)
   - E3.11-a: attendance 0.123 / quiz 0.089 / ptjob 0.024 / minutes 0.003 / faculty 0.002 / year −0.003; noise 0.006
   - E3.11-b: pd 0.531…0.106 (attendance 30–100); steepest band 55–60; cor 0.224
   - E3.12-c: 2 / 0 / 1; top-12 x1 1.00, x4 0.98, x3 0.88, x45 0.83, x6 0.63, x2 0.61, x7 0.47, x8 0.45, x43 0.44, x50 0.42, x9 0.32, x48 0.28
   - E3.13-a: all 1200 / 306 / 649 / 0.83 / 0.39; oof_auc_logit 0.782; base_rate 0.255
   - E3.15-a: logit mean 0.784 (SD 0.004), forest 0.755 (SD 0.002); wins 5/5
   - E3.16-a: logistic 0.788/0.745, kNN 0.778/0.732, tree 0.739/0.686, forest 0.768/0.743, boosting 0.773/0.735; test n 240, 8 classes, base 0.212; recall 0.804, precision 0.304; k 181, depth 4
4. `e3-browser/draft/E3_FINALISED_v2.md` Part E: one-line authority note added immediately under the "## Part E — Source figures recorded for comparison (not live claims)" heading (new L3111): "**R-output authority:** `E3_R_OUTPUTS_CORRECTED.txt` (27/27 pass, exit 0) is the authoritative E3 R record; `E3_R_OUTPUTS.txt` (17/27 pass, as-delivered) is superseded. [Added 2026-12-17 HKT, E3–E4 consistency fix pass, D-5.]" Part E was chosen because it is the file's record/deviation area (the Part C register at L2954 already names both runs without stating authority).

**Verification:** `grep PENDING e3-browser/E3_DRAFT_AUDIT.md` now returns only the §2.3 sentence stating the marker is closed — no open [PENDING] remains.

## D-6 — E4 verification file location (Minor)

`e4-browser/E4_V2_VERIFICATION.md` copied to `e4-browser/draft/E4_V2_VERIFICATION.md`. Original kept in place (not deleted, not moved). Both copies verified byte-identical: 4,937 bytes, SHA-256 `c06159db8c4096b84ea1646ff74a9276ffe33f3c4aca4c01a2b9c1b1e2dc972b`. Paths recorded: original `e4-browser/E4_V2_VERIFICATION.md`; copy `e4-browser/draft/E4_V2_VERIFICATION.md`.

## D-7 — E4 audit VIF misattribution corrected (Minor, audit-file only)

**Verified before editing:** `w11-browser/draft/W11_FINALISED_v2.md` L980 — "Check yourself. VIF = 9 multiplies the slope's SE by: (a) 1; (b) 3; (c) 9; (d) 81. *Answer:* (b)." — sits in section **11.4** (after 11.4-d L950, before "## 11.5 Model Comparison" L993). W11's own Part 0 confirms: "It gave a VIF example (11.4)". The VIF concept itself is taught in 11.4 (definition L910–913, worked examples L918–920, 11.4-c L929). The E4 lesson text itself never names "11.1" for Q5 — no lesson change needed (and none made).

| Location in `e4-browser/E4_DRAFT_AUDIT.md` | Before | After |
|---|---|---|
| L69, Decision E-6 | "Q5 → W11 **11.1** \"VIF = 9 multiplies…\"" | "Q5 → W11 **11.4** \"VIF = 9 multiplies…\"" (+ correction note appended: item is in W11 11.4, `W11_FINALISED_v2.md` L980, after 11.4-d and before 11.5-a — not 11.1) |
| L67, finding text | "**Q5 is composed** (no matching W11 item; concept taught in **11.1** but no source item)." | "**Q5 is composed** (no matching W11 item; concept taught in **11.4** but no source item)." |

The L67 "W11 11.1" in the Q1/Q2/Q4/Q6/Q7/Q8 source list was left untouched — it refers to one of those other items, not to Q5, and was not part of this finding.

## D-8 — E4.14 footer → paused C2.1 (Minor, FLAG ONLY)

**Not changed, as instructed.** E4 L2347 still reads: "Topic 46 of 56 · Builds on E4.13 · ◀ E4.13 · E5.1 Pre-Check ▶ (study order). In the Module 9 numbering the next topic is C2.1 (Topic 47 of 56); in the study order you meet it after E5." C2 was not touched. Kan's call: leave, or reword once C2's status is decided.

## Post-fix re-verification

- **E3 lesson region (L142–2841):** 0 hits for `0.978`, `about 0.19`, `plan figure`, `F-60`, `F-[0-9]`. The single `0.785` in the lesson region is the legitimate seed-3 logistic value inside the E3.15-a OUTPUT fence (file L2617) — real R output, not a plan figure.
- **E4 lesson region (L80–2458):** 0 hits for `F-[0-9]`, `plan figure`, duplicated frozen-site sentence.
- **Whole files:** `jamovi` 0/0, `[S]` 0/0 (E3/E4). No TODO/FIXME introduced.
- **Structure intact:** 27 E3 OUTPUT fences, 29 E4 OUTPUT fences — unchanged. All edits were prose/header/record lines; no ``` code fence content was touched, so no R block changed and no R re-run of a changed block was required.
- **D-1/D-2/D-3/D-4 fixed lines re-read after editing** and confirmed as in the tables above.
- **E3.4-b prose (L852–854) and E3.15.2 prose (L2630) now agree with the E3.1 worked example** — the lesson no longer contradicts itself on the leakage figures.

## Open items / follow-up

1. **D-8 (E4.14 footer → C2.1):** open, Kan's call. Pointer left as-is; C2 untouched.
2. **E3 full fresh R re-run (27 blocks): NOT attempted — VM busy.** At fix time (2026-12-17 ~16:57–16:59 HKT) the VM was running 12 parallel Manim video renders (E3_2, E3_3, E3_4, E3_5, E3_6, E3_8, E3_9, E3_10, E3_11, E3_12, E3_13, E3_14) with load average 13.62 / 8.85 / 9.99 on 1.5 shared CPUs — the same CPU-starvation condition that forced the audit's second re-run attempt to stop at 4/27 blocks. Per the task ("attempt ONLY if the VM is quiet"), no re-run was started, so as not to stall the video renders or produce another partial run. **Follow-up:** schedule the full fresh E3 re-run when the VM is quiet (no parallel Manim renders); the audit's §7.1 records the reusable setup (durable scratch `~/workspace/tmp-audit-e3e4/e3/`, `~/workspace/r-local/bin/Rscript` wrapper, stdin redirect, blocks in document order, `w11/` present from the start). The E3 coding verdict meanwhile rests on the corrected run (27/27, exit 0) plus the fence/code-identity checks, as stated in the audit.
3. **E4 re-run:** already complete (29/29, exit 0, per the audit); not redone — no E4 R block changed.
4. **Note for the parent:** E3's Part 0 register row L101 and Part E deviation table still quote the superseded plan figures (0.978, 0.812/0.785/0.791, 18.8%) as *records* of what the plan said — that is their purpose (deviation history), not a leak; the lesson region is clean.
