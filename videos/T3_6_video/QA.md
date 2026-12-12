# QA — T3_6_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 274.5s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 3.6
- [x] captions cover narration, end<=duration: 42 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 244s / 274s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 472
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.97s at (246.72, 248.69); silence 21.6% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 64, 'rate_func_easing': 108}
- [x] GATE narration wpm (speech) 130-145: 137

## Manual review
Frame-by-frame contact-sheet review of final 720p build (render/contact_sheet.png,
qa_frames B00-B13 at 70% of each beat), 2026-12-12:
- B00 title 4s, logo plate y=-1.15, undistorted; B13 credits 5s, logo y=+1.35.
- B01/B02 hook/predict decluttered, signposts clear, no answer leaked.
- B03 shift: dots + mean marker slide left together, label swaps to centre now 0
  during the move; B04 squeeze: SD-of-z bracket visible, order/doubled 3 preserved.
- B05 serif formula z=(x-xbar)/s, sign/size/no-unit, population mu/sigma; no collisions.
- B06 synthetic Exam A bracket 13, z token drops to shared axis; B07 z=1.63 vs 0.80
  (deck half-up display), names clear of bars; B08 journeys z=2.00/2.50, labels in frame.
- B09 density morph keeps right tail; B10 synthetic rainfall storm z=3.12 stays apart.
- B11 schematic skewed/symmetric labelled schematic, question unanswered.
- B12 takeaway serif, dots clear of caption zone. No website link anywhere.
- Preview defects fixed before final: z=1.62 display, bar-label overlaps/clipping,
  invisible SD bracket, signpost/header collision, transformation timing lag,
  frozen tails (TIME_SCALES + added motion; beat actuals within ~1s of planned).
- Silent render 276.3s vs planned 274.5s (0.7% stretch in assembly).
Verdict: QA PASS (pending release; no publication authorised).


## Independent QA — 2026-12-12 (subagent, read-only except this append)

Verdict: **FAIL** (S2 visual occlusions; all numeric/audio/gated gates pass).
Fix B06/B08 layout and re-render/re-QA before release. No scenes/register/PROGRESS edited.

Verified claims:
- Hash: render/final.mp4 sha256 d17a856c5d9c36b20578571705a1fb7ac31065f86dc918e5b43127fbae9e3d69
  matches manifest/claim prefix d17a856c; values.json 427d2de6... matches manifest.
  Deck 3.6 SOURCE_LOCK all 4 hashes match live deck files (content.tex 36e3a88e...,
  main.pdf ede1ba47..., main-selfstudy.pdf 0bdb6629..., metadata.json acb4ad28...).
- ffprobe: 274.533s (claim 274.5), 1280x720, h264 30fps, AAC 48kHz mono, 6,627,723 bytes.
  Beats B00-B13 sum 274.5s; hook B01 starts 4.0s; predict B02 present, unanswered;
  B11 same-z percentile posed unanswered. No website link/jamovi found.
- Recompute (independent, values.json not rewritten): exam z 13/8=1.625->1.63 deck half-up,
  8/10=0.80; journeys 6/3=2.00, 5/2=2.50; small [1,2,3,3,5,6,7,9] mean 4.5,
  s=2.7255->2.73, z range -1.28..1.65, z mean ~0, z s=1 exactly; rainfall n=12 valid
  (13 rows, -99 excluded), mean 9.25, median 3.5, s=18.83, storm z=3.1200->3.12;
  density standardised/original ratio ~1.732 constant (pure scale, shape preserved).
  Shift/scale claim correct; synthetic labels on B06/B07/B08/B10, schematic on B11.
- Crosswalk: 14 beat rows deck_frames exactly match beats.csv; all used frames exist in
  deck content.tex except fs36-credits (series credits, acceptable); 6 OMITTED rows cover
  skewness/kurtosis/workflow/CROSS/exercises. Gated: exercise_sleep (6.91/0.83) and
  exercise_symmetric values absent from script/beats/captions/scenes/values; verify/compute.py
  filters gated rows out. No gated answer leakage found.
