# QA — T2_2_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 258.0s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 2.2
- [x] captions cover narration, end<=duration: 47 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 238s / 258s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 480
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.2s at (166.51, 167.71); silence 19.3% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 43, 'rate_func_easing': 105}
- [x] GATE narration wpm (speech) 130-145: 144

## Manual review (resume-drain final, 2026-12-12)
- Final: render/final.mp4, 258.0s, 1280x720, 30fps, h264+aac,
  SHA-256 884539d63552ef9f5004d6d55f3ad408b7aedaf3c68d0df9e4f1395970a9dcbc
  (matches render/manifest.json output_sha256).
- Gates: duration 258.0s in 180-300; linter 0 hits; wpm (speech) 144 in
  130-145; longest gap 1.2s <= 2.5s; ambient/sound stem 17.0 LU below
  narration (-34.18 vs -17.21 LUFS, in 16-20); no flow/bullets
  (flow 0, bullets 0, arrows 0, fadein 0, transform 0; animate_move 43,
  easing 105). verify/compute.py PASS in build: 60x6=360, 6 problem cells,
  n 60/56/58/54, commute 45.45 (n=58) vs 40.63 kept, shift -4.81,
  sleep 6.91, zero-fill 6.45, faculty partition 13+13+11+10+7+6=60.
- Frames: contact sheet + qa_frames95 B00-B12 inspected. Defect found in
  preserved fix2 frames and fixed before this build: B08 "40.63 REJECTED"
  stamp was clipped at left edge and overlapped "45.45 on n = 58", seal
  hid the 8; stamp shrunk/repositioned, kept-mean and seal moved clear
  (verified in new B08 95% frame, all legible). B09 faculty partition
  narrowed (total width 11.4 -> 10.8) so Science segment/label sit inside
  frame; dashed total line at bar right edge is intentional.
- Deck-faithful: importing-is-a-claim insight; simulated generic
  chat/import/code labelled on screen, illustrative claim labelled,
  synthetic data labelled; air-quality variant (B10) posed unanswered,
  solution not computed in values.json; no website link, no gated answers.
- Crosswalk: SLIDE_VIDEO_CROSSWALK.csv covers all 79 deck frames + 2 EXT
  rows, verified current. description.txt verified against final values
  (40.63, 45.45, n=58), credits/TTS/synthetic labels present.
- Remaining S3 (non-blocking): B08 seal ring touches right edge of "58"
  (readable); B03/B06 pills slightly overlap code-window bottom border;
  B05 id/year mean captions small under crossing lines; caption timing
  beat-proportional; audio judged by metrics, no listening watch-through;
  TTS public-release decision pending Kan. Not published.
- Register/PROGRESS not edited by this producer.

## Independent QA (not producer, 2026-12-12) — PASS
- Identity/hash: render/final.mp4 SHA-256
  884539d63552ef9f5004d6d55f3ad408b7aedaf3c68d0df9e4f1395970a9dcbc
  = manifest output_sha256; values.json hash = manifest values_sha256;
  all 12 SOURCE_LOCK deck hashes re-verified against
  fs_slides/topics/W02/T2_2 (content.tex, both PDFs, metadata, data,
  expected values, R/Python code+outputs, both prompts).
- ffprobe: 258.000s, 1280x720, 30fps, h264 High yuv420p (7740 frames)
  + AAC-LC 48kHz mono, both streams 258.000s. Beats sum 258.0s.
- Gates reproduced independently (not read from gate_audit.json):
  duration 258 in 180-300; narration-stem silencedetect
  (-35dB, d=0.3) silence 49.8s/19.3%, longest gap outside
  title/predict/credits 1.20s at 166.51-167.71 (<=2.5); speech
  208.2s, 499 normalised words (480 whitespace tokens) = 143.8 ->
  144 wpm in 130-145; loudnorm narration -17.21 LUFS, sound stem
  -34.18 LUFS, ambient 17.0 LU below (16-20); scene grep
  flow/bullets/Arrow/FadeIn/Transform = 0/0/0/0/0, .animate 43.
- Anti-teleprompter: independent 4-gram check, narration (beats.csv)
  vs deck content.tex (LaTeX commands stripped, normalised):
  0 hits. One-insight deck faithfulness confirmed: importing is a
  claim; no new dataset/claim, no website link, no jamovi.
- Recompute from deck CSV (independent script, values.json not
  rewritten): 61 lines, 60x6=360 cells, 60 unique ids; 3 blank +
  1 unknown sleep, 2 commute -99 = 6 problem cells; n 60/56/58/54;
  commute total 2636, 2636/58=45.45 vs codes-kept 40.63, shift
  2(-99-45.45)/60=-4.81, range 5-91, median 45.5, sd 20.18; sleep
  386.8/56=6.91, zero-fill 6.45; id/year means 30.5/1.85; faculty
  13+13+11+10+7+6=60. All match values.json, deck expected values
  and verbatim Python output.
- Crosswalk/gated: 81 rows = 79 unique deck frames F1-F79 + 2 EXT,
  26 omitted-by-design incl. all exercise/answer/prompt-card/
  appendix frames. Air-quality variant posed unanswered in
  script/beats/captions/frames; values.json variant holds stated
  inputs only; no gated-solution numerals in script, beats,
  captions, scenes, values, description or chapters.
- Captions: 47 cues, 00:00:04.000-00:04:12.950 (<=258s), monotonic,
  max line 42 chars, normalised text exactly equals beats narration.
  Timing is beat-proportional (S3, producer-noted).
- Frames: fresh 95%-of-beat frames extracted from final.mp4
  (B00-B12) + B00 mid-title + thumbnail inspected, not only the
  preserved contact sheet (which predates the final). Simulated/
  illustrative/synthetic labels legible (B01/B03/B06/B08/B10);
  B04 n=56/58/54, B07 strip + shift formula, B08 40.63 REJECTED
  stamp fully in frame and 45.45 on n=58 legible, B09 partition
  inside frame, B10 unanswered with no solution, B11/B12 clean.
- S1: none. S2: none.
- S3 (non-blocking): B08 seal ring touches right edge of "58";
  B09 dashed total line crosses final "e" of Science label;
  B05 id/year mean captions small under crossing lines; B03/B06
  pills touch code-window bottom border; B00 title nearly faded
  by 95% of its 4s beat (mid-beat frame clean); thumbnail is a
  mid-animation strip with no topic/number hook; caption timing
  beat-proportional; audio judged by metrics/stems, no listening
  watch-through; TTS public-release decision pending Kan.
- Verdict: PASS (queue pending Kan release decision; not published).
  QA appended only; scenes/register/PROGRESS not edited.
