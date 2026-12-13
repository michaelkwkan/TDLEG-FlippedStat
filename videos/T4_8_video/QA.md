# QA — T4_8_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 280.4s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 4.8
- [x] captions cover narration, end<=duration: 51 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 260s / 280s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 508
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.2s at (164.1, 165.3); silence 16.7% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 33, 'rate_func_easing': 57}
- [x] GATE narration wpm (speech) 130-145: 136

## Manual review
Producer frame review 2026-12-13 (preview contact sheet + final
qa_frames B00-B14 + end-of-beat frames B05/B08/B09/B10): title B00 4s
logo plate y=-1.15 and credits B14 5s logo plate y=+1.35 render
undistorted; hollow Apr/Sep blanks read as unknown, not bars (preview
solid-fill defect fixed before final); December tower, mean/median
lines, 30 gate between 27.4 and 32.9, Exhibit B histogram with
median 10.7 / 20.4 lines and reconstruction-only tag, 21 hollow wait
rows, sensitivity band 30.4-34.3 above unsourced 30, simulated generic
chat/console with verbatim output lines, C.R.O.S.S. rail, unanswered
EXTENSION B12 and takeaway all legible with no collisions or clipping
in final frames. Serif signposting throughout; decluttered slate
stage; bottom caption zone kept clear. Content checked against deck
4.8 v1.4 read in full (75 frames): Exhibit A synthetic/illustrative,
Exhibit B published sentence + labelled reconstruction + 21 lab-added
blanks, exhibits never merged, gated answers (F60-F62) and
after-submission model memos (F63-F66) not used, no website link, no
publication. Silent render 280.3s vs planned 280.4s; every beat
animation fills its beat (elapsed 16.2-22.5s vs beats 17.4-25.0s).
Independent QA still required before QA_PASSED_PENDING_RELEASE.


## Independent QA — 2026-12-13 (separate reviewer, final.mp4 as delivered)

**Verdict: FAIL** (one S2; no S1). No scenes/register/PROGRESS edited.

Verified PASS items:
- Identity/hash: `render/final.mp4` SHA-256
  `7f5facee19d62d54397db54fefc69b9c6c0b53c8d12494473d5be6527ed16971`
  matches manifest `output_sha256` and claimed `7f5facee` prefix.
  ffprobe: 280.400s (claimed 280.4, in 180-300), 1280x720 h264 30fps,
  AAC 48kHz mono, 7,176,509 bytes; beats sum 280.4s, hook B01 at 4.0s,
  predict B02. Deck 4.8 source-lock hashes re-verified against
  `fs_slides/topics/W04/T4_8/` (content.tex/main.pdf/main-selfstudy.pdf/
  metadata.json all match SOURCE_LOCK.json/manifest); no HOLD;
  values.json hash matches manifest.
- Recompute (independent, from deck CSVs, compute.py not run as it
  rewrites values.json): Exhibit A 12 rows/10 recorded, Apr+Sep blank,
  total 329, mean 32.9 median 26.0, zero-filled 27.4167/23.5 (x10/12,
  -16.7%), Dec 96 = 29.2% of recorded, 3.69x median, excl-Dec 25.8889
  n=9, sensitivity (329+36)/12=30.4167 to (329+82)/12=34.25 (34.3
  half-up). Exhibit B 220 rows/199 recorded/21 lab blanks (9.5%),
  median 10.7, 20 above 20.4 = 10.1%, reconstruction mean 12.1327->12.13
  max 43.9, bins [13,75,61,29,12,5,2,1,1], zero-filled mean 10.97
  median 10.0 share 9.1%. All match values.json, narration, screen and
  deck outputs/audit_exhibits_{r,python}.txt verbatim values.
- One insight (blank != zero; denominator first) held throughout;
  Exhibit A synthetic/illustrative and Exhibit B published sentence +
  labelled reconstruction + disclosed hypothetical 21 blanks labelled on
  screen and in narration; exhibits never merged; simulated generic
  chat/console (no proprietary UI), console lines verbatim from deck
  outputs, R NA / pandas skipna / NumPy nan defaults correct; no
  website link or jamovi anywhere.
