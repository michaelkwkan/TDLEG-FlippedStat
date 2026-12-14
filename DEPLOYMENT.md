# FlippedStat deployment bookkeeping

## Current deployed version
- Version: v11.32.3 (P0 pilot-audit fixes, 47 embedded videos + 7 newer-video notes)
- Deployed: 2026-12-14 (HKT) — root promoted to the v11.32.3 build on Kan's
  approval (2026-12-14 17:48 HKT); root now differs further from the frozen
  `expo/` copy, which permanently preserves the 5-video Expo edition.
- Public site (poster URL): https://michaelkwkan.github.io/TDLEG-FlippedStat/
- Expo-frozen snapshot: https://michaelkwkan.github.io/TDLEG-FlippedStat/expo/
- Source standalone file: FlippedStat_v11.32.3_standalone.html
  - Bytes: 23,897,581
  - SHA-256: 2856ace860cea150927f788e50d7bdc83f7003b786389e6e3838e457b338853b

## Versioning policy (Kan, 2026-12-11)
Two tracks are kept:
1. **Expo version** — v11.32.1, frozen once deployed and tested. It is preserved
   permanently under `expo/` in this repository and is never overwritten by
   development builds. The site root serves this Expo version through the
   Teaching and Learning Innovation Expo (15 December 2026), because the
   printed poster points to the root URL.
2. **Ongoing development / public version** — development continues after the
   Expo with separately incrementing version numbers. Promoting a development
   build to the site root is an explicit decision by Kan/Michael after the
   Expo; it never happens automatically. The `expo/` snapshot stays as the
   permanent record of what Expo visitors saw.

## How the site is packaged in this repository
The standalone HTML exceeds the upload size limit of the publishing tool,
so it is split losslessly into six text parts (`part-1.txt` … `part-6.txt`).
`index.html` is a small loader that fetches the parts in order, joins them,
and writes the reconstructed document. Joining the six parts reproduces the
standalone file byte-for-byte (verified before upload; part sizes on the
public site verified after deployment). The `expo/` directory contains an
identical frozen copy (loader + parts).

To reconstruct the standalone file locally:

```sh
cat part-1.txt part-2.txt part-3.txt part-4.txt part-5.txt part-6.txt > FlippedStat_v11.32.3_standalone.html
sha256sum FlippedStat_v11.32.3_standalone.html
```

## Student assets
`assets/` contains student-useful R/Python scripts, prompts, datasets and
outputs (see `assets/README.md`). Slide PDFs/.tex follow after slide fixes.

## Previous versions
- v11.31 (2026-12-11): Perplexity round 2 complete; first live deployment
  (the repository `index.html` had been 2 bytes, serving a blank page).
  SHA-256: 77933ca62acb6a4462f7c92806c8b311230bb43496e04cbfc3d2f9b69063c2c1

## Update procedure
1. Build and test the new standalone HTML; record bytes and SHA-256 here.
2. Split into parts of at most ~4 MB each; update the loader part list.
3. Verify the joined parts reproduce the standalone file exactly.
4. Push loader + parts to `main`; the Pages workflow deploys automatically.
   Never overwrite `expo/` with a development build.
5. Verify each part on the public site (HTTP 200 and exact byte size).

## Hotfix note (2026-12-11) — reversed in v11.32.2 (2026-12-14)
Companion-slides bar was hidden until slide PDFs were uploaded (its links
would otherwise 404); this also fixed a replication bug in the earlier
collapsing code. Reversed in v11.32.2: the fs131 `topicMeta` hide was
replaced with an un-hide (idempotent guard kept), because the PDFs are
published — 210 of 211 topics have `main.pdf` + `main-selfstudy.pdf` live
on GitHub Pages (only W01/T1_4 missing, Topic 1.4 HOLD, produces nothing).
Topic 1.4 was also removed from the fs15 DECKS map so its bar shows the
honest "no deck yet" note instead of a dead link.

