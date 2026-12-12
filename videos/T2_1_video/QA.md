# QA — T2_1_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 270.4s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 2.1
- [x] captions cover narration, end<=duration: 41 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 253s / 270s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 485
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.12s at (114.5, 115.61); silence 17.9% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 75, 'rate_func_easing': 157}
- [x] GATE narration wpm (speech) 130-145: 131

## Manual review
(preview frames + final contact sheet inspected, 2026-12-12)
Final: `render/final.mp4` 270.43s (4:30), 1280x720, 30fps, 6,305,035 bytes,
SHA-256 `1d089d901e64997dcc6981c3da80acf6c12b248d665daa88b626e1e1bb5b1f3c`.
Preview 270.4s 854x480. Silent render 271.9s vs planned 270.4s
(frame-rounding waits; assembly rescales to planned duration).
Ambient/sound stem 16.9 LU below narration (narration -17.31 LUFS, sound
stem -34.20 LUFS; gate 16-20), sidechain-ducked, synthesized only; final
mix -18.34 LUFS, true peak -1.34 dBTP.
- [x] Exactly ONE insight: the grain (what one row represents) decides every
      count/share/mean denominator. Encoding/file-format beats cut per reaudit.
- [x] Mystery hook (minority/majority/both), predict B02, duplicated-row trap
      B07, harder air-station variant B10 posed unanswered (inputs only),
      takeaway B11. No gated exercise answers.
- [x] Deck-faithful, slight extension only (mystery framing, row-split motif),
      flagged EXTENSION in SLIDE_VIDEO_CROSSWALK.csv; other deck frames
      "not covered (video focus)". Numbers only from values.json via
      verify/compute.py (36/80=45% vs 132/200=66%, mean 2.5, Arts
      21.7%->23.0%, 60x6=360, 3->9 rows, 180 rows/177 marks); source-lock
      deck hashes re-verified against deck files.
- [x] Declutter: title B00 + credits B12 with soft pill logo plate, stage
      cleared between acts, signposting headers, serif/MathTex, synthetic
      labels on screen and in narration.
- [x] No website link student-facing (grep verified description/script/
      beats/scene); credits FlippedStat + Department of Statistics and Data
      Science, CUHK. No publication.
- [x] Motion fills beats: final beat actuals within 1.6s of beat durations
      (largest tail B07 1.52s); no frozen tails, no flowchart/bullets.

## Defects found in preview inspection and fixed before final
1. B09 equations/box collided with long grid; box solid green occluding text
   -> grid shifted left, equations right, stroke-only box widened to label.
2. B03 highlights solid, hiding cells -> stroke-only Create highlights.
3. B06 share fills slid in unclipped -> stretch-grow anchored at track edge.
4. B10 hollow dots rendered solid coral -> fill reset; hollow rings read.
5. B07 13-dot sequential hop overran beat; B05/B06/B08/B09 7-10s frozen
   tails -> group hop, slower morphs, counting/pulse motion, TIME_SCALES
   retuned from measured beat actuals.
6. New MathTex failed (no latex binary) -> serif Text label; Tex/text caches
   seeded preview->media_final; no stale module dirs (only t2_1_video,
   silent 270.7s verified before rerun).
7. First final assembly interrupted by runtime restart (partial final.mp4);
   silent complete, final build rerun EXIT:0, all gates True.

## Remaining S3
TTS public-release licence/decision pending Kan; audio judged by metrics not
listening; caption timing beat-proportional; "Latin Modern Roman" font
warning with pango fallback serif as seen in frames; chapter labels internal.

## Independent QA verdict 2026-12-12 — FAIL (1 S2 layout collision; no S1)
Independent reviewer (not producer). Automated section above preserved as-is.
Fresh evidence, not producer claims:
- ffprobe/hash: final.mp4 270.433s, 1280x720, 30fps, h264 + AAC mono
  48kHz, 6,305,035 bytes, SHA-256
  1d089d901e64997dcc6981c3da80acf6c12b248d665daa88b626e1e1bb5b1f3c
  (matches manifest/QA claim). Deck source-lock hashes re-verified against
  fs_slides/topics/W02/T2_1 (content.tex/main.pdf/main-selfstudy.pdf/
  metadata.json all match); values.json SHA matches manifest.
- Gate audit rerun (tools_gate_audit.py, read-only): identical to stored
  gate_audit.json — 270.4s, 485 words, 131 wpm, longest gap 1.12s at
  114.5-115.61s (<=2.5), linter 0, flow/bullets 0, all gates true.
