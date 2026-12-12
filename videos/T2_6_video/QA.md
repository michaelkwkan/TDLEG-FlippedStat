# QA — T2_6_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 275.5s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 2.6
- [x] captions cover narration, end<=duration: 45 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 249s / 276s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 503
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.98s at (268.52, 270.5); silence 20.2% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 42, 'rate_func_easing': 119}
- [x] GATE narration wpm (speech) 130-145: 141

## Manual review
Producer frame inspection (preview + final contact sheets and beat-end frames
B03/B04/B05/B06/B07/B08/B10/B12): title B00 4s logo plate y=-1.15 and credits
B13 5s logo plate y=+1.35 render correctly, undistorted; decluttered slate
stage, serif signposting, synthetic/hypothetical headers on B03/B04/B05/B09
(transport)/B10/B11; bottom caption zone clear. Defects found and fixed with
re-renders: beat overruns (TIME_SCALES retimed, silent 276.8s vs planned
275.5s, all beats within ~0.7s), B03 count labels lingering into strip act and
strip tokens dropping through header, B04 central band opaque, B05 formula
term collisions and endpoint labels sliding across stage, B05 check/coverage
labels touching, B06 ceiling-bar labels overflowing bars and rounded label
colliding with 0.631, B07 y-label overlapping first stop label, B08 orphan
1/4-1/2 labels over hill, B10 random label and opt-in label collisions.
Gates (final): duration 275.5s (180-300), linter 0, wpm 141 (130-145),
longest gap 1.98s <=2.5s outside predict/title/credits, ambient stem 16.7 LU
below narration (16-20), final -18.5 LUFS / -0.79 dBTP, captions 45 cues
<=42 chars, flow/bullets/Arrow/FadeIn 0. One insight only; EXTENSION visuals
flagged in crosswalk; B11 QC variant posed unanswered (no bound/verdict in
narration, visuals or values.json); no gated exercise answers; no website
link in narration, visuals or description. Crosswalk covers all 102 deck
frames (37 used, rest omitted rows). NOT checked: human watch-through with
audio, phone playback, screen reader, TTS public-release licence.
Status: producer QA pass, pending independent QA; QA_PASSED_PENDING_RELEASE
queue only, no publication.

## Independent QA (2026-12-12, not producer) — FAIL (S1 x2)

Method: sha256 + ffprobe of render/final.mp4; own ffmpeg frames from
final.mp4 at 50%/95% of every beat B00-B13 plus full-size spot frames
(t=100/195/220s); independent recomputation in Python (verify/compute.py
also rerun, PASS); deck W02/T2_6 content.tex read for cited frames
(fs26-predict-1, fs26-13/14/15/16, fs26-36-38f gated QC solution);
crosswalk label set vs deck label set; caption parse vs beats.csv;
ffmpeg loudnorm on narration/sound/mixed/final stems; silencedetect
(-35dB) on narration stem; own 4-gram linter narration vs deck
content.tex with escaped-\% lines retained. Scenes/register/PROGRESS
not edited by this QA; only this QA.md appended.

Verified correct:
- Hash/ffprobe: sha256
  7a8d989fd19ae5bdb2976b313f79ce105844ee83e4143196044ead9ec916ef23
  matches claim/manifest; 275.533s (claim 275.5), 1280x720, 30fps h264,
  AAC 48kHz mono, 6,373,300 bytes. Beats B00-B13 contiguous, sum 275.5s.
  SOURCE_LOCK deck hashes (content/main/main-selfstudy/metadata) and
  values.json hash c71eb613... re-verified identical to live files.
- Recompute: Marist SE 0.014847, MOE 0.029100, interval 0.631-0.689,
  1/sqrt(1018)=0.031342; commute 252/600=0.42, SE 0.020149,
  MOE 0.039493, 0.381-0.459; strip 9/20=0.45; transport 744/1200=0.62,
  0.593-0.647; worst-case 0.98/sqrt(n)=0.098/0.049/0.0245 at
  n=100/400/1600 (halving per quadrupling); variance factor 1/4, SD/MOE
  factor 1/2; p(1-p) peak 0.25 at 0.5; biased half-width
  0.98/sqrt(10000)=0.0098. All match values.json and narration.
  One insight only (MOE ~ 1/sqrt(n), sampling scatter not bias).
- Crosswalk: 29 rows (14 beats + 15 OMITTED); frame-label set = deck's
  102 labels exactly (37 used, 65 omitted-only, no missing/extra).
  EXTENSION visuals flagged (crowd tokens, dot rain, travelling curve
  point, variance/SD bars, biased cluster), no new numbers.
- Gated: B11 poses QC 18/500 vs 5% unanswered; deck solution values
  (SE 0.0083, interval 0.020-0.052, one-sided bounds 0.0497/0.0524/
  0.0529, Wilson/Clopper-Pearson, 1.645) absent from
  script/beats/captions/scenes/description (values.json hits are
  moe_curve entries only). No website link, no jamovi.