- Crosswalk: F1-F75 all accounted for programmatically (51 used in
  B00-B14, 24 OMITTED), no missing/overlap/extras; B12 documented-
  closure variant is an unanswered EXTENSION.
- Gated: exercise answers/model memos F60-F66 not used; distinctive
  gated values (174, 43.5, 29.0, loans/library/35-loan threshold)
  absent from script/beats/captions/description/values/scenes; B12
  posed unanswered with no denominator/range/staffing answer.
- Captions: 51 cues, 4.000-275.350s within duration, max line 42
  chars, caption token sequence exactly equals beats narration
  (531 hyphen-split tokens). Timing beat-proportional (S3, known).
- Audio/gates: narration stem -17.25 LUFS, sound-design stem
  -34.20 LUFS (ffmpeg loudnorm) = ambient 16.95 LU below narration,
  as claimed 17.0; final mix -18.28 LUFS, true peak -1.19 dBTP.
  Gate silence intervals sum 47.0s, longest gap outside
  title/predict/credits 1.2s at 164.1-165.3 (<=2.5 gate; own
  -45dB silencedetect on narration.wav: 1.16s at 164.14-165.30).
  WPM 531 words / 233.4s speech = 136, in 130-145, as claimed.
  Anti-teleprompter 4-gram check (own TeX strip, narration vs deck
  content.tex): 0 hits, as claimed. Scene heuristics
  flow/bullets/Arrow/FadeIn/Transform = 0, .animate = 33.
- Frames: independently extracted from final.mp4 (t=2..278s contact
  sheet plus full-size beat-end frames 102/122/142/164/184/208s) —
  title/credits logo plates clean/undistorted, hollow Apr/Sep blanks
  read as unknown, December tower, 30 gate between 27.4 and 32.9,
  21 hollow wait rows, sensitivity band above unsourced 30,
  C.R.O.S.S. rail, unanswered B12 and takeaway legible, bottom
  caption zone clear, no clipping — except S2 below.

Defects:
- S2 B07 histogram axis (frame 142s, full-size): bin left-edge labels
  0,5,10,...,40 are centred under their bins, so each printed label
  sits at the bin midpoint value (label "10" under the [10,15) bar is
  at true x=12.5; label "20" at x=22.5). The median 10.7 and 20.4
  dashed lines are placed on the true scale, so against the printed
  axis the median line reads as ~8.5 and the 20.4 line falls left of
  the "20" label — the two published Exhibit B landmarks are
  geometrically mislocated by half a bin (2.5 min) for any viewer
  reading the axis. Fix: move tick labels to bin edges (x=-5.85+i*1.3)
  or relabel as midpoints 2.5,7.5,...; scene-only change, re-render,
  re-QA B07 frame (hash will change).
- S3 documentation: producer QA "word count 508" (whitespace) vs gate
  531 (hyphen-split) and "speech 260s" does not reconcile with gate
  silence 47.0s (implies 233.4s speech, which is what makes 136 wpm
  correct); gate_audit rate_func_easing 57 vs 27 `rate_func`
  occurrences in scene source. Conclusions unaffected.
- S3 visuals: B08 mean/median/share bars share one numeric scale
  across minutes and percent (values labelled); B12 December bar
  floats without a baseline; B10 chat/console windows mostly empty.

Verdict: FAIL — content/numbers/gates all pass, but the S2 B07
histogram axis mislocates the median/top-tenth lines and must be
fixed and re-rendered, then re-QA'd. No publication; TTS licence/
human watch-through/phone/screen-reader still unchecked
(QA_PASSED_PENDING_RELEASE not reached).

## Producer fix — 2026-12-13 (S2 B07 histogram axis; independent FAIL above preserved)

Scene-only fix in `scenes/t4_8_video.py` B07, no narration/beats change
(builds run with `--skip-tts`): histogram tick labels 0,5,...,40 moved
from bin centres (`x=-5.2+i*1.3`) to left bin edges (`x=-5.85+i*1.3`,
matching `wx(minutes)=-5.85+minutes/45*11.7`), and closing edge label
45 added at `x=5.85`. Median 10.7 line (`wx=-3.068`) now sits just
right of the 10 label (`x=-3.25`) and the 20.4 line (`wx=-0.546`) just
right of the 20 label (`x=-0.65`), as the true scale requires.

