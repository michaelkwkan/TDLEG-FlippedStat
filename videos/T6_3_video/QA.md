# QA — T6_3_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 277.5s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 6.3
- [x] captions cover narration, end<=duration: 46 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 255s / 278s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 509
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.31s at (71.5, 72.81); silence 18.8% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 36, 'rate_func_easing': 67}
- [x] GATE narration wpm (speech) 130-145: 138

## Manual review
Pending frame review.
Producer frame inspection (preview + final qa_frames contact sheets, all 17 beats):
zones clean (signpost/header/stage/equation), no collisions after B02 label and
B05 chip fixes; MathTex fraction bars render clearly (B04 pmf, B08 limit, B11
13/4); serif + MathTex throughout; title/credits logo plates undistorted;
workflow generic simulated windows with verbatim values; thumbnail re-extracted
at 190s (build default 58% landed on a beat transition, near-blank) with logo strip.
Independent QA follows (not claimed here).

## Independent QA 2026-12-13 — FAIL (1 S2; no S1; not QA_PASSED)

Method: DECISIONS.md, brief/script/beats/crosswalk/SOURCE_LOCK/values read;
entire deck 6.3 (86 frames, content.tex) checked against beats; all 16
SOURCE_LOCK sha256 recomputed (all match, incl. content.tex abe9495c…);
final.mp4 sha256 0337d491f6721a22a2f0ca4fac4f0a9c1d829a4b9dc420095b4615d2a7eef7be,
ffprobe 277.533s, 1280x720, 30fps H.264 + AAC 48kHz mono, 6,933,864 bytes;
manifest/gate_audit re-read (duration 277.53, values sha 01d8fc97… matches).
Producer qa_frames B00-B16 plus own late-beat extractions from final.mp4 and
thumbnail inspected. No register/PROGRESS/publication/link touched.

### Verified correct (independent recomputation, not producer values)
- Clinic Poisson(3.2): pmf k=0..11, P(X=0)=0.0408, P(X<=2)=0.3799,
  P(X<=5)=0.8946, P(X>=6)=sf(5)=0.1054, P(X>=7)=sf(6)=0.0446 (endpoint slip
  correctly distinguished B01/B13), E=Var=lambda, SD=sqrt(3.2)=1.79.
  Lambda 2 vs 4 pmfs match fig CSV; morph shifts right and widens.
- Scaling: half hour lambda=1.6, P(X=0)=0.2019, P(X>=4)=0.0788.
- Limit: (1-2/n)^n = 0.1216/0.1340/0.1352 at n=20/200/2000 -> e^-2=0.1353,
  np=lambda fixed stated on screen; slicing visual is a fair EXTENSION of
  deck F18 bridge.
- Approximation P(X>=5): exact/Poisson 0.0517/0.0527 (n=200,p=0.01),
  0.5688/0.5595 (50,0.10), 0.5852/0.5595 (20,0.25); errors 0.001->0.026;
  variance ratios 1/(1-p) correct in values.json.
- Daily synthetic (n=20, from CSV): mean 6.1, sample var 26.9368, ratio
  4.42, D=19*var/mean=83.9; bins obs [5,7,3,2,3] vs exp
  [1.15,7.44,8.14,2.82,0.45] — quiet+extreme excess, middle depleted.
  Two-rate 1/7: mu=4, tau^2=9, Var=mu+tau^2=13, ratio 13/4=3.25;
  "inflate lambda" correctly rejected.
- Workflow synthetic clinic: 63 rows, 3 missing (-99), n=60,
  lambda-hat 3.2333, var (ddof=1) 2.8938 (ddof=0 would be 2.8456, ratio
  0.8801 — chip correctly names ddof=1), var/mean 0.8950, D=52.80 on 59 df,
  chi-square approx p=0.7018, sf(5)=P(X>=6)=0.1092 vs sf(6)=P(X>=7);
  verbatim R/Python outputs carry identical headline values; generic
  simulated chat/console, no proprietary UI, no five-clause contract text.
- Deck expected-values defect confirmed exactly as logged in DECK_ISSUES.md:
  summary line var=0.3499/ratio=0.0574/D=1.09 is the overwritten loop
  variable (transfer P(X=0)); PASS lines and deck F29-F31 carry correct
  26.94/4.42/83.9. Video uses correct values; deck not edited.
