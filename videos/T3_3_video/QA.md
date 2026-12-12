# QA — T3_3_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 260.7s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 3.3
- [x] captions cover narration, end<=duration: 42 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 229s / 261s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 455
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 2.15s at (253.55, 255.7); silence 23.1% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 70, 'rate_func_easing': 136}
- [x] GATE narration wpm (speech) 130-145: 142

## Manual review
Producer frame review 2026-12-12 (contact_sheet_final.png + beat-end frames):
title/credits logo plates clean; signposts unclipped; B04 drag tracks legible,
median fixed at 7 while mean chases to 11.17; B06 staggered centre labels
readable; B08 assay tokens separated; B09 weighted formula inside frame;
B10 removed: 0 clear; B11 variant unanswered. Defects fixed across preview/
final iterations: clipped signposts, hook-question ghost in predict, assay
token crowding, weighted-formula clipping, wrong carried signpost in B03.
Residual: silent render 261.8s vs planned 260.7s on the completing build
(manim partial-cache reuse after runtime restarts; a clean-cache render
measured 260.6s); build stretches uniformly to 260.7s final, gates pass.
Independent QA still required before QA_PASSED_PENDING_RELEASE.

## Independent QA (2026-12-12, not producer) — FAIL (fixable S2 visual collisions; content/gates pass)

Method: sha256 + ffprobe of render/final.mp4; own frame extraction at 70%
and 95% of every beat B00-B13 plus boundary frames (79.5, 192.3, 214.5,
240.9s); independent recomputation from deck W03/T3_3 data CSVs vs
values.json and T3_3_v14_expected_values.txt; SOURCE_LOCK hash re-check;
caption parse vs beats narration; ffmpeg loudnorm on narration/sound/
mixed/final; narration RMS gap scan; 4-gram narration vs deck content.tex
(LaTeX-stripped); crosswalk vs all deck frame labels/titles; grep for
links/jamovi/gated solutions. Scenes/register/PROGRESS not edited.

Verified pass:
- Media: 260.733s, 1280x720, 30fps h264 + AAC 48kHz mono, 6,352,216 bytes,
  sha256 5cc0d7ea78114fb91d8510291cba96c327a82b9480ebd10c5aaf29539f7e1356
  (matches claim 5cc0d7ea/manifest; values.json sha 1de62773... matches).
  Beats B00-B13 sum 260.7s; hook starts 4.0s, predict B02; render segments
  match beat durations exactly.
- Numbers recomputed independently: commute 13 rows/1 missing/n=12, total
  390, mean 32.5, median 27.5, 1-trimmed 29.7, mode MTR 7, six at/below
  median, Excel TRIMMEAN 10% excludes floor(1.2)=1 -> rounded to 0; halls
  weighted 6.7 vs unweighted 7.0 (totals 1300/375, n=250); assays mean 47.6,
  trimmed 46.0; small 1,2,3,3,5,6,7,9 mean 4.5/median 4/mode 3; sensitivity
  base sum 74, x12=11/25/45/60 -> mean 7.083/8.25/9.917/11.167, median 7 at
  every point (mean/median drag as claimed); districts mean 61.65, trimmed
  44.0, median 39, largest 360. All match values.json/narration/screen and
  deck expected values. All 4 SOURCE_LOCK hashes match current deck 3.3.
- Insight/gated: one insight (mean balances totals vs median splits counts)
  carried B01 hook -> B02 predict -> B04 drag -> B05 mechanism -> B12
  takeaway; trimmed/weighted/mode supporting only. B11 district-doubling
  posed unanswered; doubled centres absent from script/beats/captions/
  scenes/values (grep clean), as are exercise answers, website link, jamovi.
  Synthetic/illustrative labels on screen and in narration throughout.
- Crosswalk: 24 rows (14 beats + 10 OMITTED), 73 of 76 deck frames
  dispositioned, all cited labels exist, EXTENSION visuals (drag, 1/12
  chips, total blocks, trim brackets, posed doubling) justified, no new
  numbers. Gaps under S3 below.
- Captions: 42 cues, monotonic, 4.000-255.650s within duration, max line
  42 chars, caption words identical to beats narration (normalised).
