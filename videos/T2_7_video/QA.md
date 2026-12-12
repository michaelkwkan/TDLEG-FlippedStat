# QA — T2_7_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 247.5s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 2.7
- [x] captions cover narration, end<=duration: 39 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 224s / 248s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 440
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.54s at (137.76, 139.29); silence 19.8% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 50, 'rate_func_easing': 111}
- [x] GATE narration wpm (speech) 130-145: 135

## Manual review

Producer frame/audio inspection (v5 rebuild, 2026-12-12): preview silent
render + final qa_frames B00-B13 and contact sheets inspected; extra frames
checked at merge (125.5s) and suppression (137s). Fixes across rebuilds:
beats retimed to measured TTS (several mp3s overflowed first durations),
TIME_SCALES so animation fills beats, header/sign collisions, principle-chip
text overflow, Cap. 486 disc text, upload-gate label overlap, B11 overrun and
question-token/hall-chip collision, predict-question/sign overlap.
Final: 247.53s 1280x720 30fps H.264/AAC, 8,105,998 bytes,
SHA-256 6637318b3eec31fdf891e324413f8343f9693f16d616490b3db1c7b2f8e64aec.
Silent render 248.6s vs planned 247.5s (frame rounding over ~174 animations;
build compresses 0.996x, beat actuals all within beat). Gates: duration
180-300 pass; linter 0; wpm_speech 135 (130-145); longest narration gap
1.54s outside predict/title/credits (<=2.5); ambient stem 17.0 LU below
narration (16-20), final -18.18 LUFS / -1.01 dBTP; flow/bullets/Arrow/
FadeIn calls 0; no on-screen string >12 words.
Content: ONE insight (identifiability from combinations); exact synthetic
counts via verify/compute.py (21/3/16/7, merged 12 of 17, satisfaction split
43/31); threshold 5 labelled policy choice; AWARENESS-ONLY Cap. 486 six
principle names verbatim from deck, disclaimer on screen B08+B12 and in
description.txt, Ordinance prevails, no definitive legal advice; invented
citation labelled illustrative; hall variant posed unsolved, not computed;
gated exercises untouched; no website link (grep clean); title B00 4s logo
plate y=-1.15, credits B13 5s y=+1.35; serif signposting throughout.
Crosswalk: 14 beat rows + all 83 deck frames dispositioned + 3 EXTENSION
rows. Pre-v5 archived at videos/T2_7_video_rejected_v1/.
NOT checked: human watch-through with audio, phone playback, screen reader,
TTS public-release licence, independent QA (producer QA only; register not
edited per task). Remaining S3: faint ghost dots behind faculty labels in
B02 predict; caption cue timing is beat-proportional; silent render 1.1s
over planned from frame rounding. No publication.

## Independent QA (not producer) — 2026-12-12 HKT — PASS

Scope/method: read-only verification of the shipped artefact (hash/ffprobe,
gate_audit.json arithmetic, own frames extracted from render/final.mp4 at
2/12/28/45/62/80/100/125.5/137/152/175/200/220/236/245s plus qa_frames
B02/B05/B06/B08/B09/B12 and both contact sheets, independent recomputation
from the deck CSV without running verify/compute.py — it rewrites
values.json — deck 2.7 crosswalk/gated/legal-boundary audit, captions,
audio stems, independent 4-gram linter). No scenes/register/PROGRESS edited;
this section appended to QA.md only.

Verified claims:
- Artefact: render/final.mp4 SHA-256
  6637318b3eec31fdf891e324413f8343f9693f16d616490b3db1c7b2f8e64aec
  (matches manifest/QA claim 6637318b…), 8,105,998 bytes; ffprobe duration
  247.533s (claim 247.53), 1280x720, 30fps H.264 + AAC 48kHz mono. In
  180–300s gate. values.json SHA-256 245959d6… matches manifest.
- Source lock: all 5 deck hashes (content.tex, data/survey_synthetic.csv,
  main.pdf, main-selfstudy.pdf, metadata.json) re-hash equal to
  SOURCE_LOCK.json/manifest; deck is the locked v1.4 2.7.
- Recompute (independent, from deck survey_synthetic.csv, n=60): matrix
  [[5,4,2,2],[7,5,0,1],[6,3,1,0],[2,2,1,2],[4,0,1,1],[5,4,1,1]], faculty
  totals 13/13/10/7/6/11, 24 cells, 21 occupied / 3 empty / 16 below five /
  7 singletons / 5 size>=5, smallest occupied 1; merged Years 3+4: 17
  occupied, 12 below five; faculty×year×satisfaction: 43 occupied, 31
  singletons, sizes sum 60. All equal values.json and narration/on-screen
  numbers (B03–B07 frames checked cell by cell; B05 singleton rings at
  Business Y4, Engineering/Medicine/Social Science Y3, Science Y3+Y4,
  Social Science Y4 — correct). Threshold 5 labelled policy choice on
  screen and in narration, never law/theorem.
