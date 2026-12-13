# QA — T4_6_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 283.1s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 4.6
- [x] captions cover narration, end<=duration: 51 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 263s / 283s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 528
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.21s at (186.91, 188.11); silence 17.7% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 27, 'rate_func_easing': 49}
- [x] GATE narration wpm (speech) 130-145: 136

## Manual review
- Frame review (final qa_frames B00-B14, contact sheet inspected): title
  B00 logo plate y=-1.15 and credits B14 logo plate y=+1.35 render
  undistorted on light plate; serif signposting + header on every beat,
  no collisions, bottom caption zone clear, token text fits after fix.
- Preview defects fixed before final: token label overflow (fit-to-token),
  console line clipping (size 17), credits overrun (wait 2.3s), beat
  retiming to measured TTS (gap 3.0s -> 1.21s), per-beat TIME_SCALES so
  animation fills ~93% of each beat; B11 sway added (actual 22.92/24.0s).
- Content: one insight (ledger forecasts rows; grain decides meaning);
  deck examples only, synthetic labelled; simulated generic workflow with
  verbatim deck output lines; illustrative AI claim labelled; B12
  double-duplication EXTENSION posed unanswered; no gated answers, no
  website link, no publication.
- Crosswalk: F1-F65 covered across B00-B14; F66-F90 OMITTED rows
  (exercises/gated answers/prompt appendix). Description checked against
  values.json (inner 3, left 5, Science 50%->60%, mean 76%, dup cell 8.0).
- Final: 1280x720 30fps H.264/AAC, 283.13s; silent render 284.3s vs
  planned 283.1s, build PTS-scaled 0.996 to planned total.

## Independent QA — 2026-12-13 (PASS)

Independent re-verification (not producer claims); scenes/register/PROGRESS untouched.

- Hash/ffprobe: `render/final.mp4` sha256
  `21a96a137bb8d70779d9d5dc1291eac3bd7fa80433d77ceee7267980a667941d`
  matches manifest/claim `21a96a13…`; 1280×720, 30 fps, H.264 High
  yuv420p + AAC-LC 48 kHz mono; container 283.133 s, audio 283.100 s
  (planned/beats total 283.1 s, inside 180–300 s gate).
- Source lock: deck 4.6 at `fs_slides/topics/W04/T4_6` — content.tex
  `567b5da7…`, main.pdf `5f26ed15…`, main-selfstudy.pdf `0ab0396d…`,
  metadata.json `73f492ca…` all re-hashed and match SOURCE_LOCK.json /
  manifest; no HOLD. Deck = 90 frames by `\begin{frame}` count.
- Recompute (independent, from deck synthetic CSVs, not values.json):
  students 101 Chan Science / 102 Wong Arts / 103 Lee Business /
  104 Cheung Science; enrolments 101 STAT1011, 101 MATH1010,
  102 STAT1011, 105 STAT1011. Distinct sid 4/4 students, 3/4
  enrolments, (sid,course) 4/4. m_i = 2,1,0,0 → inner Σm_i = 3,
  left Σmax(1,m_i) = 5 (contributions 2,1,1,1); actual joins 3 / 5.
  Orphans: left-unmatched [103,104] kept NA, right-unmatched [105]
  dropped; STAT1011 3 → 2 after inner join. Science 2/4 = 50% of
  students vs 3/5 = 60% of left-join rows. Duplicated Chan:
  2×2 = 4 rows for 101, inner 3 → 5; orders×items 3×4 = 12,
  correct order_id join 4. Quiz wide 2×3 → long 6 rows, 5 scores
  (7,8,6,9,8), Wong q2 NA kept, max 10, mean 76.0%, 6 in / 6 out
  joining quiz_info; duplicated cell (7,9) → 8.0. All match
  values.json (sha256 `06c7f47b…` = manifest) and deck verbatim
  outputs `join_reshape_audit_{python,r}.txt` (ledger inner 3 left 5,
  orphans, duplicated 101, Science 0.5/0.6, long 6 / 5 / 76.0, 8.0).
- Crosswalk/gated: F1–F65 all covered across B00–B14 (no gaps);
  F66–F90 = 25 OMITTED rows with titles matching deck frames
  (exercises, gated answers F73–F79, prompt appendix). No gated
  leakage in script/scenes/description (checked distinctive gated
  content: clinic/hospital 180,000, gradebook 180/174, library
  members 202/204/206 — absent). B12 double-duplication EXTENSION
  posed unanswered only (inner ? / left ? / Science % ?, "no answer
  yet"); its solution appears nowhere. B02 predict answers are the
  deck's own main-line predict-first, resolved in B04 — not gated.
  Synthetic/illustrative/simulated-generic labelling present
  (B01/B05/B08 signposts, B10 simulated generic, B11 illustrative).
- Captions: 51 cues, 00:04.000–04:38.050 (≤ duration), max line
  42 chars, none over; caption word sequence exactly equals beats
  narration word sequence (normalised). Chapters match beat starts.
- Audio/gates (re-measured): silencedetect (−35 dB, d=0.3) on
  narration.wav reproduces gate intervals; silence 50.1 s (17.7%),
  longest gap outside title/credits 1.21 s at 186.91–188.11 s
  (≤2.5 s gate). Speech 233.0 s; 528 narration words (beats.csv)
  → 136 wpm (130–145 gate; gate file's 530-word count also → 136).
  Loudness (ffmpeg loudnorm): narration −17.33 LUFS (TP −0.98),
  sound stem −34.20 LUFS (TP −16.41) → ambient 16.9 LU below
  narration as claimed; mixed −18.31 LUFS (TP −1.90), final
  −18.37 LUFS (TP −1.38), no clipping.
  Static heuristics re-counted in scene source: flow 0, bullets 0,
  Arrow 0, FadeIn 0, Transform 0, .animate. 27.
- 4-gram linter (independent): narration vs deck content.tex,
  LaTeX-stripped normalised words — 0 hits at 4-, 5- and 6-grams,
  confirming linter 0 claim.
- Frames: qa_frames B00–B14 (1280×720) contact sheet plus frames
  extracted from final.mp4 at each beat end inspected. No
  collisions/clipping/occlusion; logo plates undistorted (B00/B14);
  B06 beat-end shows customer_id crossed + "order_id ✓ parent key";
  B10 beat-end console complete ("right-unmatched: [105]" fully
  typed, validate=/indicator=/exact FALSE tokens present — the
  qa_frame is mid-typing, final is complete); B11 claim crossed,
  C.R.O.S.S. rail + fix tokens + "program agreement ≠ right join";
  B07 bars 2→3 Science, 1/1 Arts/Business; B08 NA row kept;
  B12 question tokens only. Description numbers all match recompute.

Severity: S1 none. S2 none. S3 (non-blocking): gate_audit word
count 530 vs beats.csv 528 (wpm 136 either way); B10 windows
half-empty and a few token labels small (e.g. "Chan enrolment ×2",
"synthetic scope") but legible at 720p; qa_frames are mid-beat, so
beat-end state was verified from final.mp4 instead.

Verdict: PASS (QA_PASSED_PENDING_RELEASE — TTS licence/public
release still Kan's decision; no publication authorised).