- Captions/audio/gates: 45 cues, 4.000-270.450s (<= duration), max line
  42 chars, normalised text identical to beats narration, no overlaps.
  Narration -17.48 LUFS, sound stem -34.21 LUFS = 16.7 LU below
  (16-20), final -18.52 LUFS. Longest narration gap outside
  predict/title/credits reproduced: 1.98s (268.52 clipped at credits
  270.5) <= 2.5s. WPM 141 reproduced (514 gate words / 218.5s speech;
  500 whitespace words also in 130-145). Scene heuristics
  flow/bullets/Arrow/FadeIn/Transform = 0, .animate = 42.
- Frames: title/credits logo plates clean and undistorted; Marist,
  commute/strip, scatter band, MOE curve stops, variance/SD bars,
  threshold, biased trap, unanswered variant and takeaway legible;
  synthetic/hypothetical headers present; caption zone clear.

Findings:
- S1 (blocker 1, wrong formula on screen): B05 equation reads
  "SE(p-hat) = sqrt[p-hat(1-p-hat)/n] x 1.96 ~= 0.0395" (full-size
  frame t=100s). That equality chain is false: SE(p-hat)=0.0201;
  0.0395 is the MOE. Deck fs26-13 defines SE without 1.96 and fs26-16
  defines MOE95 ~= 1.96 SE(p-hat). Narration and the "margin of error"
  sub-label are correct, but the displayed left-hand side must be
  relabelled MOE (or an MOE term inserted) and the beat re-rendered.
- S1 (blocker 2, hard gate not met): anti-teleprompter linter is NOT 0
  under correct LaTeX stripping. Own 4-gram check (516 narration
  tokens vs deck) finds 1 hit: "halve quarter or stay" (B02), matching
  deck fs26-predict-1 "halve, quarter, or stay the same". Producer
  gate_audit reports 0 only because tools_gate_audit.py deck_words()
  strips %-to-end-of-line, deleting the predict options after the
  escaped "66\%" on that line. 5-gram hits = 0 and the hit is the
  predict option list, not copied prose, but the stated hard gate is
  zero >=4-word matches: reword B02 (e.g. break the 4-gram) and fix
  the gate tool's escaped-\% handling, then re-audit. This tool bug
  may also mask hits in other videos whose deck lines contain \%.
- S2 (non-blocking visual polish): B11 mid-frame labels "named method"
  and "verdict survives both?" overlap; B09 transport labels
  "majority threshold" / "0.593-0.647 wholly above" touch; B04
  "typical miss ~= 0.020" and "central 95%" labels are crossed by the
  curve/band; B10 pink dots rain through the header text (t=220s).
  All readable in context; fix opportunistically in the S1 re-render.
- S3 (minor/not checked): caption timing beat-proportional, not
  word-timed; producer final true-peak -0.79 dBTP vs loudnorm
  input_tp -1.14 here (meter difference, both safe). Not checked:
  human watch-through with audio, phone playback, screen reader, TTS
  public-release licence. Not published.

Verdict: FAIL. Producer claims 275.5s / sha 7a8d989f / 141 wpm /
gap 1.98s / ambient 16.7 LU / MOE ~ 1/sqrt(n) all verified, but
linter 0 is not reproduced (1 hit, gate-tool bug) and B05 displays a
false SE equation. Fix both S1 items, re-render, and re-run
independent QA before QA_PASSED_PENDING_RELEASE.

## Fix log (2026-12-12, producer fix of independent QA FAIL above)
Independent FAIL section above preserved unchanged. Fixes applied:
- S1-1 B05 false equation: left-hand side relabelled SE(p-hat) -> MOE;
  equation now reads "MOE = sqrt[p-hat(1-p-hat)/n] x 1.96 ~= 0.0395"
  with sub-label "SE(p-hat) ~= 0.0201" under the root term and
  "margin of error" retained. Verified on qa_frames/B05_fix_end.png
  (t=112.5s): correct chain, no label collisions.
