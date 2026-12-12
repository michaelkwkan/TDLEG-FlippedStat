# QA — T1_5_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 240.9s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 1.5
- [x] captions cover narration, end<=duration: 40 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 221s / 241s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 438
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.5s at (234.4, 235.9); silence 19.7% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 48, 'rate_func_easing': 115}
- [x] GATE narration wpm (speech) 130-145: 138

## Manual review
Producer QA 2026-12-12 (resume after restart interruption; independent QA pending).
Final: render/final.mp4 240.93s (4:01), 1280x720p30 h264 + aac mono 48kHz,
6,853,756 bytes, sha256
1205cd265e14a602881791e5ebdb3aca559db9c4d66a274250c1f9647b3f52b8.
Preview.mp4 regenerated as 854x480 downscale of final (preview build predated
last positional tweaks). Silent render 243.2s vs planned 240.9s (build
time-stretches to planned; ~1% visual speed-up, beat sync preserved).
First final attempt was interrupted by VM restart at B09/B10; rerun
(build_final2.log) completed exit 0. Interrupted preview logo-overlay
artefact (moov missing) was discarded; logo overlay present in final
title/credits frames.

### Hard gates
- [x] Exactly ONE insight: the same-looking numeral can be generated text
  (typed token by token, unverifiable — not necessarily wrong) or computed
  output (1083/18 = 60.17, inspectable and rerunnable). Temperature/reruns,
  fingerprint audit and four gates all serve that distinction.
- [x] Duration 180-300s: 240.93s incl. 4s title + 5s credits, no logo outro.
- [x] Linter 0 hits; wpm_speech 138 (130-145); longest narration gap 1.5s
  at 234.4-235.9 (<=2.5s, predict/title/credits excluded); ambient/sound
  stem 16.9 LU below narration (-34.19 vs -17.24 LUFS; gate 16-20),
  ducked under speech.
- [x] Motion: twin chats type, token picked and fed back into context,
  code runs over score tiles, temperature bars flatten, rerun numerals
  land staggered, tiles fuse to total and divide, blanks fill with zeroes,
  numeral travels four gates; no flow/bullets (flow 0, bullets 0, Arrow 0,
  FadeIn 0, animate_move 48, easing 115). Beat tails after TIME_SCALES
  retime: max 0.76s, no beat overrun in final build.
- [x] Declutter/serif/signposting: DejaVu Serif labels, MathTex equations
  (20 rows - 2 blank = n = 18; 1083/18 = 60.17; 1083/20 = 54.15),
  signpost header per beat (identical sentence / pause / assemble /
  plausible != computed / run the code / sampling / recompute /
  fingerprints / four gates / your turn); short on-screen text, narration
  does not read labels. Mono reserved for simulated chat/code.
- [x] Title B00 (logo plate y=-1.15) and credits B12 (logo plate y=+1.35,
  Department of Statistics and Data Science, CUHK); NO website link anywhere
  (scene, script, description, captions grep clean).
- [x] Deck-faithful, slight extensions flagged in crosswalk: simulated
  generic chat windows + kinetic token stream (F2/F4/F8), four gates as
  kinetic doors (F26-F28), queue claim 8.14/14/11 posed unanswered
  (F75/F78; solution frames omitted, answer not in values.json).
  No gated/exercise answers. Illustrative chats/reruns/temperature bars
  labelled on screen and in narration; not product measurements.
- [x] Numbers from values.json: verify/compute.py recomputes from deck
  synthetic CSVs and asserts rows 20, n 18, blanks 2, total 1083,
  mean 60.1667 -> 60.17, blanks-as-zero 54.15, SD 10.46 vs claimed 21.0,
  r -0.24, illustrative temperature 0.62/0.20/0.10/0.08 ->
  0.34/0.25/0.22/0.19, reruns 60.17/61/54.15. Scene numerals
  parameterised from values.json in resume (hardcoded copies removed).
  Source lock verified: content.tex and main.pdf sha256 match
  SOURCE_LOCK.json/manifest.
