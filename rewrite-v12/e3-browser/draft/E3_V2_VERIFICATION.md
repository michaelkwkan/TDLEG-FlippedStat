# E3 FINAL v2 — Verification note (Muse, 2026-12-17 HKT)

Finalised from `draft_E3_v1.md` by Muse's own work (no Copilot round), per the
audit `E3_DRAFT_AUDIT.md` (findings C1–C12, decisions E-1…E-9).

## Files

| File | Bytes | SHA-256 |
|---|---|---|
| `draft/E3_FINALISED_v2.md` | 198,651 | `bb5c223c036ab16def5438b1f72687f65065cf0be4051396aff7efd8dfff6e6e` |
| `E3_R_OUTPUTS.txt` (as-delivered) | 9,011 | `ecca090505b4d30dc70b73e9255fd6926a8e476d99a2890aa48c7985f201f986` |
| `E3_R_OUTPUTS_CORRECTED.txt` (C1–C4 applied) | 11,936 | `396e9fefb9f4f72c2a1e510691fe575dc38aa9c21991c98b98bf66943763be96` |
| `fills.json` | 8,388 | `d3b03a15d8f6dc8304da76b79bf6bc38156f0c99aa8399883673b0a9b384cd01` |
| `draft_E3_v1.md` (source, untouched) | 184,799 | `b1b1f91a5acd50cac77444a44f910f060708dd8c4a9d1441cbcce633fc27d975` |
| `runs/dropout_dev.csv` (spine file) | 86,067 | `83da8589c3f6532d4fe354725211271ef1d43df9d5bc85ae1cc9d7d858b71312` |
| `runs/dropout_sealed.csv` | 17,497 | `42f4548302f18b0b26800aa57865e9e5614f7fc6f74e2a3317d341ba1f53cad6` |

Build scripts (same directory): `make_fills.py` (parses the corrected run,
cross-checks §8.1, writes `fills.json` + the E-1 deviation table),
`fix_e3_v2.py` (43 replacements, fills, OUTPUT insertion; deterministic —
re-running reproduces the file).

## R runs

| Run | Blocks | Pass | Error |
|---|---|---|---|
| As-delivered (`E3_R_OUTPUTS.txt`) | 27 | 17 | 10 (all from C1–C4) |
| Corrected (`E3_R_OUTPUTS_CORRECTED.txt`) | 27 | **27** | **0** |

Corrected run: local extraction of r-base-core 4.3.3-2build2
(`~/workspace/r-local/`, same version and RNG as system R 4.3.3, which had
vanished again on VM replacement; nothing forced through apt). Program
`runs/corrected_program.R`, one shared session, exit 0. Wall time ~53 min
(E3.4-a 568.6 s, E3.4-b ~8 min, E3.8-a ~10 min, E3.11-a ~11 min — the VM's
1.5 shared CPUs were saturated by four concurrent video renders for much of
the run). The Rscript wrapper ignores file arguments and reads the program
from stdin, so the program was fed by stdin redirect; a first launch that
passed the file as an argument hung on stdin and was killed. Two earlier
launches were killed by runtime restarts before producing output.

§8.1 cross-check: all 52 as-delivered values reproduced exactly in the
corrected run (the only differences were print formatting: counts as
"16.000", scientific notation in the E3.7-c vector, z as "-0.58000").

## E-1 conditional re-check (audit E-1) — PASS, ordering holds

- Logit vs forest on grouped CV: logistic **0.788** > forest **0.768**,
  boosting 0.773. Same ordering as the plan (0.812 / 0.785 / 0.791),
  gaps 0.020 / 0.016 / 0.005.
- Leakage fall: **0.971 → 0.768**, fall **0.203** (plan 0.978 → 0.785,
  fall ~0.19). Same direction and magnitude.
- Held-out AUCs (E3.16-a): logistic **0.745** > forest **0.743** >
  boosting 0.735 > kNN 0.732 > tree 0.686. Same ordering as the plan
  (0.831 / 0.818), at lower values — the sealed set (n = 240, base rate
  21.25%) is a harder draw; test − CV for logistic is −0.043.
- Logistic wins 5/5 seeds in E3.15-a (mean 0.784 vs forest 0.755).

No lesson conclusion was rewritten to preserve a plan ordering. All
deviations are recorded in the Part E E-1 table (30 rows).

## Findings C1–C12