- Gates: gate_audit all true; static heuristics flow/bullets/Arrow/FadeIn/
  Transform calls 0 in scenes (independent grep; .animate 50), no on-screen
  string >12 words, no URL anywhere in script/scenes/captions/description.
- Audio: final loudnorm -18.18 LUFS / -1.01 dBTP (claim exact); stems
  narration -17.15 LUFS, sound_design -34.19 LUFS → ambient 17.0 LU below
  narration (16–20 gate), both 247.5s. Silence intervals in gate_audit sum
  49.05s (reported 49.1); only gaps >1.54s are title 0–4.09, predict tail
  33.94–36.11 (2.17s, inside B02), credits 241.19–247.5 — so longest gap
  outside predict/title/credits 1.54s at 137.76–139.29 confirmed; own
  silencedetect (-45dB) on narration.wav corroborates (max such gap
  ~1.44s at that threshold). Sum of B01–B12 TTS mp3s 223.5s explains the
  producer "speech 224s" line (TTS incl. internal pauses; active speech
  198.5s).
- WPM: 135 confirmed under gate tokenisation (447 words / 198.5s active
  speech = 135.1); whitespace count 440 gives 133.0 — either way inside
  130–145 (see S3 note on tokenisation).
- Anti-teleprompter 4-gram linter: independent normalisation (lowercase,
  punctuation/LaTeX stripped) of beats narration vs deck content.tex:
  0 shared >=4-word sequences. Claim linter 0 confirmed.
- Captions: 39 cues, max line 42 chars, first 4.000s, last ends 242.450s
  <= duration; caption text equals beats narration exactly after
  normalising the line-broken "quasi-/identifier".
- Crosswalk: 100 rows = 14 beats + 83 frame rows + 3 EXTENSION. The 83
  frame rows are set-equal to the 83 label=fs27-* frames in deck
  content.tex (no missing/extra); 54 omitted by design, rest covered.
  EXTENSION rows (satisfaction re-sort visualisation, hall variant posed,
  name-tag/principle-chip/gate visual framing) introduce no new claim.
- Gated/legal boundary (awareness-only): exercise/answer frames
  fs27-59…63-answer, prompt card and appendix all "omitted by design";
  no gated answer in script/scenes/captions; hall variant posed unsolved
  (B11 frame + narration ask direction only; no hall numbers in
  values.json beyond the "not computed" source note). Six Cap. 486
  Schedule 1 principle names verbatim in deck content.tex and on B08 frame
  (Purpose and manner of collection; Accuracy and duration of retention;
  Use of personal data; Security of personal data; Information to be
  generally available; Access to personal data), names only, no principle
  detail/checklist. Disclaimer on screen B08 ("Awareness only — not legal
  advice · Ordinance prevails") and B12 ("Awareness only · Ordinance
  prevails"), in narration B08 ("never legal advice… the Ordinance
  prevails") and description.txt; official sources named
  (e-Legislation/PCPD/CUHK), no link. The only "permissible" in narration
  is inside the B09 invented-citation trap, explicitly framed as a
  chatbot invention; on screen the card reads "illustrative — invented
  citation / § ? upload permitted / section number: unverifiable", is
  crossed out and removed — no fake section number is ever shown. No
  definitive legal advice or legal conclusion anywhere; upload rule is
  presented as the course rule (synthetic/approved-open), consistent with
  deck fs27-32…35.
- Frames: title/credits logo plates clean, no website link; B06 final
  frame 43 occupied / 31 singletons with 31 coral singleton dots;
  merge frame (125.5s) "12 of 17 below five" with Years 3+4 merged grid;
  suppression frame (137s) <5 labels; upload-gate tokens correct
  (synthetic/approved open pass, real marks/unsure held); one insight
  (identifiability from combinations) sustained, predict beat B02 before
  reveal B05, harder variant B11 unsolved.

Findings:
- S1: none. S2: none.
- S3 (cosmetic/documentation, non-blocking): (i) B02 faint ghost dots
  behind faculty labels (producer-noted) and the "?" token touches
  "Pause. Guess first." at ~28s; (ii) B05 per-cell superscript counts are
  small — readable at 720p, marginal on a phone; (iii) suppression frame
  keeps dimmed dots visible in <5 cells, slightly softening the narration
  "table gains gaps"; (iv) B06 settled frame is bottom-weighted with a
  large empty mid-frame; (v) caption cue timing is beat-proportional, not
  word-timed, and "quasi-identifier" breaks across lines; (vi) word-count
  tokenisation differs across artefacts (beats whitespace 440, gate_audit
  447, fully normalised 448) — wpm 133–135 under any of them, gate-safe,
  but the basis should be stated once.
- Not checked: human watch-through with audio, phone playback, screen
  reader, TTS public-release licence (audio/SOURCE.md: licence to confirm
  before release), academic review (SOURCE_LOCK: pending). No publication
  authorised by this QA.

Verdict: PASS — all producer claims (247.53s, sha 6637318b, linter 0,
135 wpm, gap 1.54s, ambient 17 LU, identifiability insight, Cap. 486
awareness-only with Ordinance prevails and no legal advice) independently
confirmed; only S3 items remain.
