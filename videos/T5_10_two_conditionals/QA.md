# QA — T5_10_two_conditionals

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 257.8s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 5.10
- [x] captions cover narration, end<=duration: 46 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 238s / 258s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 479
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.98s at (250.82, 252.8); silence 19.3% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 6, 'animate_move': 67, 'rate_func_easing': 161}
- [x] GATE narration wpm (speech) 130-145: 142

## Manual review

Pilot v5 rebuild, resumed and finished 2026-12-12 (restart drain): stale
final.mp4 (253.2s, pre-retiming) replaced by fresh
`build_video.py T5_10_two_conditionals --quality final` build,
257.83s planned 257.8s, 1280x720/30fps, sha256
47e17f6cb5b5c96503d27012054cdc535638246157d6e7e34ed7b270f42e30bf.
Gates: duration 257.8s in 180-300; linter 0 hits; wpm 142 in 130-145;
longest gap 1.98s <=2.5s (250.82-252.80, end of takeaway into credits);
ambient/sound stem 16.8 LU below narration (-34.19 vs -17.35 LUFS) in
16-20; flow/bullets 0; captions 46 cues.
One insight: rows fixed, columns move — PPV 8.8% at 1% prevalence
(95/1,085) vs 70.4% at 20% (1,900/2,700), LR+ 9.5, accuracy 90.05%/91.00%.
verify/compute.py PASS asserted vs deck F5-F17; source-lock hashes match
current deck content.tex/main.pdf. Workflow/audit format: simulated generic
AI panel labelled on screen "AI summary — illustrative, invented, synthetic"
(deck F2; narration "invented summary ... not a real case"; casebook link
A18), morphing contingency table, calculator verification moment
(=95/(95+990) -> 0.0876, =1900/(1900+800) -> 0.7037). No flowchart/checklist
beats; serif/MathTex; signposting labels; title B00 logo plate y=-1.15,
credits B13 plate y=+1.35, no website link, no publication.
Gated: exercises/solutions/model memo unused; sequential twist posed unsolved.
Frame inspection (contact sheet B00-B13 at 70% of each beat plus end-of-beat
frames B01/B07/B08/B09/B10/B11/B12): defect found in stale final and fixed
before this build — table row/column labels ghosted through B07-B13 because
the B06 morph swapped in tab_b whose labels were never added, so B07 faded
the wrong VGroup; original labels now carried over and fade correctly.
Also fixed B05 PPV equation overlapping the positive-column box/chips
(scaled/shifted) and B06 pi label clipped at right edge (scaled/shifted).
Residual minor defects, accepted: B05 fraction numerator just touches the
column-box lower border and the final "t" of "condition present" sits under
that border; B06 pi colon touches the prevalence-bar edge. No text collisions
elsewhere; no clipped labels.
S3: TTS public-release licence unconfirmed; audio judged by metrics
(loudness/gap/wpm) not listening; caption sync beat-proportional.
Status: QA_PASSED_PENDING_RELEASE (register/PROGRESS not edited by producer).

## Independent QA (not producer) — 2026-12-12
Verdict: PASS (QA_PASSED_PENDING_RELEASE; no S1/S2).
- Hash/ffprobe: render/final.mp4 sha256
  47e17f6cb5b5c96503d27012054cdc535638246157d6e7e34ed7b270f42e30bf
  matches manifest/QA claim; 257.833s, 1280x720 h264 30fps, AAC 48kHz mono,
  6,875,643 bytes. Planned beats sum 257.8s (B00-B13).
- Source lock: all four deck 5.10 hashes (content.tex, main.pdf,
  main-selfstudy.pdf, metadata.json) re-hashed and match SOURCE_LOCK.json /
  manifest; values.json sha256 matches manifest values_sha256.
- Recompute (independent, sens 0.95/spec 0.90, N=10,000): A pi=1% ->
  95/5/990/8,910, positives 1,085, PPV 95/1,085=0.08756=8.8%,
  accuracy 90.05%, prior odds 1/99, posterior 0.0960; B pi=20% ->
  1,900/100/800/7,200, positives 2,700, PPV 1,900/2,700=0.70370=70.4%,
  accuracy 91.00%, prior odds 0.25, posterior 2.375; LR+ =0.95/0.10=9.5.
  All match values.json, narration, on-screen frames and deck content.tex
  (F2 illustrative/invented/synthetic AI claim; F8/F11 PPVs; odds/LR+ 9.5).
  verify/compute.py re-run PASS (values.json rewritten byte-identical,
  hash unchanged).
- Gates/audio: gate_audit.json rechecked against stems — narration
  -17.35 LUFS, sound stem -34.19 LUFS, difference 16.8 LU (16-20);
  wpm 142 (491 normalised words / (257.8-49.8)s speech; 479 whitespace
  words would give ~138, also in 130-145); longest gap outside
  predict/outro 1.98s (250.82-252.80, takeaway into credits) <=2.5s,
  next largest 1.77s; predict pause 37.69-40.90 excluded by design;
  flow/bullets/arrow/FadeIn heuristics 0. Audio judged by metrics, not
  listening.
- 4-gram linter (independent): narration (491 normalised tokens) vs deck
  content.tex — 0 shared 4-grams and 0 shared 5-grams.
- Captions: 46 cues, 4.000-252.750s (<= duration), max line 42 chars,
  no overlaps, text matches narration (beat-proportional sync).
- Frames: all beats B00-B13 extracted at 70% and 97% and inspected
  (full-res spot checks B00/B01/B03/B05/B06/B07/B08). Numbers on screen
  correct incl. B04/B06 tables, B07 stacked bars (95/1,085 vs
  1,900/2,700, crosses = false alarms), B08 odds axis (A 0.096, B 2.375
  correctly placed), B09 calculator =95/(95+990)->0.0876 and
  =1900/(1900+800)->0.7037 with ticks. No ghost table labels B07-B13;
  no clipped labels; title/credits logo plates clean, no website link.
- Illustrative AI: B01 panel headed "AI summary — illustrative,
  invented, synthetic", narration "invented summary ... not a real
  case", description.txt likewise; never presented as authentic.
- Crosswalk/gated: SLIDE_VIDEO_CROSSWALK.csv B00-B13 consistent with
  frames/narration; omissions declared. No gated leakage: sequential
  two-positive twist (B11) posed unsolved ("No answer from me yet");
  deck sequential answer, exercises/solutions, model memo/rubric,
  plagiarism/fare extensions absent from script/captions/description/
  scenes (grep clean except crosswalk omission rows).
- S1: none. S2: none.
- S3 (minor, accepted): B05 positive-column border touches final "t" of
  "condition present/absent" and PPV numerator 95 touches border
  (producer-noted); B03 "truly healthy" final letters touch column-box
  border; B06 pi colon touches prevalence-bar end and "row rates
  locked" touches 10,000 cell corner — all readable at full res.
  Word-count definition differs QA (479) vs gate audit (491); wpm gate
  passes either way. TTS public-release licence unconfirmed
  (audio/SOURCE.md); caption sync beat-proportional, not word-level.
