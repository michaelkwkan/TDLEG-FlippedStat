# Build record — FlippedStat v12.x full standalone (Phase 5, 2026-12-17)

Muse-only consistency job (Kan, 2026-12-17 ~15:05 HKT). No Copilot
contact, no publishing, no deploys, no spending. Local file only, for
Kan's review.

## Output

- `FlippedStat_v12x_standalone.html` (this directory)
  - **10,497,678 bytes**
  - **SHA-256 `5f5e6c8969750479cd93587ac6f599e43d220d6289c1e1019c3f537143309657`**
  - 171 topics, 415,274 words (builder method: strip tags, whitespace
    split, over the 171 lesson sections only — banner and footer chrome
    excluded)

## Build route (decided after studying the frozen site)

- The frozen v11.33 standalone
  (`website_rebuild/build/FlippedStat_v11.33_standalone.html`,
  23,802,466 bytes) is a JS-driven SPA: lesson text lives in JS data
  layers (`fs13js` … `fs132js`), rendered by the site app. It was
  studied and deliberately NOT reused — adapting it would mean
  rewriting its data layers.
- The v12.x route is the static-section review build established by
  `rewrite/compiled/build_v12x_46topics.py`: one
  `<div class="review-topic" id="t-N">` per topic wrapping
  `<section class="lesson" data-topic="N">`, banner + coverage table +
  contents index + footer, frozen v11.32.3 CSS (28 style blocks),
  MathJax and Plotly v3.3.0 bundles extracted from the frozen
  standalone, FS_CHARTS script from `compiled/charts.json`. Section /
  topic structure and anchor navigation are preserved so Kan's review
  can compare directly with the frozen site.
- **W1–W6 (46 topics):** reused `build_v12x_46topics.py` as a module
  (`extract_body`, `inject_charts`, `load_charts`, `ORDER`, frozen-asset
  extraction). The 46 rebuilt sections were verified byte-identical to
  the verified compiled review file before assembly; the W1–W6 word
  total reproduces its banner figure exactly (132,384).
- **W7–W14 / E1–E4 (125 topics):** no existing route (no `markdown`
  module, no pandoc on the VM; the files' `:::` fences, `<details>`
  blocks and `$` maths need the frozen site's classes and MathJax
  delimiters anyway), so a focused converter was written:
  `build-v12x/md_to_html.py`. Only Part A lesson text is built in.
  Chapter front matter, Part 0, Part B (word counts), Part C/D/E
  (verification / execution / open items) and the W7/W8 change-notes
  appendices stay in the workspace files, exactly as the 46-topic
  builder strips change notes.
- Assembler: `build-v12x/build_v12x_full.py`. Verifier:
  `build-v12x/verify_playwright.py` (Playwright 1.66.0 in
  `build-v12x/.venv`, cached Chromium 1255 via explicit
  `executable_path`, `--no-sandbox`).

## Sources (hashes re-verified 2026-12-17 at build time)

Base: `~/workspace/flippedstat/website_rebuild/rewrite/`. All 13
hashes and sizes matched the task's expected prefixes, except W13
(see correction below).

