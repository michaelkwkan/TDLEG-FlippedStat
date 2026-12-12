# QA — T2_5_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 261.7s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 2.5
- [x] captions cover narration, end<=duration: 44 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 241s / 262s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 479
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.05s at (99.03, 100.08); silence 17.9% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 2, 'animate_move': 51, 'rate_func_easing': 143}
- [x] GATE narration wpm (speech) 130-145: 137

## Manual review
### v5 rebuild — manual review (preview + final frames)
- [x] Exactly ONE insight (measurement mechanism): shifted centre, scatter
  tightens around wrong value, RMSE floor. 1936, other bias types, dropout,
  AI test set, wording, workflow and exercises omitted (crosswalk rows).
- [x] B00 title 4s logo plate y=-1.15; B14 credits 5s logo plate y=+1.35;
  markers SOUND_DESIGN/LOGO_OVERLAY/NO_LOGO_OUTRO present; no website link
  anywhere (narration, screen, description).
- [x] Kinetic beats throughout: tokens travel calibration shifts, arc to the
  mean, rain/contract around displaced centre, stream through sensor gate,
  variance bar shrinks, points travel RMSE curves. No flowchart/checklist
  beats (flow/bullets/Arrow/FadeIn counts 0 in gate audit).
- [x] Decluttered slate stage, DejaVu Serif signposting, θ/θ̂/µg/m³ symbols,
  synthetic/schematic labels on screen and in narration (B01/B03/B05/B07/
  B09/B10); bottom caption zone clear in all qa_frames.
- [x] Values only from verify/compute.py -> values.json (sensor 17/29/41,
  mean bias +9, RMSE 0.058->0.030 floor, unbiased 0.005 at n=10,000);
  EXTENSION visuals flagged in crosswalk, no new numbers/claims.
- [x] No gated answers: B12 variant (bias 0.04) posed unanswered, not
  computed in verify/compute.py or shown on screen.
- [x] Preview defects found and fixed: filled target rings, variance/bias²
  label collision, perfect-label collision, sans fallback (Latin Modern
  Roman absent -> DejaVu Serif), beat pads causing 2.76s gap (durations
  retimed to TTS), B13 gold-on-gold token text, B10 label on dashed line.
- NOT checked: human full watch-through with audio, phone playback, screen
  reader, TTS licence for public release. Status: QA_PASSED_PENDING_RELEASE
  (no publication authorised).

## Independent QA (2026-12-12, not producer) — PASS (S3 only; no S1/S2)

Method: sha256 + ffprobe of render/final.mp4; own ffmpeg frame extractions
from final.mp4 at 29 timestamps across B00-B14 (incl. beat ends) plus
contact_sheet_final.png; independent recomputation (not verify/compute.py
rerun, to avoid rewriting values.json); deck content.tex read for cited
frames fs25-03/04/05/10/11/14/15, fs25-mse/18/19/20,
fs25-predict-bias-types, fs25-predict-exercises; narration-stem silence
analysis (10 ms windows); ebur128 loudness on narration/sound stems;
own 4-gram linter (narration vs deck content.tex). Scenes/register/PROGRESS
not edited by this QA.

- Hash/ffprobe: sha256 dbb64780a568ea2bf74ed61e9a9c346dc1c976561942eab9c942ab988fc6b6a2
  matches claim/manifest; 261.733 s (claim 261.7), 1280x720, 30 fps h264,
  AAC 48 kHz mono, 5,952,970 bytes. Beats B00-B14 contiguous, sum 261.7 s.
  Deck source-lock hashes (content.tex/main.pdf/main-selfstudy.pdf/
  metadata.json) re-verified identical to SOURCE_LOCK.json/manifest.
- Recompute: recorded = 1.2*true+5 gives 17/29/41 for true 10/20/30,
  shifts +7/+9/+11, means 29 vs 20, mean bias +9, 10,000 readings at true
  20 average 29. RMSE = sqrt(0.25/n + b^2): b=0.03 gives 0.058310 at
  n=100 (shown 0.058), 0.030004 at n=1,000,000 (shown 0.030, floor 0.03
  never crossed); unbiased 0.005000 at n=10,000. All match values.json
  exactly and deck fs25-10/11/19/20. One insight only (measurement bias /
  RMSE floor); 1936, other bias types, dropout, AI, wording, workflow
  omitted per crosswalk (15 OMITTED rows; remaining deck labels covered
  by the crosswalk's range/wildcard rows). EXTENSION visuals (gauge/stream,
  schematic cluster, wrench, decimal tokens) flagged, no new numbers.
- Gates: anti-teleprompter 4-gram linter independently 0 hits (491
  hyphen-normalised narration words vs deck; even concatenated cross-beat
  check = 0). Scene heuristics: flow/bullets/Arrow/FadeIn = 0,
  .animate = 51. Longest narration gap outside predict/title/credits
  reproduced exactly: 1.05 s at 99.03-100.08 s (<=2.5 s gate; predict
  pause 32.8-36.3 s excluded as designed). WPM: 137 reproduced as
  491 words / 215.0 s speech (261.7-46.7 gate silence); whitespace count
  is 479 (134 wpm) — either way inside 130-145 (see S3 count note).
- Audio/captions: narration stem -17.2 LUFS, sound-design stem -34.2 LUFS
  (ebur128), i.e. ambient/sound 17.0 LU below narration as claimed;
  markers SOUND_DESIGN/LOGO_OVERLAY/NO_LOGO_OUTRO present. Captions:
  44 cues, 4.000-256.650 s, max line 42 chars, normalised text identical
  to beats narration, no overlaps. No website link in
  script/beats/captions/description/frames; synthetic/schematic labels on
  screen (B01/B03/B05/B07/B09/B10) and in narration (invented/synthetic).
- Gated: B12 poses bias 0.04, n 400->10,000, "RMSE below 0.04?" exactly as
  deck fs25-predict-exercises, unanswered on screen/narration/captions;
  exercise answers (fs25-40 values) absent from script/beats/captions/
  scenes/values.json (pose only). No other gated answers used.
- Frames: title/credits logo plates clean; sensor 20->29, calibration
  17/29/41, mean +9 bracket, displaced cluster, bias/MSE equations,
  RMSE curves to 0.030 floor / unbiased 0.005, precisely-wrong trap,
  unanswered variant and takeaway all legible, bottom caption zone clear,
  no clipping at frame edges.

- S1: none. No wrong number, gated leak, broken gate or deck contradiction.
- S2: none.
- S3 (minor, non-blocking): theta-hat combining circumflex renders small,
  inside the top of theta (B06/B08 equations) — distinguishable from plain
  theta at 720p full frame and narration says "theta-hat", but easy to
  miss on a phone; enlarge/raise hat opportunistically. B01 "true level"
  final letter tucks under the sensor-box edge; B06 sub-labels
  "process centre"/"average over repetitions" touch with no gap; B10
  "keeps falling to 0" is crossed by the curve at the 0 and the 0.005
  token floats above (not on) the curve point — all readable, meaning
  carried by narration. Producer/gate word count 490 vs 479 whitespace /
  491 hyphen-normalised (wpm gate passes under any count). Caption timing
  is beat-proportional, not word-timed. Audio judged by metrics/stems, not
  listening; human watch-through, phone playback and TTS public-release
  licence still pending; not published.

Verdict: PASS. All producer claims (261.7 s, sha dbb64780..., linter 0,
137 wpm, gap 1.05 s, ambient 17 LU, measurement-bias/RMSE-floor insight)
independently verified; remaining items are S3 polish/pending-release
notes above.