Rebuilt with `build_video.py T4_8_video` preview then final
(`render/build_fix_preview.log`, `render/build_fix_final.log`); all
automated checks and gates pass in both (duration 280.4s, longest gap
1.2s at 164.1-165.3, anti-teleprompter 0 hits, flow/bullets 0,
136 wpm). Inspected final `render/qa_frames/B07.png` (137.1s) and a
full-size frame extracted at 142s: edge labels 0-45 legible in the
inter-bar gaps, no collisions/clipping, median/20.4 lines correctly
located against the printed axis, caption zone clear.

- Old final SHA-256 (FAIL build):
  `7f5facee19d62d54397db54fefc69b9c6c0b53c8d12494473d5be6527ed16971`
- New preview SHA-256:
  `4386c6e77edbd1aa7705e7c327e12a66310b2943c6c04842241b20abc56d4aea`
- New final SHA-256 (1280x720, 280.43s, matches manifest):
  `1decb47fc91834f3fd3bcad77648bf220dcf42a582154a09d3343f4e483f40e0`

Register/PROGRESS not edited. Independent re-QA of the new final
still required before QA_PASSED_PENDING_RELEASE; no publication.

## Independent re-QA — 2026-12-13 (targeted S2 B07 axis fix, new final)

**Verdict: PASS** (targeted re-QA of the S2 fix only; the independent
FAIL above is preserved as the record for the superseded build).
No scenes/register/PROGRESS edited.

- Identity/hash: `render/final.mp4` SHA-256
  `1decb47fc91834f3fd3bcad77648bf220dcf42a582154a09d3343f4e483f40e0`
  matches manifest `output_sha256` and the claimed `1decb47f` prefix
  (preview `4386c6e7…` also matches); values.json hash matches
  manifest. ffprobe: 280.433s (in 180-300), 1280x720 h264 30fps,
  AAC 48kHz mono, 7,170,955 bytes; beats sum 280.4s.
- B07 axis fix verified in scene source and on screen: tick labels
  0,5,…,40 now at left bin edges `x=-5.85+i*1.3` with closing 45 at
  `x=5.85`, identical to the landmark scale
  `wx(minutes)=-5.85+minutes/45*11.7` (10 label x=-3.25 vs median
  10.7 line x=-3.068; 20 label x=-0.65 vs 20.4 line x=-0.546).
  Independently extracted full-size frames at 130s, 137.1s and 142s:
  edge labels 0-45 legible in the inter-bar gaps with no
  collisions/clipping, median 10.7 dashed line just right of the 10
  label and 20.4 line just right of the 20 label as the true scale
  requires, bin counts 13/75/61/29/12 and reconstruction-only tag
  unchanged, caption zone clear. The S2 half-bin mislocation is fixed.
- Narration unchanged: beats.csv/script.md and per-beat TTS mp3s
  predate the fix build (scene-only change, `--skip-tts`); gate
  values identical to the FAIL build (531 words, silence 47.0s,
  longest gap 1.2s at 164.1-165.3, narration -17.25 LUFS, ambient
  17.0 LU below). Own silencedetect (-45dB) on narration.wav
  consistent.
- Captions: 51 cues, 4.000-275.350s within duration, max line 42
  chars, caption token sequence exactly equals beats narration
  (531 hyphen-split tokens).
- Gates: `render/gate_audit.json` all true (duration, gap <=2.5s,
  anti-teleprompter linter 0 hits, no flow/bullets); build_fix_final
  log QA list all True; wpm 136 in 130-145; scene heuristics
  flow/bullets/Arrow/FadeIn/Transform = 0 (own grep), .animate = 33.
  Prior S3 notes (documentation counts, B08 shared scale, B12
  floating bar, B10 empty windows) unchanged and non-blocking.

Verdict: PASS — S2 fixed and re-verified; content/numbers/gates as
previously verified. No publication; TTS licence/human
watch-through/phone/screen-reader still unchecked
(QA_PASSED_PENDING_RELEASE not reached by this re-QA alone).