| Unit | Canonical file | Bytes | SHA-256 |
|---|---|---|---|
| W1–W6 | `compiled/FlippedStat_v12x_review_2026-12-15_46topics.html` | 8,455,035 | `ae992ddc8399f5f5796c950faa36f3d4d06e67a5bab783dc074fe0ca98764d08` |
| W7 | `w7-browser/draft/W7_CORRECTED_v3.md` | 302,502 | `b06d8c16c84e3a69eab38ae53b5257bb0f30f4946314e565ae035a10d52ad0bf` |
| W8 | `w8-browser/draft/W8_v3.md` | 249,891 | `31d97e4acc1d07c3bde01c083e9c219b8ca2b65686aba6040f2044effbc67f6c` |
| W9 | `w9-browser/draft/W9_FINALISED_v4.md` | 142,049 | `5df196e94ce962eab1320a341c4faa831ce4d5f2feab42358ac648cf83a31cd5` |
| W10 | `w10-browser/draft/W10_FINALISED_v2.md` | 162,212 | `2280289b6b64fdc12b1cc61b2a0f8e0751654a49ab84d66764f9a8337574648a` |
| W11 | `w11-browser/draft/W11_FINALISED_v2.md` | 141,561 | `5cc35258e41e50fda47cc392fe298488559dc3e459417cac33273e4ac9b02794` |
| W12 | `w12-browser/draft/W12_FINALISED_v2.md` | 136,194 | `e5fedbedd7b37d96df726f5deb5bc40aabf8f210e601cdc06620336a282f66c1` |
| W13 | `w13-browser/draft/W13_FINALISED_v2.md` | 107,639 | `38dfa95a5b3cf9e62a7d2f73841e75f9a9219680d0baa0f2647c70ca04d8172a` |
| W14 | `w14-browser/draft/W14_FINALISED_v2.md` | 90,969 | `cd76e12db8b499c393f3accb19448d030300f377845a4336c434ac0286ea893e` |
| E1 | `e1-browser/draft/E1_FINALISED_v2.md` | 201,190 | `72e54aacf9628babc12f27e34d72f260af24e021a5fa90aa0bde6b37a77a49be` |
| E2 | `e2-browser/draft/E2_FINALISED_v2.md` | 174,711 | `a65d9d9190ff2a95bc356b946958ba9d48ff68baf456b01b85118fa886def8fd` |
| E3 | `e3-browser/draft/E3_FINALISED_v2.md` | 203,197 | `88b94e599275ca169fd3b06786153d91f4aad69c676f06827230f112a1d38c08` |
| E4 | `e4-browser/draft/E4_FINALISED_v2.md` | 196,888 | `a994e03bb406a353b644985736fca1c37c8b35d49bb0ab522a5be550164e585d` |

W13 hash differs from the task's input hash (`051d69ed…`) because the
task authorised the Part B correction below; bytes are unchanged.

## Housekeeping fix (b) — W13 Part B correction (done)

D5 insertion (FIX_LOG_W13-W14.md) added exactly 6 whitespace-delimited
tokens to 13.5.1 check 5 (`(W050 10.015, W098 10.975, W195 10.500)`).
The exact counting method for the recorded 13,601 is NOT recoverable
to the token from any on-record method — best reconstruction (plain
whitespace split of each TOPIC-marker span, Study-time lines excluded,
EXT content excluded, `*Answer:*` lines included) gives 13,604 on
`draft_W13_v1.md` (+3, per-topic within ±1); the +6 delta itself is
exact and undisputed, and the base 13,601 was audit-accepted. Edit
applied to `W13_FINALISED_v2.md`: 13.5 row 1,698 → 1,704 (core and
total) and Week 13 row 13,601 → 13,607, 13,953 → 13,959. Column sums
verified. Link bars are site chrome, not lesson text, and were excluded
from the count (the linking pass updated no Part B record in any file).

## Housekeeping fix (a) — COMPILE_NOTE.md fix-pass entry (done)

Appended to `rewrite/compiled/COMPILE_NOTE.md` (a build record, not a
canonical lesson file): post-2026-12-16 fix passes (W1–W6 M1–M4/m2/m5/
m6/m8/m9, banner 126,251 → 131,321; W7–W9 M1/M2/M3/m1–m8; W10–W12
D1–D7; W13–W14 D1–D5; E1–E2 M1–M6, M7 OPEN; E3–E4 D-1–D-8), the
linking pass (banner 132,384), and this full build.

## Topic counts (verified from the files, not taken on trust)

W1–W6: 46. W7: 10, W8: 9, W9: 7, W10: 8, W11: 8, W12: 8, W13: 7,
**W14: 6 (not 7 as the task's expected list said — only 14.1–14.6
exist)**, E1: 16, E2: 15, E3: 17, E4: 14. Total new topics 125.
**Total in the build: 171.** Excluded: HOLD 1.4 and 2.7 (never
rewritten), W6 6.5–6.8 (not yet rewritten). No E5/C2/C3/C4 content
(asserted: no `t-E5`, `t-C` sections).

## Converter notes (build-v12x/md_to_html.py)

- `:::` fences (W7/W8 only): callout, ai → `<div class="callout
  note">`; extension → `<div class="callout extension">`;
  workbench → `<div class="workbench">`; equation → transparent
  wrapper → `<div class="fsaeq">\[…\]</div>`.