- Numbers recomputed independently from deck CSVs + expected-values file:
  clinic patients 20/24/18/12/6=80, visit rows 20/48/54/48/30=200,
  frequent 36/80=45% vs 132/200=66%, mean 200/80=2.5; survey 60x6=360,
  Arts 13/60=21.7% -> 14/61=23.0%; reshape 3x3=9, 60x3=180 rows,
  180-3=177 marks. All match values.json and deck fs21-16/17/20/25.
  One insight (data grain) holds; encoding/format material excluded.
- Crosswalk: 83 rows; all 80 labelled deck frames + 1 unlabelled figure
  accounted for, titles match content.tex, 63 rows "not covered (video
  focus)"; 2 EXTENSION rows flagged (mystery framing/row-split motif;
  B10 air-station harder variant posed unanswered — no 96/91 answer in
  narration, captions, script, description or scene strings).
- Paraphrase: own 4-gram check of beats narration vs stripped deck
  content.tex (8,290 deck words) = 0 hits.
- Captions: 41 cues, word-for-word equal to beats narration (485 words),
  monotonic, max line 42 chars, last cue ends 265.35s <= duration.
  Timing is beat-proportional (S3, producer-noted).
- Audio (metrics, not listening): narration -17.31 LUFS, sound stem
  -34.20 LUFS = 16.9 LU below (gate 16-20), final mix -18.34 LUFS,
  true peak -1.34 dBTP. Final-mix silencedetect (-35dB/0.3s): only
  0-0.93s title, two ~0.32s dips (144.4s, 179.3s), 269.5-270.4s tail —
  ambient carries pauses.
- Frames: extracted own mid+late frames for every beat B00-B12 (26 frames
  at 50%/88% of each beat) and viewed all. Serif/MathTex, signposting
  headers, synthetic labels, soft-pill logo plate on title/credits, stage
  decluttered between acts, no website link anywhere student-facing
  (grep: description/script/beats/captions/scene clean).

### S2 (must fix + rerender + targeted re-QA)
1. B01 late (~22.8s) and B02 mid/late (32.9s/38.6s, i.e. the whole predict
   beat): the axis label "visits per patient" overlaps the bottom line
   ("Minority, majority — or both?" / "Pause. Commit to an answer.") —
   glyphs collide across "majority"/"Commit". Both lines stay readable,
   but it is a persistent text-on-text collision in the hook+predict.
   Fix: fade/shift the axis label when the bottom line rises, or move the
   bottom line down; then rerender and re-QA B01/B02 frames + hash/gates.

### S3 (non-blocking)
- B03 column headers "commute satisfaction" touch with no visible gap.
- B02 "?" token transiently occludes the "24" bar label mid-arc.
- B08 late: long grid + equation right-shifted, left half of frame empty.
- B09 header/"3 marks missing" stack is tight (no overlap at full res);
  "mean denominator: 177" renders in a sans fallback unlike the serif
  elsewhere (producer-noted Latin Modern Roman warning).
- Caption timing beat-proportional; TTS public-release licence/decision
  still pending Kan; audio judged by metrics, not listening; no human
  watch-through/phone playback check.

Verdict: FAIL on the S2 collision only. Content, numbers, gates, audio
metrics, captions, crosswalk and paraphrase all PASS. Producer to fix,
rerender, update hash/manifest/QA, and request targeted re-QA of B01/B02.
Register/PROGRESS/scenes not edited by this reviewer.

## S2 fix applied by producer 2026-12-12 (awaiting targeted re-QA; verdict above preserved)
- Fix (scenes/t2_1_video.py, B01 only): the axis label "visits per patient"
  now fades out in the same 1.1s animation in which the bottom line
  "Minority, majority — or both?" rises, and stays out through the B02
  predict beat ("Pause. Commit to an answer."). Tick labels 1-5 remain.
  Same run_time, so beat timing unchanged; no narration/content change.
- TTS/content unchanged: sha256 of beats.csv, script.md, audio/B01-B11.mp3
  and captions/en.vtt verified identical before/after the rerender.
- Rerender: `.venv/bin/python build_video.py T2_1_video --quality final`
  from ~/workspace/flippedstat/videos, EXIT:0, all 13 automated checks
  True (log: render/build_final_s2fix.log).
- New final.mp4: 270.400s, 1280x720, 30fps, h264 + AAC mono 48kHz,
  6,294,030 bytes, SHA-256
  98bd4ad59163397953c37f93c2875a265cfcd95158296eacd6a5c89d6acbb341
  (manifest.json updated by build; supersedes 1d089d90.../6,305,035 bytes).
