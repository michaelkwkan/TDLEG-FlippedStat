# QA — T7_4_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 293.2s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 7.4
- [x] captions cover narration, end<=duration: 58 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 273s / 293s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 569
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 0.83s at (132.57, 133.39); silence 17.6% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 33, 'rate_func_easing': 58}
- [x] GATE narration wpm (speech) 130-145: 145
- [x] GATE no blank run >1.0s outside title/credits (2fps scan): longest 1.0s, total 10.5s

## Manual review
(producer, final build 2026-12-14 HKT)

- Final build exit 0; silent render 287.3 s vs planned 287.5 s; final 287.53 s, 1280×720, 30 fps, H.264/AAC, 7,679,157 bytes.
- SHA-256 (manifest and re-hash agree): `6c6d2f48643435b16201f78718a8d45002b06a64b2c270c76bbb6cf831e4d81b`.
- Gates (all pass, `render/gate_audit.json`): duration 287.5 s; longest gap 0.79 s at (90.95, 91.74); silence 17.4% informational; wpm 145 (speech, at the 130–145 cap); linter 0; no flow/bullets; ambient/sound stem 17.0 LU below narration (−34.19 vs −17.2 LUFS); no blank run >1.0 s outside title/credits (2 fps scan, longest 1.0 s).
- Frame review: contact sheet `render/contact_final.png` (21 beats) plus full-res B05/B08/B11 and late-frame extracts at 118 s (B08) and 160 s (B11) inspected. B05: t₃ gold tail shade now visible above the normal grey shade, both shades bounded by their curves; dashed |x|=2 guides and tail probabilities legible. B08: “± language misleads” chip now sits below the axis, legible and crossed as intended; late frame confirms it. B11: χ²₁₀ range segment (3.25–20.48), mean-10 dot, and label all present and legible in the late frame (the 70% qa-frame catches them mid-animation). B00/B20 logos undistorted in the soft pill; B20 credits legible, including IMS2 adaptation attribution (Cetinkaya-Rundel & Hardin, OpenIntro, CC BY-SA 3.0, shared under the same licence), also present in `description.txt`. Crossed chips in B01/B10/B15/B16 are intentional corrections and remain partly readable as designed. No fraction-bar clipping, header clipping, or gated-answer leakage seen.
- Thumbnail: regenerated after the final build from settled B08 at 115.5 s; crop adjusted to exclude the clipped “support x ≥ 0” line. Title/subtitle and chi-square curves, all content wholly above the logo strip; non-spoiler (no predict answer).
- `beats.csv`: 22 rows (header + 21 beats), 11 fields each; `SLIDE_VIDEO_CROSSWALK.csv`: 23 rows, 5 fields each. Captions: 58 WebVTT cues, lines ≤42 chars. TTS: `avocado_v2:MAI_03`, speed 100 (fresh for this video).
- Fix history for this final: first final build was interrupted by a runtime restart during assembly (incomplete `final.mp4`, no moov atom) and was rerun cleanly; frame-review fixes applied before the rerun were B05 shade order (t₃ over normal), B08 chip moved below the axis, B11 range label/segment shown before the segment grows, and B06 scale 1.26→1.18 (its 0.6 s overrun removed).
- Known deck defects (already logged in `DECK_ISSUES.md`, deck not edited): F16 moments table silent for ν≤1 (mean does not exist, variance undefined); F31 “0.27=1/3.72” is equality only at rounded precision (exact 0.2690).

## Independent QA (2026-12-14 HKT) — VERDICT: FAIL