## v11.32.1 lesson videos (2026-12-14)
- #videos gallery + per-topic YouTube embeds (click-to-load facade) + demo watch step.
- Primary viewing: YouTube playlist https://www.youtube.com/playlist?list=PLfaEdJoIJSKc (@cuhk.sta.elearn). At build time 5 videos published (Topics 1.2, 1.3, 1.5, 1.6, 1.7); remaining 42 uploading in batches, gallery structure ready.
- GitHub videos/ contains partial base64 backup chunks pushed before the YouTube decision; GitHub is backup only, not primary viewing. Full 47-video backup continues in batches.
- Standalone SHA-256: 8ffec9ce34c68ed6149ad200b5f0bc429871d7404bc801e68923bfd2a7811301 (23,888,750 bytes).

## v11.32.1 lesson videos — all 47 published (2026-12-14)
- #videos gallery + per-topic YouTube embeds (click-to-load facade) + demo watch step.
- All 47 lesson videos published public on the FlippedStat playlist
  https://www.youtube.com/playlist?list=PLfaEdJoIJSKc (@cuhk.sta.elearn),
  in curriculum order (Topics 1.2–7.6); gallery copy updated from "published
  so far / more being added" to the complete set.
- Canonical IDs (browser-verified): 6.6 = `o3QZyloMgh0`, 7.6 = `0rNL6XitBQw`
  (duplicates X4mPPIKzU0g / vdyZIsI1tO0 added by another process are not used;
  removal from the playlist awaits Kan's decision). 2.2 = `rv19LKWk7Z8`.
- Standalone SHA-256: d89f407530a118ccb956829ce1ef7540f38372044e9222ec11b50a3a599acd95 (23,893,577 bytes).
- Root-vs-expo divergence: root serves this 47-video build; `expo/` remains
  the frozen 5-video Expo edition (SHA-256
  8ffec9ce34c68ed6149ad200b5f0bc429871d7404bc801e68923bfd2a7811301) and was not
  touched by this push.

## v11.32.2 companion slides restored (2026-12-14)
- Root only; `expo/` untouched (frozen 5-video Expo edition, SHA-256
  8ffec9ce34c68ed6149ad200b5f0bc429871d7404bc801e68923bfd2a7811301).
- Diagnosis: the slide PDFs were already on GitHub (210/211 topics, both
  builds, direct links HTTP 200); the website's own fs131 layer hid every
  `.fs15-deck` bar (`display:none` + `aria-hidden`) on topic pages, so Kan
  could not find them. No re-upload of the 420 PDFs was needed.
- Changes vs v11.32.1 (47-video build d89f4075): fs131 `topicMeta` un-hides
  the bar (guard kept); DECKS drops Topic 1.4 (no remote PDF, HOLD);
  user-visible version markers bumped to v11.32.2 (title, footer, About,
  release-history edition line, #teachers/#videos titles). Video embeds,
  playlist URL and all 47 demo URLs unchanged. Audit-trail strings that
  record v11.32.1 as history (FSE_DATA version, fs132 layer comment) left
  as-is. Standalone SHA-256:
  a9d12aa0f00cddaae02f6a69425ba66ad8a18754f038087e05a1f7ec817d79c0
  (23,893,617 bytes).
- Slide refresh in the same window: `slides/topics/W04/T4_2/main.pdf` +
  `main-selfstudy.pdf` re-uploaded (Ghostscript-compressed, same settings
  as the Dec 11 batch) — local rebuild of 2026-12-13 corrects the
  rescaling text ("ten times flatter … slope divided by ten" was "ten
  times steeper"); remote copy was stale. All other remote PDFs verified
  against local builds: same version string and page count for all 420,
  and extracted-text comparison shows only Ghostscript line/glyph
  extraction artefacts in 124 files (e.g. φ̂ codepoint, ½ fraction order),
  no content change.
- Inventory: 211 local topics, 422 PDFs; remote 210 topics × 2 PDFs.
  Missing remote: W01/T1_4 only (HOLD, correct). `slides/view.html`
  (base64 `.b64` viewer) exists but only 51 topics have `.b64` files and
  the website does not link to it; direct PDF links are the live format.
- Live verification after deploy: loader + 6 parts (byte sizes + joined
  SHA-256), all 422 slide URLs HEAD-checked, sample topic bars live.

## v11.32.3 P0 pilot-audit fixes (2026-12-14, root only; rebased on live v11.32.2)
- Rebase note: a first v11.32.3 draft built from v11.32.1 (SHA a54fd291...,
  23,897,506 bytes) was NEVER deployed — a concurrent v11.32.2 deploy landed
  on root mid-build (main head e2ec9e69 -> 5a478a5d) and the draft was
  discarded. This build re-applies the v11.32.3 changes on the live v11.32.2
  base (SHA a9d12aa0...), keeping v11.32.2's topicMeta un-hide verbatim.
- P0-1 companion slides: the two links are now labelled "Teaching slides
  (PDF)" vs "Self-study slides with answers (PDF)" (fs15 bar and fs124
  E5/C2/C3/C4 rewrite alike). Verified live: all 210 slide topics x 2 PDFs
  = 420 x HTTP 200 `application/pdf` (repo `slides/topics/`, 2026-12-14);
  the 211th topic, 1.4 (HOLD), 404s on both PDFs as expected. Topic 1.4
  handling changed vs v11.32.2 (which dropped it from DECKS, showing the
  "no deck yet" note): 1.4 is back in DECKS with a bar() special case showing
  an honest HOLD note with NO links. The 34 E5/C2/C3/C4 topics are wired by
  the fs124 runtime rewrite (not by the fs15 DECKS map); all 211 topics with
  decks now show working links. Render-checked desktop + mobile (206/206
  checks): bar visible, labelled, two links, no replication.
- P0-2 seven newer videos NOT embedded (Kan 2026-12-14: no website addition
  for these in this pass): fs134 layer adds an honest per-topic note on
  #t/6.7, #t/7.2, #t/7.4, #t/7.5, #t/7.7, #t/7.8, #t/7.9 with the direct
  youtu.be link (6.7 SzkR5L6vR7Q, 7.2 H-w5bqzflg4, 7.4 TCeRAz4DngQ,
  7.5 SSnjAoK3sZA, 7.7 dmSUuaNvG-E, 7.8 0XwDjPQ2pro, 7.9 rGfKQzQUJsM)
  and a #videos count note: 47 videos embedded here, 54 on the playlist.
  6.4 left in the registry as-is (targeted re-QA pending).
- P1-1 thumbnail fallback: facade image hides itself on load error, leaving
  the solid #111 background with the legible "Watch" button (verified with
  thumbnails blocked).
- Not done in this pass (per brief): P1 grouping/durations on #videos,
  demo-bar changes.
- Standalone SHA-256: 2856ace860cea150927f788e50d7bdc83f7003b786389e6e3838e457b338853b (23,897,581 bytes).
- Root-vs-expo divergence (explicit): root serves this v11.32.3 build;
  `expo/` remains the frozen 5-video Expo edition v11.32.1 (SHA-256
  8ffec9ce34c68ed6149ad200b5f0bc429871d7404bc801e68923bfd2a7811301) and was not
  touched by this push. The poster QR points at root; expo/ is the permanent
  record of what Expo visitors saw.
- Build: `website_rebuild/build/build_v11323.py` (rebased) from the live
  v11.32.2 standalone (SHA a9d12aa0...); fs134 layer
  `website_rebuild/build/fs134_layer.html`; render test
  `website_rebuild/build/test_v11323.py` (206/206 desktop+mobile);
  essentials checkpoint `website_rebuild/backup/FlippedStat_essentials_v11.32.3.*`
  (restore-tested: standalone hash matches).
