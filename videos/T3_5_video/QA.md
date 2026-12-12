# QA — T3_5_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 262.2s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 3.5
- [x] captions cover narration, end<=duration: 40 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 243s / 262s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 485
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.16s at (235.64, 236.81); silence 19.9% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 41, 'rate_func_easing': 89}
- [x] GATE narration wpm (speech) 130-145: 142

## Manual review
Frame-checked contact sheet (12 beats, 720p final): title/credits logo plates
clear (y=-1.15/+1.35); synthetic group rows with common mean 65, span labels
clear of mean line; predict tokens incl. duplicated 3 offset, guess tokens
1/2.7/5; range brackets 6/40 and IQR bars 4/30 with labels clear of bars
(median of halves); deviation segments both ways cancelling to 0; area
squares accumulating (mid-beat total shown in qa frame, ends 52); sample
52/7=7.43 s=2.73 vs population 52/8=6.5 sigma=2.55 divisor tokens; correction
bars +41.4/+15.5/+6.9/+2.6/+0.5%; np.std 2.55 crossed as sample s, ddof=1
repair 2.73, default chips separated; 68->98 posed unanswered; takeaway over
squares; bottom caption zone clear. Fixes after preview: signpost/header
overlaps (B03/B09), IQR label occlusion, span-label/mean-line collision,
unit/question overlap, chip collision, duplicate-3 token, TIME_SCALES 0.905
(silent 265.1s vs planned 262.2s, 1.1% setpts), B06/B10 TTS speed 80
(wpm 145 -> 142). Appendix E: source locked (deck 3.5 v1.4 hashes
re-verified) + crosswalk accounts all 85 deck frames (21 used, rest OMITTED
rows, EXTENSION visuals flagged); every number from values.json asserted in
verify/compute.py against deck CSVs/expected values (groups mean 65 R 6/40
IQR halves 4/30, deviations sum 0, squares SS=52, s^2=7.43 s=2.73 divisor
n-1, sigma^2=6.5 sigma=2.55 divisor n, correction 6.9%/0.5%); synthetic
labels on screen and in narration; no gated answers (fs35-33/34 and answer
frames not used; 68->98 posed unsolved, not computed); one insight, predict
pause, misconceptions addressed; captions 40 cues <=42 chars; ambient stem
16.9 LU below narration (16-20 gate); longest gap 1.16s <=2.5; linter 0;
142 wpm. NOT checked: full watch-through with audio by a human, phone
playback, screen reader, TTS licence for public release. Deck issues: none;
tasking title mismatch (boxplots = Topic 3.4) flagged in brief/DECISIONS.
Status: QA_PASSED_PENDING_RELEASE. No publication.


## Independent QA (2026-12-12, not producer) — PASS

Method: sha256 + ffprobe of render/final.mp4; own frame extraction at 70% and
95% of every beat B00-B11 (plus full-size B01/B02/B03/B04/B05/B08/B09);
independent recomputation from deck W03/T3_5 data/scores_synthetic.csv and
eight_values.csv vs values.json and data/T3_5_v14_expected_values.txt;
SOURCE_LOCK/manifest hash re-check; caption parse vs beats.csv; ffmpeg
loudnorm on narration/sound/mixed/final; own 10ms RMS (-45dB) narration gap
scan + ffmpeg silencedetect; 4-gram narration vs deck content.tex
(LaTeX-stripped); crosswalk vs all deck frame labels/titles; grep for
links/jamovi/gated frames and the posed-variant solution. Scenes, register
and PROGRESS not edited.

Verified pass:
- Media/hash: 262.233s (claim 262.2), 1280x720, 30fps h264 + AAC 48kHz mono,
  sha256 8f2e95e3a4d2418463550a0979699c1d5aa30b5c302f6cad7bc7de4a37183f5f
  (matches claim/manifest output_sha256); values.json hash matches manifest;
  all 4 SOURCE_LOCK deck hashes (content.tex/main.pdf/main-selfstudy.pdf/
  metadata.json) match current deck 3.5 v1.4 files.
- Numbers recomputed independently: synthetic groups 62,64,65,66,68 and
  45,55,65,75,85, both mean 65, range 6/40, median-of-halves Q1/Q3 63/67 and
  50/80, IQR 4/30; eight values 1,2,3,3,5,6,7,9 mean 4.5, deviations
  -3.5,-2.5,-1.5,-1.5,+0.5,+1.5,+2.5,+4.5 sum 0, squares
  12.25,6.25,2.25,2.25,0.25,2.25,6.25,20.25, SS=52, s^2=52/7=7.43,
  s=2.7255->2.73, sigma^2=52/8=6.5, sigma=2.5495->2.55; n-1 correction
  41.4/15.5/6.9/2.6/0.5% for n=2/4/8/20/100. values.json identical to
  recomputation; deck expected-values file agrees on every used number.
