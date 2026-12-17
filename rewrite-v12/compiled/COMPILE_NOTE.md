# Compile note — FlippedStat v12.x review build (2026-12-15)

## File

- `FlippedStat_v12x_review_2026-12-15.html` — 3,202,332 bytes, single
  self-contained local file. **Local only: never uploaded to GitHub, never
  deployed** (Kan's instruction, 2026-12-15 17:01 HKT).
- Builder: `build_v12x.py` in this directory (re-runnable; it asserts on
  every structural check below and fails loudly instead of shipping a
  broken file).

## Contents

- **45 of 213 topics, 113,492 words**, in unit order: W1 (1.1, 1.2, 1.3,
  1.5, 1.6, 1.7, 1.8, 1.9), W2 (2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.8), W3
  (3.1–3.8), W4 (4.1–4.9), W5 (5.1–5.10), W6 (6.2, 6.3, 6.4).
- **Excluded:** HOLD topics 1.4 and 2.7 (never rewritten); 6.1 (draft
  complete, Muse-patched revision, still awaiting coordinator
  verification — a quick win for the next run); 6.5–6.8, W7–W14, E1–E5,
  C1–C4 (not yet rewritten).
- **Sources per topic:** pile topics from their `assembled-draft.md`
  (1.8, 1.9, 2.4, 2.5, 2.6, 2.8, 4.3, 4.6, 4.9, 6.2, 6.4); by-topic
  topics from their audited `revision.md`; 6.3 from the pilot
  `topics/6.3/old-rules/revision.md` (the top-level `topics/6.3/draft.md`
  is a refusal, not the passed draft).
- **Styling:** the frozen v11.32.3 standalone's 28 `<style>` blocks,
  extracted verbatim (110,625 chars, zero external `url()` refs, zero
  `@font-face`) — the file reads like the site.
- **Math:** the frozen standalone's embedded MathJax 3.2.1 (config block
  + 2.1 MB library), so the file renders offline. The frozen bundle is
  driven by the site app, so its automatic startup typeset does not fire
  on a static file; the build adds one small trigger script that calls
  `MathJax.typesetPromise()` on `load` (it waits for MathJax startup).

## Verification (Playwright/Chromium, fs-venv, local HTTP)

- 45/45 `<section class="lesson">` present; 45 review-topic divs;
  banner and coverage table present; anchor navigation works
  (`#t-6.4` lands on 6.4).
- **MathJax: 443 `mjx-container` elements after load** (360 fsaeq blocks
  + inline `\(...\)` maths), 0 page errors, 0 failed requests.
- Static checks in the builder: every topic contributes exactly one
  `<section>` with matching heading tags, no stray code fences, no
  `<script>` in any lesson body, no credits div in any body, no leaked
  change-notes text.

## Repairs applied in the compiled copy ONLY (source files untouched)

- **6.2:** its `assembled-draft.md` lost its closing `</section>` and
  carries 81 mismatched heading tags (`<h3>…</h2>`, `<h4>…</h3>` …) from
  its broken first assembly pass (the pass LESSONS.md says was
  "discarded" — the file on disk still carries the defect). The compiled
  copy restores the closing tag and re-emits 82 closing tags to match
  their openings. The source file needs the same mechanical fix; it was
  left untouched because 6.2 is a passed topic and the fix is the parent
  agent's call.
- Two builder bugs were caught by the builder's own assertions and fixed
  before shipping: (1) the first build cut 6.2's section at a
  `</section>` *mentioned inside its change notes*, leaking the notes
  into the lesson — the extractor now cuts at the first markdown heading
  before looking for the closing tag; (2) the pilot 6.3 file's notes
  heading is "## Updated change notes", not "## Change notes".

## Known gaps (also listed in the file's footer for Kan)

- **6.3 is the pre-correction pilot draft.** It passed audit before Kan's
  2026-12-15 07:44 correction (rewrite-from-scratch, one author's
  voice) and has not been reworked under the corrected instruction.
- **Interactives are described, not live.** "Try the interactive" blocks
  describe the widget's displayed values; WebR workbench blocks are code
  listings, not a live console.
- **No R block was executed in R.** Rscript is not installed on the
  build VM; every R value was recomputed in Python and verified by exact
  R semantics. An R-execution pass is still owed before the website goes
  live.
- **Readings / credits** live in the per-topic ledger entries and change
  notes, not in the lesson bodies (by design); section-level spot-checks
  of the credited readings are still pending.
