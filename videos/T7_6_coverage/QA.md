# QA — T7_6_coverage

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 225.5s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 7.6
- [x] captions cover narration, end<=duration: 37 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 205s / 226s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 402
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.49s at (128.12, 129.6); silence 20.1% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 3, 'animate_move': 72, 'rate_func_easing': 187}
- [x] GATE narration wpm (speech) 130-145: 134

## Manual review
Producer QA 2026-12-12 (rebuild to pilot v5 standard; independent QA pending).
One insight: 95% is long-run procedure coverage, not a probability for this
interval. Mystery hook (48.3-56.5, ? token), predict, mu-fixed capture/miss,
worked example n=25 (52.4 +/- 2.064x2), 20 seeded t intervals rain with
capture tally (18 captured, misses 4 and 16 crossed), 2,000-interval rain
(8 waves, genuine seeded flags from values.json cover_flags_t, cumulative
tally to captured 1908 / missed 92 = 0.954 vs 0.95 marker), MathTex
P(L<=mu<=U)=0.95 term-highlighted before/after sampling, single-interval
trap crossed out with correct report (method + n + endpoints), wrong-z
qualifier (2.13 -> 1.96 shrink, coverage 0.935, axis-from-0.90 labelled),
takeaway + double-width challenge posed unsolved (EXTENSION). Sleep/width/
proportion/Wald beats from v1 cut (reaudit REBUILD-LIGHT).
- Scheme labels on stage (t interval, n, mu/sigma, seed 7606); serif labels
  (Noto Serif; Latin Modern Roman absent in env, fallback was sans) +
  MathTex equations. MathTex cache seeded via verify/seed_tex_cache.py
  (pdflatex tight-box + pdftocairo; latex/dvisvgm/standalone.cls absent);
  preview first, final seeded from preview cache.
- Title B00 4s silent, logo plate y=-1.15; credits B11 5s silent, plate
  y=+1.35; markers SOUND_DESIGN/LOGO_OVERLAY/NO_LOGO_OUTRO present.
- Beat animation actuals within 0.35s of beat durations (TIME_SCALES);
  silent render 225.7s vs planned 225.5s.
- Sound: synthesized ambient/Foley stem, ducked; sound stem 16.8 LU below
  narration (gate 16-20). No website link anywhere (grep-checked).
- Crosswalk: 12 beat rows + every deck frame F1-F92 either covered or
  "not covered (video focus)"; EXTENSION flagged (rain/tally framing,
  double-width challenge). No gated answers used.
- Frame inspection: contact_sheet.png + qa_frames incl. B04/B05/B06 end
  frames. Fixes applied across builds: scheme-label clipping, tally
  overlap, mu line through note, SE label, scatter-dot clipping, z-label
  occlusion, B06 result-fraction occlusion by proportion bar.
S3: TTS public-release licence unconfirmed; caption sync beat-proportional;
audio judged by metrics (loudness/gap/wpm), not listening; preview.mp4 is
the earlier 223.5s timing cut (final supersedes).

## Independent QA 2026-12-12 — FAIL (S2 layout; no S1)
Verified independently (not producer): final.mp4 ffprobe 225.533s, 1280x720
30fps h264 + AAC mono 48kHz, 6,015,256 bytes, SHA-256
92be5c0c98160b917b14da86f611feb3fcb86ebf524ab4abb8f302feb4a765ed
(matches manifest/claim 92be5c0c); values.json SHA matches manifest;
deck 7.6 SOURCE_LOCK hashes all match on disk (content.tex/main.pdf/
main-selfstudy.pdf/metadata.json).
- Recompute (own seed-7606 replication, mu=50 sigma=10 n=16 B=2000):
  t15=2.1314, z=1.9600; coverage z-known 1919, t 1908 (0.954, missed 92),
  wrong z-with-s 1870 (0.935) — all exact; cover_flags_t identical
  (2000 flags, 1908 ones), cumulative/250 [239,473,713,947,1190,1428,
  1667,1908] exact; first-20 cover 18, misses exactly 4 and 16, mids/
  half-widths match values.json. Deck content.tex states same counts.
- Worked n=25: SE=10/5=2, t24=2.0639, 52.4+/-2.064x2=(48.27,56.53),
  rounded (48.3,56.5) as narrated/shown. One insight (95% = long-run
  procedure coverage, not P(mu in this interval)) held throughout;
  P(L<=mu<=U)=0.95 before/after sampling correct; double-width
  challenge posed unsolved.
- Gates: linter 0 (own 4-gram narration vs deck content.tex: 0 hits);
  flow/bullets/Arrow/FadeIn 0 in scene; 402 words, speech 180.1s =>
  133.9 wpm (claim 134); longest narration gap outside title/predict/
  credits 1.48-1.49s at 128.12-129.6 (<=2.5); loudnorm re-measured
  narration -17.38 LUFS, sound stem -34.17 LUFS (16.8 LU below, gate
  16-20), final -18.42 LUFS TP -1.40 dBTP; ambient carries pauses
  (silencedetect -35dB on final: only initial 0.93s before narration).
- Captions: 37 cues, max line 42 chars, last cue ends 220.45s <=
  duration, caption words identical to beats narration (402).
- Crosswalk: 12 beat rows + 73 omitted rows; covered frames
  {2,3,4,5,7,8,9,10,11,16,17,19-26} union omitted = F1-F92 complete,
  no overlap; EXTENSION flagged. No gated FSAnswer values in script/
  scene/captions (25.74/34.26, 0.868, 0.227/0.373, 1.645 absent);
  no website link/jamovi anywhere student-facing.