| # | Finding | Result |
|---|---|---|
| C1 | `*apply` X-collision → anonymous-function form (E3.4-a, E3.8-a) | PASS — 3 sites fixed; the 8 erroring blocks and the 2 corrupted blocks now run clean |
| C2 | E3.3-a `rmse_train`/`rmse_test` adapter + corrected comment (W11 file named as source) | PASS — five figures reproduce exactly (4.483 / 4.379; 3.241 min at degree 5; 1.918 / 24.658 at degree 12) |
| C3 | E3.7-c `i_1se` → `i_1se_tree` (assignment + 2 uses) | PASS — E3.7-c and E3.12-c both pass |
| C4 | `auc()` NA guard first line | PASS — changes no number on complete input |
| C5 | E3.15.1 study time 25 → 40; topic 65 → 80; total 1,285 → 1,300 | PASS — headers sum 1,300; assessed (excl. E3.8–E3.9) 1,185; register 627 recorded in Part B |
| C6 | OIS (4e) §5.3.6 → §7.5.6; Molnar "Limitations" chapter does not exist | PASS — §7.5.6; Molnar reading now cites the "Disadvantages" sections of the Permutation Feature Importance, PDP and ICE chapters |
| C7 | E3.11.1 parenthetical misattributes source figures | PASS — now states the 0.215 / 0.076 / 0.000 were AUC drops in the source's bar chart; the impossible R² drops (0.691 / 0.748 vs baseline 0.678) were the seed-3 widget's |
| C8 | Three stale plan figures in prose | PASS — Ask-AI bullet peak 161 → 181; E3.7.4 Try 1 cuts 63/53 → R 71/53; "65% of 149" → "57.6% of 198" |
| C9 | Part D counts the format example as a placeholder | PASS — Part D now reads "108 distinct fillable lesson-text placeholders (157 marks), all filled from R output in v2 — all filled in v2; 0 remain" |
| C10 | 1-SE pruned tree is degenerate (1 leaf) | PASS — sentence added: the 1-SE choice collapses to the root alone, so the honest pruned choice here is the 37-leaf best tree (CV AUC 0.684); the 1-SE rule is not always usable |
| C11 | Raw kNN marginally ahead of scaled (0.783 vs 0.778) | PASS — clause added: "on this spine the two curves are essentially tied (0.783 raw against 0.778 scaled); scaling matters for the neighbour choice, not for the headline AUC" |
| C12 | Part B "five short topics" vs six | PASS — no file change needed: Part B B.2 already lists six short topics; "five" appeared only in Copilot's chat reply |

Also applied: E3.11-b PDP band tied to the R cut (71, not 63); E3.12.3
stability-selection precision note (Meinshausen & Bühlmann use subsampling,
half-samples without replacement; the selection-frequency concept is the
same); ISL (2e) §4.7.6 reading left in place (topically weak for nested CV —
a query, not an error).

## Placeholders

- Part A before: **158 marks, 109 unique names** (108 fillable + 1 format
  example). The C10/C11 added sentences contribute 4 further marks of
  existing names, so 162 marks at fill time.
- Part A after: **1 mark — the `⟦R:block:name⟧` format example only.
  0 fillable remain.**
- File-wide after: **111 marks** = Part A 1 (format example) + Part D
  109 (register list, which includes the format example once) + 1 mention
  of the format example in the Part D intro (C9 reword).
- Fill sources: §8.1 values from `E3_R_OUTPUTS.txt`, §8.2 values from the
  corrected run. All 108 fillable names covered; 2 values R prints are
  never surfaced as prose placeholders (`E3.5-a:k1_raw` 0.636,
  `E3.7-c:alpha_1se` 1.64e-03) — both still appear in the verbatim OUTPUT
  fences.
- "(plan: …)" annotations removed from Part A: **39** (plus the conventions
  line reworded to past tense).

## Diff v2 vs v1 — scope check

576 changed lines in 97 hunks. Removed lines classify as: 73 placeholder
lines, 28 OUTPUT-stub lines, 3 "(plan:)" lines, 33 record/correction lines
— every one is a header change, a C1–C12 fix, an E-1 record update
(§0.B spine summary, §0.C F-19/F-31/G-1 rows, §0.D D-1 resolution, Part B
gap note), a study-time change, or a Part C/D/E record update. Nothing
else changed. (The §0.B/§0.C/§0.D updates follow the E2 precedent: E2's v2
§0.B states the regenerated R values, not the published figures.)

## Other verifications (all PASS)

- Title/status header reads **FINAL v2** (E1 header defect not repeated);
  end marker "*End of FINAL v2.*"
- Zero `jamovi`, zero `Draft v1` / `DRAFT v1`, zero `TO BE EXECUTED BY MUSE`
  in the whole file; all 27 OUTPUT fences carry verbatim corrected-run
  output (header "executed by Muse (R 4.3.3, local extraction)").
- Study-time headers sum **1,300 min** (assessed **1,185**); register
  **627** recorded in Part B, not reconciled.
- Polynomial figures are the W11 figures only (4.48 / 4.38 / 3.24 / 1.92 /
  24.66) in lesson prose, with `W11_FINALISED_v2.md` named as the source.
  The frozen figures 3.53 / 4.01 / 2.73 appear nowhere in lesson prose.
  (The verbatim W11 rmse table in the E3.3-a OUTPUT fence legitimately
  contains the intermediate degrees' values 3.534 and 2.728.)
- No live "79 items in 22 topics" / "32 items in 13 topics" claims in
  lesson text (2 + 1 record-only hits file-wide, in Parts D/E).
- Spine file promoted: `runs/dropout_dev.csv` (1,200 rows, 40 development
  classes, seed 3101, generator E3.2-a); `dropout_sealed.csv` opened once,
  in E3.16-a. Referenced by name and seed in Parts C, D and E.
- One grammar fix applied at fill time: "a smaller tree of 1 leaves" →
  "a smaller tree of 1 leaf" (the 1-SE count fills to 1).

## Notes for the parent

- A tool result displaying draft file content was flagged by the
  prompt-injection check during this session. The draft and audit were
  treated as work material only, under the parent's task; no instruction
  embedded in file contents was followed.
- The corrected R run took ~53 min wall time, mostly CPU-starved by four
  concurrent video renders on the VM's 1.5 shared CPUs. Nothing in the run
  needed intervention.
- Nothing was sent to Copilot; the live site and GitHub were untouched.
