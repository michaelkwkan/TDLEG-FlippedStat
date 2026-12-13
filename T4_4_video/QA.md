# QA — T4_4_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 279.8s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 4.4
- [x] captions cover narration, end<=duration: 51 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 259s / 280s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 501
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.18s at (145.74, 146.92); silence 18.5% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 41, 'rate_func_easing': 85}
- [x] GATE narration wpm (speech) 130-145: 139

## Manual review
Frame-by-frame contact-sheet inspection (preview + final qa_frames + settled
end-of-beat frames):
- B00 title 4s, logo plate y=-1.15 undistorted; B14 credits 5s, logo y=+1.35.
- Preview defects fixed before final: B03 pie sectors displaced (Sector
  move_to -> shift by centre) and slice labels colliding; B06 task-token text
  clipped (pill tokens); B08/B10 base labels clipped at axis (moved inside);
  B12 question token overlapping header and guess tokens in caption zone;
  B01 unit label overlapping zero tick. Final defect fixed + re-rendered:
  B03 Congestion label overlapping side notes; B08 base label crossed by line.
- Final settled frames: no occlusions or clipped text; signposts (SYNTHETIC /
  PREDICT FIRST / SIMULATED GENERIC / ILLUSTRATIVE CLAIM / UNANSWERED) legible;
  serif type throughout; bars grow from zero, pie angles sweep, radius trap
  swells and is crossed, index lines draw and rescale under rebasing.
- Values spot-checked against deck: n=400, shares 42.0/29.5/21.0/5.5/2.0,
  top two 71.5, angles 151.2/106.2/75.6/19.8/7.2 (sum 360), overslept gaps
  30.6 vs 55.8 degrees, area 25->100 honest r x2/area x4 vs trap r x4/area x16,
  fee index 100/102.5/107.5/112.5/115, enrolment 100/98.75/95/92.5/90,
  gap 25 points, rebased x0.930 to 93.0/95.3/100/104.7/107.0, library
  visits 125 vs downloads 200, ratio 42.0/21.0=2.0, fee +15% / enrolment -10%,
  Python float artefact 75.60000000000001 reported as 75.6.
- Gates (final): duration 279.8s (180-300), silent render 280.4s vs planned
  279.8s, wpm_speech 139 by gate tokenisation (529 tokens; 501 whitespace
  words), longest gap 1.18s (<=2.5), linter 0 hits, ambient 17.1 LU below
  narration (16-20), no flow/bullets, 1280x720 30fps, sha256
  b2b11aae0e87e7cfd607d463f856f7f63bd0a60dddee7279e87136b426672326.
- Crosswalk covers all 80 deck frames (beat rows F1-F60 + F66 scope sentence
  echoed in B13; OMITTED F61-F65/F67 exercises, F68-F73 gated answers,
  F74 prompt card, F75-F80 copy-ready appendix); EXTENSION B12 rebase-to-2026
  flagged, posed unanswered; gated answers not used.
- Fresh TTS speed 93 (speed 86 measured 122 wpm, below gate; regenerated).
- No website link, no publication. Register/PROGRESS not edited (parent-owned).
Verdict: QA_PASSED_PENDING_RELEASE (producer QA; independent QA pending).


## Independent QA (2026-12-13 HKT) — FAIL
Verifier did not edit scenes/register/PROGRESS. Fresh frames extracted from
render/final.mp4 (mid-beat + end-0.4s per beat), not producer contact sheets.

Verified claims:
- Hash/encoding: final.mp4 sha256
  b2b11aae0e87e7cfd607d463f856f7f63bd0a60dddee7279e87136b426672326 matches
  manifest/claim; ffprobe 279.800s, H.264 High yuv420p 1280x720 30fps
  (8394 frames), AAC-LC 48kHz mono, 6,624,134 bytes. Deck source-lock hashes
  (content.tex/main.pdf/main-selfstudy.pdf/metadata.json) all match deck 4.4
  on disk; values.json sha matches manifest.
- Recompute (independent, from counts/series): n=400, shares
  42.0/29.5/21.0/5.5/2.0 (sum 100), angles 151.2/106.2/75.6/19.8/7.2
  (sum 360), top-two 71.5, ratio 42/21=2.0, angle gaps 30.6 vs 55.8,
  area 25->100 honest r x2/area x4 vs trap r x4/area x16, fee index
  100/102.5/107.5/112.5/115, enrolment 100/98.75/95/92.5/90, gap 25 points,
  fee +15%/enrolment -10%, rebase x0.930 to 93.0/95.3/100/104.7/107.0,
  library 125 vs 200. All match values.json/on-screen/script.
- Gates/audio: duration 279.8 in 180-300; silencedetect (-35dB) longest gap
  outside title/predict/credits 1.18s at 145.74-146.92 (<=2.5); narration
  -17.06 LUFS, sound stem -34.19 LUFS, ambient 17.13 LU below (16-20);
  final mix -18.08 LUFS, TP -1.30. WPM ~139-141 depending on tokenisation/
  silence threshold (501 whitespace words, 529-530 split tokens), in 130-145.
  No flow/bullets/Arrow/FadeIn/Transform calls in scene (only "workflow"
  comment); easing present. No jamovi/URL.
- Captions: 51 cues, 4.000-274.750s, monotonic non-overlapping, max line
  42 chars, text equals narration except hyphen line-break "square-/check".
- Crosswalk/gated: all 80 deck frames accounted (beat rows + OMITTED
  F61-F65/F67 exercises, F68-F73 gated answers, F74-F80 prompt appendix;
  F66 scope sentence echoed in B13, its exercise question not used).
  B12 rebase-to-2026 is EXTENSION, posed unanswered, no solution shown.
  No gated-answer distinctive values/wording in script/captions/description.
