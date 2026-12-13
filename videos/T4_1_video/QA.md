# QA — T4_1_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 287.1s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 4.1
- [x] captions cover narration, end<=duration: 45 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 268s / 287s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 507
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 0.93s at (103.28, 104.21); silence 17.3% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 45, 'rate_func_easing': 95}
- [x] GATE narration wpm (speech) 130-145: 133

## Manual review
Producer frame review 2026-12-13 (preview + final contact sheets, late frames
B04/B09): title/credits logo plates undistorted (y=-1.15/+1.35), synthetic/
schematic/illustrative/simulated signposts legible, boxes/panels/pair-grid
readable, bottom caption zone clear. Fixes applied and re-rendered: axis unit
collision removed, B04 overlap shade made translucent with IQR/range label
moved off tick labels, 59.1% token resized. One insight only; EXTENSION
visuals flagged in crosswalk; gated exercise data/answers not read; B12
schematic variant posed unanswered. TTS speed 89 (speed 86 gave 129 wpm,
below gate; 89 gives 133). Independent QA still required before
QA_PASSED_PENDING_RELEASE; no publication authorised; register/PROGRESS
not edited by producer.

## Independent QA — 2026-12-13 HKT — PASS

Reviewer independent of producer; scenes/register/PROGRESS not edited.
Verdict: **PASS** (QA_PASSED_PENDING_RELEASE candidate; no publication
authorised by this review). S1: none. S2: none. S3: notes below only.

- Hash/ffprobe: `render/final.mp4` sha256
  `51c589145d2881abb916014d0ca8c2bcddd7aa662b6863a0c4d5066471236681`
  matches manifest/claim (`51c58914…`); 287.133s, 1280x720 h264 30fps,
  AAC 48kHz mono, 7,477,248 bytes. Values sha256 matches manifest.
- Source lock: deck 4.1 v1.4.1, no HOLD; all four locked hashes
  (content.tex, main.pdf, main-selfstudy.pdf, metadata.json) re-hashed
  in `fs_slides/topics/W04/T4_1/` and match SOURCE_LOCK.json/manifest.
- Recompute (independent, from deck CSVs, exercise CSV not read):
  A/B/C n=15; medians 63/67/61, Q1/Q3 61/68, 62.5/71.5, 55/63;
  IQR 7/9/8; ranges 19/42/16; means 63.67/66.67/59.80;
  SD (n-1) 5.83/10.59/5.12; B fences 49/85, outlier 43 only,
  85 on fence not flagged; hist [40,50) counts A 0,3,9,3,0 /
  B 1,1,9,2,2 / C 0,6,9,0,0, right-closed B 1,3,7,3,1;
  B beats A 132 wins + 2 ties /225 = 0.5911 (59.1%);
  counterexample both mean/median 60, quartiles 50/70, range 40-80,
  SD 12.47 vs 15.35. All script/on-screen numbers agree.
- Crosswalk/gated: 15 beat rows + 10 OMITTED rows; 75 labelled deck
  frames all accounted for (49 used in beats, rest OMITTED incl.
  county/faceting, prompt card/appendix, pred4/ex1/ex2/31/32 gated,
  plus 5 unlabelled stop/answer frames omitted). EXTENSION visuals
  flagged (12 rows); B12 schematic variant posed unanswered, not
  computed; no gated data/answers, website link or jamovi in
  script/beats/captions/description/scenes. Significance/causal
  wording appears only as the illustrative claim being refused (B11/B13).
- Captions: 45 cues, 4.000-282.050s (<= duration), max line 42 chars,
  normalised caption text exactly equals beats narration (531 tokens).
- 4-gram linter (independent): narration vs deck content.tex,
  raw and LaTeX-stripped normalisation, 0 hits of >=4 words — matches claim.
- Audio/gates: gate_audit longest narration gap 0.93s at
  103.28-104.21 (<=2.5s), silence 17.3% informational; final-mix
  silencedetect (-45dB) finds only head/tail, ambient carries pauses.
  Loudness re-measured: narration -17.15 LUFS, sound stem -34.20 LUFS,
  i.e. 17.1 LU below narration — matches claim; mixed -18.13 LUFS.
  WPM 133 on the gate's speech definition (525 words / 237.5s
  non-silence); incl. pauses over 268.3s of beat MP3s it is ~117,
  definitional note only, gate as specified passes (130-145).
  Static heuristics re-grepped: flow/bullets/Arrow/FadeIn/Transform 0.
- Frames: contact sheet, qa_frames B04/B09, thumbnail, plus fresh
  late-beat frames extracted from final.mp4 at 2/24/43/62/84/103/123/
  141/166/189/214/240/259/281/286s. Settled states legible, no
  collisions/clipping, bottom caption zone clear, synthetic/
  simulated/illustrative/schematic/unanswered signposts present,
  logo plates undistorted, pair grid (225, gold=B wins) and
  identical-box dots read correctly. One insight (highest median !=
  separation; centre+spread+shape+overlap on common scales) held.
- S3 notes (non-blocking, no re-render required): thumbnail logo
  plate partly occludes the 40-90 axis tick labels; B04 settled
  "gap 4" label sits close under the title (readable, no overlap);
  mid-beat qa_frames B04/B09 are dimmer than settled states, so
  late frames were used for the visual verdict.