- Insight/structure: same-mean hook (B01) -> predict typical distance (B02,
  guesses 1/2.7/5, no answer) -> range/IQR contrast (B03) -> signed gaps
  cancel (B04) -> squares accumulate to 52 (B05) -> divisor 7 vs 8 (B06) ->
  why n-1/correction fades (B07) -> NumPy ddof trap (B08) -> 68->98 posed
  unanswered (B09) -> takeaway (B10). One insight, synthetic labels on screen
  (B01/B03) and in narration, no website link, no jamovi (grep clean).
- Gated leakage: none. Crosswalk omits fs35-33/33-answer/34/34-answer and
  prompt-card/appendix frames; script/beats/scenes/captions/description
  contain only the posed 68->98 inputs with "range ? / IQR ? / by how much ?"
  — solution values absent (36/19 hits are font-size/radius literals only);
  verify/compute.py poses it without computing it.
- Crosswalk: all 85 deck frame labels accounted for exactly once — 21 used
  across B00-B11, 64 in OMITTED rows, no overlap, none unaccounted, none
  invented; used-frame titles in the crosswalk excerpts match content.tex
  frame titles (0 mismatches); EXTENSION visuals (span brackets, guess
  tokens, area squares, correction bars, tool panel, posed variant) flagged
  and deck-faithful, no new claim.
- Captions: 40 cues, monotonic, 4.000-257.150s (within 262.23s), max line
  42 chars, caption words identical to beats narration (485 = 485).
- Audio/gates: narration -17.31 LUFS, sound stem -34.20 LUFS (16.9 LU below,
  claim matches), mixed -18.28, final -18.34 LUFS, true peak -1.28 dBTP;
  longest narration gap outside title/predict/credits ~1.15s by own RMS scan
  (132.76-133.91; gate_audit 1.16s at 235.64-236.81 — both well under 2.5s);
  predict pause and outro excluded as designed; final-mix silencedetect
  (-45dB) shows ambient carries pauses (only 0.53s head / 0.56s tail);
  every beat MP3 shorter than its beat (no truncation; B02 19.8s in 22.7s
  predict beat); wpm 142 per gate_audit, 138-142 under every word-count
  variant (485 split / 496 gate / 500 normalised), inside 130-145.
  Anti-teleprompter: 0 shared 4-grams narration vs deck content.tex
  (independent recount; gate_audit linter also 0). Static heuristics
  confirmed in scenes source: flow/bullets/Arrow/FadeIn/Transform 0,
  .animate 41.
- Frames: title (B00) and credits (B11) logo plates clean/legible at 70%
  (95% frames catch the designed fade-out); deviation segments point both
  ways with signed labels; area squares accumulate 25.5 mid-beat to total 52;
  s^2/sigma^2 divisor contrast, correction bars, np.std cross + ddof=1 repair
  and default chips all readable at 720p, bottom caption zone clear, no
  text-on-text collisions at 70%/95%.

Findings:
- S1: none. No wrong numbers, no gated-answer or posed-variant leakage, no
  link, synthetic labels present.
- S2: none.
- S3 (polish only): B01/B03 "group 1"/"group 2" labels sit within ~2px of
  the left frame edge (not clipped, readable); B01 "mean 65 · both" and
  "62-68" stack touching; B04 dotted x-bar line crosses the "+" of "+0.5";
  B05 +2.5/+4.5 squares touch at their shared border; B02 duplicate-3 token
  overlaps its neighbour (by design, both digits clear). Metadata nits:
  gate_audit narration_words 496 vs script/QA/beats 485 (tokenisation;
  wpm in band either way); beats.csv tts_speed 86 for all beats vs
  script.md B06/B10 speed 80 (audio/SOURCE.md says 86) — reconcile docs
  opportunistically, no re-render needed.

Verdict: PASS. Claims (262.2s, sha 8f2e95e3, linter 0, 142wpm, gap 1.16s,
ambient 16.9 LU below, SS=52, s=2.73) all independently verified; only S3
polish/metadata items remain. Human watch-through, phone playback and TTS
public-release licence confirmation still pending (per producer QA /
audio/SOURCE.md); not published.