- Anti-teleprompter 4-gram: independent tokenisation vs deck content.tex
  gives 0 hits at 4, 5 and 6 grams. Claim linter0 verified.

Defects:
- S1: none (no wrong numbers, no gated leakage, no encoding failure).
- S2: B03 settled frame "Overslept 75.6°" label is clipped at the left
  frame edge (initial O cut off). Producer claim "no occlusions or clipped
  text" does not hold for the shipped final.
- S3: B04 "most accurate -> least" overlapped by the area step bar;
  B05 "trap" letter a obscured by the crossing X; B08 brace line crosses
  "25 points"; B12 x-axis cuts across the three guess tokens and
  "gap survives?"/"ratios fixed?" text spills outside its circles;
  B07 check badge overlaps console border; caption hyphen split
  "square-/check"; render/qa_end + contact_sheet_end are stale preview
  artefacts (20:14) vs final (20:44), and producer QA "speech 259s" line is
  inconsistent with gate silence 51.9s (non-silent ~228s).

Verdict: FAIL (S2 visual clipping; fix B03 label position, ideally S3
occlusions too, re-render, then re-QA). All numeric/audio/caption/gated/
crosswalk gates pass.

## Fix round (2026-12-13 HKT, producer; independent FAIL above preserved)
- Scene-only edits, no narration/script/caption change (`--skip-tts`):
  B03 pie centre x -2.6 -> -2.25, "Overslept 75.6°" label x -5.85 -> -5.50
  (Connections label recentred) — S2 left-edge clipping fixed, label fully
  inside frame and clear of the pie in final settled frame (63s).
  S3 also fixed: B04 "most accurate -> least" moved below ladder steps
  (-0.8, -0.28); B05 "trap" label raised above circle centre (y 1.05),
  clear of crossing X; B07 check seal moved inside console (5.9, -1.55);
  B08 gap brace x 4.35 -> 4.22 and "25 points" x 5.15 -> 5.40 (no line
  through text, incl. "enrolment 90"); B12 guess tokens enlarged r 0.64 ->
  0.75, lowered to y -2.68 (below x-axis, text inside circles, sway dy 0.04).
  Not addressed (non-scene S3): caption hyphen split "square-/check",
  stale qa_end/contact_sheet_end artefacts, producer "speech 259s" line.
- Rebuilt preview then final via build_video.py T4_4_video
  (--quality preview/final --skip-tts, .venv python); all 13 build QA
  checks True both times. Final: 279.83s, 1280x720 30fps H.264 + AAC,
  6,621,322 bytes, sha256
  58138254d6691560863531cb7af53e5d731f8890f5166eb9fcbf071344d0df40
  (manifest matches). Gates: wpm_speech 139, longest gap 1.18s
  (145.74-146.92), linter 0 hits, ambient 17.1 LU below narration,
  no flow/bullets.
- Settled frames inspected from preview (B03/B04/B05/B07/B08/B12) and
  final (B03 63s, B08 166s): Overslept label fully visible; S3 overlaps
  above resolved.
- Register/PROGRESS not edited (parent-owned). Awaiting independent re-QA;
  verdict above remains FAIL until then.

## Independent re-QA (2026-12-13 HKT) — PASS
Targeted re-QA of S2 fix only; prior FAIL above preserved. Verifier did not
edit scenes/register/PROGRESS. Fresh frames extracted from render/final.mp4,
not producer contact sheets.

- Hash/encoding: final.mp4 sha256
  58138254d6691560863531cb7af53e5d731f8890f5166eb9fcbf071344d0df40 matches
  manifest output_sha256 and producer fix claim; 6,621,322 bytes. ffprobe:
  279.833s container (audio 279.800s), H.264 High yuv420p 1280x720 30fps,
  8395 frames counted, AAC-LC 48kHz mono. values.json sha256
  b9f7feef... matches manifest.
- B03 S2 fixed: fresh frames at 55/60/63/64.0s — "Overslept 75.6°" fully
  inside frame with clear left margin, no clipping, clear of pie and of
  "Weather 19.8°"; all five slice labels legible (151.2/106.2/75.6/19.8/7.2),
  side notes unobscured.
- S3 spot-checks (settled frames): B04 84.0s "most accurate -> least" below
  ladder, unobscured; B05 103.5s "trap" clear of crossing X; B07 145.5s
  check seal inside console border; B08 166.0s brace clear of "25 points"
  and "enrolment 90"; B12 254.5s guess tokens below x-axis, text inside
  circles. Remaining non-scene S3 unchanged: caption hyphen split
  "square-/check", stale qa_end/contact_sheet_end artefacts, producer
  "speech 259s" line — none blocking.
- Narration unchanged: per-beat TTS mp3s and script.md predate fix round
  (untouched mtimes); captions regenerated by build but content identical
  to beats narration (529 normalised words, equal). Captions: 51 cues,
  4.000-274.750s, monotonic non-overlapping, max line 42 chars.
- Gates: gate_audit.json all true — duration 279.8s (180-300),
  wpm_speech 139 (130-145), longest gap 1.18s at 145.74-146.92 (<=2.5),
  linter 0 hits, ambient 17.1 LU below narration (16-20), no
  flow/bullets/Arrow/FadeIn/Transform in scene. Final mix loudnorm
  -18.08 LUFS, TP -1.18; silencedetect (-35dB) on final mix shows no
  gap >0.96s (outro). No jamovi/URL in script/captions/description.

Verdict: PASS (S2 B03 clipping fixed; S3 scene occlusions resolved;
numeric/audio/caption/gated/crosswalk results from prior independent QA
stand, narration/captions unchanged). Pending Kan release decision;
register/PROGRESS parent-owned, not edited.
