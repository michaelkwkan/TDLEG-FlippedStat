# VIDEO + SLIDE LINKING LOG — FlippedStat consistency job

**Date:** 2026-12-17 HKT (afternoon). **Scope:** Weeks 1–14 and Electives E1–E4 ONLY (177 topics). E5, C2, C3, C4 untouched.
**Job:** Muse-only, per Kan's instruction 2026-12-17 ~15:05 HKT. No Copilot contact, no publishing, no deploys, no spending.
**Input:** `consistency-2026-12-17/VIDEO_SLIDE_MAPPING.md` (177-row per-topic table) and the audit/fix logs in the same directory.

## Result in one paragraph

**171 of 177 in-scope topics now carry per-topic video + slide links** in their canonical chapter files: 46 in the W1–W6 compiled review HTML (added via the topic source files and rebuilt with the official build script) and 125 in the W7–W14 / E1–E4 Markdown chapter files. **93 YouTube video links** were added (42 in the compiled HTML, 51 in the Markdown files); every ID was taken verbatim from the mapping table, is a well-formed 11-character ID, and agrees with the two independent upload logs the mapping cross-checked. **78 topics carry an honest no-video note instead of a link** (see §4). **All 171 linked topics carry both slide PDF links** (342 PDF links); every linked PDF path was checked to exist on local disk before the link was written — 0 broken link targets. **6 topics could not be linked** because they have no rewritten page in the canonical file set (see §5). No lesson numbers, lesson text, or R code were changed: every file strips back byte-identically to its pre-edit hash when the inserted link lines are removed (§6).

## 1. Pre-edit hash verification

All 13 canonical files matched the hashes given in the task before any editing (SHA-256, sizes in bytes):

| File | SHA-256 (pre-edit) | Bytes | Match |
|---|---|---|---|
| W1–W6 compiled HTML `compiled/FlippedStat_v12x_review_2026-12-15_46topics.html` | `b909b70a7680a89eab411aca0e424a1cd30394f33e53b7b93da83f68a8db96aa` | 8,438,370 | Y |
| W7 `w7-browser/draft/W7_CORRECTED_v3.md` | `638608aba3464ca04cda59c8c918d42f36bf34670b4f8105bf3da1af847d7492` | 299,871 | Y |
| W8 `w8-browser/draft/W8_v3.md` | `9db18341543f9da74d24796c1ee9d3e594ef34bdcc60c5d37e9b9bf532a2a2c4` | 247,532 | Y |
| W9 `w9-browser/draft/W9_FINALISED_v4.md` | `a36cdba582b8f4fdb9ff3c4796daf8dabf24172de12d413c512e6e51fcf685e0` | 140,214 | Y |
| W10 `w10-browser/draft/W10_FINALISED_v2.md` | `59e703568b666745860628b53b138dbdbff00a73199ad998171ecd4bb38ee4f5` | 160,018 | Y |
| W11 `w11-browser/draft/W11_FINALISED_v2.md` | `c7c55802144b4ccce19a697c4b389fe53ed56e9b2db9a9d03b3675195d0f3946` | 139,420 | Y |
| W12 `w12-browser/draft/W12_FINALISED_v2.md` | `ba056efb31af24e94989d457dadc7cd8138af0c49cc935a05abb8e2bbd8213c1` | 134,036 | Y |
| W13 `w13-browser/draft/W13_FINALISED_v2.md` | `bb10fecb8b03094e71b9055b5d2e8798b4cd00d6628689e0ffdd8e1e31612841` | 105,720 | Y |
| W14 `w14-browser/draft/W14_FINALISED_v2.md` | `a89bbd8e72fd827c889b738d3f7b00360984efcaa2e7fd31d0f0e13e1b85f990` | 89,404 | Y |
| E1 `e1-browser/draft/E1_FINALISED_v2.md` | `4793a17b52c2012ae51e438888ad639feeb251724161689aee0a06001ff43588` | 196,447 | Y |
| E2 `e2-browser/draft/E2_FINALISED_v2.md` | `c457b6f588e6fbf0081f031b18ad9926e90194a212d439de47b1bfedcaafb7c1` | 170,393 | Y |
| E3 `e3-browser/draft/E3_FINALISED_v2.md` | `c4e5768e137de820f0e6e6764880faab1da4d129b8b2779a296bf3eb0d346d96` | 198,879 | Y |
| E4 `e4-browser/draft/E4_FINALISED_v2.md` | `357c59724b247aa7033246f5e13a959ba27932690b980aec50c34209d634dff4` | 193,380 | Y |

No file was stopped for a hash mismatch; all 13 proceeded.

## 2. Existing link format (found, not invented)

Neither the frozen v11.33 standalone nor the W1–W6 compiled HTML contains per-topic video/slide links as plain text — both carry them in JavaScript layers. The formats below are taken verbatim from those layers and adapted only in syntax (Markdown links in `.md` files, HTML anchors in the compiled HTML sections).

- **Slides — fs15 layer** (`<script id="fs15js">` in `website_rebuild/build/FlippedStat_v11.33_standalone.html`, v11.5-dev): a `Companion slides` bar inserted at the top of each topic page, wording `Companion slides for Topic <no> (<title>): slides (PDF) · self-study version with answers (PDF)`, relative paths `slides/topics/<unit>/<dir>/main.pdf` and `main-selfstudy.pdf` (PROJECT_MEMORY decision D5; `deckPath` maps W topics to `topics/W01/T1_1` and E topics to `topics/E1/E1_1`). HOLD topics get the extra note `Official-source wording for this topic is pending confirmation.` — but see §5 for why Topic 1.4 gets no slide links here.
- **Video — fs133 layer** (`var VIDEOS=[{"d": deck_id, "t": title, "yt": id}, …]` in `website_rebuild/build/FlippedStat_v11.32.1_standalone.html`; the v11.33 standalone no longer carries this array): each video card links `Watch on YouTube ↗` → `https://youtu.be/<yt>`, with a per-topic embed on `#t/<deck_id>`. The chapter files are static text, so the per-topic video is rendered as that same link text, not an embed.
- **Title source:** the title in each bar is taken from the topic's own heading in the file being edited (rewritten titles where they differ from the frozen site's fs15 `DECKS` map), so the bar always agrees with the page it sits on.
- **Placement:** directly after the topic header block (heading + metadata/nav/study-time lines in Markdown; immediately after the `<h2>` title inside `<section class="lesson">` in the W1–W6 sources) — the same 'top of the topic page' position the fs15 bar occupies on the live site.

### Exact inserted text

Markdown (W7–W14, E1–E4), two paragraphs after the topic header block:

```markdown
**Companion slides for Topic 7.2 (Sampling Distributions):** [slides (PDF)](slides/topics/W07/T7_2/main.pdf) · [self-study version with answers (PDF)](slides/topics/W07/T7_2/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/H-w5bqzflg4)
```

HTML (W1–W6 lesson sections), same wording, fs15 class for the slides bar (the frozen CSS already styles `.fs15-deck`); the video line is a plain `<p>` (no invented CSS class):