- Frames: extracted mid+end for all beats B00-B11 from final.mp4 and
  inspected (full-size spot checks B03/B04/B05/B06/B08/B09).
S1: none.
S2 (fix + rerender + targeted re-QA):
  1. B09 z label clipped at right edge: "z: 1.96 (wrong here" — closing
     text off-frame in both mid and end frames (scene x=5.3 too far
     right); also 0.935 value struck through by the advertised-0.95
     dashed line. Move/shrink z label, offset 0.935 clear of dashes.
  2. B06 mid-wave tally clipped at right edge ("captured 1190 · missed"
     + cut digit, digit-morph overlap visible) though end frame
     "captured 1908 · missed 92" fits; tally anchored too wide during
     wave transitions. Shrink/re-anchor tally (and check scheme label
     left margin at same timestamps).
  3. B08 end frame: mu token occludes the "n" of "never moved"
     ("mu)ever moved"). Offset token or text so settled frame is clear.
S3: B05 duplicate tally (top-right + centre "18 captured · 2 missed");
caption sync beat-proportional; TTS public-release licence unconfirmed;
audio judged by metrics, not listening; preview.mp4 superseded by final;
chapter labels internal.

## S2 fix log 2026-12-12 (producer; independent verdict above unchanged)
Fixes for the three S2 items, layout only — narration/TTS unchanged
(beats.csv + B01-B10.mp3 SHA-256 verified identical before/after):
1. B09: interval arms shifted left (mid_x -0.95), z label scale 0.82 at
   x=4.55 — "z: 1.96 (wrong here)" fully in frame; 0.935 moved inside the
   coral bar (dark ink), clear of the advertised-0.95 dashed line. t/z,
   bar-value, advertised and tag labels now rise in place instead of
   sliding across arms/bars; tag shrunk (size 26) to fit right margin.
2. B06: tally size 32->27 re-anchored x=4.15->3.8, scheme label size
   26->22 at x=-3.45 — both fit with margin during the 0.97 camera zoom
   and mid-wave digit morphs (frames 113s/117.5s/128s checked).
3. B08: mu token home raised/left (-5.2, 0.7), "mu never moved" lowered
   to y=0.25, excursion arc rerouted above the note (to (4.9, 1.15)) —
   token clear of the text in transit (171.5s/173.5s) and settled (174.2s).
Rerender: build_video.py T7_6_coverage --quality final (Tex cache seeded
from media_preview as before; no new MathTex strings), log
render/build_final_s2fix.log, exit 0. New final.mp4 225.533s, 1280x720
30fps, 5,914,593 bytes, SHA-256
5f03a7ed344e19099c09ef682db989064b9ffb682c0e41d1a03b9a703ec31c35
(matches manifest output_sha256). Gates all pass: duration, longest gap
1.49s (<=2.5), linter 0 hits, flow/bullets/Arrow/FadeIn 0, wpm 134.
Evidence frames refreshed: render/qa_frames/B06_mid.png, B06_end.png,
B08_end.png, B09_end.png. Targeted independent re-QA still required;
FAIL verdict above stands until then.

## Targeted independent re-QA 2026-12-12 — PASS (S2 fixes verified)
Scope: only the three prior S2 items + hash/ffprobe/gates + title/credits
spot + new-collision check; prior FAIL and producer fix log above preserved.
- Identity: render/final.mp4 SHA-256
  5f03a7ed344e19099c09ef682db989064b9ffb682c0e41d1a03b9a703ec31c35
  (matches manifest output_sha256 and claim 5f03a7ed), 5,914,593 bytes;
  ffprobe 225.533s, 1280x720 30fps h264 + AAC mono 48kHz.
- Gates: gate_audit.json all true (duration 180-300, gap, linter,
  no-flow/bullets); longest gap 1.49s at 128.12-129.6 (<=2.5), linter
  0 hits, wpm 134, 402 narration words (recounted from beats.csv);
  own scene grep flow/bullets/Arrow(/FadeIn: no hits; captions 37 cues,
  max line 42 chars, last cue ends 220.45s <= duration.
- Frames independently extracted from final.mp4 and inspected full-size:
  B06 113/116.8/117.5/118.2/121/128/129s, B08 171.5/174.2s,
  B09 186/192/197.5s, title 2s, credits 223s.
  1. B09 FIXED: "z : 1.96 (wrong here)" fully in frame with right margin
     at 186/192/197.5s; 0.935 sits inside coral bar, clear of the
     advertised-0.95 dashed line; t:2.13, 0.954, advertised/label tags
     all clear, no overlap with arms/bars.
  2. B06 FIXED: tally fully in frame at every sampled time incl. mid-wave
     morph (117.5s) and settled 713/37 (113s), 1428/72 (118.2s),
     1908/92 (121/128/129s); scheme label "2,000 t intervals · same
     recipe · seed 7606" clear of left edge; end fraction
     1908/2000 = 0.954 and 0.95 marker clear of proportion bar.
  3. B08 FIXED: mu token clear of "mu never moved" in transit (171.5s)
     and settled (174.2s); crossed-out sentence, correct report
     (95% t interval · n=25 · (48.3, 56.5)) and footer all legible.
- Title (2s) and credits (223s) spot-checked: text and logo plate fully
  in frame, no occlusion, no website link.
- No new collisions/clipping found in sampled frames. S3 (unchanged/
  noted, not blocking): B06 tally digits overlap transiently during the
  ~1s wave morph (e.g. 116.8-117.5s) before settling legible — in frame,
  pre-existing morph behaviour, not the prior clip; plus prior S3 items
  (B05 duplicate tally, caption sync, TTS licence, audio by metrics).
Verdict: PASS. Prior S2 FAIL superseded for this hash only.