- Audio/gates: narration -17.13 LUFS, sound stem -34.19 LUFS (17.06 LU
  below, claim 17.1), mixed -18.12, final -18.17 LUFS, true peak -1.41 dBTP;
  ambient carries pauses (mixed -45dB longest internal silence 0.2s).
  Longest narration gap outside predict/outro 2.15s at 253.55-255.70
  (independent RMS scan agrees; other internal gaps <=1.95s; 5.15s predict
  pause by design). WPM 142 on gate tokens (474 hyphen-split / ~200.5s
  speech; 136 on 455 whitespace words) — both in 130-145. Anti-teleprompter:
  0 shared 4-grams narration vs deck content.tex (independent recount).
  Static heuristics flow/bullets/FadeIn/Transform/Arrow = 0 in scene.
- Beat sync / silent-drift caveat: build log confirms silent render 261.8s
  vs planned 260.7s, final setpts=PTS*0.995925 uniform compression. No
  material desync in the delivered file: 70%/95% frames show the correct
  beat throughout, B11 signpost is in by 214.5s (start 213.5) and B11 stage
  is faded out by 240.9s (B12 start 239.9). Caveat benign as delivered.
- Frames otherwise: title/credits logo plates clean, serif signposting,
  B03 balance/median/mode, B05 x-bar formula + 1/12 chips, B06 staggered
  centre labels, B07 total blocks, B08 trimmed 46.0, B10 removed: 0,
  B11 unanswered — all legible at 720p, no clipping at frame edges.

Findings:
- S1: none. No wrong numbers, no gated-answer leakage, no link, labels present.
- S2 (must fix before QA_PASSED_PENDING_RELEASE): B04 end state — "no
  ceiling on the mean" is placed on the same line as "added value x12" and
  the two labels strike through each other (text-on-text at 79.5s and at
  95%/80.71s; persists through the sway to beat end). Fix: fade/move
  "added value x12" before the ceiling label enters, or offset vertically.
- S2: B09 — "combined 6.7" fades in at the naive marker and travels left
  across "7.0 · wrong" on the same line, reading "combined 6.77.0 · wrong"
  mid-animation (70%/184.64s; clear by 95%). Fix: fade the combined label
  in after the shift, or offset it vertically from the naive label.
- S3 (minor, readable, non-blocking): B04 "statistic" label touches
  "median 7"; B06 pull line connects mean to 48 only though label says
  "48 and 75 pull"; B08 assay token borders overlap (numbers clear);
  B13 logo overlay remains at full opacity while credits text fades (95%
  frame); crosswalk omits disposition for fs33-predict-the-median-mode,
  fs33-35-answer and fs33-36-answer (73/76 frames; no leakage, add OMITTED
  rows in the fix pass) and truncates the fs33-28 title.

Verdict: FAIL until the two S2 label collisions (B04 ceiling/added-value,
B09 combined/naive) are fixed and re-rendered; everything else — content,
numbers, gates, captions, audio, beat sync, gated-unanswered, labels,
no-link — passes independent verification. S3 items are polish for the
same re-render. Human watch-through and TTS public-release decision still
pending (per audio/SOURCE.md); not published.

## Fix pass (2026-12-12, producer; independent FAIL above preserved)

Minimal fixes, no narration/beats/timing change:
- B04 S2: "no ceiling on the mean" slide-in target moved y=2.55 -> y=0.62
  (between the two tracks), so it no longer strikes through
  "added value x12" on the upper label line.
- B09 S2: "combined 6.7" now stays invisible while its marker travels
  left and fades in at its final position together with the weighted-mean
  equation (same run_times), so it never crosses "7.0 · wrong".
- Crosswalk: added 3 OMITTED rows for fs33-predict-the-median-mode,
  fs33-35-answer and fs33-36-answer (gated answers not reproduced);
  27 rows total (14 beats + 13 OMITTED), all 76 deck frames dispositioned.

