# QA — T2_3_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 280.0s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 2.3
- [x] captions cover narration, end<=duration: 45 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 252s / 280s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 488
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.72s at (204.59, 206.31); silence 21.2% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 45, 'rate_func_easing': 109}
- [x] GATE narration wpm (speech) 130-145: 137

## Manual review
Rebuild-full v5 (2026-12-12). Old build archived untouched as
T2_3_video_rejected_v1. Final 280.0s, 1280x720/30, 6,208,332 bytes,
SHA-256 f98c1974863a93ce30cbd912e15fdbafe1b09118900f4bd0d949015da3743133.
- [x] Exactly ONE insight (register): design, not gap size, decides the claim;
  randomisation breaks confounding. Stent/census/blocking/placebo/workflow omitted.
- [x] Gates: duration 280.0s (180-300); linter 0; wpm_speech 137 (130-145);
  longest gap 1.72s <=2.5 outside predict/title/credits; ambient stem 16.8 LU
  below narration (16-20); flow/bullets/Arrow/FadeIn calls 0.
- [x] Kinetic only: tokens self-sort, bars grow/merge under weights,
  confounder arrow-tokens launch (B06) and snap under assignment (B08),
  dice shuffle, gap bar swings +23 to about -10, tenfold crowd. No
  flowchart/checklist beats; stage cleared between acts; signposting labels
  (synthetic, lanes, licences) <=12 words per element.
- [x] Values only from verify/compute.py -> values.json against deck CSVs:
  app 50/43.8, lanes 80/90 + 20/30, composition 100/200 vs 30/130,
  weighted identity, synthetic-400 +23 / true -8 / randomised -9..-10.5 /
  strong share 75% vs 49-49.5%. Synthetic labelled on screen + narration.
- [x] B00 title 4s logo plate y=-1.15; B13 credits 5s logo plate y=+1.35;
  markers SOUND_DESIGN/LOGO_OVERLAY/NO_LOGO_OUTRO present; no website link
  (grep NO_URL in script/description/beats/scene).
- [x] Frame QA: contact_sheet + qa_frames inspected incl. late frames
  B01/B03/B08/B09/B10 (end states clean, stamp legible, logo overlays in
  place). Fixes during production: beat durations retimed to measured TTS
  (B10/B11 overflow, B04 tail gap), TTS regenerated slower (wpm 146->137),
  TIME_SCALES per beat (animation within ~2s of every beat), exact scaled
  token counts B03, drawn dice (glyph missing), dark stamp fill, header
  fade before B07 token rain.
- Defects/notes (S3): build environment lost latex + Latin Modern fonts
  mid-production; equations rendered as Liberation Serif text with proper
  symbols (½, ≈, −, ×) instead of MathTex, serif standard preserved.
  Mid-beat QA frames show sequential reveals in progress (by design).
  Caption sync beat-proportional. TTS public-release licence pending Kan.
  No publication; register/PROGRESS untouched.

## Independent QA (not producer, 2026-12-12) — PASS (pending release decision)
- Hash/ffprobe: render/final.mp4 SHA-256
  f98c1974863a93ce30cbd912e15fdbafe1b09118900f4bd0d949015da3743133
  (= claim/manifest), 6,208,332 B, 280.033s, 1280x720 h264 30fps,
  AAC 48kHz mono. Deck 2.3 source-lock hashes re-verified unchanged
  (content.tex/main.pdf/main-selfstudy.pdf/metadata.json); values.json
  hash = manifest.
- Gates re-run read-only (tools_gate_audit.py): duration 280.0,
  linter 0, wpm_speech 137 (504 words), longest gap 1.72s at
  204.59-206.31 (<=2.5 outside predict/title/credits), ambient
  -34.19 vs narration -17.37 LUFS = 16.8 LU below (16-20),
  flow/bullets/Arrow/FadeIn/Transform 0, animate 45, easing 109,
  no long on-screen strings. Independent silencedetect (-40dB)
  corroborates longest outside gap 1.71s.
- Recompute (read-only, deck CSVs/outputs): app lanes 80/90, 20/30,
  overall 100/200=50% vs 57/130=43.8%, strong share 50% vs 23.1%,
  weighted identity 0.5(80)+0.5(20)=50, (30/130)90+(100/130)30=43.85;
  synthetic-400 self-chosen 68 vs 45 (+23), true -8, strong share
  75%; randomised -9 (R, 49.5% strong) / -10.5 (Python, 49%) from
  deck outputs/design_claims_{r,python}.txt. All match narration,
  frames and values.json. Synthetic labelled on screen + narration.
- Insight/crosswalk/gated: one insight (design, not gap size, decides
  claim; randomisation breaks confounding; Simpson reversal B01-B06,
  sampling-vs-assignment licences B10). Crosswalk B01-B12 + omissions
  consistent with deck fs23 labels present in content.tex; B11 variant
  posed unanswered. No gated-answer/omitted terms (mentor/stent/
  placebo/blocking/bus/pavement) in script/beats/captions/scene;
  no URL in script/description/beats/scene.
- Captions/audio: 45 cues, 4.000-274.950s, max line 42 chars, text =
  beats narration modulo line-break hyphen joins (non-users x2,
  twenty-three). Markers SOUND_DESIGN/LOGO_OVERLAY/NO_LOGO_OUTRO
  present; final loudness -18.40 LUFS, TP -1.39.
- Frames: contact sheet + independently extracted beat-end frames
  (B00-B13, final.mp4) inspected: end states clean/legible, no
  overlap/clipping, logo plates B00/B13, stamp + caveats B09,
  two licences B10. Mid-beat contact frames show reveals in progress.
- S1: none. S2: none.
- S3: producer QA automated block word count 488 / speech 252s
  inconsistent with gate_audit/beats (504 words, speech ~220.8s);
  gate values themselves verified correct. Concatenated-beats 4-gram
  check yields one cross-beat artifact "apart from chance the"
  (B08 end + B09 start); per-beat linter = 0 as claimed. B07
  "synthetic 400" header fades before beat end (labelled earlier +
  narration). Thumbnail sparse (prep arrow + dice). Liberation Serif
  equations (no latex) as producer noted. Caption sync
  beat-proportional. TTS public-release licence pending Kan; no
  publication. Scenes/register/PROGRESS not edited by this QA.
