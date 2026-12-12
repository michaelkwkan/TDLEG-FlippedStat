# QA — T3_2_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 251.5s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 3.2
- [x] captions cover narration, end<=duration: 38 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 225s / 252s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 438
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.79s at (244.71, 246.5); silence 21.1% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 51, 'rate_func_easing': 117}
- [x] GATE narration wpm (speech) 130-145: 136

## Manual review
Producer frame/audio inspection (v5 rebuild, 2026-12-12): preview contact
sheet + final qa_frames B00-B12 and final contact sheet inspected; extra
frames B05/B08/B09/B11 checked full-size. Fixes across rebuilds: beats
retimed to measured TTS, TIME_SCALES so animation fills beats (silent render
251.6s vs planned 251.5s), header/signpost collisions and left-edge clipping,
predict/formalise/dotplot/schematic label overlaps, clinic slot fill,
valley-dot position, skew tail-line artefact.
Final: 251.53s 1280x720 30fps H.264/AAC 48kHz, 6,665,843 bytes,
SHA-256 91bac9e47368562fea4d5e84481a18a24bac35ed48cd806a047f2c0b45dd4c44.
Gates: duration 180-300 pass; linter 0; wpm_speech 136 (130-145); longest
narration gap 1.79s outside predict/title/credits (<=2.5); ambient stem
17.1 LU below narration (16-20), final -18.21 LUFS / -1.26 dBTP;
flow/bullets/Arrow/FadeIn/Transform calls 0; no on-screen string >12 words.
Content: ONE insight (shape = values + binning; survivors only, area not
height); exact synthetic counts/densities via verify/compute.py (56 valid of
60, counts 7/19/25/4/1, peaks 0.446/0.571, unequal tail 0.045/h area
0.089=5/56, six at 7.0, lone 9.0, median 7.0 mean 6.91, counterexample
mean 8.4 below median 9.0); synthetic/schematic labels on screen and in
narration/description; clinic variant posed unsolved, not computed; gated
exercises and worked-example solution untouched; no website link (grep
clean); title B00 4s logo plate y=-1.15, credits B12 5s y=+1.35; serif
signposting + MathTex formula throughout.
Crosswalk: 13 beat rows + all 91 deck frames dispositioned (61 omitted by
design) + 3 EXTENSION rows. Pre-v5 partial archived at
videos/T3_2_video_rejected_v1/.
NOT checked: human watch-through with audio, phone playback, screen reader,
TTS public-release licence, independent QA (producer QA only; register/
PROGRESS not edited per task). Remaining S3: B09 mass label sits close to
the synthetic signpost at beat end; B07 median/mean lines + ring are dense
at centre; caption cue timing is beat-proportional. No publication.


## Independent QA (2026-12-12) — FAIL
Verifier: independent subagent; frames extracted from render/final.mp4 at
2/10/20/36/59/70/85/112/131/157/184/200/211/231/245/249s (not producer
qa_frames), full-size B06/B07/B09. No scenes/register/PROGRESS edited.

Verified PASS items:
- Hash/ffprobe: SHA-256 91bac9e47368562fea4d5e84481a18a24bac35ed48cd806a047f2c0b45dd4c44
  matches claim/manifest; 6,665,843 B; 251.533s (180-300); 1280x720 30fps
  H.264 + AAC mono 48kHz; beats sum 251.5s, hook B01 at 4s, predict B02.
- Source lock: deck 3.2 content.tex/main.pdf/main-selfstudy.pdf/metadata.json
  hashes all match SOURCE_LOCK.json/manifest.
- Recompute from deck CSVs (own script, compute.py not run as it rewrites
  values.json): sleep 60 rows/4 missing/n=56, mean 6.9071 median 7.0,
  six at 7.0, max 9.0; w1 counts 7/19/25/4/1 peak 0.4464; w0.5 counts
  3/4/9/10/16/9/3/1/1 peak 0.5714; unequal [8,10) count 5 density 0.04464
  area 0.08929=5/56; counterexample 3x5/6x9/1x15 mean 8.4 median 9.0;
  clinic counts 14/16/9/5/3/1 n=48. All match values.json/narration/screen.