- Gates (render/gate_audit.json): duration_180_300, no_unnatural_gap_le2s
  (longest gap 1.12s at 114.5-115.61s), linter_zero (0 hits),
  no_flow_bullets (flow/bullets 0) all true; 485 words, 131 wpm;
  narration -17.31 LUFS, sound stem -34.20 LUFS (16.9 LU below).
- Frame evidence (viewed at full res): render/qa_frames/s2fix_22.8s.png
  (B01 late), s2fix_32.9s.png and s2fix_38.6s.png (B02 mid/late) — axis
  label absent, bottom lines fully clear of ticks/other text, no
  text-on-text collision. Contact sheet regenerated from the new final
  (26 tiles, B00-B12 at 50%/88%, 1281x2160, render/contact_sheet.png);
  late qa_frames Bxxb.png refreshed from the new final.
- Register/PROGRESS not edited. Targeted independent re-QA of B01/B02
  still required before this FAIL can be cleared.

## Independent targeted re-QA 2026-12-12 — PASS (S2 cleared; prior FAIL preserved above)
Independent reviewer (not producer), targeted scope only: the B01/B02 axis-label
collision, hash/ffprobe/gates, title/credits spot beats, and the
narration/captions-unchanged claim. Fresh evidence, not producer claims:
- Hash/ffprobe: `render/final.mp4` SHA-256
  98bd4ad59163397953c37f93c2875a265cfcd95158296eacd6a5c89d6acbb341,
  6,294,030 bytes, 270.400s, 1280x720, 30fps, h264 + AAC mono 48kHz —
  matches the producer's stated new final and `render/manifest.json`
  (`output_sha256`, duration 270.4s). Superseded 1d089d90... final is gone.
- Gate audit rerun read-only (`tools_gate_audit.py T2_1_video`): output
  identical to stored `render/gate_audit.json` — 270.4s, 485 words,
  131 wpm, longest gap 1.12s at 114.5-115.61s (<=2.5), linter 0 hits,
  flow/bullets 0, narration -17.31 LUFS / sound stem -34.20 LUFS
  (16.9 LU below), all four gates true.
- Frames extracted independently from the new final (not producer
  qa_frames) and viewed at full res: 22.8s (B01 late), 32.9s and 38.6s
  (B02 mid/late). The axis label "visits per patient" is absent in all
  three; tick labels 1-5 remain; "Minority, majority — or both?" and
  "Pause. Commit to an answer." are fully clear of ticks and all other
  text — no text-on-text collision. Transition spot-checks at
  19.0/20.5/21.5s show the label fading as the question rises, with no
  persistent overlap. The S2 is fixed.
- Spot beats: title at 2.0s and credits at 267.5s viewed — soft-pill logo
  plate, FlippedStat / Department of Statistics and Data Science, CUHK,
  no website link, no collisions. Regenerated contact sheet (B00-B12)
  scanned: no new collisions introduced elsewhere; the axis label's
  return in B04/B05 sits clear of other text as before.
- Narration/captions unchanged (spot-check, consistent with claim):
  beats.csv and script.md mtimes 2026-12-11 19:21 UTC and audio/B01-B11.mp3
  19:18-19:19 UTC, all predating the 23:28 UTC rerender (SHA-256 beats.csv
  faf3b1ae..., script.md 630837cc...). Captions were regenerated by the
  build (mtime 23:28 UTC, SHA-256 8c15086a...) but content matches the
  prior QA exactly: 41 cues, 485 words word-for-word equal to the
  unchanged beats narration, monotonic, max line 42 chars, last cue ends
  265.35s <= 270.4s. No pre-fix caption hash is on record, so byte-identity
  rests on these content metrics rather than a stored hash.

### Remaining S3 (non-blocking, unchanged from prior QA)
- B02 "?" token still transiently occludes the "24" bar label mid-arc
  (visible at 32.9s); B03 header touch, B08 empty left half, B09 tight
  stack/sans fallback, beat-proportional caption timing, TTS
  public-release licence/decision pending Kan, audio judged by metrics
  not listening, no human watch-through/phone playback check.

Verdict: PASS. The sole S2 from the independent QA above is cleared on the
98bd4ad5... final; content, numbers, gates, captions and audio metrics were
already PASS and are unchanged within this targeted scope.
Register/PROGRESS/scenes not edited by this reviewer.