- Final checked: `render/final.mp4`, SHA-256 `6c6d2f48643435b16201f78718a8d45002b06a64b2c270c76bbb6cf831e4d81b` (re-hash matches manifest), duration 287.53 s, 1280×720, 30 fps, H.264/AAC, 7,679,157 bytes. Deck read in full on disk (`fs_slides/topics/W07/T7_4/content.tex`, 86 frames, title “t, chi-square and F distributions”, v1.4.1, RICH-DRAFT); all 27 SOURCE_LOCK hashes match the on-disk deck; deck not edited.
- **S1 — B10 “Symmetry guarantees no mean” (narration + on-screen header + captions).** Beats B10 first sentence, captions 02:13.300–02:17.583, header in `scenes/t7_4_video.py:386`, visible in `render/qa_frames/B10.png` and the contact sheet. As stated it is false: symmetry never guarantees that a mean fails to exist — symmetric t₃, t₅, t₁₀ all have mean 0 (deck F16 table; the video's own variance bars in the same beat). The Cauchy t₁ has no mean because its tails decay too slowly (E|T| = ∞, deck F17), not because it is symmetric. This is the exact trap the deck sets in F71 item 2 (“t₁ is symmetric about 0, so its mean is 0”) and refuses in F72 (“Symmetry alone never proves that a mean exists, and only integrability can prove such a claim”). Fix: reword header and first narration sentence (e.g. “Symmetry does not guarantee a mean” / “Heavy tails can kill the mean”), re-record B10, regenerate captions, re-render.
- **S2 — B08 χ²₂ density clipped, true geometry broken.** `plot()` clamps curve height with `min(y, y_max)` (`scenes/t7_4_video.py:151`); B08 passes y_max 0.30 while the χ²₂ density peaks at 0.5 at x = 0 (values.json), so the pink curve is drawn as a flat plateau from x ≈ 0 to ≈ 1.0 — visible in `qa_frames/B08.png` and in my own extract from the final at 118 s. The brief claims “True chi-square density curves”. Same clamp clips B09 F₁₀,₃₀ (peak 0.8728 vs y_max 0.85, ~2.6%, small flat top visible in `qa_frames/B09.png`) — S3 on its own, same root cause. Fix: raise y_max (B08 ≥ 0.55, B09 ≥ 0.90) and re-render.
- **S3 — B09 axis labels partly covered.** The “0” and “5” x-axis labels (y = −1.75) are half-hidden behind the two df chips (top edge −1.725) in `qa_frames/B09.png`. Move chips down or labels up.
- **S3 — wpm basis discrepancy (documentation only, gate passes either way).** Producer QA lists word count 560 (plain whitespace split) while `gate_audit.json` reports 575 words / 145 wpm. My recount confirms both: the gate tool's regex tokeniser splits 15 hyphenated tokens (chi-square ×4, twenty-nine, Ninety-seven, ninety-five ×2, upper-tail, off-peak ×2, two-sided ×2, thirty-two, One-sided) into two words each. On 237.6 s speech (287.5 − 49.9 s silence) that is 145.2 wpm tokenised vs 141.4 wpm plain-split — both inside 130–145, but 145 sits exactly at the cap and QA.md presents the two counts without reconciling them. Record one basis in future QA notes.
- **Verified PASS (independent re-checks).** Numbers recomputed from scratch with scipy against the deck CSVs: t tails beyond |2| 0.295/0.139/0.073, normal 0.046; t₀.₉₇₅ 12.71/2.57/2.23/2.04/1.96 (ν = 1/5/10/30/z), t₁₅ one-sided 1.753; t variances 3.00/1.67/1.25; χ²₁₀ central range 3.247–20.483, χ²₁₅ 6.262–27.488; F means 1.25/1.07, F₁₅,₁₅ crit 2.862; waits mean 4.8, s 1.6, SE 0.40, t = 2.00, p two-sided 0.064 / one-sided 0.032, CI μ 3.95–5.65, σ CI 1.18–2.48, F = 4.00, two-sided p 0.011, numpy ddof=0 sd 1.549, residuals sum 0 — all exact to displayed precision; values.json hash matches manifest (`1fcf3dfd…`). B15 console lines verbatim vs deck R/Python outputs. B18 reciprocal extension unanswered, correct option (“p stays equal”) present, not computed. Gated answers F70–F77 absent from script/beats/captions/scenes/description (zero hits for 2.571, 2.236, 2.093, 0.0285, 0.057, 3.17, 18.31, canteen, 0.4025). Five-clause contract F44/F80 not reproduced (Topic 1.4 HOLD untouched); no website link in description/captions/chapters/script (no `http`). One insight held throughout (denominator randomness). B05 tail shades bounded by their curves (t₃ gold over normal grey, labels 0.295/0.139/0.073/0.046); B08 “± language misleads” chip crossed and legible below the axis plus equation confirmed in my 118 s extract; B11 χ²₁₀ segment 3.25–20.48 with mean-10 dot confirmed in my 160 s extract; B04/B12 fraction bars clean; B20 credits legible with IMS2 attribution (Cetinkaya-Rundel & Hardin, OpenIntro, CC BY-SA 3.0) and share-alike, also in `description.txt`; thumbnail (B08 at 115.5 s) title/subtitle/curves/tagline all above the logo strip, non-spoiler. Captions 58 cues, last end 04:41.450, max line 42 chars. Beats 21 rows × 11 fields; crosswalk 22 data rows × 5 fields. Chapters match beats.
- **Gates re-run independently** (`tools_gate_audit.py T7_4_video`, fresh run reproduces `render/gate_audit.json` exactly): duration 287.5 s; longest gap 0.79 s at (90.95, 91.74), threshold 2.5 s; silence 49.9 s / 17.4% informational; wpm 145 (see basis note above); linter 0 hits ≥ 4 words; no flow/bullets (animate_move 33, easing 58); ambient/sound stem 17.0 LU below narration (−34.19 vs −17.2 LUFS, within 16–20 LU); blank scan 2 fps longest run outside title/credits 1.0 s, total 11.0 s; all five gates True.
- **Required before pass:** fix B10 wording (audio + header + captions) and B08/B09 plot y_max (plus B09 label/chip overlap), rebuild, and re-QA the changed beats on the new final (new SHA/duration).

## Fix — independent QA FAIL S1+S2+S3 (2026-12-14 HKT, producer)

- **S1 — B10 reworded (narration + on-screen header + captions).** New first sentence
  “Symmetry does not guarantee a mean”; full new narration (39 words): “Symmetry does
  not guarantee a mean. Cauchy tails decay too slowly; its average never settles.
  Symmetric t three, t five and t ten have mean zero. Variance shrinks: three, then one
  point six seven, then one point two five.” Deck basis: F16 table (t mean 0 if ν>1,
  undefined if ν≤1 — so t₃/t₅/t₁₀ have mean 0) and F17 (t₁ Cauchy has no mean because
  its tails decay too slowly, ∫|t|f(t) dt diverges, average never settles); this is the
  F71 item-2 trap refused in F72 (“Symmetry alone never proves that a mean exists, and
  only integrability can prove such a claim”). Header in `scenes/t7_4_video.py:386`
  changed to the same sentence; no other B10 visual changed (t₁ chip crossed, “average
  never settles”, variance bars 3.00/1.67/1.25).
- **B10 re-recorded only.** Stale `audio/B10.mp3` deleted; new B10 TTS only, voice
  `avocado_v2:MAI_03`, SHA-256 `9c437afcf28f755abd01e49bbac8a72f3eb070e94103a2a39ef0e943e0e6a404`,
  18.10 s. All other beat audio untouched. Beats retimed: B10 13.0→18.7 s; B11–B20 starts
  +5.7 s; total planned 287.5→293.2 s. `TIME_SCALES` B10 1.5→2.15 (animation 18.0/18.7 s).
  Captions regenerated (58 cues, lines ≤42 chars; B10 cues 02:13.300–02:31.950). Noted in
  `audio/SOURCE.md`.
- **WPM (gate basis note).** First fixed preview (B10 at speed 100, 16.72 s) measured
  **146 wpm and failed the gate** (584 tokenised words / 240.5 s speech). Slowing B10
  alone to speed 92 (audio 18.10 s) restored 145; preview re-run passed all gates, then
  final build. WPM basis, reconciling the independent-QA S3 note: the gate tool's regex
  tokeniser counts 584 words (splits 15 hyphenated tokens), plain whitespace split counts
  569 words — 584/241.6×60 = 145.0 wpm tokenised vs 569/241.6×60 = 141.3 wpm plain-split;
  both inside 130–145, and the gate figure is the tokenised **145, at the cap**.
- **S2 — plot y_max raised (no numbers changed).** B08 χ²: y_max 0.30→0.55 (χ²₂ peak 0.5
  = 91% of plot height, true geometry, no clamp). B09 F: y_max 0.85→0.95 (F₁₀,₃₀ peak
  0.8728 = 92% of plot height). **S3 — B09 labels/chips:** “0”/“5” labels −1.75→−1.62,
  df chips −2.15→−2.40 (chip top −1.975 vs label bottom ≈−1.79, clear gap).
- **No other numbers changed.** `values.json` SHA-256 unchanged
  `1fcf3dfd1cb8eb54321cb5d39cdf5ef65d8d3275ec47ab8629ca67fc87880729`;
  `verify/compute.py` passed in every build; only B10 narration/beats/scenes/audio and
  the B08/B09 plot geometry changed. No register/PROGRESS edit, no publish, no website
  link; Topic 1.4 HOLD untouched (F44/F80 still not reproduced; gated F70–F77 answers
  still absent).
- **Final build:** exit 0; silent render 294.6 s vs planned 293.2 s; final **293.23 s**,
  1280×720, 30 fps, H.264/AAC, 7,776,752 bytes. SHA-256 (manifest and re-hash agree):
  `0480fcfd2add4a1f9e8090c32fcddb4e9915325b36d4c4fda401eb015cf9adc4`.
- **Gates (all pass, `render/gate_audit.json`; fresh `tools_gate_audit.py` re-run
  reproduces it exactly):** duration 293.2 s; longest gap 0.83 s at (132.57, 133.39)
  (B09→B10 boundary); silence 51.6 s / 17.6% informational; wpm 145 (tokenised basis, at
  cap); linter 0 hits ≥4 words; no flow/bullets (animate_move 33, easing 58);
  ambient/sound stem 17.0 LU below narration (−34.2 vs −17.21 LUFS); blank scan (2 fps)
  longest run outside title/credits 1.0 s, total 10.5 s.
- **Frame review (final):** contact sheet `render/contact_final.png` (21 beats) plus
  full-res `render/qa_frames/B08.png`, `B09.png`, `B10.png` and late-frame extracts at
  118.0 s (B08), 132.0 s (B09, caught mid fade-out), 149.0 s (B10). B08: χ²₂ curve peaks
  at x=0 with a smooth descent, no flat plateau; χ²₅/χ²₁₀ rounded peaks; “± language
  misleads” chip crossed and legible below the axis; equation legible. B09: both F curves
  rounded peaks, no flat top; “0” and “5” fully clear of both df chips; both chips
  visible. B10: corrected header legible on one line; t₁ chip crossed; variance bars
  3.00/1.67/1.25. Fraction bars clean, no clipping: B04 at 60.5 s
  (T = Z/√(V/ν) = (X̄−μ)/(s/√n)), B12 at 175.0 s (t = (4.8−4.0)/(1.6/√16) = 2.00),
  B19 at 281.0 s (T = (X̄−μ)/(s/√n), ν = n−1). B00/B20 logos undistorted; B20 credits
  legible with IMS2 attribution. No header clipping or gated-answer leakage seen.
- **Thumbnail:** regenerated from settled B08 at 115.5 s (`verify/make_thumbnail.py`);
  title/subtitle/curves/tagline all above the logo strip; non-spoiler.
- **Build history:** first fixed preview build was interrupted by a runtime restart during
  the Manim render (no output produced) and was rerun cleanly; the rerun failed only the
  wpm gate (146, B10 at speed 100), B10 was re-recorded at speed 92, the preview re-run
  passed all gates, then the final build ran. Logs: `render/build_preview.log`,
  `render/build_final.log`.

## Independent re-QA (2026-12-14 HKT) — VERDICT: PASS

- Final checked: `render/final.mp4`, SHA-256 `0480fcfd2add4a1f9e8090c32fcddb4e9915325b36d4c4fda401eb015cf9adc4`
  (re-hash matches manifest and the task brief), duration 293.23 s, 1280×720, 30 fps,
  H.264/AAC, 7,776,752 bytes. (Path note: the video directory is
  `videos/videos/T7_4_video/` — double nesting under `videos/`; DECISIONS.md read at
  `videos/DECISIONS.md`.) Deck read on disk (`fs_slides/topics/W07/T7_4/content.tex`,
  86 frames); all 27 SOURCE_LOCK hashes match the on-disk deck; deck not edited.
  Frames below are my own fresh extracts from this final, not the producer's qa_frames.
- **S1 — PASS: B10 corrected wording, all three channels.** On-screen header in my
  extracts at 145.0 s and 149.0 s reads “Symmetry does not guarantee a mean” on one
  line (`scenes/t7_4_video.py:386`, identical string); the old false wording occurs
  nowhere in script/beats/captions/scenes. Narration (`beats.csv` = `script.md`
  verbatim, 39 words): “Symmetry does not guarantee a mean. Cauchy tails decay too
  slowly; its average never settles. Symmetric t three, t five and t ten have mean
  zero. Variance shrinks: three, then one point six seven, then one point two five.”
  Captions: 3 cues 02:13.300–02:31.950, text identical to the beats narration.
  Audio: `audio/B10.mp3` SHA-256 `9c437afc…a404` (matches fix note), 18.10 s, speed 92;
  envelope correlation 0.965 against the final-mix 133.3–152.0 s segment (mean −19.0 dB,
  max −1.8 dB, zero silences ≥0.3 s in the window) — the re-record is in the final.
  Limitation, stated not hidden: no ASR tool is installed in this environment (no
  whisper/faster-whisper), so spoken wording is verified by provenance + timing +
  envelope match, not by transcription. On screen: t₁ chip crossed (“t1 Cauchy: mean
  exists?”), “average never settles”, variance bars 3.00/1.67/1.25 labelled Var t3/t5/t10.
  Deck basis checked: F16 (t mean 0 if ν>1, undefined if ν≤1), F17 (t₁ Cauchy has no
  mean because its tails decay too slowly, ∫|t|f(t) dt diverges, average never settles;
  variances 3/1.67/1.25), F71 item 2 trap and F72 refusal (“Symmetry alone never proves
  that a mean exists, and only integrability can prove such a claim”). Correct.
- **S2 — PASS: B08/B09 true geometry restored.** Code: B08 y_max 0.30→0.55
  (`scenes/t7_4_video.py:351`), B09 y_max 0.85→0.95 (line 370); `plot()` clamps only at
  `min(y, y_max)`. `values.json` curve maxima (recomputed, scipy agrees): χ²₂ peak 0.5
  at x=0 (91% of 0.55), F₁₀,₃₀ peak 0.8728 at x=0.75 (92% of 0.95) — no clamping is
  mathematically possible. Frames: B08 at 115.5 s — pink χ²₂ curve descends smoothly
  from its peak at x=0; pixel scan of the plot band (y 190–470) gives top y
  222, 224, 228, 230, 234… strictly descending from the peak, no flat run at the peak
  (longest flat run 13 px is the tail near the axis); χ²₅/χ²₁₀ peaks rounded. B09 at
  129.0 s and 131.0 s — both F curves rounded peaks, no flat top (blue peak longest
  flat run 13 px at the apex = stroke rounding, versus the old ~200 px plateau).
  `values.json` SHA unchanged `1fcf3dfd…`; `verify/compute.py` re-run passes with the
  SHA unchanged.
- **S3 — PASS: B09 labels clear; wpm basis reconciled.** Labels “0”/“5” at y=−1.62,
  df chips at −2.40 (chip top −1.975 vs label bottom ≈−1.79); my 129 s and 131 s frames
  show both labels fully clear above both chips with a visible gap. WPM: gate
  tokeniser 584 words / 241.6 s speech = 145.0 wpm (at the cap); plain whitespace split
  569 words = 141.3 wpm; both inside 130–145, and the gate figure is the tokenised 145,
  as the fix note states. B10 is 39 words plain.
- **No regression (independent re-checks).** Fresh `tools_gate_audit.py T7_4_video`
  reproduces `render/gate_audit.json` exactly: duration 293.2 s; longest gap 0.83 s at
  (132.57, 133.39), threshold 2.5 s; silence 51.6 s / 17.6% informational; wpm 145;
  linter 0 hits ≥4 words; no flow/bullets (animate_move 33, easing 58); ambient/sound
  stem 17.0 LU below narration (−34.2 vs −17.21 LUFS); blank scan 2 fps longest run
  outside title/credits 1.0 s, total 10.5 s; all five gates True. Captions: 58 cues,
  max line 42 chars, last end 04:47.150 ≤ 293.23 s; all 19 spoken beats covered
  (6 raw string mismatches are hyphen line-breaks only, e.g. “chi- / square”). Fraction
  bars clean: B04 at 60.5 s (T = Z/√(V/ν) = (X̄−μ)/(s/√n)), B12 at 175.0 s
  (t = (4.8−4.0)/(1.6/√16) = 2.00, crit 2.131, p = 0.064). B20 credits at 290.0 s
  legible with IMS2 attribution (Cetinkaya-Rundel & Hardin, OpenIntro, CC BY-SA 3.0)
  and share-alike, also in `description.txt`; logos undistorted. Gated answers
  F70–F77 absent from script/beats/captions/scenes/description (zero hits for 2.571,
  2.236, 2.093, 0.0285, 0.057, 3.17, 18.31, canteen, 0.4025). No website link
  (no `http`/`www.` in script/beats/captions/description/chapters). Topic 1.4 HOLD
  untouched: no five-clause text in any video file; F44/F80 appear only in the
  crosswalk OMITTED row. Thumbnail (`render/thumbnail.png`, B08 at 115.5 s):
  title/subtitle/curves/tagline all above the logo strip, non-spoiler (no predict
  answer, no gated answer). Beats 21 rows × 11 fields; crosswalk 22 data rows ×
  5 fields; chapters match beats (B08 01:45, B09 01:59, B10 02:13).
- **Scope note.** This re-QA targeted S1/S2/S3 plus the listed no-regression checks; it
  does not re-audit every number in the video (the prior independent QA's full numeric
  recomputation stands, and `values.json` is byte-identical to that check). No
  register/PROGRESS edit, no publish, no website link; Topic 1.4 HOLD untouched.