- S1-2 B02 4-gram "halve quarter or stay": narration paraphrased to
  "Pause and commit: down to a half, a quarter, or unchanged? Pick
  one, and keep hold of your reason before a single token moves."
  (beats.csv/script.md/crosswalk updated; on-screen card now "Half,
  quarter, or unchanged?"). Stale audio/B02.mp3 + segment deleted,
  TTS regenerated (10.67s in unchanged 13.4s beat, no retime needed).
  Captions regenerated with new wording.
- S2 B11 label overlap: bottom row shrunk to size 25 and spread
  (sidedness? x=-4.3, named method? x=-1.2, verdict survives both?
  x=3.6); first attempt still overlapped ~20px at beat end, second
  render verified clean on qa_frames/B11_fix_end.png (t=253.0s).
  B02 frame qa_frames/B02.png also inspected clean. Other S2 items
  (B09/B04/B10) untouched.
- Rerendered final twice via build_video.py T2_6_video --quality
  final (logs render/build_final_fix1.log, build_final_fix2.log),
  exit 0 both. New final.mp4 sha256
  c8a56d62db11ed3f92519c198ff8efb806ad0fe7bbcb7a8c9cf42c8db4feccc2,
  275.533s, 1280x720 30fps, 6,365,375 bytes (manifest matches).
- Gates (render/gate_audit.json): linter 0 hits, wpm 141 (130-145),
  longest gap 1.98s <=2.5s, ambient 16.7 LU below narration,
  flow/bullets/Arrow/FadeIn/Transform 0, duration/captions/verify
  all pass. Register/PROGRESS/tools not edited by this fix.
Status: producer fix complete, pending independent re-QA before
QA_PASSED_PENDING_RELEASE. Not published.

## Independent re-QA (2026-12-12, targeted S1 fix, not producer) — PASS

Method: sha256 + ffprobe of render/final.mp4 vs manifest/fix log; own
ffmpeg frames from final.mp4 at t=29/35s (B02), 100/112.5s (B05),
242/253s (B11); own 4-/5-gram linter, narration (beats.csv) vs deck
W02/T2_6 content.tex with only unescaped-% comments stripped (escaped
\% lines retained); caption parse vs beats narration; verify/compute.py
rerun; loudnorm on narration/sound/final; gated-leak grep over
script/beats/captions/scenes/description; source-lock hashes rechecked.
Scenes/register/PROGRESS not edited; only this QA.md appended. Prior
independent FAIL and producer fix log above preserved unchanged.

Verified:
- Hash/ffprobe: sha256
  c8a56d62db11ed3f92519c198ff8efb806ad0fe7bbcb7a8c9cf42c8db4feccc2
  matches fix claim and manifest output_sha256; 275.533s, 1280x720,
  30fps h264, AAC 48kHz mono, 6,365,375 bytes. Beats B00-B13 contiguous,
  sum 275.5s. SOURCE_LOCK deck hashes (content/main/main-selfstudy/
  metadata) and values.json c71eb613... identical to live files.
- S1-1 B05 fixed: own frames t=100s and t=112.5s read
  "MOE = sqrt[p-hat(1-p-hat)/n] x 1.96 ~= 0.0395" with sub-label
  "SE(p-hat) ~= 0.0201" under the root term and "margin of error"
  retained; synthetic/Wald header, interval 0.381-0.42-0.459, counts
  252/348 >= 10, no collisions, caption zone clear. Recompute
  SE=sqrt(0.42*0.58/600)=0.020149, MOE=1.96*SE=0.039493; chain correct.
  verify/compute.py PASS.
- S1-2 B02/linter fixed: narration now "Pause and commit: down to a
  half, a quarter, or unchanged? Pick one, and keep hold of your reason
  before a single token moves." (audio/B02.mp3 10.67s in unchanged 13.4s
  beat); old "halve quarter or stay" absent from narration. Own linter
  (519 narration tokens vs 12,385 deck tokens, escaped-\% retained, deck
  sanity-checked to still contain "halve quarter or stay"): 4-gram hits
  0, 5-gram hits 0 — producer gate linter 0 now independently reproduced.
  Own B02 frames t=29/35s: card "Half, quarter, or unchanged? Pause.
  Commit first.", halve/quarter/stay tokens legible, no overlap.
- B11 S2 fixed: own frames t=242/253s, bottom labels "sidedness?",
  "named method?", "verdict survives both?" fully separated, no overlap;
  synthetic variant posed unanswered (18/500, 0.036 vs claim below 5%,
  no bound/verdict). Gated solution values (0.0083, 0.020-0.052, 0.0497/
  0.0524/0.0529, Wilson/Clopper-Pearson, 1.645), jamovi and website link
  absent from script/beats/captions/scenes/description.
- Narration/captions/gates: captions 45 cues, 4.000-270.450s (<=
  duration), max line 42 chars, no overlaps, normalised caption text
  identical to beats narration incl. new B02 wording. Gate audit:
  duration 275.5s (180-300), wpm 141 (130-145), longest gap 1.98s
  <=2.5s outside predict/outro, linter 0, flow/bullets/Arrow/FadeIn/
  Transform 0 (scene grep agrees, .animate=42). Loudnorm reproduced:
  narration -17.49 LUFS, sound stem -34.21 LUFS = 16.7 LU below
  (16-20), final -18.53 LUFS, true peak -1.36 dBTP (safe).

Residual (non-blocking): producer gate tool's escaped-\% stripping bug
not re-verified as fixed — immaterial here because own linter is 0, but
it may still mask hits in other videos; fix tool separately. Other
prior S2 polish items (B09/B04/B10) untouched per fix log, readable.
Not checked: human watch-through with audio, phone playback, screen
reader, TTS public-release licence. Not published.

Verdict: PASS. Both S1 blockers fixed and independently verified on
sha c8a56d62; eligible for QA_PASSED_PENDING_RELEASE queue only,
no publication.