- [x] Captions WebVTT 40 cues, lines <=42 chars; chapters.txt B00-B12.
- [x] Narration unchanged in resume, existing TTS kept (no stale TTS);
  per-beat speeds 84-87 in beats.csv. Contact sheet render/contact_sheet.png
  (88% frames); qa_frames/ from final build.

### Defects found in resume inspection and fixed
1. Beat timing: B07 overran +1.9s, B09 +5.4s, B11 +0.7s; frozen tails
   B08 7.6s, B05 2.4s, B02 1.6s, B01 1.3s, B06 1.0s. TIME_SCALES retimed
   per beat + extra B08 motion (zero hop, claim pulse, pill hop);
   final tails <=0.76s, no overruns.
2. B02 predict-card labels sat on card bottom borders: label raised and
   shrunk, group rises to own centre.
3. B01 illustrative tag overlapped chat-window bottom borders: windows
   raised/shrunk, tag moved clear below.
4. B04 collapsed mini-tile artifact persisted above computed 60.17:
   mini tiles now fade out as the numeral rises.
5. B05 "blank" tile text clipped at tile scale: blank label size reduced.
6. B06 rerun tokens 60.17/61 overlapped on number line: 61 staggered higher.
7. B08 SD/causal pills occluded score tiles: moved below tiles; H4 stamp
   repositioned clear of tiles.
8. B09 gate doors left dark diamond shapes and final token/seal crowded
   right edge: doors fade to 0.04 opacity, token/seal moved inside frame.
9. B10 side pills occluded queue tiles: moved right.
10. B03 stray candidate chips (marks/roughly) lingered: fade after the
    picked piece joins the context.
11. Scene numerals hardcoded in several beats: parameterised from
    values.json (same rendered strings, MathTex cache preserved).

### Remaining S3 (accepted)
B08 H1/H4 stamps overlap each other and touch SD pill edge during hop;
B10 synthetic-claim pill touches last "min" tile edge; B02 card labels
close to bottom borders; B09 refused 54.15 token rests bottom-left of
gate 1; brief sparse moments B06 (empty number line before reruns land)
and B07 (total alone before division); B03 picked chip crosses context
chips in flight. All readable at 720p.
Independent QA and public-release decision still pending; register/PROGRESS
not edited by producer.

## Independent QA 2026-12-12 — PASS
Reviewer: independent QA (not producer). No scenes/register/PROGRESS edited;
this section appended to QA.md only. Frames extracted independently from
render/final.mp4 at 50% and 88% of every beat B00-B12, plus B03/B05/B06/B08
spot frames; producer contact sheet cross-checked against them.

### Verified claims
- Hash/media: render/final.mp4 sha256
  1205cd265e14a602881791e5ebdb3aca559db9c4d66a274250c1f9647b3f52b8
  (matches producer/manifest), 6,853,756 bytes, ffprobe 240.933s,
  1280x720 h264 30fps + AAC mono 48kHz. Preview 854x480, same duration.
  values.json sha256 ae35b412... matches manifest.
- Source lock: deck 1.5 content.tex 09a46108..., main.pdf 9aed0a36...,
  main-selfstudy.pdf 93221501..., metadata.json fe717c10... all match
  SOURCE_LOCK.json/manifest by sha256sum.
- Recompute (independent, from deck data/quiz_synthetic.csv +
  fig_temperature.csv, verify/compute.py not re-run as it rewrites
  values.json): rows 20, n 18, blanks 2 (ids 7,14), total 1083,
  mean 60.1667 -> 60.17, blanks-as-zero 1083/20 = 54.15, sample SD
  10.4614 vs claimed 21.0 (wrong SD 20.9969), r = -0.2394 -> -0.24,
  temperature low 0.62/0.20/0.10/0.08 and high 0.34/0.25/0.22/0.19
  (both sum 1.0), candidates 60.17/60.2/61/59.8, reruns 60.17/61/54.15.
  All match values.json and on-screen/narrated numerals. Scene source
  contains no hardcoded 60.17/1083/54.15/8.14 literals.