- The file is a review build, not the site: no navigation chrome, no
  search, no progress tracking, no library/credits pages, no deck links.
  Those belong to the site build.

## 46-topic rebuild (2026-12-15 ~22:16 HKT)

- Builder: `build_v12x_46topics.py` (copy of `build_v12x.py`; the 45-topic builder is untouched).
- Output: `FlippedStat_v12x_review_2026-12-15_46topics.html` — 3,222,572 bytes, 46 topics, 115,838 words. Adds Topic 6.1 (verified-passed 2026-12-15 ~18:45 HKT; verification.md spot-checked by Muse: diff is exactly 43 changed lines, B1/B2 numbers recompute exactly).
- Verification (Playwright/Chromium, fs-venv, local HTTP): 46/46 `<section class="lesson">` present, 46 topic divs, **474 `mjx-container` elements**, 385 fsaeq blocks, banner present, `#t-6.1` anchor present, 0 page errors, 0 failed requests.
- Note: the 6.2 source file (`topics/6.2/assembled-draft.md`) was repaired by Muse on 2026-12-15 ~17:57 HKT (81 mismatched heading tags + `</section>` placement; backup kept), so the builder's 6.2 repair now runs as a safety net only. The "source needs the same fix" note above is superseded.

## Remediated rebuild — W1–W6 close-read remediation (2026-12-15 ~23:00 HKT)

- Builder: `build_v12x_46topics.py` (same file, same name — this rebuild
  replaces the 46-topic file in place with remediated content).
- Output: `FlippedStat_v12x_review_2026-12-15_46topics.html` — 3,233,217
  bytes, 46 topics, 117,687 words (was 115,838: +1,849 from box intros +
  glue sentences, recovered exercise stems, the file-map table, the 4.9.2
  answer key and the Study time headers, minus dedup removals).
- What changed (full record: `QA_CHECKLIST.md`, `AUDIT_MANUAL.md`,
  `LESSONS.md` B19–B43): P0 factual fixes (6.4.1 MathJax `\lt`, 3.2.1
  sleep bins, score-file relabel, 3.8.2 label, 4.9.2 answer key); P1
  meta-leak stripping across all six weeks; P2 dedup + orphan fixes;
  Core + Extension restructuring (BRIEF.md §10) — 22 Extension boxes in
  1.8, 1.9, 2.4, 2.5, 2.6, 2.8, 3.2, 6.2 (4.6: no genuine edge-case
  material, core 5,412 / extension 0); all 46 titles standardised to
  Title Case (Kan, 2026-12-15 22:50 HKT); Study time headers on all 46
  topics (W3/2.3 label-derived; 27 estimates at the Week 5 pace of ~25
  words/min, flagged as estimates in the ledger entries).
- Builder changes in this round: a MathJax guard assertion (fails the
  build on any raw `<` inside `\(...\)` / `\[...\]`) and the
  `.callout.extension` style (blue box) for the Extension boxes.
- Verification (Playwright/Chromium, fs-venv, local HTTP): 46/46
  `<section class="lesson">` present, 46 topic divs, **476
  `mjx-container` elements, 0 `mjx-merror`**, 0 page errors, 0 failed
  requests. The two 6.4.1 equations verified complete in the built file
  (`P(a\lt X\lt b) = \int_a^b f(x)\,dx` and `P(X\lt b) = P(X\le b)`;
  no bare truncated `P(a` / `P(X` lines remain). 22 Extension boxes
  render; 46/46 topics carry a Study time header; all 46 titles render
  in Title Case.
- 6.2 heading-repair count in the compiled copy is now 72 (was 80 after
  the W6 remediation, 82 before it). The drop is not separately
  explained — the W6 Extension pass rewrote 6.2.1/6.2.2 sections; the
  builder still repairs the remainder in the compiled copy and all
  heading assertions pass. The 81-vs-82 discrepancy is recorded as an
  open flag in `AUDIT_MANUAL.md`.
- Held (unchanged): 1.1.2 hours trim; 1.5 "uses one file all week"
  (needs Kan's call). Parked: visual pass; R execution pass (Rscript
  still not installed).

## Muse-only fix pass rebuild (2026-12-16)

Coordinator + 16 workers, all local Muse edits, no gateway calls (Kan:
"Carefully fix everything for weeks 1 to 6, no need to hurry"). Rebuilt
with `python3 compiled/build_charts.py && python3 compiled/build_v12x_46topics.py`.