- Crosswalk: 13 beat rows + 91 frame rows + 3 EXT = 107; frame rows exactly
  the 91 unique deck labels (none missing/dup), 61 omitted by design.
- Gated: clinic posed only — fs32-34 solution values (0.000347, 0.0208,
  1/48, shares) absent from script/beats/captions/description; exercise
  answers omitted; no website link/jamovi found.
- Captions: 38 cues, 4.000-246.450s (<=duration), max line 42 chars,
  word-for-word match to beats narration (453 normalised tokens).
- 4-gram linter (own TeX strip, narration vs deck content.tex): 0 hits.
  Scene heuristics: flow/bullets/Arrow/FadeIn/Transform = 0, .animate. = 51,
  no on-screen string >12 words. (rate_func occurs 55x in source, not 117;
  easing still pervasive — documentation S3 only.)
- Audio: narration -17.1 LUFS, sound stem -34.2 LUFS => ambient 17.1 LU
  below (16-20); final true peak -1.2 dBFS; silence intervals sum 53.0s,
  longest gap outside title/predict/credits 1.79s (244.71->246.5, <=2.5);
  wpm 132 (438 words) / 136 (451 hyphen-split) over 198.5s speech, in 130-145.

Defects:
- S2 B09 (frame 211s, full-size): "six nines outweigh one far value"
  glyph-overlaps "SYNTHETIC counterexample" ("counterexample"+"six"
  collide, both partly illegible) — producer S3 understated; mass label
  and syn label share y=2.55. Move mass label right/down or drop syn label.
- S2 B09 signpost: persistent top-left "SYNTHETIC · n = 56" (sleep) stays
  through B08 schematic curves and B09 counterexample (n=10, 10 dots shown);
  only replaced at B10 clinic. Wrong n for the counterexample on screen.
  Replace/fade signpost at B08-B09 (e.g. SCHEMATIC / SYNTHETIC n=10).
- S3 B06 (131s): merged unequal bins retain 0.5-width seams with pair-equal
  heights (e.g. [7.5,8) as tall as [7,7.5)); total area/height labels are
  correct for the 1h/2h bins, but seams invite reading as 0.5 bins with
  wrong densities. Remove seams or outline each merged bin like the tail.
- S3 B08 label density ("heavy tails..."/"waits stretch rightward"/
  SCHEMATIC close but readable); B12 credits grey-on-dark low contrast;
  caption timing beat-proportional (producer-noted).

Verdict: FAIL — content/numbers/gates all pass, but S2 B09 overlap +
wrong-n signpost must be fixed and re-rendered (hash will change), then
re-QA B08-B09 frames. No publication; TTS licence/human watch-through/
phone/screen-reader still unchecked.

## Fix log (2026-12-12, producer fix of independent QA S2; FAIL above preserved)
Scene-only edits in scenes/t3_2_video.py; no narration change, no TTS
deleted/regenerated (--skip-tts, cached audio reused); register/PROGRESS
not edited.
- B09 glyph overlap: dropped left "SYNTHETIC counterexample" label and moved
  mass label x 1.15 -> 1.9; "six nines outweigh one far value" now clear.
- Signpost per beat: sleep "SYNTHETIC · n = 56" now fades out at B08,
  replaced by top-left "SCHEMATIC · not data" (duplicate y=2.55 schematic
  label removed, also clearing the "heavy tails..." label); B09 signpost
  "SYNTHETIC · n = 10"; B10 clinic n=48 and B11 fade unchanged.
- B06 seams (S3): after the unequal morph, half-segments swapped for single
  seam-free bars per unequal bin ([5,6)/[6,7)/[7,8)/[8,10), values.json
  densities); heights/area labels unchanged.
