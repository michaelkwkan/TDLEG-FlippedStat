# Build record — FlippedStat v12.x FULL standalone (213 topics, 2026-12-17)

Muse-only consistency job (Worker B, 2026-12-17 HKT). No Copilot contact,
no E5/C2/C3/C4 sends, no deploys, no GitHub Pages. Local file only, for
Kan's review. The 171-topic standalone
(`FlippedStat_v12x_standalone.html`) and the frozen v11.33 standalone
were NOT modified.

## Output

- `FlippedStat_v12x_FULL_standalone.html` (this directory)
  - **12,415,026 bytes**
  - **SHA-256 `600d2b511e3e79764c9b195f29db1aecf457232f32c12fc1a071d042696d403d`**
  - **213 topics, 490,259 words** (builder method: strip tags, whitespace
    split, over the 213 lesson sections only — banner and footer chrome
    excluded; same method as the 171-topic build's 415,274)

## Build route

Builder: `build-v12x/build_v12x_FULL.py` (adapted from
`build_v12x_full.py`). Verifier: `build-v12x/verify_full_playwright.py`
(adapted from `verify_playwright.py`). Machine-readable stats:
`build-v12x/build_full_stats.json` (source hashes, per-topic words,
fragment hashes, final order).

1. **The 171 rewritten topics — reused verbatim from the current
   build.** Each `<div class="review-topic" id="t-…">` block was
   extracted verbatim from `FlippedStat_v12x_standalone.html`
   (10,497,678 bytes, SHA-256
   `5f5e6c8969750479cd93587ac6f599e43d220d6289c1e1019c3f537143309657`)
   and re-emitted in frozen `FS.units` order. No lesson text was
   re-converted and nothing was re-typed. The only sequence change
   vs the 171 file: W9 9.5/9.6/9.7 move to frozen order (the 171 file
   has 9.4, 9.7, 9.5, 9.6). Sections are verified byte-identical at
   build time (extraction + exact reconstruction of the original
   span) and again by an independent post-build comparison (see
   Verification).
2. **E5 (13) + C2 (4) — converted from the finalised v2 Markdown** by
   `build-v12x/md_to_html.py`, the same converter as W7–E4. The two
   files' topic-heading patterns are not in the converter's
   `TOPIC_PATTERNS`, so the split is done in the builder with the
   same fence-aware logic: E5 topics `## E5.n`, stop at `# Part E`;
   C2 topics `### C2.n`, stop at `## Part C` (R workbench). Only
   Part A lesson text is built in; Part 0/B/C/D/E stay in the
   workspace files. Two build-time normalisations, both recorded
   here: (a) E5's in-lesson `# Part B/C/D — …` divider headings are
   dropped (structural dividers, not lesson text — they fall at the
   end of the preceding topic's body); (b) C2's 10 ```` ```output ````
   fence openers are normalised to ```` ```text ```` (the converter's
   `r-output` class) — fence label only, content unchanged. The
   drafts carry no slides bar or video line, so those are added at
   build time in the current build's exact format (see Media).
3. **The 25 frozen topics — wrapped verbatim.** Fragments from
   `work/full_gap/frozen_topics/` (rendered from the frozen
   standalone; 1,752,010 bytes, sidecar lesson-body words 39,746)
   are placed inside the same review-topic section shell
   (`<section class="lesson frozen-topic" data-topic="…">` with an
   `<h2>` from the `FS.units` title). No frozen wording was edited:
   only the marking banner, the static-content note, the breadcrumb
   line (verbatim from the sidecar), the slides bar and the video
   line wrap the fragment, which keeps its own `<!-- FROZEN TOPIC
   … -->` header comment.
4. **Shell.** The 171-topic build's `<head>` (frozen v11.32.3 CSS,
   28 style blocks; MathJax config + the `boldsymbol` fallback
   macro; Plotly v3.3.0; typeset trigger) and its `FS_CHARTS` tail
   script are reused verbatim; only the `<title>` is updated and one
   small `<style>` block is added for the status banners
   (`.review-status`, `.frozen-static-note`, `.frozen-crumb`,
   `.idx-status`). Banner, coverage table, contents index and footer
   are rebuilt for the full 213-topic scope.

## Sources (hashes verified at build time)

Base: `~/workspace/flippedstat/website_rebuild/rewrite/`.

| Source | Bytes | SHA-256 |
|---|---|---|
| `consistency-2026-12-17/build-v12x/FlippedStat_v12x_standalone.html` (171 topics) | 10,497,678 | `5f5e6c8969750479cd93587ac6f599e43d220d6289c1e1019c3f537143309657` |
| `e5-browser/draft/E5_FINALISED_v2.md` | 75,046 | `f1336430e540efa815f984ccdfedf12a598385bd2c0fc62ee78a5e747ab53b9a` |
| `c2-browser/draft/C2_FINALISED_v2.md` | 59,544 | `2d16f9fe680a4afcdfc49689803b7f3d048c8df4508f0a352c9880bf1dda3ebc` |
| Frozen standalone `website_rebuild/build/FlippedStat_v11.33_standalone.html` (via `work/full_gap/frozen_topic_list.json`) | 23,883,588 | `cc9072a1ffba27abf07d6f320cda6e47e8d4ccc638337dc61f6bf5540a6c0e18` |

Fragment SHA-256s (25) are in `build_full_stats.json`
(`frag_hashes`); fragment bytes 1,752,010 total. All 25 fragments
were re-validated at build time: well-formed HTML (balanced tags,
HTMLParser), no `<script>`, no `id="t-…"`, no `<html>`/`<body>`.

## Topic order (verified against `frozen_topic_list.json`)

Final order is exactly the `FS.units` order in
`work/full_gap/frozen_topic_list.json` (213 ids, no duplicates):
W1 (1.1–1.9 incl. 1.4), W2 (2.1–2.8 incl. 2.7), W3–W5, W6 (6.1–6.8),
W7–W14, E1–E4, **E5 (E5.1–E5.13)**, **C1 (C1.1–C1.4), C2 (C2.1–C2.4),
C3 (C3.1–C3.6), C4 (C4.1–C4.9)**. The 171 reused sections appear in
their current sequence except W9, which is reordered to frozen order
(9.4, 9.5, 9.6, 9.7). The full 213-id order is stored in
`build_full_stats.json` (`final_order`).

## Marking (visible in the page, per topic, in the section header area)

| Group | Banner text | Count |
|---|---|---|
| E5 | Finalised v2 — audit record; coverage expansion pending; NOT for student release | 13 |
| C2 | Finalised v2 — acceptance held | 4 |
| Frozen (C3/C4/C1/1.4/2.7/6.5–6.8) | Not rewritten — frozen v11.33 source, as-is | 25 |
| Rewritten 171 | (no banner) | 171 |

Frozen topics additionally carry: *"Static rendering of the frozen
v11.33 lesson: buttons, inputs, Plotly/WebR widgets and other
interactive elements are shown as rendered/static content in this
review build and are not live."* Interactive elements were NOT
re-activated (483 buttons, 90 inputs, 86 textareas, 61 widget mounts
across the 43 extracted fragments, per GAP_ENUMERATION §6 — the 25
built here are a subset). The coverage table lists every unit with
its topics under Rewritten / Finalised v2 / Not rewritten, and the
contents index lists all 213 topics with a status tag per item.

## Media (slides + video, per topic)

Format is the current build's exact format: slides bar
`<p><strong>Companion slides for Topic N (title):</strong>
<a href="slides/topics/…/main.pdf">slides (PDF)</a> ·
<a href="slides/topics/…/main-selfstudy.pdf">self-study version with
answers (PDF)</a></p>` and video line
`<p><strong>Lesson video:</strong> <a
href="https://youtu.be/…">Watch on YouTube</a></p>` (or an honest
note). W1–W6 sections keep their own `<div class="fs15-deck">`
slides-bar format from the 171 build.

- **YouTube links: 97** — 93 carried over from the 171 build plus
  2.7 `KQY_Utb0n2E`, 6.5 `1Fqt35E_eC8`, 6.6 `o3QZyloMgh0`,
  6.7 `SzkR5L6vR7Q` (IDs from VIDEO_SLIDE_MAPPING.md, verified
  there).
- **Slides bars with links: 209** (171 + 13 E5 + 4 C2 + 15 C3/C4 +
  6 W-frozen). All 84 remainder deck PDFs (E5/C2/C3/C4/W 1.4/2.7/6.5–6.8
  × main + main-selfstudy) were verified to exist on local disk
  before linking. Remote live status rests on the 2026-12-14 HEAD
  sweep (SLIDES_INDEX.md); **1.4 is the exception — its remote PDFs
  are absent by design (HOLD, deliberately never uploaded)** and
  this is stated in the page.
- **C1: no media.** No `fs_slides/topics/C1` directory exists; the
  four C1 topics carry the honest note *"No companion slide deck
  for this topic yet."* and *"No video for this topic."* — no links
  invented.
- **Video notes for the remainder:** 1.4 and 6.8 — "No video for this
  topic by design." (HOLD / EXEMPT); E5.1 and E5.13 — "No video for
  this topic by design." (assessment/admin, EXEMPT); E5.2–E5.12, C2.1–C2.4,
  C3.1–C3.6, C4.1–C4.9 — "Video planned; not yet produced."
- **Slides-line count note:** the raw phrase "Companion slides for
  Topic" occurs 228 times in the file — 213 slides lines + 15
  occurrences inside the C3/C4 fragment header comments (which
  record the deck-bar text). Raw `main.pdf` / `main-selfstudy.pdf`
  counts are 224 each (209 bars + 15 comment occurrences).

## Word counts (builder method)

| Group | Words |
|---|---|
| Rewritten 171 | 415,274 (reproduces the 171-build banner figure exactly) |
| E5 (13) | 9,327 |
| C2 (4) | 7,321 |
| Frozen 25 | 58,337 |
| **Total (213 sections)** | **490,259** |

Per-topic words are in `build_full_stats.json`
(`words_per_topic`). E5 per topic: 589/1,090/892/1,034/727/756/531/
642/941/546/430/402/747 (E5.1–E5.13). C2 per topic: 1,418/1,961/
1,915/2,027 (C2.1–C2.4). Frozen per topic (builder method):
1.4: 1,553; 2.7: 1,840; 6.5: 3,573; 6.6: 3,587; 6.7: 2,465; 6.8: 1,408;
C1.1: 1,769; C1.2: 1,528; C1.3: 2,083; C1.4: 1,732; C3.1: 2,637; C3.2: 2,084;
C3.3: 2,960; C3.4: 2,579; C3.5: 3,191; C3.6: 1,831; C4.1: 1,858; C4.2: 1,771;
C4.3: 2,245; C4.4: 2,751; C4.5: 2,021; C4.6: 2,778; C4.7: 2,120; C4.8: 3,042;
C4.9: 2,931.

**Frozen word-count note.** The builder-method frozen total (58,337)
is higher than the fragments' sidecar lesson-body sum (39,746).
The gap is a method difference, verified by inspection: the tag-strip
counts text the sidecar count does not, chiefly repeated
track/alternative-reading blocks inside the companion fragments
(e.g. C1.3 carries 11 near-identical ~95-word track-item intros;
C3.6/C4.5 show the same pattern) plus the added section chrome
(h2, banner, static note, breadcrumb, slides/video lines, ~70 words
per frozen topic). Removing assistive-MathML/SVG blocks changes the
fragment total only from 55,900 to 55,672, so pre-rendered maths is
NOT the cause. The headline figure stays the builder method, the
same method as the 171 build, with the sidecar sum recorded here.

## Exclusions (with reasons)

- **C4.10, C4.11** — NOT included. They are runtime-only entries
  added by the v6.1 overlay Phase C layer (script 6, lines
  5033–5043: `c4.topics.push(...)` + `Object.assign(FS.content,
  {…})`), not authored topics in `window.FS` (213). Their slide
  decks (C4_10, C4_11, both PDFs, remote 200/200) and planned
  videos (batch_18, no YouTube ID) are listed in manifest §12 of
  GAP_ENUMERATION.md. Fragments exist in
  `work/full_gap/frozen_topics/` if Kan later decides to include
  them.
- **D1.1–D1.16** — NOT included. Same overlay layer pushes the D1
  "Depth shelf" unit (16 reading-shelf entries, no lesson topics, no
  decks, no videos). Fragments exist in the same directory.
- **C1 scope question (open, Kan's decision).** C1 topics ARE
  included as frozen source, with their fs123 archive note intact
  ("Archived legacy topic… retired code-based toolkit unit… kept
  only for reference"). Whether the retired jamovi unit belongs in
  the full build at all is Kan's call (GAP_ENUMERATION §4); this
  build includes it rather than silently dropping 4 authored
  topics, and flags the question here and in the page footer.

## Converter notes (E5/C2, `md_to_html.py`)

- E5: 13 topics, 36 headings, 25 ```r fences, 8 tables, 2
  blockquotes, 4 inline display-math conversions, 0 leftover `$`,
  0 unclosed `$` lines, 0 placeholders. E5 topics carry "header N
  min" in the breadcrumb line, not a "Study time:" header — no
  "Study time" line was fabricated.
- C2: 4 topics, 11 headings, 21 fences (10 r-code, 11 r-output
  after the ```` ```output ```` → ```` ```text ```` normalisation),
  4 tables, 8 blockquotes, 7 inline display-math conversions,
  36 list items, 0 leftover `$`, 0 unclosed `$` lines.
- Combined converter stats (E5+C2): headings 47, fences 46
  (35 r-code, 11 r-output), lists 15 (49 items), tables 12,
  blockquotes 10, display-math-inline 11.
- No Part B/C/D/E content leaked into any E5/C2 section (asserted
  post-build: no "Part E — Change notes" in E5 sections, no
  "R workbench" / "Part E — Flags" in C2 sections; C2.4 ends on its
  lesson close, E5.13 ends on its post-check close).

## Verification

### Builder assertions (all passed at build time)

- 213 `<div class="review-topic">` divs, ids unique, order exactly
  the frozen `FS.units` order; no `t-C4.10`, `t-C4.11`, `t-D1.*`.
- All 171 reused sections present verbatim as substrings of the
  output; rejoining the extracted divs reproduces the original
  171-file span byte-for-byte.
- 213 slides lines (209 with links + 4 C1 no-deck notes); 213 video
  lines; 97 YouTube links; 17 finalised banners + 25 frozen
  banners + 25 static notes.
- No `⟦`/`⟧`, no `<script>` in any section body, no TODO/FIXME.
- Deck hrefs in every C3/C4 section agree with the sidecar
  `deck_hrefs`; W-topic deck paths agree with
  VIDEO_SLIDE_MAPPING.md.

### Independent post-build check (separate script, from disk)

- 213 divs, order == frozen order; 171 common sections, **0
  differing**; nothing missing from the FULL file.
- Word totals recomputed independently: 490,259 total (415,274 /
  9,327 / 7,321 / 58,337).
- Bytes + SHA-256 recomputed (see Output above); 1 doctype,
  1 `</html>`; 213 contents-index items; 97 YouTube links; 0
  `<script>` in section bodies; 0 placeholders.
- `jamovi` occurs 41 times inside section bodies — expected: the
  C1 frozen text (the retired jamovi unit) plus C2's readings
  citing *Learning Statistics with jamovi* by title. The 171-build
  "no jamovi" rule does not apply to these frozen/finalised
  sources; no jamovi wording was added or removed.

### Playwright render check (Chromium 1255, headless, file URL) — DONE

Run 2026-12-17 ~14:17–14:27 HKT (`verify_full_playwright.py`,
`verify_full_results.json`, `verify_full_run.log`). The VM was
saturated at launch (load ~25) so the first poll cycle was slow;
once the load dropped the page completed on the first poll.

- readyState complete; **213/213 sections**; **219 Plotly SVGs
  rendered across 59 chart hosts** (53 W1–W6 hosts from the 171
  build + 6 pre-rendered Plotly hosts inside the frozen fragments);
  **1,112 `mjx-container`, 0 `mjx-merror`, 0 page errors, 0 console
  errors, 0 failed requests** — the MathJax `boldsymbol` fallback
  fix holds on the full page, and the frozen fragments' pre-rendered
  maths coexists with the fresh typeset.
- **115 Extension boxes; 269 blockquotes** (259 + 10 from E5/C2);
  **183 Study time headers** (`<strong>` count, as in the 171
  build); **213/213 slides bars; 213/213 video lines; 97 YouTube
  links; 419 PDF links** (209 slides bars × 2, plus one in-text PDF
  link inside the 2.7 frozen fragment:
  `https://www.gs.cuhk.edu.hk/download/VII-C.pdf`); 32 topics with
  a "No video for this topic" note; 26 with an "awaiting upload
  approval" note; 116 topics with no YouTube link; 25 frozen-banner
  topics; 17 finalised-banner topics; no `⟦` in text.
- `badTopics` (88) is the known checker limitation, not a content
  defect: the checker counts Study time only in `<strong>`
  elements. All 88 are E2/E3/E4 (46 — Study time as a plain
  paragraph, same as the 171 build's run 5), E5/C2 (17 — E5 carries
  "header N min" and C2 "Plan about N minutes" in the breadcrumb,
  by design, no "Study time" line fabricated), and the 25 frozen
  topics (frozen v11.33 text has no v12.x Study time header).
  Slides bars and video lines are 213/213 by the same run, and the
  builder assertions confirm exactly 1 slides line + 1 video line
  in every one of the 213 sections, so no topic is actually missing
  either element.

## Known limitations / open items

1. Frozen fragments carry duplicate internal `id`s across topics
   (13 ids: widget/MathJax mount ids `s-book`, `trackhost`,
   `donecb` ×19, `fs129-banner-real` ×3,
   `fs129-banner-synthetic` ×9, `MJX-*-TEX-*` ×6). They are inert
   without the widget runtime and were left verbatim rather than
   edited (the task forbids editing frozen content beyond the
   marking banner and section shell).
2. C2 lesson text cites *Learning Statistics with jamovi* by title
   in its readings; C1 frozen text is the retired jamovi unit
   (see `jamovi` count above).
3. C1 inclusion (archive vs include) is Kan's decision (see
   Exclusions).
4. Remote slide-PDF live status rests on the 2026-12-14 HEAD sweep;
   no live-browser check of slide PDF URLs in this job. YouTube IDs
   are well-formed `youtu.be` links; no live per-video check was run
   in this job.
5. E5/C2 topics have no Plotly charts in this build (all 53 charts
   are W1–W6); their `[WIDGET: …]` lines describe the intended
   widget, and the WebR workbench console is text/code listings
   only, as in the 171-topic build. Frozen topics keep their
   rendered Plotly/WebR mount points as static content.
6. Nothing was deployed or uploaded. The file stays on disk for
   Kan's review.