- One insight holds (lambda = expected count per stated window fixing centre
  and variance together); limit/approx/workflow beats subordinate to it and
  slide-consistent. Labels present: ILLUSTRATIVE·INVENTED (B01), PREDICT·
  ILLUSTRATIVE (B02), CLINIC·ILLUSTRATIVE (B05), SYNTHETIC DAILY COUNTS
  (B10), WORKFLOW·GENERIC TOOL + synthetic file (B12); description labels
  all scenarios illustrative/synthetic, no website link anywhere.
- B14 EXTENSION (two hours, threshold 12) posed unanswered with options;
  no answer computed in values.json/script/scene/captions/description;
  scheme follows F2+F12 proportionality. Gated F69-F73 answers absent from
  script/beats/scene/captions/description/values (distinctive values
  searched); seedlings/HK help desk/checklist/appendix omitted as declared.
- Bars true-height proportional from values.json (clinic scale 8.5,
  lambda2/4 scale 7.0, approx 3.4, daily 0.32; only sub-visible tail bars
  floored at 0.05 units). Fraction bars clear: B04 pmf e^-lambda lambda^k/k!,
  B08 (1-2/n)^n, B11 13/4; MathTex lambda/mu/tau/sqrt in equations.
  Title/credits logo plates undistorted on light plate at full opacity;
  credits text correct. No clipping; zones clean in all 17 beats.
- Captions: 46 cues, max line 42 chars, 04.000-272.450s within duration,
  text matches narration (only "sixty-/three" hyphen split). Audio:
  narration -17.21 LUFS, sound stem -34.19 LUFS = 17.0 LU below (16-20
  gate); own silencedetect (-45dB) longest internal gap 1.24s at
  71.57-72.80 (gate audit 1.31s at its threshold; both <=2.5s). Linter:
  own 4-gram check of narration vs deck text = 0 hits. WPM: 509 words by
  whitespace (gate 519 hyphen-split); speech wpm ~136-138 either way,
  inside 130-145. Duration/gap/linter/static gates pass.

### S1
- None. No wrong number, claim, endpoint, or gated leakage found.

### S2 (must fix + rerender + targeted re-QA)
- B09 approximation bars never name the event: deck F23/F24 define the
  comparison as P(X>=5), but narration says only "exact tail", on-screen
  chips/legends show n,p and values with no P(X>=5) label, and captions/
  description/crosswalk likewise omit the threshold. The six headline
  probabilities are correct but undefined for the viewer — the same
  endpoint-naming discipline the video itself teaches (B12/B13). Fix: add
  a "P(X>=5)" signpost/chip (MathTex) to B09 and the threshold to the
  crosswalk/description; narration change optional if the label is clear.

### S3 (polish, fix in same rerender)
- Chips use ASCII "lambda", "sqrt(3.2)", "<=", ">=", "->" while equations
  use proper MathTex symbols; signposting standard prefers symbols.
- B11/B13 cross-out lines strike through chip text (legible at 720p, but
  heavy); B05 top chips touch border-to-border.
- Credits/title fade: logo overlay outlives the light plate in the last
  ~1s, leaving dark logo text on the dark canvas (frame 277.2s).
- Thumbnail is the B11 frame + logo strip with the crossed-out chip
  prominent and no title; readable but weak.
- Crosswalk B12 lists p=0.7018 and brief lists D=83.9 (daily), neither
  shown/narrated in the video — doc overclaim, not a video error.
- B14 does not restate steady/independent assumptions across the two hours.

Verdict: FAIL on the single S2 (B09 undefined event) only. Content, maths,
source lock, gates, captions, audio, labels, EXTENSION and gated-answer
handling all pass independent verification. Producer claim "PASS only no
S1S2" not sustained. Not QA_PASSED; no register/PROGRESS edited, nothing
published, no link added. Human watch-through and TTS public-release
licence confirmation remain pending per audio/SOURCE.md.

## Producer fix 2026-12-13 (S2 + low-risk S3; targeted re-QA follows, not QA_PASSED)
- S2 B09: gold MathTex chip "event: P(X>=5)" (proper >= symbol) fades in
  before the axis/bars and stays up the whole beat, pulsing with the error
  chip; legends shifted left for clearance. B09 TIME_SCALE 1.79->1.68 keeps
  beat actual 17.97s/18.1s. Narration/captions/TTS unchanged (on-screen
  endpoint explicit, per QA "narration change optional if label is clear");
  threshold added to crosswalk B09, description, script/beats visual, brief.
- S3 logo fade: credits hold lengthened (wait 1.6->2.05s) and shared
  build_video.py credits logo overlay fade-out changed end-0.4/d=0.4 to
  end-0.9/d=0.8 (mirrors title), so plate and logo fade together; frame
  276.9s inspected, logo still on light plate.