- Blockquotes (W9–W14/E1–E4): 292 runs; Extension-headed runs (42:
  `**Extension — …**`, `### … *(Extension)*`, `**Extension block ·
  …**`) → `<div class="callout extension">`; all others →
  `<blockquote>`. (A first build shipped blockquotes as paragraphs
  with literal `>` — the branch was missing; fixed before delivery.
  Totals now: 115 extension boxes = 27 W1–W6 + 46 W7/W8 `:::` + 42
  blockquote; 259 blockquotes = 250 MD + 9 W1–W6.)
- Fences: ```r → `r-code`, ```text and bare ``` → `r-output`,
  ```python → `python-code` (471 fences: 285 r-code, 174 r-output,
  12 python-code). Fences inside blockquotes (`> ```) handled by
  recursion. E3.10's inline table headers (`1. Logistic decile
  table: | … |` followed by the separator row, and trailing prose
  after the last row's final `|`) are split by a preprocessor into
  list item + standalone table and row + paragraph.
- Tables: 119 GFM tables with alignment. Lists: 833 lists, 2,863 items
  (nested by indentation). `<details>`: 246 blocks.
- Math: frozen MathJax config uses `\(…\)` / `\[…\]` only, no `$`
  delimiters. `$…$` → `\(…\)`, `$$…$$` → `\[…\]` at build time
  (119 display blocks + 63 inline display + 4 inline `$…$`
  conversions). Literal `<` in maths → `\lt`, `&` → `&amp;`. HK$ /
  US$ / `$42.87` currency (99 `$` outside code/math in MD sections)
  left literal — verified: 0 non-currency `$` leftovers. `⟦R…⟧`
  placeholders: 0 in topic text (converter fails loudly on them).
- HTML comments in Part A are only `<!-- TOPIC … -->` / `<!-- EXT
  -->` markers — dropped (171 dropped in conversion; none leak into
  the output — the single `<!--` in the file is inside the bundled
  MathJax library's own source).
- `jamovi`: 0 in lesson text. No `<script>`, no TODO/FIXME/XXX, no
  unclosed fences/details, no `$$` left in output.

## Build-time rendering fix — MathJax `\boldsymbol`

E3 (ridge/lasso formulas, E3.5/E3.6) uses `\boldsymbol` — 6 uses, the
only extension-dependent macro in the build (survey of all 79 distinct
TeX commands in MD maths: everything else is base/ams). The frozen
bundle carries no boldsymbol extension file, so the lazy load of
`/input/tex/extensions/boldsymbol.js` fails under `file://` and
aborts the whole typeset. Fix at the config layer, source files
untouched: a `boldsymbol:['\\mathbf{#1}',1]` fallback macro was added
to the frozen MathJax config's own macro table (the same mechanism as
the site's `resp`/`var`/`pounds` macros) by the assembler — bold,
same meaning; bold-italic vs bold-upright is the only change.
Verified by a minimal test page (same config + library + the E3
formulas, same load trigger): unpatched control reproduces the failure
exactly (0 containers, page error `Can't load
"/input/tex/extensions/boldsymbol.js"`); patched page typesets 2/2
containers with 0 errors and 0 page errors.

## Verification

### Builder assertions (run at every build, all passed)

- 171 topics; per-topic exactly 1 "Companion slides" bar and 1
  "Lesson video" line; ≥1 "Study time" per topic; 171 slides bars,
  171 video lines, 93 YouTube links (`youtu.be/[11 chars]`), 342
  slide PDF links (171 × 2); no out-of-scope topics; no `⟦`, no
  `<script>`, no TODO/FIXME/XXX; `jamovi` 0; W1–W6 word total
  reproduces 132,384; all 46 W1–W6 sections byte-identical to the
  verified compiled file.

### Playwright (Chromium 1255, headless, file URL)

- **Run 1 (pre-patch build; sections, charts and links byte-identical
  to the final build):** readyState complete; **171/171 sections**;
  **53/53 chart hosts rendered** (159 SVGs); **115 Extension boxes**;
  **259 blockquotes**; **183 Study time headers**; 171 video lines;
  93 YouTube links; 342 slide PDF links; 24 topics with a "No video
  for this topic" note, 26 with an "awaiting upload approval" note
  (78 topics have no YouTube link; the rest carry other honest-note
  wordings); no `⟦` in text. Exactly **1 page error and 1 failed
  request, both the MathJax boldsymbol extension load** — which also
  meant 0 `mjx-container` in that run (typeset aborted).