- Captions: 42 cues, 4.000-269.450s (<=274.53), monotonic non-overlapping, max line 42 chars,
  normalised caption text exactly equals beats narration (492 hyphen-split words;
  472 whitespace words in script — both counts explained, not an error).
- 4-gram linter: independent narration-vs-content.tex normalised 4-gram check = 0 hits,
  confirming claim. Static heuristics: flow/bullets/Arrow/FadeIn/Transform = 0,
  .animate. = 64, easing tokens = 108 (51 rate_func + 30 smooth + 27 ease_*).
- Audio: narration -17.11 LUFS, sound_design -34.20 LUFS, difference 17.09 LU (claim 17.1);
  mixed -18.11, final -18.18 LUFS, TP -1.34 dB. Silence (ffmpeg -40dB): longest gap outside
  title/predict/outro ~1.94s at 246.7-248.7 (claim 1.97, threshold difference only) <=2.5 gate.
  WPM: 492 words / (274.5-59.21 silence) = 137.1 (claim 137, in 130-145).
  Note: QA automated line "speech 244s" is inconsistent with gate silence 59.2s (implies 215.3s
  non-silence); wpm gate itself recomputes correctly. Correct that line on re-QA.
- Frames: contact sheet + qa_frames B00-B13 + extracted final frames at beat ends reviewed.

Findings:
- S1: none (no wrong mathematics, no gated leakage, no HOLD breach).
- S2: B06 green "1.63" token persistently overlaps equation "13 / 8 = 1.63", reading as
  "1.6313 / 8 = 1.63" (qa_frame B06 and final frames 135s/139s). Contradicts manual QA
  "no collisions". Move token or equation.
- S2: B08 bars persistently cover the "min" in "A · 38 min" / "B · 45 min" labels
  (qa_frame B08, final 180s). Contradicts "labels in frame / names clear of bars".
  Shift labels left or bars right.
- S3: B01 "comparison = guesswork" touches/overlaps 78 token (22s); B03 crossfades briefly
  overlap text (xbar=4.5 vs "centre now 0" ~55s; "nobody overtakes anybody" vs value list ~62s)
  and qa_frame B03 axis labels are near-invisible mid-transition (legible by beat end);
  B05 formula glyphs render as capital-looking Z/S vs lowercase population z; B07 highlight
  circle clips "A · 78" at left edge; caption hyphen-splits "seventy-/eight" across cues.

## S2 fix applied — 2026-12-13 (fixer subagent; FAIL above preserved)

Minimal layout-only fix in scenes/t3_6_video.py (2 lines, no narration/script/
beats/audio change; beats.csv and script.md sha256 unchanged, builds run with
--skip-tts):
- B06: equation "13 / 8 = 1.63" slide-in target moved right,
  Xzc(z)+1.9 -> Xzc(z)+2.75 (same y=-1.15). Measured text width 2.90 units, so
  left edge now ~1.62 vs token right edge ~0.79 (~0.85 at pulse peak): clear gap.
- B08: journey name labels "A · 38 min" / "B · 45 min" size 26 -> 22 and centre
  x -6.0 -> -6.18. Measured width 1.72 units, right edge ~-5.32 vs bar start
  Xzc(0)=-5.2, left edge ~-7.04 inside frame: "min" fully clear of both bars.
  Bars/z scale unchanged.

Builds (build_video.py T3_6_video --skip-tts):
- Preview exit 0, all 13 automated checks/gates True; preview.mp4 sha256
  f9e1a8d11b8412c783efc15baa991d877591e63cc11ae0fbf8abe9f18cac911e.
  Preview qa_frames B06/B08 inspected: both occlusions gone.