- S3 thumbnail: re-extracted from title frame (2.6s, "One Rate, Two Jobs" +
  Topic 6.3 + logo plate) with standard logo strip, replacing crossed-out
  B11 frame. Other S3 items (ASCII chips, cross-out weight, doc overclaim,
  B14 assumptions) not changed.
- Rebuilt preview + final (--skip-tts, .venv python); all automated gates
  pass both builds. Final 277.533s, 1280x720 30fps H.264 + AAC 48kHz mono,
  6,963,423 bytes, sha256
  2bacc08ef19915aa8a5b2c96ff041acb98333c04a7eaa5b82a6af0f183945037.
  Preview sha256 6555e1245b6fb9918d23025bd3f8848188bcd7367503a0cb8874b5f07010eab8;
  thumbnail sha256 b7fbfdb5d1d851d02f8bcae3095058895247478b50bd2e7c9562d56caf4d3437.
  B09 early/mid/end, credits end, thumbnail and 17-beat contact sheet
  inspected: chip legible at 480p and 720p, no collisions. No register/
  PROGRESS/publication/link touched.

## Independent targeted re-QA 2026-12-13 — FAIL (original S2 fixed; 1 new S2 doc/source regression; no S1; not QA_PASSED)

Method: prior FAIL + producer fix + DECISIONS.md read; hash/ffprobe/manifest/
gate_audit recomputed; own frame extractions from final.mp4 at B09
142.6/143.5/145/145.5/146.5/147.5/148.5/150/155/158.5/159.8s, title
2.6/3.7s, credits 273.5/275.5/276.5/276.9/277.2/277.45s; 17-beat qa_frames
contact sheet, thumbnail, scene + shared build_video.py inspected;
captions/narration/linter/audio/source-lock independently rechecked.
No register/PROGRESS/publication/link touched.

### Verified fixed / no regression
- final.mp4 sha256
  2bacc08ef19915aa8a5b2c96ff041acb98333c04a7eaa5b82a6af0f183945037,
  6,963,423 bytes, ffprobe 277.533s, 1280x720, 30fps H.264 + AAC 48kHz
  mono; preview 854x480/277.533s sha 6555e124...; thumbnail sha
  b7fbfdb5... — all match producer claim. Manifest output_sha256 and
  values_sha256 01d8fc97... match recomputation; all 17 SOURCE_LOCK
  hashes match. Gate audit: duration 277.5, wpm 138, longest gap 1.31s
  at 71.5-72.81, linter 0, static heuristics flow/bullets/arrow/fadein/
  transform all 0, narration -17.21 LUFS vs sound stem -34.19 (17.0 LU
  below). Own narration-stem gap check (-45dB, 0.05s windows): longest
  internal gap 1.30s at 71.5-72.8 (title/credits excluded), <=2.5s gate.
  Own 4-gram linter narration vs deck content.tex: 0 hits.
- B09 event chip: gold MathTex "event: P(X>=5)" with proper >= symbol.
  Absent only during signpost/header entrance (142.6-145s); fading in
  145.5s, fully legible by 146.5s — before axis/bars (147.5s) and before
  any bar value — then held through 150/155/158.5s, pulsing with error
  chip, fading only with the whole beat at 159.8s. Legible at 720p and
  in 854x480 downscale; no collision with shifted legends
  (exact binomial / Poisson(np)) or header. Bars/values unchanged and
  recomputed: P(X>=5) exact/Poisson 0.0517/0.0527 (n=200,p=0.01),
  0.5688/0.5595 (50,0.10), 0.5852/0.5595 (20,0.25), errors
  0.001/0.009/0.026. Original S2 is fixed on screen.
- Threshold now in description ("event P(X>=5)"), crosswalk B09,
  script B09 visual and brief (approx P(X>=5)); no website link in
  description/script/beats/crosswalk. Narration unchanged (B09 text as
  before, 509 words whitespace); captions unchanged in substance:
  46 cues, 04.000-272.450s, max line 42 chars, normalised caption text
  identical to beats narration. Beat actual B09 17.97s/18.1s, B16
  4.83s/5.0s in build log; total duration unchanged.
- Credits fade: shared build_video.py credits logo overlay now
  fade-out end-0.9/d=0.8, identical formula to title (title unchanged);
  scene credits hold wait 2.05s. Frames 276.5/276.9/277.2s show logo
  and light plate fading together — no dark-logo-on-dark-canvas orphan
  as at 277.2s in prior build; 277.45s near-blank canvas. Title frame
  and fade clean, logo plate undistorted.
