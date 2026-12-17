# Fix Log — Weeks 1–6 (FlippedStat v12.x, 46-topic review build)

**Fix agent:** Muse-only FIX subagent (Kan 2026-12-17 ~15:05 HKT; fixing errors and
minor amendments under Kan's standing delegation). No Copilot contact, no publishing,
no deploys, no spending. Scope W1–W6 only.
**Date of fix:** 2026-12-17 ~15:25–15:45 HKT.
**Audit fixed:** `consistency-2026-12-17/AUDIT_W1-W6.md` (0 Critical, 4 Major, 9 Minor).

## Rebuilt file

| Item | Before (audited) | After (fixed) |
|---|---|---|
| Canonical file | `compiled/FlippedStat_v12x_review_2026-12-15_46topics.html` | same file, rebuilt |
| Size | 8,436,075 bytes | **8,438,370 bytes** |
| SHA-256 | `8447d223f83d4b173a1e7415742e74d63deef56203153853f09e4957968c711c` | **`b909b70a7680a89eab411aca0e424a1cd30394f33e53b7b93da83f68a8db96aa`** |
| Banner words | 126,251 | **131,321** (see "Word-count basis" note below) |
| mtime | 2026-12-16 02:31 HKT | 2026-12-17 15:31 HKT |

**Method:** every defect was fixed at the SOURCE (lesson bodies in `topics/*/revision.md`
or `topics/*/assembled-draft.md`, or the builder `compiled/build_v12x_46topics.py` for
banner/footer/escaping), then rebuilt with `build_v12x_46topics.py` and verified in the
rebuilt HTML. The frozen standalone and the live site were not touched. No defect
existed only in the compiled output, so no HTML-direct fix was needed.

**Builder change note:** `build_v12x_46topics.py` was edited (m5, m6, m8 — see below).
Its own hash is not part of the audited record; the rebuilt HTML hash above is the
verification anchor.

## Verification performed before fixing

- **IMS source re-checked live** (2026-12-17, https://openintro-ims.netlify.app/data-design.html):
  §2.1 stratified example — "each of the 30 teams could represent a stratum … Then we
  might randomly sample 4 players from each team for our sample of 120 players."
  Malaria multistage example — "we could randomly select half of the villages, then
  randomly select 10 people from each." Both audit claims confirmed verbatim.
- **M3 auditor sums re-checked** from the pre-fix file: W1–W4 headers 825+1024+633+965
  = 3,447 min = 57.45 h; W5–W6 headers 590+815 = 1,405 min = 23.42 h. The auditor's
  arithmetic checks out exactly. (The figures actually applied are the POST-fix sums —
  see M3 — because M4/m2 changed headers first; the task order is "recompute from the
  rebuilt file first".)
- **M4/m2 counting basis:** word counts use the audit's method (compiled HTML, strip
  tags, split on whitespace, per-`<h3>` subtopic, including injected figure captions;
  W1–W6 topics in scope have no Extension boxes except where noted). See "Word-count
  basis" note below — the m8 fix corrected the counting itself, so allocations were
  computed from the corrected (true) counts.

## Fixes applied

### M1 (Major, 2.4) — IMS baseball citation reversed

**Source:** `topics/2.4/assembled-draft.md:995` (methods-table follow-up paragraph).

- Before: "the IMS baseball study sampled **4 teams × 30 players = 120 players**
  through a stratified design, while the malaria example sampled 15 of 30 villages and
  then **10 households** within each selected village, producing 150 observations."
- After: "the IMS baseball study sampled **30 teams × 4 players = 120 players**
  through a stratified design, while the malaria example sampled 15 of 30 villages and
  then **10 people** within each selected village, producing 150 observations."
- Evidence: IMS 2e §2.1 live page, verified 2026-12-17 (see above). The old wording
  described taking 30 players from each of only 4 teams — cluster-style selection, not
  the stratified design the sentence illustrates. No R block involved. Verified in
  rebuilt HTML: new sentence present, old wording 0 hits. (The same sentence carries
  Minor m9 — fixed together here; see m9.)

### m9 (Minor, 2.4) — malaria paraphrase drift

Same sentence as M1 (same source line). "10 households" → "10 people", matching the IMS
source ("randomly select 10 people from each"). Design (multistage) and arithmetic
(15 × 10 = 150) were already correct and are unchanged.

### M2 (Major) — pointers to excluded HOLD topics 1.4 / 2.7

All six audited pointers were reworded to point at the concept, not the missing topic
number. No replacement ethics/policy wording was drafted (1.4/2.7 content is pending
official CUHK/PCPD wording). A **seventh** pointer of the same class was found during
verification — 2.6's topic intro refers to "the next topic, on the ethics gate…" without
naming 2.7 — and was fixed the same way (M2g below).

| # | Source | Before | After |
|---|---|---|---|
| M2a | `topics/1.5/revision.md:5` | "In Topic 1.4 you met the AI tools available to you." | "You already have AI tools available to you, Copilot among them." |
| M2b | `topics/2.4/assembled-draft.md:1008` (inside the "Ethics of snowball sampling" Extension box) | "Consent and privacy are examined in much greater detail in **Topic 2.7**." | "Consent and privacy deserve much greater attention than this topic can give them." |
| M2c | `topics/2.6/assembled-draft.md:1014` (topic close) | "The next topic, **2.7**, asks a different question: even when the numbers are precise, should a particular use of them be trusted or acted upon?" | "A different question stays with you from here on: even when the numbers are precise, should a particular use of them be trusted or acted upon?" ("Precision is not permission." retained verbatim.) |
| M2d | `topics/2.8/assembled-draft.md:8` (topic intro) | "…the ethics gate of 2.7, passed through rather than around." | "…the ethics check is passed through rather than around." |
| M2e | `topics/2.8/assembled-draft.md:12` | "The ethics discussion in 2.7 ended with a practical question: can you safely upload a file to Copilot?" | "The ethics question is a practical one: can you safely upload a file to Copilot?" |
| M2f | `topics/2.8/assembled-draft.md:1053` (Ex. 6 answer) | "…keep identifiers separate from the measurements, as Topic 2.7 explained." | "…keep identifiers separate from the measurements." (clause deleted; no new claim added) |
| M2g | `topics/2.6/assembled-draft.md:8` (topic intro; found in verification, not in the audit's six) | "…and the next topic, on the ethics gate the numbers must pass through, will ask whether a precise number is permission to use it." | "…and the ethics question, whether a precise number is permission to use it, stays with you alongside every interval you build." |

- Evidence: each pointer's exact wording was verified in the source file AND the
  pre-fix HTML before changing it; a full scan of all 46 lesson bodies (before the
  change-notes cut) confirmed these seven are the only 1.4/2.7 pointers in lesson text.
  The banner, coverage table and footer still label 1.4/2.7 as HOLD — that is review
  chrome, correct as is.
- Verified in rebuilt HTML (lesson text only): "Topic 1.4" 0 hits, "Topic 2.7" 0 hits,
  no bare "2.7" topic reference. The 2.4 change-notes mention of the 2.7 cross-reference
  (after the `##` cut, not in the build) was left untouched — it is audit trail, not
  student text.

### M3 (Major, 1.1) — course-map block hours do not reconcile

**Source:** `topics/1.1/revision.md:104–105` (Core blocks list) + a note paragraph added
inside the same callout.

- Before: Block A "43.29 h", Block B "18.65 h" (frozen register figures).
- After: Block A "**58.38 h — rewritten-lesson total**", Block B "**23.55 h —
  rewritten-lesson total**", plus the note: "Blocks A and B are the totals of the
  rewritten lessons' study-time headers (Weeks 1–4 and Weeks 5–6). Blocks C–E are
  still the course-register figures, as is the 115.82 h core total below, so the five
  figures in this list do not sum to that total: the rewritten lessons carry more study
  time than the register allowed for."
- Recomputation (from the rebuilt file, post-M4/m2, as the task orders): W1–W4 headers
  825 + 1,075 + 633 + 965 = **3,503 min = 58.38 h**; W5–W6 headers 588 + 815 =
  **1,413 min = 23.55 h**. Re-verified from the final rebuilt file: 3,503 min and
  1,413 min exactly.
- Scope decision, recorded: the 115.82 h core total, the 50.00 h elective total, the
  165.82 h whole-course total, the two-bases note and the 1.1 R block (`core <- 115.82`,
  endorsement outputs 134.05 / 137.82 / 165.82) were **not** changed — they are the
  course-register figures and they feed the verified R outputs (re-run below, still
  reproducing exactly). Changing them would be a re-basing of the course totals, which
  the audit flagged as needing a Kan/Michael decision. The lesson note now states the
  mixed basis explicitly so a student adding the five block figures is not misled.
  Full re-basing remains a decision for Kan (see OPEN list).

### M4 (Major, 2.3) — study time understated by more than 2×

**Source:** `topics/2.3/revision.md:7` (header line only; no per-subtopic labels exist
elsewhere in the topic).

- Before: "Study time: about **44 minutes (2.3.1 18 · 2.3.2 26)**."
- After: "Study time: about **100 minutes (2.3.1 65 · 2.3.2 35)**."
- Recomputation (true core-path words, 25 wpm, per-subtopic rounding to nearest 5):
  2.3.1: 1,602 words → 64.08 min → **65**; 2.3.2: 854 words → 34.16 min → **35**;
  header = sum = **100**. Topic total 2,585 words → 103.4 min → 105 by the
  total-words basis, so the header (100) is within the ±5 min tolerance of that basis.
  No Extension boxes in 2.3. No R block involved; arithmetic re-verified from the
  rebuilt file (subtopic counts 1,602 / 854, allocations 65 / 35, header 100).
- Note: the first pass used the audit's undercounted words (1,546 / 822 → 60 / 35 → 95);
  the m8 counting correction (below) showed the true counts are 1,602 / 854, so the
  header was corrected to 100 before the final rebuild. The auditor's own range for
  this topic was "~95–100 min"; 100 sits at its top end.

### m2 (Minor, W5) — per-subtopic allocations do not track subtopic length

**Sources:** `topics/5.2/revision.md:7`, `5.3:7`, `5.4:7`, `5.5:7`, `5.6:7`, `5.7:7`,
`5.8:7`, `5.9:7`, `5.10:16` (header lines only — no other occurrence of the allocations
exists in these topics).

Allocations recomputed from core word counts at 25 wpm, rounded to nearest 5
(round-half-up); each header set to the sum of its new allocations, preserving the
file's convention that allocations sum exactly to the header. 5.3's ", plus about 15
minutes of reading" clause is unchanged.

| Topic | Subtopic words (true) | Old allocations → header | New allocations → header |
|---|---|---|---|
| 5.2 | 1,051 / 494 / 270 / 332 | 30 · 19 · 25 · 16 → 90 | **40 · 20 · 10 · 15 → 85** |
| 5.3 | 990 / 326 / 433 | 23 · 16 · 26 → 65 | **40 · 15 · 15 → 70** |
| 5.4 | 499 / 463 / 419 | 17 · 24 · 25 → 66 | **20 · 20 · 15 → 55** |
| 5.5 | 691 / 336 / 390 | 18 · 15 · 16 → 49 | **30 · 15 · 15 → 60** |
| 5.6 | 512 / 406 / 301 / 542 | 19 · 27 · 17 · 26 → 89 | **20 · 15 · 10 · 20 → 65** |
| 5.7 | 830 / 487 / 354 | 21 · 26 · 17 → 64 | **35 · 20 · 15 → 70** |
| 5.8 | 340 / 616 / 453 / 530 | 17 · 28 · 17 · 26 → 88 | **15 · 25 · 20 · 20 → 80** |
| 5.9 | 642 / 850 | 18 · 25 → 43 | **25 · 35 → 60** |
| 5.10 | 453 / 492 | 11 · 12 → 23 | **20 · 20 → 40** |

- W5 total (excl. 5.1's 13-min task-basis pre-check): 590 → **588 min** (still within
  5% of the 25-wpm week estimate, as before).
- Worked examples of the old skew, now fixed: 5.2.3 was 25 min for 270 words
  (≈ 11 min) → now 10; 5.3.1 was 23 min for 990 words (≈ 40 min) → now 40;
  5.6.2 was 27 min for 406 words (≈ 16 min) → now 15.
- Noted consequence: 5.6's new header (65) sits 10 min below its total-words value
  (1,842 words → 75), because per-subtopic rounding rounds four subtopics down. All
  other new headers are within ±5 of their total-words values. No W5 topic has
  Extension boxes, so core-path words = all words in the subtopic (including figure
  captions, per the file's convention).
- Arithmetic re-verified from the rebuilt file for all nine topics (allocations sum
  to headers; see verification section).

### m5 (Minor, footer) — R-execution status stale

**Source:** `compiled/build_v12x_46topics.py` (footer bullet, "R code was executed in R").

- Before: "Six blocks could not run because their data files are missing (2.2 #2,
  4.3 #0, 4.6 #10, 4.8 #0/#2/#4) — listed in `rewrite/AUDIT_MANUAL.md`; their claimed
  values were verified by Python recomputation where possible."
- After: "Four blocks that were blocked on missing data files (2.2 #2, 4.6 #10,
  4.8 #0/#2) now run against the CSVs recovered from the frozen standalone; 4.3 #0
  errors standalone by design (its data is created by the student in the workbench
  first) and its code pattern was verified by test vector; only 4.8 #4 still cannot
  run, because README.txt is unrecoverable from every source searched."
- Evidence: `fixpass/r-execution-log.md` lines 1555–1564 (CSV-recovery re-run: 4 now
  pass, 1 verified by test vector, 1 still BLOCKED) and `compiled/COMPILE_NOTE.md`,
  "CSV-recovery rebuild" section. Verified in rebuilt HTML: old sentence 0 hits, new
  sentence present.

### m6 (Minor, banner) — banner omits Topic 6.1

**Source:** `compiled/build_v12x_46topics.py` (banner paragraph).

- Before: "…plus W6 topics 6.2, 6.3 and 6.4…"
- After: "…plus W6 topics **6.1,** 6.2, 6.3 and 6.4…"
- Evidence: coverage table in the same file lists W6 as "6.1, 6.2, 6.3, 6.4" and 6.1
  is in the build (46 sections). Verified in rebuilt HTML.

### m8 (Minor) — raw `<-` in R code blocks (595 occurrences)

**Source:** `compiled/build_v12x_46topics.py`, `extract_body()` — a new escaping step
after the MathJax guard, before `return body`:

```python
body = re.sub(r'(<pre class="r-code">)(.*?)(</pre>)',
              lambda m: m.group(1) + m.group(2).replace('<', '&lt;') + m.group(3),
              body, flags=re.S)
```

- Effect: every literal `<` inside `<pre class="r-code">` blocks is emitted as `&lt;`
  (635 `&lt;-` occurrences in the rebuilt file; 0 raw `<` left in any r-code block).
  Already-escaped arrows are untouched (`&lt;` contains no literal `<`), and a scan
  confirmed r-code blocks contain no HTML tags, so nothing else is affected.
  Browsers render `&lt;-` identically to the old raw `<-`; the change is display-only.
- R execution is unaffected: the R log extracts code from the source `.md` files,
  which are unchanged. Spot-checked by extracting the 1.1 block from the rebuilt HTML,
  unescaping, and running it (see verification section).
- Not changed (out of the audit's scope, same harmless class): 15 raw `<` inside
  `<pre class="r-output">` blocks — all `<=` inside quoted strings such as
  "P(X <= 2)", where `<` followed by `=` cannot start a tag and browsers render
  correctly. Noted here for a future pass, not treated as a defect.

## Word-count basis — why the banner count changed (126,251 → 131,321)

The m8 fix exposed a counting error in the old build. The builder counts words with
`re.sub(r'<[^>]+>', ' ', body)`: on the OLD file, a raw `<-` inside an r-code block
opened a fake "tag" that the regex swallowed up to the next `>` in the code, deleting
real words from the count (52 such `<- … >` spans in the old file; 39 topics affected).
The old banner figure 126,251 was therefore an undercount. With `<` escaped, the same
method counts correctly: **131,321 words** (+5,006 from the counting correction, +64
from the M3 note paragraph added to 1.1). Lesson text did not grow by 5,006 words —
the words were always there; they are now counted. The audit's per-topic word counts
were measured the old way and are undercounted by the same mechanism; M4/m2 allocations
above were computed from the corrected counts. (The 6.3 footer note's hardcoded
"8,549 words" was not changed — it is a separate hardcoded figure, out of scope.)

## Post-rebuild verification (official file, 2026-12-17)

- **46/46 sections present, in order** 1.1–6.4; **46 Study time headers**; 27 Extension
  boxes; 165 `<pre class="r-code">` blocks.
- **All fixes present; all old wordings absent** (checked in the rebuilt HTML):
  M1 new / old gone; m9 new / old gone; all seven M2 pointers gone from lesson text
  ("Topic 1.4", "Topic 2.7", bare "2.7" topic references all 0 in lesson text);
  M4 header "about 100 minutes (2.3.1 65 · 2.3.2 35)"; m6 banner; m5 new footer
  sentence; m8 0 raw `<` in r-code blocks.
- **M3 re-verified from the rebuilt file:** W1–W4 headers sum 3,503 min = 58.38 h
  (stated 58.38); W5–W6 headers sum 1,413 min = 23.55 h (stated 23.55).
- **M4/m2 arithmetic re-verified from the rebuilt file:** all ten recomputed topics
  have allocations = round(subtopic words / 25, nearest 5) and allocations summing
  exactly to their headers (see tables above).
- **Markers in student text (tag-stripped lesson text):** jamovi 0, `DRAFT` 0, `TODO` 0,
  `FIXME` 0, `XXX` 0, `TBD` 0, `F-###` 0, `[S]` 0. (The footer still mentions
  `rewrite/AUDIT_MANUAL.md` once, in the 6.3 split-vs-accept note — review chrome, not
  student text, unchanged.)
- **R re-run:** the 1.1 endorsement block was extracted from the rebuilt HTML,
  unescaped, and run with `/usr/bin/Rscript` (R 4.3.3). Output reproduces the claimed
  `<pre class="r-output">` exactly: `[1] 50`, `[1] 134.05`, `[1] 137.82`,
  `[1] 165.82`. No R code was changed by this fix (M1 has no R; M3/M4/m2 are header
  figures; m8 is display-only escaping in the builder), so no wider R re-run was
  required. The 6.3 / 3.6 corrected values the audit confirmed were not touched.
- **Playwright render check** (playwright-cli, Chromium, file served over localhost
  on 127.0.0.1:8931; server stopped afterwards): page `readyState complete`;
  46 sections, **53/53 Plotly charts rendered** (SVG present in every `.plotly-host`),
  **704 `mjx-container`, 0 `mjx-merror`**, 27 Extension boxes, 46 Study time headers.
  Console: 1 error, which is only the localhost favicon 404 (`/favicon.ico` — the
  page has no favicon and the test server serves none); no page errors from the file
  itself. (The `open` call itself timed out at 30 s on first load — MathJax typeset +
  53 charts are slow to settle — but the browser session stayed open and the page was
  verified complete afterwards; this is a test-harness timing artefact, not a file
  defect.)

## OPEN — known items NOT decided (left exactly as they are)

Verified still present and untouched in the rebuilt file:

| Item | Location | State |
|---|---|---|
| m1 — 5.1 "Pre-check" vs "Pre-Check" | 5.1 title: "Block B Pre-check: Readiness from Block A (Formative)" | Unchanged. Standing rule gives "Pre-Check"; Kan's decision pending. |
| m3 — W3 study-time pace | W3 headers (e.g. 3.4: 139 min for 1,895 words, 13.6 wpm; 3.8: 29 min for 1,572 words, 54.2 wpm) | Unchanged. Coordinator recommends keeping the labels; Kan's decision pending. |
| m4 — 2.8 study time 210 vs ~225 | 2.8 header: "Study time: about 210 minutes" (5,611 words by the old count; ~5,978 by the corrected count → ~240 min) | Unchanged. COMPILE_NOTE lists it as held/open; Kan's decision pending. Note: the corrected word count makes the gap larger than the audit stated. |
| m7 — 4.8 #4 BLOCKED | 4.8.3: "Searches for '25' and 'standard' in the file and README return nothing" — README.txt unrecoverable, block cannot run, no student-facing note in the lesson | Unchanged. Kan's call whether to add a student-facing note. (The m5 footer update now states this accurately in the review chrome.) |
| 6.3 split-vs-accept | Footer note: "split-vs-accept is flagged for Kan in `rewrite/AUDIT_MANUAL.md` (coordinator recommends accept)" | Unchanged. Kan's decision pending. |
| Full re-basing of course totals (M3 follow-on) | 1.1: 115.82 h core / 165.82 h whole-course totals and the endorsement range remain register figures; the block list is now mixed-basis (A/B rewritten-lesson totals, C–E register) with the basis stated in the lesson note | Kan/Michael decision pending (the audit flagged this as needing their decision). |

## Files changed

Lesson sources (W1–W6 only):

- `topics/1.1/revision.md` — M3 block figures + basis note (1.1.2).
- `topics/1.5/revision.md` — M2a.
- `topics/2.3/revision.md` — M4 header.
- `topics/2.4/assembled-draft.md` — M1/m9 sentence; M2b (Extension box).
- `topics/2.6/assembled-draft.md` — M2g (intro), M2c (close).
- `topics/2.8/assembled-draft.md` — M2d (intro), M2e, M2f (Ex. 6 answer).
- `topics/5.2/revision.md`, `topics/5.3/revision.md`, `topics/5.4/revision.md`,
  `topics/5.5/revision.md`, `topics/5.6/revision.md`, `topics/5.7/revision.md`,
  `topics/5.8/revision.md`, `topics/5.9/revision.md`, `topics/5.10/revision.md` —
  m2 headers.

Builder:

- `compiled/build_v12x_46topics.py` — m6 banner, m5 footer bullet, m8 r-code escaping
  in `extract_body()`.

Output (rebuilt, not hand-edited):

- `compiled/FlippedStat_v12x_review_2026-12-15_46topics.html` — 8,438,370 bytes,
  SHA-256 `b909b70a7680a89eab411aca0e424a1cd30394f33e53b7b93da83f68a8db96aa`.

Not changed: `compiled/COMPILE_NOTE.md` (it describes the pre-fix build; a fix-pass
entry there is left for the parent to decide), the frozen standalone, the live site,
any W7+/E1–E5/C2–C4 file. Test builds were written only to `/tmp`
(`FlippedStat_v12x_test_fix.html`, `FlippedStat_v12x_test_fix2.html`) and the localhost
test server on 127.0.0.1:8931 was stopped after the Playwright check.