```html
  <div class="fs15-deck">Companion slides for Topic 1.2 (What Statistics Is): <a href="slides/topics/W01/T1_2/main.pdf">slides (PDF)</a> · <a href="slides/topics/W01/T1_2/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/El_niFei0Zg" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>
```

No-video notes (same `**Lesson video:**` / `<p>Lesson video:` line, no URL invented):

| Reason | Note text |
|---|---|
| EXEMPT (no video by design) | `No video for this topic by design.` |
| E1/E2 produced, QA-passed, never uploaded (26 topics) | `Video produced and QA-passed; awaiting upload approval — no public link yet.` |
| E2.13 (render exists, manual frame review pending) | `Video produced; manual frame review pending — no public link yet.` |
| E3/E4 PLANNED (27 topics) | `Video planned; not yet produced.` |

## 3. W1–W6 source-vs-compiled decision

**Decision: links added in the SOURCE files and the compiled HTML rebuilt with the official build script** — not a direct edit of the compiled HTML.

- The builder is `rewrite/compiled/build_v12x_46topics.py`. It reads each topic body from `rewrite/topics/<topic>/assembled-draft.md` if present, else `revision.md` (6.3 from `topics/6.3/old-rules/revision.md`), extracts the `<section class="lesson">…</section>`, injects the 53 Plotly charts from `compiled/charts.json`, and writes `compiled/FlippedStat_v12x_review_2026-12-15_46topics.html`.
- **Reproducibility test (before editing):** running the builder with `--out /tmp/repro46.html` reproduced the canonical file byte-for-byte (SHA-256 `b909b70a…`, 8,438,370 bytes). Rebuild-from-source was therefore safe.
- The link bars were inserted into the 46 source files (11 `assembled-draft.md`, 34 `revision.md`, 1 `topics/6.3/old-rules/revision.md`; the source file for each topic is the builder's `final_file()` for that topic), then the official file was rebuilt twice: once after insertion, once after a blank-line tidy (see below). Final rebuild output: `topics: 46, total words: 132,384` (was 131,321; +1,063 words, all link text), `6.2: heading repair … 0 true mismatches`, charts 53/53.
- **Diff old → new compiled HTML** (`diff`, 8.4 MB files): 139 added lines, 1 changed line, 0 removed content lines. The 139 are exactly 46 slides divs + 46 video `<p>` lines + 46 blank lines + 1 banner line. The 1 changed line is the banner word total (`131,321 words` → `132,384 words`). No other line in the file differs — no lesson text, numbers, R code, charts, or MathJax changed.
- **Strip-back proof:** removing the two inserted lines (+ surrounding blank) from each of the 46 source files restores each file byte-identically to its pre-edit hash (checked against the recorded pre-edit hashes and against pre-edit backup copies).
- Consequence: a future rebuild with `build_v12x_46topics.py` preserves the links, because they now live in the sources. No open item remains on the W1–W6 side.

## 4. Counts

| | Count |
|---|---|
| Topics in scope | 177 |
| Topics linked | **171** (46 compiled HTML + 125 Markdown) |
| YouTube video links added | **93** (42 compiled HTML + 51 Markdown); 93 unique IDs, all from the mapping table |
| Slide PDF links added | **342** (171 topics × 2 PDFs); every target verified to exist on local disk |
| Topics with a no-video note (no link, by design) | **78** |
| — of which EXEMPT (no video by design) | 24 linked (4 in W1–W6: 1.1, 1.8, 4.9, 5.1; 20 in W7–W14/E1–E4) + 1 unlinked (6.8) = 25 in scope |
| — of which E1/E2 produced, awaiting upload approval | 26 (E1.2–E1.15, E2.2–E2.12, E2.14) |
| — of which E2.13, manual frame review pending | 1 |
| — of which E3/E4 PLANNED | 27 (E3.2–E3.16, E4.2–E4.13) |
| — of which 14.1–14.3 (EXEMPT, counted in the EXEMPT row above) | 3 — slide links added, video note only |
| Topics NOT linked (no rewritten page in the canonical set) | **6** (1.4, 2.7, 6.5, 6.6, 6.7, 6.8) — see §5 |
| Broken link targets (link to a missing PDF, or invented YouTube ID) | **0** |

Note on the 97-video figure: 93 of the 97 mapped YouTube videos are now linked. The other 4 (2.7 `KQY_Utb0n2E`, 6.5 `1Fqt35E_eC8`, 6.6 `o3QZyloMgh0`, 6.7 `SzkR5L6vR7Q`) belong to topics with no rewritten page (§5).

## 5. Topics not linked, and why

| Topic | Video in mapping | Slides on disk | Why not linked |
|---|---|---|---|
| 1.4 | none (HOLD) | both PDFs exist locally; remote 404 by design | No rewritten page in the canonical set (HOLD — never rewritten; excluded from the 46-topic build). By the task's rule, no video and no remote PDF link: the remote PDFs deliberately do not exist (HOLD), so linking them would create a broken link. Nothing to add here until the HOLD is lifted and the topic is rewritten. |
| 2.7 | `KQY_Utb0n2E` | both PDFs exist locally; remote 200 | No rewritten page in the canonical set (HOLD in the rewrite; excluded from the 46-topic build). Its video/slide links live only in the frozen v11.33 site layers (fs15/fs133) until the topic is rewritten. |
| 6.5 | `1Fqt35E_eC8` | both PDFs exist locally; remote 200 | Not yet rewritten (W6 topics 6.5–6.8 are outside the 46-topic build). Links live only in the frozen site layers until rewritten. |
| 6.6 | `o3QZyloMgh0` | both PDFs exist locally; remote 200 | As 6.5. (Canonical ID kept; the deleted duplicate `X4mPPIKzU0g` was not used.) |
| 6.7 | `SzkR5L6vR7Q` | both PDFs exist locally; remote 200 | As 6.5. |
| 6.8 | none (EXEMPT) | both PDFs exist locally; remote 200 | As 6.5 (EXEMPT topic; slide links also await the rewritten page). |

## 6. Verification performed (and its limits)

- **Hashes:** all 13 pre-edit hashes matched the task (§1); new hashes are in §8.
- **YouTube IDs:** all 93 linked IDs copied verbatim from `VIDEO_SLIDE_MAPPING.md`; each is a well-formed 11-character ID; the set is unique (42/42 in the compiled HTML, 51 in the Markdown files); each ID sits under the topic the mapping assigns it to (checked per topic, not just counted). The mapping itself cross-checked the IDs exactly against `videos/YOUTUBE_URLS.md` and `videos/YOUTUBE_UPLOAD_LOG.csv` (97/97 agree, zero mismatches) and against a live playlist fetch of 2026-12-17 07:14 UTC (all 97 titles in curriculum order).
- **PDF targets:** all 354 in-scope PDF paths (`main.pdf` + `main-selfstudy.pdf` per topic) checked to exist on local disk under `fs_slides/topics/` before linking; all 342 linked targets re-checked after linking by parsing the edited files. 0 missing.
- **No other changes:** for each of the 12 Markdown files, deleting the inserted link lines (and only those lines) from the edited file reproduces the pre-edit file byte-for-byte (SHA-256 match). For the 46 W1–W6 sources, the same strip-back reproduces the pre-edit hashes (also cross-checked against pre-edit backup copies). For the compiled HTML, `diff` old→new shows only the 92 link lines + 46 blank lines + banner word total (§3). No lesson numbers, lesson text, or R code changed.
- **Placement:** every inserted block sits directly after its topic's header block (verified per topic: the preceding non-blank line is a header line — heading, module/week line, nav line, study-time line, or session-plan line — and no header line follows the block). Two placement defects found and fixed during the job: (a) in E2/E3/E4 the first pass put 43 blocks before the `Topic N of 56 · …` metadata lines (the header-line recogniser had missed that shape); the three files were stripped back to their verified original hashes and re-linked with the fixed recogniser; (b) E4.5, E4.12, E4.13 originally have no blank line between the header block and the body — the inserted block there likewise has no trailing blank line, matching the file's own rhythm.
- **Not verified here (open items, §7):** the per-ID live-browser check (96/97 IDs) and a fresh live HEAD sweep of the remote PDFs.

## 7. Open items (for the parent agent)

1. **Per-ID live-browser check (96/97 YouTube IDs).** Only 7.10 (`btI0MM-8Hgo`) was individually fetched live (mapping job); the other 96 rest on the playlist fetch + two agreeing local logs. A live-browser pass opening each `https://youtu.be/<id>` once (or a YouTube playlist-items API check returning IDs) is still needed before the IDs are treated as live-verified. This is a verification gap, not evidence of a problem — no ID is suspected wrong.
2. **Topics 1.4, 2.7, 6.5, 6.6, 6.7, 6.8 have no video/slide links in the rewrite files** (§5). When they are rewritten, link them from the mapping table the same way (1.4: no video, no remote PDF until the HOLD is lifted).
3. **Remote PDF live status (420/420) rests on the SLIDES_INDEX.md HEAD sweep of 2026-12-14** and was not re-verified live in this job. A fresh live HEAD sweep of the 422 remote PDF URLs is needed before the 420/420 figure is treated as current. (The two T1.4 404s are expected by design.)
4. **Stale records flagged by the mapping job, not fixed here:** `videos/YOUTUBE_UPLOAD_LOG.json` is stale (54 videos, ends at 7.9; the CSV is the current record); `videos/VIDEO_REGISTER.csv` is stale (2026-12-12). Recommend a register refresh as a follow-up.
5. **Pre-edit backups of the 46 W1–W6 source files** were kept at `/tmp/w16_sources_backup/` (ephemeral — `/tmp` does not persist). The durable proof is the strip-back hash check recorded in §3/§6, not those copies.

## 8. New hashes (post-linking)

| File | SHA-256 (post-linking) | Bytes |
|---|---|---|
| W1–W6 compiled HTML `compiled/FlippedStat_v12x_review_2026-12-15_46topics.html` | `ae992ddc8399f5f5796c950faa36f3d4d06e67a5bab783dc074fe0ca98764d08` | 8,455,035 |
| W7 `w7-browser/draft/W7_CORRECTED_v3.md` | `b06d8c16c84e3a69eab38ae53b5257bb0f30f4946314e565ae035a10d52ad0bf` | 302,502 |
| W8 `w8-browser/draft/W8_v3.md` | `31d97e4acc1d07c3bde01c083e9c219b8ca2b65686aba6040f2044effbc67f6c` | 249,891 |
| W9 `w9-browser/draft/W9_FINALISED_v4.md` | `5df196e94ce962eab1320a341c4faa831ce4d5f2feab42358ac648cf83a31cd5` | 142,049 |
| W10 `w10-browser/draft/W10_FINALISED_v2.md` | `2280289b6b64fdc12b1cc61b2a0f8e0751654a49ab84d66764f9a8337574648a` | 162,212 |
| W11 `w11-browser/draft/W11_FINALISED_v2.md` | `5cc35258e41e50fda47cc392fe298488559dc3e459417cac33273e4ac9b02794` | 141,561 |
| W12 `w12-browser/draft/W12_FINALISED_v2.md` | `e5fedbedd7b37d96df726f5deb5bc40aabf8f210e601cdc06620336a282f66c1` | 136,194 |
| W13 `w13-browser/draft/W13_FINALISED_v2.md` | `051d69ed8fef23c2d0ef7ed0fe9940688581a988072e7fa66eb4382395e7a208` | 107,639 |
| W14 `w14-browser/draft/W14_FINALISED_v2.md` | `cd76e12db8b499c393f3accb19448d030300f377845a4336c434ac0286ea893e` | 90,969 |
| E1 `e1-browser/draft/E1_FINALISED_v2.md` | `72e54aacf9628babc12f27e34d72f260af24e021a5fa90aa0bde6b37a77a49be` | 201,190 |
| E2 `e2-browser/draft/E2_FINALISED_v2.md` | `a65d9d9190ff2a95bc356b946958ba9d48ff68baf456b01b85118fa886def8fd` | 174,711 |
| E3 `e3-browser/draft/E3_FINALISED_v2.md` | `88b94e599275ca169fd3b06786153d91f4aad69c676f06827230f112a1d38c08` | 203,197 |
| E4 `e4-browser/draft/E4_FINALISED_v2.md` | `a994e03bb406a353b644985736fca1c37c8b35d49bb0ab522a5be550164e585d` | 196,888 |

All paths are relative to `~/workspace/flippedstat/website_rebuild/rewrite/` (W1–W6 sources under `topics/`).

## 9. Per-topic link additions

`Verified` = Y means: slide PDF links point at files verified to exist on local disk, and the YouTube ID (where present) is copied verbatim from the mapping table for that topic. It does **not** mean live-verified — see open item 1. `Location` is the file the links were added to.

| Topic | Location | Video link added | Slide links added | Verified |
|---|---|---|---|---|
| 1.1 | W1–W6 compiled HTML (via source) | note: no video by design | [slides (PDF)](slides/topics/W01/T1_1/main.pdf) · [self-study (PDF)](slides/topics/W01/T1_1/main-selfstudy.pdf) | Y |
| 1.2 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/El_niFei0Zg) | [slides (PDF)](slides/topics/W01/T1_2/main.pdf) · [self-study (PDF)](slides/topics/W01/T1_2/main-selfstudy.pdf) | Y |
| 1.3 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/iXdKFunFems) | [slides (PDF)](slides/topics/W01/T1_3/main.pdf) · [self-study (PDF)](slides/topics/W01/T1_3/main-selfstudy.pdf) | Y |
| 1.4 | — no rewritten page | note: no video — HOLD | NOT LINKED — no rewritten page in the canonical set | — |
| 1.5 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/Q6IVc0CjikE) | [slides (PDF)](slides/topics/W01/T1_5/main.pdf) · [self-study (PDF)](slides/topics/W01/T1_5/main-selfstudy.pdf) | Y |
| 1.6 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/yrnpK-lii1c) | [slides (PDF)](slides/topics/W01/T1_6/main.pdf) · [self-study (PDF)](slides/topics/W01/T1_6/main-selfstudy.pdf) | Y |
| 1.7 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/2d0yr_RFj7c) | [slides (PDF)](slides/topics/W01/T1_7/main.pdf) · [self-study (PDF)](slides/topics/W01/T1_7/main-selfstudy.pdf) | Y |
| 1.8 | W1–W6 compiled HTML (via source) | note: no video by design | [slides (PDF)](slides/topics/W01/T1_8/main.pdf) · [self-study (PDF)](slides/topics/W01/T1_8/main-selfstudy.pdf) | Y |
| 1.9 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/_5jj_mCm8mI) | [slides (PDF)](slides/topics/W01/T1_9/main.pdf) · [self-study (PDF)](slides/topics/W01/T1_9/main-selfstudy.pdf) | Y |
| 2.1 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/XJWohaD-hco) | [slides (PDF)](slides/topics/W02/T2_1/main.pdf) · [self-study (PDF)](slides/topics/W02/T2_1/main-selfstudy.pdf) | Y |
| 2.2 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/rv19LKWk7Z8) | [slides (PDF)](slides/topics/W02/T2_2/main.pdf) · [self-study (PDF)](slides/topics/W02/T2_2/main-selfstudy.pdf) | Y |
| 2.3 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/v819JuXkasA) | [slides (PDF)](slides/topics/W02/T2_3/main.pdf) · [self-study (PDF)](slides/topics/W02/T2_3/main-selfstudy.pdf) | Y |
| 2.4 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/-3e1h4AE40I) | [slides (PDF)](slides/topics/W02/T2_4/main.pdf) · [self-study (PDF)](slides/topics/W02/T2_4/main-selfstudy.pdf) | Y |
| 2.5 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/q-hfV3B4sAk) | [slides (PDF)](slides/topics/W02/T2_5/main.pdf) · [self-study (PDF)](slides/topics/W02/T2_5/main-selfstudy.pdf) | Y |
| 2.6 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/klkXiBu3q4g) | [slides (PDF)](slides/topics/W02/T2_6/main.pdf) · [self-study (PDF)](slides/topics/W02/T2_6/main-selfstudy.pdf) | Y |
| 2.7 | — no rewritten page | [Watch on YouTube](https://youtu.be/KQY_Utb0n2E) | NOT LINKED — no rewritten page in the canonical set | — |
| 2.8 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/RPPwBH3d1b4) | [slides (PDF)](slides/topics/W02/T2_8/main.pdf) · [self-study (PDF)](slides/topics/W02/T2_8/main-selfstudy.pdf) | Y |
| 3.1 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/9C-rVb25ZDI) | [slides (PDF)](slides/topics/W03/T3_1/main.pdf) · [self-study (PDF)](slides/topics/W03/T3_1/main-selfstudy.pdf) | Y |
| 3.2 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/Jf5wx2bXfqI) | [slides (PDF)](slides/topics/W03/T3_2/main.pdf) · [self-study (PDF)](slides/topics/W03/T3_2/main-selfstudy.pdf) | Y |
| 3.3 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/OTZmOxxjOoc) | [slides (PDF)](slides/topics/W03/T3_3/main.pdf) · [self-study (PDF)](slides/topics/W03/T3_3/main-selfstudy.pdf) | Y |
| 3.4 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/l7GRzV5oRMU) | [slides (PDF)](slides/topics/W03/T3_4/main.pdf) · [self-study (PDF)](slides/topics/W03/T3_4/main-selfstudy.pdf) | Y |
| 3.5 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/M5z7-ymj96Q) | [slides (PDF)](slides/topics/W03/T3_5/main.pdf) · [self-study (PDF)](slides/topics/W03/T3_5/main-selfstudy.pdf) | Y |
| 3.6 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/n0LuiPgkCvY) | [slides (PDF)](slides/topics/W03/T3_6/main.pdf) · [self-study (PDF)](slides/topics/W03/T3_6/main-selfstudy.pdf) | Y |
| 3.7 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/IHlxCkaDbxY) | [slides (PDF)](slides/topics/W03/T3_7/main.pdf) · [self-study (PDF)](slides/topics/W03/T3_7/main-selfstudy.pdf) | Y |
| 3.8 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/drurxgL7p84) | [slides (PDF)](slides/topics/W03/T3_8/main.pdf) · [self-study (PDF)](slides/topics/W03/T3_8/main-selfstudy.pdf) | Y |
| 4.1 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/aasPo-7YvsY) | [slides (PDF)](slides/topics/W04/T4_1/main.pdf) · [self-study (PDF)](slides/topics/W04/T4_1/main-selfstudy.pdf) | Y |
| 4.2 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/g_TlliqLWIc) | [slides (PDF)](slides/topics/W04/T4_2/main.pdf) · [self-study (PDF)](slides/topics/W04/T4_2/main-selfstudy.pdf) | Y |
| 4.3 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/FQkQg8IpvnU) | [slides (PDF)](slides/topics/W04/T4_3/main.pdf) · [self-study (PDF)](slides/topics/W04/T4_3/main-selfstudy.pdf) | Y |
| 4.4 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/gipYyyhh0D0) | [slides (PDF)](slides/topics/W04/T4_4/main.pdf) · [self-study (PDF)](slides/topics/W04/T4_4/main-selfstudy.pdf) | Y |
| 4.5 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/Q-wJAbz_HrM) | [slides (PDF)](slides/topics/W04/T4_5/main.pdf) · [self-study (PDF)](slides/topics/W04/T4_5/main-selfstudy.pdf) | Y |
| 4.6 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/VL-eErZb8S8) | [slides (PDF)](slides/topics/W04/T4_6/main.pdf) · [self-study (PDF)](slides/topics/W04/T4_6/main-selfstudy.pdf) | Y |
| 4.7 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/m99K_73eN9s) | [slides (PDF)](slides/topics/W04/T4_7/main.pdf) · [self-study (PDF)](slides/topics/W04/T4_7/main-selfstudy.pdf) | Y |
| 4.8 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/ZeD2rydHuFc) | [slides (PDF)](slides/topics/W04/T4_8/main.pdf) · [self-study (PDF)](slides/topics/W04/T4_8/main-selfstudy.pdf) | Y |
| 4.9 | W1–W6 compiled HTML (via source) | note: no video by design | [slides (PDF)](slides/topics/W04/T4_9/main.pdf) · [self-study (PDF)](slides/topics/W04/T4_9/main-selfstudy.pdf) | Y |
| 5.1 | W1–W6 compiled HTML (via source) | note: no video by design | [slides (PDF)](slides/topics/W05/T5_1/main.pdf) · [self-study (PDF)](slides/topics/W05/T5_1/main-selfstudy.pdf) | Y |
| 5.2 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/XUgn3qbgli8) | [slides (PDF)](slides/topics/W05/T5_2/main.pdf) · [self-study (PDF)](slides/topics/W05/T5_2/main-selfstudy.pdf) | Y |
| 5.3 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/_Z8iGJoLMLA) | [slides (PDF)](slides/topics/W05/T5_3/main.pdf) · [self-study (PDF)](slides/topics/W05/T5_3/main-selfstudy.pdf) | Y |
| 5.4 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/B3EpfKCnyZo) | [slides (PDF)](slides/topics/W05/T5_4/main.pdf) · [self-study (PDF)](slides/topics/W05/T5_4/main-selfstudy.pdf) | Y |
| 5.5 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/uvUGHhXqOWk) | [slides (PDF)](slides/topics/W05/T5_5/main.pdf) · [self-study (PDF)](slides/topics/W05/T5_5/main-selfstudy.pdf) | Y |
| 5.6 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/EF-ruN1TEl0) | [slides (PDF)](slides/topics/W05/T5_6/main.pdf) · [self-study (PDF)](slides/topics/W05/T5_6/main-selfstudy.pdf) | Y |
| 5.7 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/zf66hzQr_iA) | [slides (PDF)](slides/topics/W05/T5_7/main.pdf) · [self-study (PDF)](slides/topics/W05/T5_7/main-selfstudy.pdf) | Y |
| 5.8 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/tVW4B69l0m8) | [slides (PDF)](slides/topics/W05/T5_8/main.pdf) · [self-study (PDF)](slides/topics/W05/T5_8/main-selfstudy.pdf) | Y |
| 5.9 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/iVHhIGk5grQ) | [slides (PDF)](slides/topics/W05/T5_9/main.pdf) · [self-study (PDF)](slides/topics/W05/T5_9/main-selfstudy.pdf) | Y |
| 5.10 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/aN1WgNs3_Uw) | [slides (PDF)](slides/topics/W05/T5_10/main.pdf) · [self-study (PDF)](slides/topics/W05/T5_10/main-selfstudy.pdf) | Y |
| 6.1 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/XhFu6bVPyEg) | [slides (PDF)](slides/topics/W06/T6_1/main.pdf) · [self-study (PDF)](slides/topics/W06/T6_1/main-selfstudy.pdf) | Y |
| 6.2 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/1S1fY696FkM) | [slides (PDF)](slides/topics/W06/T6_2/main.pdf) · [self-study (PDF)](slides/topics/W06/T6_2/main-selfstudy.pdf) | Y |
| 6.3 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/yj4tYgaMJmQ) | [slides (PDF)](slides/topics/W06/T6_3/main.pdf) · [self-study (PDF)](slides/topics/W06/T6_3/main-selfstudy.pdf) | Y |
| 6.4 | W1–W6 compiled HTML (via source) | [Watch on YouTube](https://youtu.be/JB5Zxb10CO0) | [slides (PDF)](slides/topics/W06/T6_4/main.pdf) · [self-study (PDF)](slides/topics/W06/T6_4/main-selfstudy.pdf) | Y |
| 6.5 | — no rewritten page | [Watch on YouTube](https://youtu.be/1Fqt35E_eC8) | NOT LINKED — no rewritten page in the canonical set | — |
| 6.6 | — no rewritten page | [Watch on YouTube](https://youtu.be/o3QZyloMgh0) | NOT LINKED — no rewritten page in the canonical set | — |
| 6.7 | — no rewritten page | [Watch on YouTube](https://youtu.be/SzkR5L6vR7Q) | NOT LINKED — no rewritten page in the canonical set | — |
| 6.8 | — no rewritten page | note: no video by design | NOT LINKED — no rewritten page in the canonical set | — |
| 7.1 | W7 MD | note: no video by design | [slides (PDF)](slides/topics/W07/T7_1/main.pdf) · [self-study (PDF)](slides/topics/W07/T7_1/main-selfstudy.pdf) | Y |
| 7.2 | W7 MD | [Watch on YouTube](https://youtu.be/H-w5bqzflg4) | [slides (PDF)](slides/topics/W07/T7_2/main.pdf) · [self-study (PDF)](slides/topics/W07/T7_2/main-selfstudy.pdf) | Y |
| 7.3 | W7 MD | [Watch on YouTube](https://youtu.be/fqjVqEDKfi0) | [slides (PDF)](slides/topics/W07/T7_3/main.pdf) · [self-study (PDF)](slides/topics/W07/T7_3/main-selfstudy.pdf) | Y |
| 7.4 | W7 MD | [Watch on YouTube](https://youtu.be/TCeRAz4DngQ) | [slides (PDF)](slides/topics/W07/T7_4/main.pdf) · [self-study (PDF)](slides/topics/W07/T7_4/main-selfstudy.pdf) | Y |
| 7.5 | W7 MD | [Watch on YouTube](https://youtu.be/SSnjAoK3sZA) | [slides (PDF)](slides/topics/W07/T7_5/main.pdf) · [self-study (PDF)](slides/topics/W07/T7_5/main-selfstudy.pdf) | Y |
| 7.6 | W7 MD | [Watch on YouTube](https://youtu.be/0rNL6XitBQw) | [slides (PDF)](slides/topics/W07/T7_6/main.pdf) · [self-study (PDF)](slides/topics/W07/T7_6/main-selfstudy.pdf) | Y |
| 7.7 | W7 MD | [Watch on YouTube](https://youtu.be/dmSUuaNvG-E) | [slides (PDF)](slides/topics/W07/T7_7/main.pdf) · [self-study (PDF)](slides/topics/W07/T7_7/main-selfstudy.pdf) | Y |
| 7.8 | W7 MD | [Watch on YouTube](https://youtu.be/0XwDjPQ2pro) | [slides (PDF)](slides/topics/W07/T7_8/main.pdf) · [self-study (PDF)](slides/topics/W07/T7_8/main-selfstudy.pdf) | Y |
| 7.9 | W7 MD | [Watch on YouTube](https://youtu.be/rGfKQzQUJsM) | [slides (PDF)](slides/topics/W07/T7_9/main.pdf) · [self-study (PDF)](slides/topics/W07/T7_9/main-selfstudy.pdf) | Y |
| 7.10 | W7 MD | [Watch on YouTube](https://youtu.be/btI0MM-8Hgo) | [slides (PDF)](slides/topics/W07/T7_10/main.pdf) · [self-study (PDF)](slides/topics/W07/T7_10/main-selfstudy.pdf) | Y |
| 8.1 | W8 MD | [Watch on YouTube](https://youtu.be/4tu4GsSzbUM) | [slides (PDF)](slides/topics/W08/T8_1/main.pdf) · [self-study (PDF)](slides/topics/W08/T8_1/main-selfstudy.pdf) | Y |
| 8.2 | W8 MD | [Watch on YouTube](https://youtu.be/jiQ6awn27_Y) | [slides (PDF)](slides/topics/W08/T8_2/main.pdf) · [self-study (PDF)](slides/topics/W08/T8_2/main-selfstudy.pdf) | Y |
| 8.3 | W8 MD | [Watch on YouTube](https://youtu.be/y4jqxESNvCQ) | [slides (PDF)](slides/topics/W08/T8_3/main.pdf) · [self-study (PDF)](slides/topics/W08/T8_3/main-selfstudy.pdf) | Y |
| 8.4 | W8 MD | [Watch on YouTube](https://youtu.be/u78uD4-iJGE) | [slides (PDF)](slides/topics/W08/T8_4/main.pdf) · [self-study (PDF)](slides/topics/W08/T8_4/main-selfstudy.pdf) | Y |
| 8.5 | W8 MD | [Watch on YouTube](https://youtu.be/R7zG_nwdoXU) | [slides (PDF)](slides/topics/W08/T8_5/main.pdf) · [self-study (PDF)](slides/topics/W08/T8_5/main-selfstudy.pdf) | Y |
| 8.6 | W8 MD | [Watch on YouTube](https://youtu.be/J351uIg1kWE) | [slides (PDF)](slides/topics/W08/T8_6/main.pdf) · [self-study (PDF)](slides/topics/W08/T8_6/main-selfstudy.pdf) | Y |
| 8.7 | W8 MD | [Watch on YouTube](https://youtu.be/NXU0uvBxksM) | [slides (PDF)](slides/topics/W08/T8_7/main.pdf) · [self-study (PDF)](slides/topics/W08/T8_7/main-selfstudy.pdf) | Y |
| 8.8 | W8 MD | [Watch on YouTube](https://youtu.be/Rh1zuwu1nQQ) | [slides (PDF)](slides/topics/W08/T8_8/main.pdf) · [self-study (PDF)](slides/topics/W08/T8_8/main-selfstudy.pdf) | Y |
| 8.9 | W8 MD | [Watch on YouTube](https://youtu.be/y6wumCHeA9Q) | [slides (PDF)](slides/topics/W08/T8_9/main.pdf) · [self-study (PDF)](slides/topics/W08/T8_9/main-selfstudy.pdf) | Y |
| 9.1 | W9 MD | [Watch on YouTube](https://youtu.be/Nf-NvceXBXs) | [slides (PDF)](slides/topics/W09/T9_1/main.pdf) · [self-study (PDF)](slides/topics/W09/T9_1/main-selfstudy.pdf) | Y |
| 9.2 | W9 MD | [Watch on YouTube](https://youtu.be/I04SzwnViLk) | [slides (PDF)](slides/topics/W09/T9_2/main.pdf) · [self-study (PDF)](slides/topics/W09/T9_2/main-selfstudy.pdf) | Y |
| 9.3 | W9 MD | [Watch on YouTube](https://youtu.be/asmof1aRCjA) | [slides (PDF)](slides/topics/W09/T9_3/main.pdf) · [self-study (PDF)](slides/topics/W09/T9_3/main-selfstudy.pdf) | Y |
| 9.4 | W9 MD | note: no video by design | [slides (PDF)](slides/topics/W09/T9_4/main.pdf) · [self-study (PDF)](slides/topics/W09/T9_4/main-selfstudy.pdf) | Y |
| 9.5 | W9 MD | note: no video by design | [slides (PDF)](slides/topics/W09/T9_5/main.pdf) · [self-study (PDF)](slides/topics/W09/T9_5/main-selfstudy.pdf) | Y |
| 9.6 | W9 MD | note: no video by design | [slides (PDF)](slides/topics/W09/T9_6/main.pdf) · [self-study (PDF)](slides/topics/W09/T9_6/main-selfstudy.pdf) | Y |
| 9.7 | W9 MD | [Watch on YouTube](https://youtu.be/CZuIWc95KSQ) | [slides (PDF)](slides/topics/W09/T9_7/main.pdf) · [self-study (PDF)](slides/topics/W09/T9_7/main-selfstudy.pdf) | Y |
| 10.1 | W10 MD | [Watch on YouTube](https://youtu.be/eUjrR_BcAyo) | [slides (PDF)](slides/topics/W10/T10_1/main.pdf) · [self-study (PDF)](slides/topics/W10/T10_1/main-selfstudy.pdf) | Y |
| 10.2 | W10 MD | [Watch on YouTube](https://youtu.be/R3X1tsAxoeA) | [slides (PDF)](slides/topics/W10/T10_2/main.pdf) · [self-study (PDF)](slides/topics/W10/T10_2/main-selfstudy.pdf) | Y |
| 10.3 | W10 MD | [Watch on YouTube](https://youtu.be/WmfcGrqzQI8) | [slides (PDF)](slides/topics/W10/T10_3/main.pdf) · [self-study (PDF)](slides/topics/W10/T10_3/main-selfstudy.pdf) | Y |
| 10.4 | W10 MD | [Watch on YouTube](https://youtu.be/IgsVwOdZrQE) | [slides (PDF)](slides/topics/W10/T10_4/main.pdf) · [self-study (PDF)](slides/topics/W10/T10_4/main-selfstudy.pdf) | Y |
| 10.5 | W10 MD | [Watch on YouTube](https://youtu.be/_DJNv48AFfo) | [slides (PDF)](slides/topics/W10/T10_5/main.pdf) · [self-study (PDF)](slides/topics/W10/T10_5/main-selfstudy.pdf) | Y |
| 10.6 | W10 MD | [Watch on YouTube](https://youtu.be/c84X38yJBPg) | [slides (PDF)](slides/topics/W10/T10_6/main.pdf) · [self-study (PDF)](slides/topics/W10/T10_6/main-selfstudy.pdf) | Y |
| 10.7 | W10 MD | [Watch on YouTube](https://youtu.be/kCLLf395WSE) | [slides (PDF)](slides/topics/W10/T10_7/main.pdf) · [self-study (PDF)](slides/topics/W10/T10_7/main-selfstudy.pdf) | Y |
| 10.8 | W10 MD | [Watch on YouTube](https://youtu.be/HnGQtezphbs) | [slides (PDF)](slides/topics/W10/T10_8/main.pdf) · [self-study (PDF)](slides/topics/W10/T10_8/main-selfstudy.pdf) | Y |
| 11.1 | W11 MD | [Watch on YouTube](https://youtu.be/sfOAOzTFwx8) | [slides (PDF)](slides/topics/W11/T11_1/main.pdf) · [self-study (PDF)](slides/topics/W11/T11_1/main-selfstudy.pdf) | Y |
| 11.2 | W11 MD | [Watch on YouTube](https://youtu.be/LpkG8dunw0U) | [slides (PDF)](slides/topics/W11/T11_2/main.pdf) · [self-study (PDF)](slides/topics/W11/T11_2/main-selfstudy.pdf) | Y |
| 11.3 | W11 MD | [Watch on YouTube](https://youtu.be/wfRle-l1HIk) | [slides (PDF)](slides/topics/W11/T11_3/main.pdf) · [self-study (PDF)](slides/topics/W11/T11_3/main-selfstudy.pdf) | Y |
| 11.4 | W11 MD | [Watch on YouTube](https://youtu.be/mhjfqEnxUHo) | [slides (PDF)](slides/topics/W11/T11_4/main.pdf) · [self-study (PDF)](slides/topics/W11/T11_4/main-selfstudy.pdf) | Y |
| 11.5 | W11 MD | [Watch on YouTube](https://youtu.be/DE6QYj8-6o0) | [slides (PDF)](slides/topics/W11/T11_5/main.pdf) · [self-study (PDF)](slides/topics/W11/T11_5/main-selfstudy.pdf) | Y |
| 11.6 | W11 MD | [Watch on YouTube](https://youtu.be/CsljznJ-uNk) | [slides (PDF)](slides/topics/W11/T11_6/main.pdf) · [self-study (PDF)](slides/topics/W11/T11_6/main-selfstudy.pdf) | Y |
| 11.7 | W11 MD | note: no video by design | [slides (PDF)](slides/topics/W11/T11_7/main.pdf) · [self-study (PDF)](slides/topics/W11/T11_7/main-selfstudy.pdf) | Y |
| 11.8 | W11 MD | note: no video by design | [slides (PDF)](slides/topics/W11/T11_8/main.pdf) · [self-study (PDF)](slides/topics/W11/T11_8/main-selfstudy.pdf) | Y |
| 12.1 | W12 MD | [Watch on YouTube](https://youtu.be/jOTaUtaynJY) | [slides (PDF)](slides/topics/W12/T12_1/main.pdf) · [self-study (PDF)](slides/topics/W12/T12_1/main-selfstudy.pdf) | Y |
| 12.2 | W12 MD | [Watch on YouTube](https://youtu.be/wYKoG0tiLf4) | [slides (PDF)](slides/topics/W12/T12_2/main.pdf) · [self-study (PDF)](slides/topics/W12/T12_2/main-selfstudy.pdf) | Y |
| 12.3 | W12 MD | [Watch on YouTube](https://youtu.be/8V-c7sGq-P4) | [slides (PDF)](slides/topics/W12/T12_3/main.pdf) · [self-study (PDF)](slides/topics/W12/T12_3/main-selfstudy.pdf) | Y |
| 12.4 | W12 MD | [Watch on YouTube](https://youtu.be/ib-GggJwclE) | [slides (PDF)](slides/topics/W12/T12_4/main.pdf) · [self-study (PDF)](slides/topics/W12/T12_4/main-selfstudy.pdf) | Y |
| 12.5 | W12 MD | [Watch on YouTube](https://youtu.be/OjfMLn2fslk) | [slides (PDF)](slides/topics/W12/T12_5/main.pdf) · [self-study (PDF)](slides/topics/W12/T12_5/main-selfstudy.pdf) | Y |
| 12.6 | W12 MD | [Watch on YouTube](https://youtu.be/wqMecG21aW8) | [slides (PDF)](slides/topics/W12/T12_6/main.pdf) · [self-study (PDF)](slides/topics/W12/T12_6/main-selfstudy.pdf) | Y |
| 12.7 | W12 MD | [Watch on YouTube](https://youtu.be/hKq_TUqaU0g) | [slides (PDF)](slides/topics/W12/T12_7/main.pdf) · [self-study (PDF)](slides/topics/W12/T12_7/main-selfstudy.pdf) | Y |
| 12.8 | W12 MD | note: no video by design | [slides (PDF)](slides/topics/W12/T12_8/main.pdf) · [self-study (PDF)](slides/topics/W12/T12_8/main-selfstudy.pdf) | Y |
| 13.1 | W13 MD | [Watch on YouTube](https://youtu.be/heFbeg2zu9w) | [slides (PDF)](slides/topics/W13/T13_1/main.pdf) · [self-study (PDF)](slides/topics/W13/T13_1/main-selfstudy.pdf) | Y |
| 13.2 | W13 MD | [Watch on YouTube](https://youtu.be/nqh4IdDoHYc) | [slides (PDF)](slides/topics/W13/T13_2/main.pdf) · [self-study (PDF)](slides/topics/W13/T13_2/main-selfstudy.pdf) | Y |
| 13.3 | W13 MD | [Watch on YouTube](https://youtu.be/IegLIyVcF4g) | [slides (PDF)](slides/topics/W13/T13_3/main.pdf) · [self-study (PDF)](slides/topics/W13/T13_3/main-selfstudy.pdf) | Y |
| 13.4 | W13 MD | [Watch on YouTube](https://youtu.be/YFDdype271g) | [slides (PDF)](slides/topics/W13/T13_4/main.pdf) · [self-study (PDF)](slides/topics/W13/T13_4/main-selfstudy.pdf) | Y |
| 13.5 | W13 MD | note: no video by design | [slides (PDF)](slides/topics/W13/T13_5/main.pdf) · [self-study (PDF)](slides/topics/W13/T13_5/main-selfstudy.pdf) | Y |
| 13.6 | W13 MD | [Watch on YouTube](https://youtu.be/yz0zXaWRw68) | [slides (PDF)](slides/topics/W13/T13_6/main.pdf) · [self-study (PDF)](slides/topics/W13/T13_6/main-selfstudy.pdf) | Y |
| 13.7 | W13 MD | note: no video by design | [slides (PDF)](slides/topics/W13/T13_7/main.pdf) · [self-study (PDF)](slides/topics/W13/T13_7/main-selfstudy.pdf) | Y |
| 14.1 | W14 MD | note: no video by design | [slides (PDF)](slides/topics/W14/T14_1/main.pdf) · [self-study (PDF)](slides/topics/W14/T14_1/main-selfstudy.pdf) | Y |
| 14.2 | W14 MD | note: no video by design | [slides (PDF)](slides/topics/W14/T14_2/main.pdf) · [self-study (PDF)](slides/topics/W14/T14_2/main-selfstudy.pdf) | Y |
| 14.3 | W14 MD | note: no video by design | [slides (PDF)](slides/topics/W14/T14_3/main.pdf) · [self-study (PDF)](slides/topics/W14/T14_3/main-selfstudy.pdf) | Y |
| 14.4 | W14 MD | [Watch on YouTube](https://youtu.be/06KVQpF_20E) | [slides (PDF)](slides/topics/W14/T14_4/main.pdf) · [self-study (PDF)](slides/topics/W14/T14_4/main-selfstudy.pdf) | Y |
| 14.5 | W14 MD | [Watch on YouTube](https://youtu.be/A5MgtMhxDOY) | [slides (PDF)](slides/topics/W14/T14_5/main.pdf) · [self-study (PDF)](slides/topics/W14/T14_5/main-selfstudy.pdf) | Y |
| 14.6 | W14 MD | [Watch on YouTube](https://youtu.be/oX_h9K6fWBg) | [slides (PDF)](slides/topics/W14/T14_6/main.pdf) · [self-study (PDF)](slides/topics/W14/T14_6/main-selfstudy.pdf) | Y |
| E1.1 | E1 MD | note: no video by design | [slides (PDF)](slides/topics/E1/E1_1/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_1/main-selfstudy.pdf) | Y |
| E1.2 | E1 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E1/E1_2/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_2/main-selfstudy.pdf) | Y |
| E1.3 | E1 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E1/E1_3/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_3/main-selfstudy.pdf) | Y |
| E1.4 | E1 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E1/E1_4/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_4/main-selfstudy.pdf) | Y |
| E1.5 | E1 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E1/E1_5/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_5/main-selfstudy.pdf) | Y |
| E1.6 | E1 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E1/E1_6/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_6/main-selfstudy.pdf) | Y |
| E1.7 | E1 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E1/E1_7/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_7/main-selfstudy.pdf) | Y |
| E1.8 | E1 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E1/E1_8/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_8/main-selfstudy.pdf) | Y |
| E1.9 | E1 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E1/E1_9/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_9/main-selfstudy.pdf) | Y |
| E1.10 | E1 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E1/E1_10/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_10/main-selfstudy.pdf) | Y |
| E1.11 | E1 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E1/E1_11/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_11/main-selfstudy.pdf) | Y |
| E1.12 | E1 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E1/E1_12/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_12/main-selfstudy.pdf) | Y |
| E1.13 | E1 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E1/E1_13/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_13/main-selfstudy.pdf) | Y |
| E1.14 | E1 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E1/E1_14/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_14/main-selfstudy.pdf) | Y |
| E1.15 | E1 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E1/E1_15/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_15/main-selfstudy.pdf) | Y |
| E1.16 | E1 MD | note: no video by design | [slides (PDF)](slides/topics/E1/E1_16/main.pdf) · [self-study (PDF)](slides/topics/E1/E1_16/main-selfstudy.pdf) | Y |
| E2.1 | E2 MD | note: no video by design | [slides (PDF)](slides/topics/E2/E2_1/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_1/main-selfstudy.pdf) | Y |
| E2.2 | E2 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E2/E2_2/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_2/main-selfstudy.pdf) | Y |
| E2.3 | E2 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E2/E2_3/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_3/main-selfstudy.pdf) | Y |
| E2.4 | E2 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E2/E2_4/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_4/main-selfstudy.pdf) | Y |
| E2.5 | E2 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E2/E2_5/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_5/main-selfstudy.pdf) | Y |
| E2.6 | E2 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E2/E2_6/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_6/main-selfstudy.pdf) | Y |
| E2.7 | E2 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E2/E2_7/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_7/main-selfstudy.pdf) | Y |
| E2.8 | E2 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E2/E2_8/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_8/main-selfstudy.pdf) | Y |
| E2.9 | E2 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E2/E2_9/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_9/main-selfstudy.pdf) | Y |
| E2.10 | E2 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E2/E2_10/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_10/main-selfstudy.pdf) | Y |
| E2.11 | E2 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E2/E2_11/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_11/main-selfstudy.pdf) | Y |
| E2.12 | E2 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E2/E2_12/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_12/main-selfstudy.pdf) | Y |
| E2.13 | E2 MD | note: produced, manual frame review pending | [slides (PDF)](slides/topics/E2/E2_13/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_13/main-selfstudy.pdf) | Y |
| E2.14 | E2 MD | note: produced + QA-passed, awaiting upload approval | [slides (PDF)](slides/topics/E2/E2_14/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_14/main-selfstudy.pdf) | Y |
| E2.15 | E2 MD | note: no video by design | [slides (PDF)](slides/topics/E2/E2_15/main.pdf) · [self-study (PDF)](slides/topics/E2/E2_15/main-selfstudy.pdf) | Y |
| E3.1 | E3 MD | note: no video by design | [slides (PDF)](slides/topics/E3/E3_1/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_1/main-selfstudy.pdf) | Y |
| E3.2 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_2/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_2/main-selfstudy.pdf) | Y |
| E3.3 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_3/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_3/main-selfstudy.pdf) | Y |
| E3.4 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_4/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_4/main-selfstudy.pdf) | Y |
| E3.5 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_5/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_5/main-selfstudy.pdf) | Y |
| E3.6 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_6/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_6/main-selfstudy.pdf) | Y |
| E3.7 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_7/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_7/main-selfstudy.pdf) | Y |
| E3.8 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_8/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_8/main-selfstudy.pdf) | Y |
| E3.9 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_9/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_9/main-selfstudy.pdf) | Y |
| E3.10 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_10/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_10/main-selfstudy.pdf) | Y |
| E3.11 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_11/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_11/main-selfstudy.pdf) | Y |
| E3.12 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_12/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_12/main-selfstudy.pdf) | Y |
| E3.13 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_13/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_13/main-selfstudy.pdf) | Y |
| E3.14 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_14/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_14/main-selfstudy.pdf) | Y |
| E3.15 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_15/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_15/main-selfstudy.pdf) | Y |
| E3.16 | E3 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E3/E3_16/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_16/main-selfstudy.pdf) | Y |
| E3.17 | E3 MD | note: no video by design | [slides (PDF)](slides/topics/E3/E3_17/main.pdf) · [self-study (PDF)](slides/topics/E3/E3_17/main-selfstudy.pdf) | Y |
| E4.1 | E4 MD | note: no video by design | [slides (PDF)](slides/topics/E4/E4_1/main.pdf) · [self-study (PDF)](slides/topics/E4/E4_1/main-selfstudy.pdf) | Y |
| E4.2 | E4 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E4/E4_2/main.pdf) · [self-study (PDF)](slides/topics/E4/E4_2/main-selfstudy.pdf) | Y |
| E4.3 | E4 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E4/E4_3/main.pdf) · [self-study (PDF)](slides/topics/E4/E4_3/main-selfstudy.pdf) | Y |
| E4.4 | E4 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E4/E4_4/main.pdf) · [self-study (PDF)](slides/topics/E4/E4_4/main-selfstudy.pdf) | Y |
| E4.5 | E4 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E4/E4_5/main.pdf) · [self-study (PDF)](slides/topics/E4/E4_5/main-selfstudy.pdf) | Y |
| E4.6 | E4 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E4/E4_6/main.pdf) · [self-study (PDF)](slides/topics/E4/E4_6/main-selfstudy.pdf) | Y |
| E4.7 | E4 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E4/E4_7/main.pdf) · [self-study (PDF)](slides/topics/E4/E4_7/main-selfstudy.pdf) | Y |
| E4.8 | E4 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E4/E4_8/main.pdf) · [self-study (PDF)](slides/topics/E4/E4_8/main-selfstudy.pdf) | Y |
| E4.9 | E4 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E4/E4_9/main.pdf) · [self-study (PDF)](slides/topics/E4/E4_9/main-selfstudy.pdf) | Y |
| E4.10 | E4 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E4/E4_10/main.pdf) · [self-study (PDF)](slides/topics/E4/E4_10/main-selfstudy.pdf) | Y |
| E4.11 | E4 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E4/E4_11/main.pdf) · [self-study (PDF)](slides/topics/E4/E4_11/main-selfstudy.pdf) | Y |
| E4.12 | E4 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E4/E4_12/main.pdf) · [self-study (PDF)](slides/topics/E4/E4_12/main-selfstudy.pdf) | Y |
| E4.13 | E4 MD | note: video planned, not yet produced | [slides (PDF)](slides/topics/E4/E4_13/main.pdf) · [self-study (PDF)](slides/topics/E4/E4_13/main-selfstudy.pdf) | Y |
| E4.14 | E4 MD | note: no video by design | [slides (PDF)](slides/topics/E4/E4_14/main.pdf) · [self-study (PDF)](slides/topics/E4/E4_14/main-selfstudy.pdf) | Y |