- **File:** `FlippedStat_v12x_review_2026-12-15_46topics.html` (same name),
  **8,435,610 bytes, 126,261 words** (builder count, chart captions
  included; lesson bodies unchanged by the chart build). 46 topics,
  53 Plotly charts (plotly.js v3.3.0 bundled, 4,838,051 bytes, extracted
  from the frozen standalone like MathJax), 27 Extension boxes, 46 Study
  time headers.
- **What changed (full record: `QA_CHECKLIST.md`, `AUDIT_MANUAL.md`,
  `LESSONS.md` B44–B67):** 6.3 rewritten from scratch + §10 conformance
  (core 7,446, ext 1,103, 5 boxes; Study time 340 min estimate);
  2.8 Ex.3 + Ex.6 recovered from the deck with answers, rubric pointer
  added; 1.5 "one file all week" reworded (two files, same shape);
  1.1.2 hours RESOLVED by basis distinction (no figure changed); 6.2
  heading-count discrepancy RESOLVED (83 elements, 0 true mismatches; 11
  `<{H}>` placeholders fixed; builder print now reports elements +
  true mismatches); 4.6/6.2 Extension re-examination — NONE further
  boxable (per-candidate reasoning in the notes files); 1.9 clause-order
  move verified already applied; subtopic Title Case on all 1,185
  headings (952 retitled, 0 remain); R execution pass CLOSED for these
  46 topics (165 blocks in R 4.3.3); visual inventory
  (`VISUAL_INVENTORY.md`) + 53 charts built from lesson data, 23 figures
  flagged not built (no traceable data source).
- **Correction to the remediated-rebuild note above:** the "6.2
  heading-repair count is now 72" line counted total heading elements,
  not mismatches — the drop 80 → 72 was the W6 Extension pass rewriting
  10 headings as `<{H}>` placeholders (since fixed) and removing 2. The
  discrepancy is resolved; see `AUDIT_MANUAL.md`.