- Gates re-run (tools_gate_audit.py, read-only): duration 240.9s,
  linter 0 hits, wpm_speech 138 (444 words; 130-145 gate), longest
  narration gap outside predict/title/credits 1.5s at 234.4-235.9
  (<=2.5s; silence 47.5s/19.7% informational), narration -17.24 LUFS,
  sound stem -34.19 LUFS, ambient 16.9 LU below narration (16-20 gate),
  flow 0, bullets 0, Arrow 0, FadeIn 0, Transform 0, .animate. 48,
  rate_func/easing 115, no long on-screen strings. Title/credits audio
  in final is ambient-only (mean -36.3/-34.9 dB), no narration there.
- 4-gram anti-teleprompter: independently recomputed narration vs deck
  content.tex (LaTeX stripped, with and without numerals): 0 hits.
- Captions: 40 WebVTT cues, max line 42 chars, first cue 4.000s, last
  ends 235.85s (<= duration), normalised caption text exactly equals
  beats.csv narration (444 words both).
- Crosswalk: 99 rows = F1-F95 sequential (27 covered, 68 omitted by
  design) + 3 EXTENSION rows + final-build row. Covered frames match
  beats/chapters; extensions (simulated chats/token stream, four kinetic
  gates, queue posed) are visualisation-only with illustrative/synthetic
  labels on screen (B01/B03/B05/B06/B08/B10) and in narration.
- One insight holds on screen: B01 twin chats print identical 60.17,
  B03 token loop with file shut, B04 typed 6-0-.-1-7 stamped
  UNVERIFIABLE / "might still be right" vs computed 60.17, B05 code
  counts 18/2 and outputs 60.16667, B07 tiles fuse to 1083/18 = 60.17,
  B08 blanks-as-zero fingerprint 1083/20 = 54.15, B09 four gates.
  Generated = unverifiable, not "wrong"; computed = inspectable/rerunnable.
- Gated answers: queue variant B10 poses 8.14 across 14, 11 recorded,
  above/below + denominator questions only. Grep of script/beats/
  captions/description/values/scene found no queue solution values
  (no 10.36, 114/11, 2.91) and no website URL / jamovi anywhere.
  F79-F81 answer frames omitted in crosswalk.

### S1 (blocking)
- None.

### S2 (major)
- None.

### S3 (minor, accepted)
- B08 end state: SD pill ("SD: claimed 21.0, actual 10.46") border runs
  off the right frame edge (text fully visible); H1/H4 stamps overlap
  each other and touch the pill edge, as producer noted.
- B10: "synthetic - illustrative claim" pill occludes the last top-row
  "min" tile (reads "mi"); count still inferable from 11 min + 3 ? tiles.
- B09: verified 60.17 token and extra check circle sit hard against the
  right edge; refused 54.15 rests bottom-left of gate 1. Both readable.
- B05: code panel shows an offset double border with empty space below
  the output; synthetic pill overlaps the panel border. Readable.
- B06 brief sparse moment (empty number line before reruns land, ~123s);
  B03 picked chip transiently crosses context chips at 50%; B02 card
  labels close to card bottom borders. All readable at 720p.
- Doc inconsistency only: automated-checks header above says word count
  438 and speech 221s; actual narration is 444 words and gate speech
  basis is 240.9-47.5 = 193.5s, giving the verified 138 wpm. Video and
  gate_audit.json are correct; header line is stale.

### Verdict
PASS. All producer claims (240.93s, sha 1205cd26, linter 0, 138 wpm,
gap 1.5s, ambient 16.9 LU, generated-vs-computed 60.17, queue
unanswered) independently verified. S3 items above do not block.
Public release remains Kan's decision; TTS licence note in
audio/SOURCE.md still applies before release.
