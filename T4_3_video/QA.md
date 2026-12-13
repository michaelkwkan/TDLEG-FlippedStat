# QA — T4_3_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 286.4s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 4.3
- [x] captions cover narration, end<=duration: 46 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 264s / 286s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 497
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.39s at (260.68, 262.07); silence 18.8% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 53, 'rate_func_easing': 94}
- [x] GATE narration wpm (speech) 130-145: 133

## Manual review
Frame-by-frame contact-sheet inspection (preview + final qa_frames + end-of-beat frames):
- B00 title 4s, logo plate y=-1.15 undistorted; B13 credits 5s, logo y=+1.35.
- Preview defects fixed before final: B01 shade occluded dots/labels (opacity),
  B01/B09 centre labels colliding, B02 queue/pause overlap, B03 log-mean label
  over count 14, B08 step label over colony endpoint.
- Final settled frames: no occlusions or clipped text; signposts (SYNTHETIC /
  PREDICT FIRST / SIMULATED GENERIC / ILLUSTRATIVE CLAIM / UNANSWERED) legible;
  serif type throughout; B03 migration, B04 reciprocal flip, B07 c-gap morph
  settle inside frame.
- Values spot-checked against deck: mean 34.09, median 28.55, 30/40 below 40,
  max 176.5, log hist 3,5,8,14,7,2,0,1, log mean/median 1.4413/1.4556,
  ln mean 3.3186, +0.301/doubling, +0.1 -> x1.259 (+25.9%), returns zeros 4/24,
  c gaps 2.004/1.041/0.301, colony log2 steps 1, GM 27.62 < median 28.55 <
  AM 34.09, back-median 28.548, sd divisors 0.6340/0.6260.
- Gates (final): duration 286.4s (180-300), silent render 286.3s = planned,
  wpm_speech 133 (130-145), longest gap 1.39s (<=2.5), linter 0 hits,
  ambient 16.9 LU below narration (16-20), no flow/bullets, 1280x720 30fps.
- Crosswalk covers all 89 deck frames (beat rows + OMITTED exercises/gated
  answers/appendix/county illustration); EXTENSION B11 flagged, posed
  unanswered; gated answers not used.
- No website link, no publication. Register/PROGRESS not edited (parent-owned).
Verdict: QA_PASSED_PENDING_RELEASE.

## Independent QA (2026-12-13) — FAIL
Verifier re-extracted mid/end frames from render/final.mp4 (not only the
supplied contact sheets), recomputed from deck CSVs, and re-ran gate checks
independently. Scenes/register/PROGRESS not edited.

Verified PASS items:
- Hash/ffprobe: final.mp4 sha256 3a031e6d2b9d4a180ca29f303bb86cc3c101f0763c6e1195196c295cea8f9a15
  matches manifest; 286.400s, 1280x720, 30fps, 8592 frames, h264+aac 48kHz mono.
- Source lock: deck 4.3 v1.4.1 hashes (content.tex/main.pdf/main-selfstudy.pdf/
  metadata.json) all match on-disk deck; 89 frames confirmed; no HOLD.