- **R-execution gap is now CLOSED for these 46 topics.** Every R block
  was executed in R 4.3.3 and its shown output is the verbatim R print
  (durable logs `fixpass/r-execution-log.md` + `r-execution-log-6.3-2.8.md`).
  Six blocks remain BLOCKED on missing data files (2.2 #2, 4.3 #0, 4.6
  #10, 4.8 #0/#2/#4) — their claimed values were Python-verified where
  possible. R is a system install, lost on VM replacement (reinstalled
  twice during the pass); the executed outputs recorded in files persist.
- **Builder changes in this round:** Plotly chart injection from
  `compiled/charts.json` (generated by `compiled/build_charts.py`;
  `--out` flag for test builds; fails loudly if `charts.json` is
  missing); the 6.2 heading-repair print now reports heading elements
  processed and true mismatches separately; footer gaps updated (6.3
  rewritten; charts live; R executed).
- **Verification (Playwright/Chromium, fs-venv, local HTTP; coordinator's
  independent run on the official file):** 46/46 `<section
  class="lesson">` present (all 46 topics), **53/53 chart hosts rendered
  (non-empty Plotly SVG), 53 figures, Plotly loaded, 704 `mjx-container`
  elements, 0 `mjx-merror`**, 27 Extension boxes, 46/46 Study time
  headers, 0 page errors, 0 failed requests. Spot checks in the built
  file: 1.5 new wording present ("two files with the same shape…"),
  old wording gone; 1.1.2 new wording present ("The design basis counts
  the hours the course was planned around"); zero `<{H}>` placeholders;
  topic title 5.1 still "Pre-check" (flagged, untouched). The
  coordinator's Title Case spot-check flags (8 headings) are false
  positives of the checker's small-word list (`per`, `into` correctly
  lowercase; `sleep_column.csv` a preserved identifier) — the worker's
  idempotency re-run (0 changes) is the authoritative evidence.
- **Held / open (unchanged or new):** 6.3 split-vs-accept (coordinator
  recommends accept); 5.1 "Pre-check" vs "Pre-Check"; W3 Study-time pace
  (report-only — labels total 633 min vs @25 wpm 615 min; recommend
  keeping the labels); R BLOCKED items (missing CSVs); 2.8 Study time
  210 vs ~225 min estimate; 6.2 revision-file drifts; 23 flagged-not-
  built figures; ~200 bold-lead paragraphs (Title Case scope question).
  Parked: nothing from this pass remains parked — visual and R passes
  are done for W1–W6 as far as traceable data allows.

## CSV-recovery rebuild (2026-12-16 ~10:31 HKT, Muse)

- The four missing CSVs were recovered from the frozen standalone
  (`FSWEBR_DATA` for sleep_column/students_by_semester/enrolments;
  the `FS` labs object for clinic_waits) and the 6 blocked R blocks
  re-run; extracted copies in `fixpass/data/` (21 files). Full record:
  `fixpass/notes-csv-recovery.md`, `fixpass/r-execution-log.md`
  (now 1,570 lines).
- **Correction:** the packet's stated sleep sum 760.65 was wrong — the
  genuine total is 761.0 (no value has more than 1 decimal place).
  2.2 text corrected (2.533333, "266 + 495 = 761"); 4.3 AFL summary
  reclassified as a stated summary; 4.8 outputs now verbatim R
  (`[1] 230  31 199`, 12.26784, 10.61435). R execution for these 46
  topics is now closed except **4.8 #4, still BLOCKED — README.txt
  is unrecoverable from every source searched** (Kan's call whether
  to add a student-facing note). 4.3 #0 errors standalone by design
  (likert.raw is student-created in the workbench first).
- **Rebuilt file (same name):** 46 topics, 126,251 words, 8,436,075
  bytes, 53 charts, 27 Extension boxes. Playwright-verified
  (fs-venv, local HTTP): 46/46 sections, 53/53 chart hosts rendered,
  704 `mjx-container`, 0 `mjx-merror`, 27 Extension boxes, 46/46
  Study time headers, 0 page errors, 0 failed requests. Lesson-body
  checks: 2.2 holds 0× "760.65" (761 and 2.533333 present); the two
  remaining "760.65" hits in the file are substring coincidences
  inside minified library/float data, not student text.

## Post-2026-12-16 fix passes and the full 171-topic build (2026-12-17, Muse-only consistency job)

- **W1–W6 audit fixes applied to the compiled file** (M1–M4, m2, m5,
  m6, m8, m9): IMS citation fix; 7 HOLD pointers reworded; 1.1 block
  hours 58.38 / 23.55 h; 2.3 Study time 44 → 100 min; W5 allocations
  recomputed; footer/banner fixes; 595 raw `<-` escaped. Banner
  126,251 → **131,321** words.
- **W7–W9 fixes:** M1 six Excel/Python placeholders filled; M2 v4
  addendum; M3 superseded-file marking; m1–m8. **W10–W12:** D1–D7.
  **W13–W14:** D1–D5, including D5 (+6 tokens in 13.5.1 check 5) —
  W13 Part B core record corrected 13,601 → **13,607** (13.5 row
  1,698 → 1,704; week total 13,953 → 13,959) in
  `w13-browser/draft/W13_FINALISED_v2.md` (new SHA-256
  `38dfa95a…`, bytes unchanged at 107,639). The exact counting method
  for the 13,601 base is not recoverable to the token from any
  on-record method (best reconstruction 13,604, ±3); the +6 delta
  itself is exact and the base was audit-accepted.
- **E1–E2:** M1–M6 applied; M7 OPEN (Kan's call). **E3–E4:** D-1–D-8
  (2 Major + 6 Minor).
- **Video/slide linking pass** (same job): 171 of 177 in-scope topics
  linked; 93 YouTube links, 342 slide PDF links (171 × 2); 78 topics
  carry an honest no-video note; 6 topics unlinked (1.4, 2.7, 6.5–6.8
  — no rewritten page). Banner in the 46-topic file 131,321 → **132,384**
  (link text only).
- **Full build:** `rewrite/consistency-2026-12-17/build-v12x/
  FlippedStat_v12x_standalone.html` — 171 topics (46 W1–W6 + 125
  W7–W14/E1–E4), 415,274 words (builder method), 10,497,678 bytes,
  SHA-256 `5f5e6c8969750479cd93587ac6f599e43d220d6289c1e1019c3f537143309657`.
  W1–W6 sections byte-identical to the verified 46-topic file;
  W7–W14/E1–E4 converted from the finalised Markdown by
  `build-v12x/md_to_html.py` (no markdown library or pandoc on the
  VM). One build-time rendering fix: E3 uses `\boldsymbol` (ridge/
  lasso formulas), whose extension file does not exist in the frozen
  bundle — a `\boldsymbol`-to-`\mathbf` fallback macro was added to
  the frozen MathJax config's own macro table; source files
  untouched. Full record: `build-v12x/BUILD_RECORD.md`.