Rebuilds: build_video.py T3_3_video --quality preview --skip-tts and
--quality final --skip-tts, both exit 0, all automated checks/gates pass
(duration 260.7s, captions 42 cues, longest gap 2.15s, linter 0 hits,
wpm 142). Preview sha256
589885380f874177f97c32b0c7d8f28e89cff398b7ee9beba6c73e77de6fad8a;
final render/final.mp4 260.733s, 1280x720 30fps h264 + AAC 48kHz mono,
6,346,821 bytes, sha256
d08f97303d50ce45b820464b8d4e1eb17a652bc083d896f6bfdab45b16cd012b
(manifest matches). Silent render 261.7s vs planned 260.7s, uniform
stretch as before.

Producer frame inspection of the fixed final (qa_frames/fix_final_*):
B04 at 80.7s — "added value x12" intact on the upper line, "no ceiling
on the mean" clear between tracks above "mean 11.17", no text-on-text;
B09 at 184.64s — combined marker arrived, its label not yet shown,
"7.0 · wrong" uncrossed; B09 at 190.0s — "combined 6.7" faded in left
of the crossed naive marker, fully separated. Same checks passed on
preview frames (qa_frames/fix_B04_80.7.png, fix_B09_184.64/190.0.png).
S3 items left as-is (minimal fix scope). Register/PROGRESS not edited.
Awaiting independent re-QA before QA_PASSED_PENDING_RELEASE.

## Independent re-QA (2026-12-12, targeted S2 fix) — PASS

Scope: only the two prior S2 collisions, plus hash/ffprobe/gates,
narration/caption invariance and crosswalk completeness. Prior FAIL and
producer fix pass above preserved unchanged. Scenes/register/PROGRESS
not edited.

Verified:
- Media: render/final.mp4 sha256
  d08f97303d50ce45b820464b8d4e1eb17a652bc083d896f6bfdab45b16cd012b
  (matches claimed d08f9730 and render/manifest.json output_sha256);
  ffprobe 260.733s, 1280x720, 30fps h264 + AAC 48kHz mono,
  6,346,821 bytes. Preview sha256 58988538... also matches fix-pass claim.
- Gates: build_final.log QA list all 13 True; gate_audit.json duration
  260.7s, wpm 142, longest gap outside predict/outro 2.15s at
  253.55-255.70, anti-teleprompter linter 0 hits, static heuristics
  flow/bullets/FadeIn/Transform/Arrow = 0, narration -17.13 LUFS,
  sound stem 17.1 LU below — identical to prior independent QA values.
- B04 S2 fixed (own frame extraction 77.0/79.5/80.71/81.5s): at the
  prior fail points 79.5s and 80.71s (95%) and at 81.5s, "added value
  x12" sits intact on the upper label line and "no ceiling on the mean"
  sits between the tracks above "mean 11.17" — no text-on-text, both
  fully legible, median 7 unchanged.
- B09 S2 fixed (own frames 182.0/183.5/184.64/186.5/188.5/190.0/190.8s):
  combined marker travels left from the naive position with no label
  shown (184.64s = prior 70% fail point: marker arrived, "7.0 · wrong"
  uncrossed); "combined 6.7" then fades in at its final position
  (faint 186.5s, clear 188.5-190.8s), fully separated left of the
  crossed "7.0 · wrong". No "combined 6.77.0" reading at any sampled
  point.
- Narration unchanged: beats.csv/script.md and audio/B01-B12.mp3
  timestamps predate the fix pass (09:38-09:39 UTC); rebuild was
  --skip-tts; gate values above identical to prior QA. Captions:
  42 cues, 4.000-255.650s within duration, max line 42 chars, caption
  words identical to beats narration (normalised, 475 tokens).
  values.json sha256 1de62773... unchanged from prior QA.
- Crosswalk: 27 rows (14 beats + 13 OMITTED); the three added OMITTED
  rows fs33-predict-the-median-mode, fs33-35-answer, fs33-36-answer
  present (gated answers not reproduced); 76 unique deck frames
  dispositioned in total.

Verdict: PASS. Both S2 collisions are fixed in the delivered final
(d08f9730) with no narration, caption, timing or values change; gates
and crosswalk pass. Prior S3 polish items remain as recorded above
(non-blocking, left as-is by minimal fix scope). Human watch-through
and TTS public-release decision still pending; not published.
QA_PASSED_PENDING_RELEASE may now be recorded by the parent/register
owner.