- **Minimal MathJax test (see above):** control 0 containers + the
  boldsymbol page error; patched 2/2 containers, 0 `mjx-merror`,
  0 page errors. The fix is proven at the config layer.
- **Full-page re-runs on the patched build did not finish:** the VM
  was saturated by video-render work (load average 25–74, nine ffmpeg
  processes) and the 10.5 MB page never reached `load` within the
  10-minute poll window; the runs were stopped, not failed on content.
  **A full-page MathJax container count on the patched build is still
  to be confirmed on a quiet VM.** The footer of the delivered file
  states this plainly instead of claiming an unmeasured count.
- `verify_results.json` (run 1) and `verify_final.json` (footer
  numbers + note) are in this directory. Note: run 1's `slidesBars`
  check counted anchor text and reported 0 — a checker bug (the bar
  text sits in the `<p>`, not the `<a>`); the build-time assertion
  (171 "Companion slides for Topic" strings) and the 342 PDF links
  are the correct evidence; the checker was fixed afterwards.

### Playwright run 5 (patched build, 2026-12-17 ~11:36 HKT) — DONE, MathJax count confirmed

- VM load at start: 1-min 3.55, 5-min 0.85, 15-min 0.29 (VM had just
  rebooted; no ffmpeg/video-render processes running). The run
  completed on the first poll cycle — no 10-minute wait.
- **890 `mjx-container`, 0 `mjx-merror`, 0 page errors, 0 console
  errors, 0 failed requests.** The boldsymbol fallback fix is now
  confirmed on the full page, not only on the minimal test page.
- Full counts (run 5, `verify_results.json` overwritten by this run;
  run 1's file is preserved at `/tmp/verify_results_run1.json` on the
  VM only): readyState complete; **171/171 sections**; **53/53 chart
  hosts, 159 SVGs**; **115 Extension boxes**; **259 blockquotes**;
  **183 Study time headers** (strong-element count); 171 slides bars;
  171 video lines; 93 YouTube links; 342 slide PDF links; 24 topics
  with a "No video for this topic" note, 26 with an "awaiting upload
  approval" note (78 topics with no YouTube link); no `⟦` in text.
- Checker note (same class as the run-1 slidesBars bug, not a content
  defect): run 5 lists 46 `badTopics` — all of E2/E3/E4. The checker
  counts Study time only in `<strong>` elements, but E2/E3/E4 topics
  render it as a plain paragraph (`<p>Study time: 60 min</p>`), while
  W7–W14/E1 render it bold. Verified directly in the file: all 171
  topics contain the literal text "Study time" (230 occurrences
  total), and all 46 E2/E3/E4 topics have one. Slides bars and video
  lines are 171/171 by the same run, so no topic is actually missing
  any of the three elements. No rebuild was triggered by this finding.

## Known limitations / open items

1. Full-page MathJax container count on the patched build unmeasured
   (see above) — re-run `verify_playwright.py` on a quiet VM.
2. Per-ID live-browser YouTube check still open (LINKING_LOG §7
   item 1): video IDs are well-formed `youtu.be` links, but no live
   per-video check was run in this job.
3. Remote slide-PDF live status rests on the 2026-12-14 HEAD sweep;
   no live-browser check of slide PDF URLs in this job.
4. 6 unlinked topics (1.4, 2.7, 6.5–6.8) have no rewritten page and
   so no video/slide links in this build.
5. W13 Part B base-count reconstruction caveat (±3, see above); the
   +6 correction itself is exact.
6. W7–W14 / E1–E4 topics have no Plotly charts in this build (all 53
   charts are W1–W6); their `[WIDGET: …]` lines describe the intended
   widget, and the WebR workbench console is text/code listings only,
   as in the 46-topic review build.
7. The `.venv` (Playwright) lives inside `build-v12x/`; it is tooling,
   not part of the deliverable.
8. Nothing was deployed or uploaded. The file stays on disk for Kan's
   review; the GitHub backup step belongs to the parent coordinator,
   not this build job.