Builds: preview build_video --quality preview --skip-tts EXIT 0, all 13
automated checks/gates true, preview SHA-256
7039a402fdbe37e3907766aec7838a2b2a9b7f0d208cfc05542321ab7dd8c2a7
(first preview attempt failed on missing latex/MathTex cache; cache seeded
from media_final, one rerun interrupted by runtime restart mid-assembly,
then completed). Final build_video --quality final --skip-tts EXIT 0,
silent render 252.0s vs planned 251.5s; final.mp4 251.533s 1280x720 30fps
H.264/AAC 48kHz, 6,578,010 bytes, SHA-256
e4476455d21f95d8714f884d217fe64c5a30f49ec0f8e308f5bbe929519418d4
(manifest matches). Gates: duration 251.5s pass; linter 0 hits; wpm_speech
136 (130-145); longest gap 1.79s at (244.71, 246.5) <=2.5; ambient 17.1 LU
below narration; flow/bullets/Arrow/FadeIn/Transform 0; captions 38 cues.
Producer frame inspection: preview + final frames at 131s (B06 seam-free,
n=56 correct), 185s (B08 SCHEMATIC signpost, no n=56, heavy-tails label
clear), 211s (B09 SYNTHETIC n=10, mass label fully legible, no overlap).
Status: producer-fixed, awaiting independent re-QA of B08-B09 (and B06);
no publication. Human watch-through/phone/screen-reader/TTS licence still
unchecked.

## Independent re-QA (2026-12-12, targeted S2 fix) — PASS
Verifier: independent subagent; frames extracted from render/final.mp4 at
125/131/165/180/185/195/205/211s (not producer qa_frames), full-size
B06 (131s), B08 (185s), B09 (211s) plus mid-beat 125/165/195s. Prior
independent FAIL above preserved unchanged. No scenes/register/PROGRESS
edited.

- Hash/ffprobe: SHA-256
  e4476455d21f95d8714f884d217fe64c5a30f49ec0f8e308f5bbe929519418d4
  matches fix-log/manifest claim; 6,578,010 B; 251.533s (180-300);
  1280x720 30fps H.264 + AAC mono 48kHz; beats sum 251.5s.
- Gates (gate_audit.json + build log): all 13 automated checks true;
  duration/linter-zero/no-flow-bullets/no-unnatural-gap gates true;
  linter 0 hits; wpm_speech 136 (130-145); longest gap 1.79s at
  (244.71, 246.5) <=2.5; ambient 17.1 LU below narration;
  flow/bullets/Arrow/FadeIn/Transform 0, .animate. 51, no on-screen
  string >12 words.
- B06 (125s, 131s): "SYNTHETIC · n = 56" correct for sleep data;
  unequal bins [5,6)/[6,7)/[7,8)/[8,10) now single seam-free bars
  (prior S3 half-width seams gone); [8,10) height 0.045/h, area
  0.089 = 5/56, five dots, all legible, no overlap.
- B08 (165s, 185s): signpost now "SCHEMATIC · not data" throughout;
  no "n = 56" anywhere in beat; heavy-tails / waits-stretch-rightward /
  unimodal / bimodal / right-skewed / mean-in-the-valley labels all
  legible with no glyph overlap.
- B09 (195s, 211s): signpost now "SYNTHETIC · n = 10" throughout
  (correct for 3x5 + 6x9 + 1x15); prior S2 glyph overlap gone —
  "six nines outweigh one far value" fully legible, no competing
  "SYNTHETIC counterexample" label; mean 8.4 left of median 9.0,
  counts 3 at 5 / 6 at 9 / 1 at 15 clear.
- Narration unchanged: beats.csv/script.md untouched since 08:24 UTC,
  per-beat TTS mp3s untouched since 08:23-08:24 UTC (fix rebuilt with
  --skip-tts, cached audio re-concatenated); gate silence/wpm figures
  identical to pre-fix audit.
- Captions: 38 cues, 4.000-246.450s (<= duration), max line 42 chars,
  normalised tokens 451 = beats narration tokens, word-for-word equal.

Verdict: PASS — both prior S2 defects (B09 overlap, wrong-n signpost
through B08-B09) and the B06 seam S3 are fixed in hash e4476455...;
content/numbers/gates unchanged from the prior PASS items. Remaining
non-blocking: caption timing beat-proportional, B12 credits contrast
(prior S3s, unchanged); human watch-through/phone/screen-reader/TTS
public-release licence still unchecked. No publication.