- Final exit 0, all 13 automated checks/gates True (duration 274.5s, 42 cues,
  longest gap 1.97s at 246.72-248.69, linter 0 hits, flow/bullets/Arrow/FadeIn/
  Transform 0, animate_move 64, easing 108, wpm 137). First final attempt was
  SIGTERM-killed mid-render; re-run completed. Logs: render/build_fix_preview.log,
  render/build_fix_final.log.
- Final render/final.mp4: 274.533s, 1280x720 h264 30fps, AAC, 6,630,504 bytes,
  sha256 11865e942be0398bd10bb749f1f74d30bd103940a1718a0c40e93138ec3cdf72
  (supersedes d17a856c... in the FAIL section; manifest.json updated by build).
- Final qa_frames B06 (134.55s) and B08 (175.75s) plus extracted frames at
  139.5s and 180s inspected: B06 token and equation fully separated, reading
  "1.63   13 / 8 = 1.63"; B08 both "min" labels fully visible left of bars.
  render/contact_sheet.png regenerated from the new final qa_frames.
- Note: automated "speech 244s" line is build-generated (sum of per-beat mp3
  durations capped at beat length), not non-silence time (gate silence 59.2s);
  wpm gate recomputes correctly at 137. Left as generated.
- S3 items in the FAIL section untouched (out of scope). VIDEO_REGISTER.csv and
  PROGRESS.md not edited by this fix (their hashes changed during the long
  builds, i.e. updated elsewhere in parallel).

Status: S2 fixes applied and self-inspected; awaiting independent re-QA.
No release/publication authorised by this fix.

## Independent re-QA (targeted S2 fix) — 2026-12-13 (subagent, read-only except this append)

Verdict: **PASS** (both prior S2 occlusions fixed; prior FAIL section above preserved
unchanged). No scenes/register/PROGRESS edited. No release/publication authorised.

Verified claims:
- Hash: render/final.mp4 sha256
  11865e942be0398bd10bb749f1f74d30bd103940a1718a0c40e93138ec3cdf72, matching
  manifest.json output_sha256 and the claimed 11865e94 prefix (supersedes d17a856c...).
  values.json 427d2de6... still matches manifest.
- ffprobe: 274.533s, 1280x720, h264 30fps, AAC 48kHz mono, 6,630,504 bytes —
  same duration/format as the FAIL build, as expected for a layout-only fix.
- Gates: render/build_fix_final.log shows all 13 automated checks/gates True;
  gate_audit.json gates all true (duration, gap, linter, no-flow/bullets),
  longest gap 1.97s at 246.72-248.69 (<=2.5), linter 0 hits, flow/bullets/Arrow/
  FadeIn/Transform 0, animate_move 64, easing 108, wpm 137 (130-145) — identical
  gate values to the prior FAIL build.
- B06 frame check (independently extracted from final.mp4 at 135.0s and 139.5s,
  plus qa_frame/contact sheet): green "1.63" token and equation "13 / 8 = 1.63"
  are now fully separated with a clear gap; no longer reads as "1.6313 / 8".
  Prior S2 B06 occlusion resolved, including at the later/pulse stage (139.5s).
- B08 frame check (extracted at 175.75s and 180.0s, plus qa_frame/contact sheet):
  "A · 38 min" and "B · 45 min" are fully visible, in frame, and clear of both
  bars ("min" no longer covered); z = 2.00 / 2.50 labels clear. Prior S2 B08
  occlusion resolved.
- Narration unchanged: beats.csv and script.md mtimes predate the fix build and
  per-beat TTS audio/B01-B12.mp3 mtimes (2026-12-12 12:50-12:53 UTC) predate the
  scene edit (15:17 UTC) and final render (16:05 UTC), consistent with --skip-tts;
  gate silence/wpm/LUFS figures identical to the prior build.
- Captions: captions/en.vtt 42 cues, 4.000-269.450s (<=274.533), monotonic
  non-overlapping, max line 42 chars; normalised caption text exactly equals
  beats.csv narration (492 words both).
- S3 items from the prior FAIL remain untouched/out of scope for this targeted
  re-QA and do not block this verdict.