- Recompute from deck synthetic CSVs: n=40, mean 34.085->34.09, median 28.55,
  30/40 below 40, max 176.5, log10 mean 1.4413, log median 1.4556, ln mean
  3.3186, GM 27.62, back-median 28.548, hist income 10,20,7,1,1,0,0,0,1,
  hist log 3,5,8,14,7,2,0,1, recip 0.0057/0.1408, sd(ln) 0.6340/0.6260,
  returns n=24 zeros=4, c gaps 2.004/1.041/0.301, colony log2 1.585..5.585
  steps exactly 1, 10^0.1=1.2589 (+25.9%), log10(2)=0.3010. All match
  values.json and deck outputs/*.txt.
- Crosswalk: all 89 deck frames accounted for (beat rows + OMITTED);
  gated F59-F70 exercises/answers not used (gated numbers 52.30/1.6021/
  6.10/37.25 etc. absent from script/beats/scenes/captions/description);
  B11 doubling variant EXTENSION, posed unanswered, no solution leaked.
- Captions: 46 cues, max line 42 chars, monotonic, 4.000-281.350s within
  duration, token-identical to beats narration (514 tokens).
- Audio/gates: narration stem silence 53.71s, speech 232.69s, longest gap
  outside title/predict/credits 1.39s at 260.68-262.07 (<=2.5); narration
  -17.28 LUFS, sound stem -34.20 LUFS, ambient 16.9 LU below (16-20);
  final -18.30 LUFS, TP -0.98. WPM 133 by gate tokenisation (514 tokens).
- 4-gram linter: 0 narration hits vs deck content.tex (independent rerun).
  No flow/bullets/FadeIn/Transform/Arrow in scenes; .animate x53.
- Frames: settled beats legible, signposts present (SYNTHETIC/PREDICT FIRST/
  SIMULATED GENERIC/ILLUSTRATIVE CLAIM/UNANSWERED), logo plates undistorted,
  thumbnail clean.

Findings:
- S1: none.
- S2 (FAIL): B11 histogram draws the zero-count log bin (count 0, correctly
  labelled 0 in B03) as a visible bar ~75% the height of the count-1 bar
  (scene h=max(0.18, n*0.24)). The silhouette therefore asserts households
  in an empty bin, in the beat asking viewers to judge histogram shape.
  Fix: zero-height (or baseline tick only) for n=0, re-render, re-QA.
- S3: B07 c=0.1 stage label "c = 0.1" sits inside the coral gap bar in
  same-colour text (low contrast/occluded) until the c=1 morph.
- S3: B08 "3k" label is crossed by the x-axis; "steps of exactly +1"
  touches the 48k endpoint/label.
- S3: B03 dots complete migration to log positions while axis still reads
  0-160; tick labels swap only afterwards (intermediate misread risk).
- S3: B06 console lines are abbreviated ("log10 mean=1.4413 med=1.4556"),
  not verbatim deck output lines as brief/crosswalk claim; values correct.
- S3: WPM gate depends on hyphen-splitting tokenisation (514 tokens=133wpm;
  497 whitespace words=128wpm). Gate tool is consistent series-wide, but
  QA.md "word count: 497" beside "133 wpm" should state the basis.
- S3: Crosswalk lists F63 under both B12 and OMITTED (scope sentence used,
  exercise omitted) — annotate rather than double-count.

Verdict: FAIL (S2 B11 zero-bin bar). All numeric/audio/caption/gated gates
pass; fix B11 bar height (and ideally S3 label items in same re-render),
then independent re-QA of changed beats + hash/gates.

## Fix (2026-12-13) — S2 B11 zero-bin bar + crosswalk F63
- B11 scene: bar height `h = n * 0.24` (was `max(0.18, n * 0.24)`); zero-count
  bin (hist_log 3,5,8,14,7,2,0,1) now renders as a 0.04-unit baseline tick
  only, no visible bar. No narration/beats/captions change (--skip-tts).
- Crosswalk: F63 removed from B12 deck_frame ("F1, F52"); F63 remains only in
  OMITTED (exercises gated; scope sentence echoed in B12 takeaway, as that row
  already notes). All 89 deck frames still accounted for; F63 listed once.
- Rebuilt preview + final via build_video.py T4_3_video --skip-tts; all
  automated checks/gates pass in both (duration 286.4s, wpm_speech 133,
  longest gap 1.39s, linter 0 hits, ambient 16.9 LU below narration,
  no flow/bullets, 1280x720 30fps final).
- B11 settled frame inspected in preview and final qa_frames/B11.png
  (255.37s): zero bin is a baseline tick, clearly below the count-1 bar;
  silhouette 3,5,8,14,7,2,0,1 reads correctly. No other beat changed.
- New final.mp4 sha256
  55f3964a0845b8c7a63aa8880f54e4b781663ed90de1295f4477f2b87af7ff38
  (manifest matches); preview.mp4 sha256
  ff034fee16ebe095328f699d6cf67bfc129d1e99140294a9b0b7740918281ff2.
- Independent FAIL verdict above preserved; S3 items not addressed (minimal
  fix scope). Register/PROGRESS not edited. Awaiting independent re-QA.

## Independent re-QA (2026-12-13) — PASS (S2 fix verified)
Targeted re-QA of the B11 zero-bin fix only; prior FAIL verdict above
preserved unchanged. Scenes/register/PROGRESS not edited by verifier.
Frames re-extracted from render/final.mp4 (248s, 255.37s, 260s), not
only supplied qa_frames.

- Hash/ffprobe: final.mp4 sha256
  55f3964a0845b8c7a63aa8880f54e4b781663ed90de1295f4477f2b87af7ff38
  matches manifest output_sha256 and the fix note; preview.mp4
  ff034fee16ebe095328f699d6cf67bfc129d1e99140294a9b0b7740918281ff2
  also matches. 286.400s, 1280x720, 30fps, 8592 frames, h264 + aac
  48kHz mono. values.json sha256 matches manifest; SOURCE_LOCK deck
  hashes match manifest deck_sha256 (deck 4.3 v1.4.1, no HOLD).
- B11 S2 fix CONFIRMED: scene h = n * 0.24 with 0.04-unit baseline tick
  for n=0. Settled frames show silhouette 3,5,8,14,7,2,0,1 with the
  zero bin as a baseline tick only. Pixel-measured bar heights at
  255.37s: 65,109,175,304,153,45,5,22 px (~21.7px per count; zero bin
  5px tick vs 22px count-1 bar) — proportional, no phantom bar.
  UNANSWERED signpost, x2 token, shape?/centre?/geometric? legible,
  no occlusion/clipping; EXTENSION posed unanswered, no solution.
- Gates (gate_audit.json, cross-checked): duration 286.4s (180-300),
  wpm_speech 133 (130-145; 514 hyphen-split tokens, 497 whitespace
  words — basis as noted in prior S3), longest gap 1.39s at
  260.68-262.07 (<=2.5), linter 0 hits, ambient 16.9 LU below narration
  (16-20; narration -17.28 LUFS, sound stem -34.20 LUFS), no
  flow/bullets/FadeIn/Transform/Arrow, .animate x53. All gate flags true.
- Narration unchanged: beats.csv/script.md predate the fix render;
  narration metrics identical to prior FAIL audit (silence 53.7s,
  speech/gap/LUFS/wpm/duration all same); --skip-tts consistent.
- Captions: 46 cues, 4.000-281.350s within duration, max line 42 chars,
  token-identical to beats narration (514/514 hyphen-split tokens).
- Crosswalk: F63 now appears once, only in OMITTED; B12 deck_frame is
  "F1, F52". All 89 deck frames accounted for (89 unique F1-F89, none
  missing; F1/F12/F13/F52 legitimately referenced twice as
  title/extension scheme). hist_log 3,5,8,14,7,2,0,1 sums to 40.
- Residual S3 (non-blocking, from prior FAIL, not in minimal fix scope):
  B07 c=0.1 same-colour label, B08 "3k" axis crossing, B03 axis-swap
  timing, B06 abbreviated console lines, WPM tokenisation basis, and
  beats.csv B12 deck_frame still lists F63 (crosswalk itself fixed).

Verdict: PASS — S2 B11 zero-bin bar fixed and verified in the rendered
final; hash/gates/captions/crosswalk/narration all pass. Prior FAIL
preserved above for the record. QA_PASSED_PENDING_RELEASE (public
release remains Kan's decision; register/PROGRESS parent-owned).
