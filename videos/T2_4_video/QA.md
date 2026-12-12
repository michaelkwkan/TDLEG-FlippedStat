# QA — T2_4_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 230.0s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 2.4
- [x] captions cover narration, end<=duration: 34 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 199s / 230s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 409
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 2.18s at (222.82, 225.0); silence 23.3% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 3, 'animate_move': 58, 'rate_func_easing': 139}
- [x] GATE narration wpm (speech) 130-145: 140

## Manual review
Rebuild-full v5 (REAUDIT: flow() beat + 23-word verbatim lift + 166 wpm in
v1). Old build archived untouched at videos/T2_4_video_rejected_v1/; fresh
directory, no stale TTS/preview/Tex/segments carried over.
- [x] Exactly ONE insight: random sampling is fair only inside the frame
  given; missing cases have inclusion probability zero, so flawless samples
  centre on the frame value (7.0) not the target (6.8). Enumeration, park
  workflow, reviews, Digest, kit poll cut (auxiliary candidates in brief).
- [x] Duration 230.0s (3:50) 1280x720 30fps; silent render 230.7s vs
  planned 230.0s (frame rounding); beat animation fill
  within ~1.2s of every beat (build_final.log beat actual lines).
- [x] Gates: linter 0 hits; wpm_speech 140 (130-145); longest narration
  gap 2.18s <= 2.5 outside predict/title/credits, ambient carries pauses;
  flow/bullets/Arrow/FadeIn 0; no flowchart/checklist beat.
- [x] Sound: synthesized ambient/Foley stem -34.18 LUFS, 17.0 LU below
  narration -17.19 LUFS (target 16-20), ducked; separate stems retained.
- [x] Values only from verify/compute.py -> values.json, asserted against
  deck expected-values file: 5,000 replies; stipulated 800@7.0 + 200@6.0
  -> 6.8, bias +0.2; n/N inside, 0 outside; duplicate 33.3% -> 52.4%
  (11/21); register coverage 80%. Dot field exact scaling (50 x 20).
  Repeated-estimate markers qualitative only, no invented estimate values.
  Harder variant posed unsolved, answer not computed; no gated answers.
- [x] Crosswalk: 97 rows — 14 beats, all 80 deck frames accounted
  (16 covered, 64 not covered (video focus)), 3 EXTENSION rows justified.
- [x] Declutter/serif/signposting: slate canvas, header signposts, stage
  cleared between acts, DejaVu Serif labels + serif-Text mathematics
  (no latex binary on VM; no MathTex cache), on-screen text <= 12 words,
  colour always paired with label/position. Title B00 4s logo plate
  y=-1.15, credits B13 5s logo plate y=+1.35, official logo undistorted
  on light pill; NO website link student-facing (grep verified).
- [x] Frame inspection: contact_sheet.png (70% of each beat) + 95% frames
  inspected; fixes applied and re-rendered: bar/equation label collisions,
  filled selection rings (stroke-only), excluded/sample/gap label
  occlusions, B04/B09 animation fill. Captions 34 cues <= 42 chars.
- [x] No publication/link; register/PROGRESS untouched; slides untouched.
S3 / not checked: full human watch-through with audio, phone playback,
screen reader; caption sync beat-proportional; TTS public-release licence
unconfirmed. Status: QA_PASSED_PENDING_RELEASE.

Final: render/final.mp4 230.0s, 5,605,817 bytes, SHA-256 5714d33d6f10a8a2dd74a3dad4f60eaf47d217d6cbea84583fae9385b6d393ef.
Final loudness -18.25 LUFS, true peak -1.31 dBTP.

## Independent QA (not producer) — 2026-12-12
Verdict: **PASS** (QA_PASSED_PENDING_RELEASE; no publication/link).
Scenes/register/PROGRESS not edited by this QA; only this QA.md appended.

Verified independently:
- Hash/ffprobe: render/final.mp4 SHA-256
  5714d33d6f10a8a2dd74a3dad4f60eaf47d217d6cbea84583fae9385b6d393ef,
  5,605,817 bytes, 230.000s, 1280x720, 30fps, 6,900 frames, H.264 +
  AAC mono 48kHz — all match manifest/QA claims. SOURCE_LOCK deck 2.4
  hashes (content.tex/main.pdf/main-selfstudy.pdf/metadata.json) and
  values.json hash 311cb488… re-verified against the live deck files.