- Thumbnail is now title frame ("One Rate, Two Jobs", Topic 6.3, logo
  plate) + standard bottom logo strip, replacing crossed-out B11 frame;
  readable (S3: logo therefore appears twice, plate + strip).
- 17-beat contact sheet: no new collisions/clipping; other prior S3
  items (ASCII chips, cross-out weight, doc overclaim, B14 assumptions)
  unchanged, as declared.

### S1
- None.

### S2 (must fix; doc/source only, no rerender needed)
- beats.csv B09 row is malformed by the fix edit: the new visual text
  "Gold MathTex event chip event: P(X>=5) before bars, held all beat; ..."
  contains an unquoted comma, so the row parses as 12 fields vs 11 for
  every other row. Columns shift: scene_class=" held all beat; ...",
  m_code="T6_3_video", value_keys="M1, M5", deck_frame="approx",
  tts_speed="F17, F23, F24, F25, F26", extra field "90". Consequences
  already visible: render/chapters.txt B09 reads "(deck approx)" instead
  of F17/F23-F26; a future rebuild without --skip-tts would pass the
  deck-frame string as B09 --speed to TTS. Video/narration/captions are
  unaffected (leading fields intact, gates pass), but the production
  source must not be passed/backed up malformed. Fix: quote the B09
  visual field (or remove the comma), regenerate chapters.txt, and
  confirm all rows parse to 11 fields with deck_frame="F17, F23, F24,
  F25, F26", value_keys="approx", tts_speed="90". No rerender required
  if final.mp4 hash stays 2bacc08e...; targeted doc recheck only.

Verdict: FAIL on the single new S2 (malformed beats.csv B09 / chapters)
only. Original B09 undefined-event S2, credits-fade and thumbnail S3s
are fixed; content, maths, gates, captions, audio and linter pass.
Not QA_PASSED; no register/PROGRESS edited, nothing published, no link
added. Human watch-through and TTS public-release licence confirmation
remain pending per audio/SOURCE.md.

Coordinator doc fix 2026-12-13: quoted B09 visual field in beats.csv (11 fields/row; deck_frame F17, F23, F24, F25, F26; value_keys approx; tts_speed 90) and regenerated render/chapters.txt. Final MP4 unchanged sha256 2bacc08e. Targeted doc recheck dispatched.

## Independent targeted doc recheck 2026-12-13 — PASS (no S1; no S2)

Scope: only the malformed `beats.csv` B09 row / regenerated
`render/chapters.txt` regression from the preceding targeted re-QA; prior
verified content, maths, captions, audio and visual findings preserved.
No register/PROGRESS edited, nothing published, no link added.

- `beats.csv` independently parsed with Python `csv`: header plus all
  17 beat rows (B00-B16) parse to exactly 11 fields; no overflow/extra
  field on any row. B09 now parses as scene_class `T6_3_video`,
  m_code `M1, M5`, value_keys `approx`,
  deck_frame `F17, F23, F24, F25, F26`, tts_speed `90`, with the quoted
  visual field intact: "Gold MathTex event chip event: P(X>=5) before
  bars, held all beat; paired exact vs Poisson bars for three scenarios;
  error chips 0.001 and 0.026; p labels".
- `render/chapters.txt`: all 17 rows independently regenerated from
  beats start_s/beat_id/beat_type/deck_frame and match byte-for-byte
  line content, including `00:02:22 B09 build (deck F17, F23, F24, F25,
  F26)`; no `(deck approx)` remains.
- Final unchanged: `render/final.mp4` sha256
  `2bacc08ef19915aa8a5b2c96ff041acb98333c04a7eaa5b82a6af0f183945037`,
  6,963,423 bytes; ffprobe 277.533s, 1280x720, 30fps H.264 + AAC
  48kHz mono, matching manifest `output_sha256`. Gate audit unchanged
  in substance: duration 277.5s, wpm 138, longest gap 1.31s
  (71.5-72.81s), linter 0, static heuristics flow/bullets/arrow/
  fadein/transform all 0, narration -17.21 LUFS vs sound stem
  -34.19 LUFS (17.0 LU below); all four recorded gates true.

### S1
- None.

### S2
- None. The sole preceding S2 (malformed B09 / chapters) is fixed.

Verdict: PASS / QA_PASSED for the targeted doc recheck, preserving the
preceding re-QA's verified fixes. Human watch-through and TTS
public-release licence confirmation remain pending per audio/SOURCE.md;
this is not a publication or release approval.
