# QA — T3_4_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 271.5s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 3.4
- [x] captions cover narration, end<=duration: 42 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 243s / 272s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 490
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.62s at (131.88, 133.5); silence 20.7% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 77, 'rate_func_easing': 155}
- [x] GATE narration wpm (speech) 130-145: 140

## Manual review
Producer manual review (v5 rebuild, 2026-12-12): preview contact sheet and
final qa_frames (70%) + qa_frames95 (95%) for B00-B13 inspected; thumbnail
inspected. Fixes across rebuilds: beats retimed to measured TTS (planned
271.5s, silent 272.3s, beat actuals within 0.4s), TIME_SCALES per beat,
B01 percentile-label/token overlap, B05 equation position, B06 whisker label
off the fence line, B09 fence/zoom label spacing, B10 range bracket and SD
bar opacity after become-shrink, sequential label swap in B10.
Final: 271.53s 1280x720 30fps H.264/AAC 48kHz, 6,344,806 bytes,
SHA-256 f9c51bd3d4cb4afa08200a50b9c6074f793858e8c3fc445ae144de382a2ba2c3.
Gates: duration 180-300 pass; linter 0; wpm_speech 140 (130-145); longest
narration gap 1.62s outside predict/title/credits (<=2.5); ambient stem
17.0 LU below narration (16-20); flow/bullets/Arrow/FadeIn/Transform calls 0;
no on-screen string >12 words.
Content: ONE insight (five positions built by a named convention; fences flag,
never delete; label flips by convention). Values only from verify/compute.py
-> values.json: conventions 2.25/2.5/2.75 and 6.75/6.5/6.25, median 4; box
example 2/5/7/9.25/25, IQR 4.25, fences -1.375/15.625, whiskers 2/11;
journeys medians 37.5/51, IQR 3.5/11.25 (x3.2), flagged 55/78; sleep fences
8.9625 vs 9.025 around 9.0; robustness range 23->10, SD 5.86->2.98, median
and IQR unchanged. Illustrative synthetic/synthetic labels on screen and in
narration; B11 slide-25 variant posed unanswered, not computed; gated
exercises/answers untouched; no website link, no jamovi (grep clean);
title B00 4s logo plate y=-1.15, credits B13 5s y=+1.35; serif signposting.
Crosswalk: 14 beat rows + omitted groups accounting for all 91 deck frames,
EXTENSION items flagged. Pre-v5 archived at videos/T3_4_video_rejected_v1/.
Deck identity note: deck 3.4 is "Position and the boxplot"; "Measures of
spread" is Topic 3.5 — built to deck 3.4, mismatch flagged to parent.
NOT checked: human watch-through with audio, phone playback, screen reader,
TTS public-release licence, independent QA (producer QA only; register/
PROGRESS not edited per task). Remaining S3: B09 zoom label sits close to the
zoom fence ticks; B05 Q3 token label dense against its landmark label;
thumbnail logo strip covers the axis unit label; caption cue timing is
beat-proportional. No publication.


## Independent QA (2026-12-12, separate reviewer) — PASS
- Identity/hash/ffprobe: deck 3.4 "Position and the boxplot" (metadata.json;
  not 3.5 "Measures of spread"); all 4 SOURCE_LOCK hashes match deck on disk.
  final.mp4 SHA-256 f9c51bd3d4cb4afa08200a50b9c6074f793858e8c3fc445ae144de382a2ba2c3
  (= manifest), 6,344,806 bytes, 271.533s, 1280x720, 30fps, H.264 + AAC
  48kHz mono; planned/beats 271.5s, 14 contiguous beats B00-B13.
- Recompute: verify/compute.py rerun in /tmp (live values.json untouched) ->
  byte-identical values.json (sha 34f58108...). Independent spot formulas:
  conventions Q1 2.25/2.5/2.75, Q3 6.75/6.5/6.25, median 4; box 2/5/7/9.25/25,
  IQR 4.25, fences -1.375/15.625, whiskers 2/11; journeys medians 37.5/51,
  IQR 3.5/11.25 (ratio 3.214), middle halves apart (39.25<46.5), flagged 55/78;
  sleep inclusive fence 8.9625 < 9.0 < R-hinge fence 9.025 (hinges independently
  6.4/7.45 from sorted n=56) — convention label flip correct; robustness range
  23->10, sample SD 5.864->2.980, median 7/IQR 4.25 unchanged. All narration
  numbers match deck frames cited.
- Crosswalk/gated: 14 beat rows + 8 OMITTED rows, 91 unique deck frames =
  all 91 labels in content.tex, none missing/extra; 8 rows EXTENSION-flagged.
  Exercises/answers (fs34-55..58) omitted, not read for content; B11 slide-25
  variant posed as questions only, no computed answer shown or narrated;
  predict beats B01/B02 answered later from deck concept frames as intended.
  No jamovi, no website link (grep clean); synthetic/illustrative labels on
  B05-B07/B09/B10 frames and in B05/B07/B09 narration; B08 schematic dots labelled.
- Gates/audio/captions: duration 180-300 pass; own 4-gram linter narration vs
  content.tex = 0 hits (also 5/6-gram 0); scene grep flow/bullets/Arrow/FadeIn/
  Transform = 0, no on-screen string >12 words. Words 490 whitespace / 502
  hyphen-split (gate) / 503 normalised; speech (non-silence) 215.3s ->
  140 wpm (130-145); per-beat TTS mp3 sum 243.2s vs beat padding incl. B02
  predict pause. Longest ordinary narration gap 1.62s (131.88-133.5, <=2.5;
  longer gaps only title/predict/credits), silencedetect spot-confirmed.
  Loudnorm: narration -17.16 LUFS, sound stem -34.20 LUFS = 17.0 LU below
  (16-20); final -18.21 LUFS, TP -1.33. Captions: 42 cues, max line 42 chars,
  monotonic, 4.00-266.45s, normalised text identical to narration.
- Frames: contact sheets (70%/95%) B00-B13 + thumbnail inspected; 12 frames
  re-extracted from final.mp4 match qa_frames/qa_frames95 exactly (mean diff
  0.0). Construction legible: percentile segments 25/25/25/15/10, sliding
  convention markers with median fixed, box/fences/whiskers, journey boxes,
  sleep fence flip with zoom, range/SD shrink with IQR fixed, takeaway/credits.
- S1: none. S2: none.
- S3 (non-blocking): B06 "fence -1.375" and "Q1 5" labels overlap slightly;
  B05 Q3 token text 9.25 wider than its token (label above clear); B09
  "inclusive fence 8.9625" starts over the box edge and zoom ticks strike the
  zoom label (all values still readable); B08/B11 carry no synthetic label
  (continuation of labelled example); thumbnail logo strip covers axis unit
  label; caption timing beat-proportional, not word-level; B09 narration
  "Positive exemplars G1 and G2" is deck-internal jargon for a public viewer.
- Not checked: human watch-through with audio, phone playback, screen reader,
  TTS public-release licence. No publication; scenes/register/PROGRESS untouched.
- Verdict: PASS (pending Kan release decision).