- Gates: anti-teleprompter 4-gram linter re-run narration vs deck
  content.tex (LaTeX stripped): 0 hits. Scene heuristics: flow/bullets/
  Arrow/FadeIn 0, Transform 3, animate 58. Beats sum 230.0s, hook B01
  starts 4.0s, predict B02 present. WPM: 409 words (beats.csv; gate file
  counts 411) over ~176s speech = ~139-140 wpm, inside 130-145 either way.
- Audio: loudnorm re-measured narration -17.19 LUFS, sound_design stem
  -34.18 LUFS = 17.0 LU below narration (16-20 target), mixed -18.19,
  final -18.25 LUFS, true peak -1.31 dBTP — exact match to claims.
  Silence re-analysis (-40dB): longest gap outside title/predict/credits
  2.18s (222.82-225.0, takeaway into credits) <= 2.5s; predict pause
  32.38-36.09s is the designed pause, ambient stem carries pauses.
- Recompute (independent, not via compute.py): (800x7.0+200x6.0)/1000
  = 6.8, bias 7.0-6.8 = +0.2; SRS N=6,n=2: 15 samples, each unit in 5,
  5/15 = n/N inside, 0 outside; duplicate 1-C(5,2)/C(7,2) = 11/21
  = 52.4% vs fair 33.3%; register 9,600/12,000 = 80%; dot field
  50x20=1,000, 40/10 dots = 800/200 exact. All match deck fs24-1/7/8/
  14/21/23/24/25/30 and the deck expected-values file.
- Crosswalk: 97 rows = 14 beats + 80 deck-frame rows + 3 EXTENSION.
  The 80 frame labels match the deck's 80 frame labels exactly, in
  order (16 covered, 64 omitted by design). EXTENSION rows (50-dot
  scaling, qualitative estimate markers, posed variant) are justified
  and introduce no new claim. One insight only (fair inside the frame).
- Gated answers: none revealed. Grep of script/beats/captions/scenes/
  description finds no register worked answers (7.2%, 6.0% centre,
  1.2pp, 480/5%), no exercise/appendix answers, no URL/website link.
  B11 poses the 80%-register doubled-sample variant unsolved.
- Captions: 34 cues, max line 42 chars, 00:04.000-03:44.950, text
  exactly equals beats.csv narration (normalised). Beat-proportional
  timing (not word-aligned) as producer disclosed.
- Frames: contact sheet + independently extracted 50%/95% frames of
  every beat from final.mp4 inspected. End states correct: B03 40-in/
  10-out labelled 800/200, B04 bars 7.0/6.0h, B05 equation =6.8h with
  +0.2 bias, B06 markers centred 7.0 vs target 6.8, B07 tighter cluster
  sample x4 gap stays, B08 n/N inside P(included)=0 outside, B09
  33.3% vs 52.4% A A B C D E F, B10 centre 6.8 after repair, B11 80%
  register unsolved, B12 takeaway no link, B13 credits logo undistorted.

Findings:
- S1 (blocker): none.
- S2 (non-blocking, doc/visual polish; no rerender required for PASS):
  (a) Crosswalk "covered" overstates partial coverage for fs24-15
  (only repair principle used; worked prevalence values deliberately
  unused), fs24-21 (subset definition not stated), fs24-12 (ineligible
  entries not shown), fs24-4 (study population not named — noted in
  row). Recommend relabelling "partially covered" at next doc touch.
  (b) B09 end state: "52.4%" slightly overlaps "draw 2 from 7 entries"
  ("entries" partly occluded); B05 "+0.2 bias" label touches the 7.0h
  bar/dashed line. Both remain readable.
  (c) Producer QA wording "95% frames inspected" — render/qa_frames/
  and contact sheet are 70%-of-beat frames per build_final.log
  timestamps; this QA extracted and inspected true 50%/95% frames.
- S3 (minor / not checked): word-count basis differs (409 beats vs 411
  gate vs 412 normalised; wpm in gate regardless); B02 dimmed ghost
  text and B11 "?" token occluding one coral dot are intentional/
  readable; B06 estimate markers fall through the dot field before
  settling on the number line; caption sync beat-proportional only.
  Not checked: full human watch-through with audio, phone playback,
  screen reader, TTS public-release licence (pending Kan release).
