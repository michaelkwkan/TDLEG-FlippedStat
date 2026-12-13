# QA — T5_6_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 294.8s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 5.6
- [x] captions cover narration, end<=duration: 48 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 274s / 295s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 546
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.13s at (288.67, 289.8); silence 18.8% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 39, 'rate_func_easing': 79}
- [x] GATE narration wpm (speech) 130-145: 137

## Manual review
Producer manual review (pilot v5), 2026-12-13. Final 288.6s (4:49), 1280x720
30fps H.264/AAC, 6,745,285 bytes, SHA-256
c5393c66300ed210f6976ff9f8a42cf503aec98cf7d9d6a1130adb6b7c09ea5a.
Preview 854x480 downscale of final (preview build also rendered and
frame-checked before final; B01/B13 opacity fixes and beat retiming applied
after preview, verified on final frames).
- [x] Exactly ONE insight: conditioning swaps the denominator; same numerator,
  different surviving world, P(A|B) != P(B|A) by the base-rate ratio,
  catastrophic when rare. Chain rule, email spam, seed germination omitted
  (crosswalk reasons); total probability/tree/workflow serve the same insight.
- [x] Title scene (Swap the Denominator + Topic 5.6 Multiplication law and
  conditional probability + soft pill logo plate y=-1.15) and credits scene
  (logo plate y=+1.35 + department credit); no website link anywhere
  student-facing (grep verified).
- [x] Deck read entire (92 frames + titlepage), source-locked by hash;
  crosswalk: 60 frames covered, 32 omitted with reasons, EXTENSION flags on
  B01/B02/B13; gated exercise/self-study answers never used; B13 posed
  unanswered and not computed in values.json; Topic 1.4 contract text not
  reproduced, HOLD untouched; deck not edited, no deck maths defect found
  (all values incl. omitted email/seed/chain audited in verify/compute.py).
- [x] Numbers only from verify/compute.py -> values.json: die 2/3, aces
  4/52 x 3/51 = 1/221, tutorial 0.80/0.45/0.625/0.64 ratio 1.25, urn paths
  20/15/15/6 over 56 and second red 5/8, commute 0.15/0.30/0.21 and 18/42,
  factory 9/10 vs 9/108 = 1/12; CSVs recomputed, fig CSVs matched, verbatim
  R/Python output lines asserted and shown in simulated generic console.
- [x] Kinetic, decluttered acts/zones, fade-before-enter, serif + MathTex
  (seeded SVG cache, verify/seed_tex_cache.py; standalone.cls absent),
  signposting incl. synthetic/illustrative labels, equation term highlights,
  no bullets/flowchart/teleprompter (flow 0, bullets 0, Arrow 0, FadeIn 0;
  on-screen strings <=12 words). Beat animation actuals within 0.4s of beat
  durations (silent render 288.5s vs planned 288.6s); contact sheet +
  qa_frames inspected at 70% and late frames; fixes applied: alarm rings,
  ghost-frame opacity, overall-rate label, branch labels, equation group
  fades, beat retiming.
- [x] Narration fresh TTS avocado_v2:MAI_03 speed 87 (speed 93 measured
  149 wpm speech, regenerated), 536 words, 137 wpm speech, longest gap
  1.13s outside predict/credits (gate <=2.5s), silence 18.7% informational,
  linter 0. Synthesized ambient/Foley stem 17.0 LU below narration
  (-34.19 vs -17.21 LUFS, target 16-20), ducked; final -18.24 LUFS,
  true peak -1.43 dBTP (measured on previous identical-audio final).
  WebVTT 48 cues, lines <=42 chars.
- [x] Workflow earns its place: simulated generic chat/console, live typing,
  verbatim verified outputs only, Excel denominator-range chips; no
  proprietary UI/logos. Free/open only; no publication, no register/PROGRESS
  edits by producer. Independent QA follows.
S3: caption cue sync beat-proportional; audio judged by metrics, not listening;
TTS public-release licence unconfirmed (release pending Kan).


## Independent QA (2026-12-13) — FAIL, S2 defects found (no S1)

Reviewer read DECISIONS.md, brief.md, script.md, beats.csv,
SLIDE_VIDEO_CROSSWALK.csv, SOURCE_LOCK.json, values.json and the entire
deck 5.6 content.tex (92 frames + titlepage, incl. gated/appendix), and
extracted fresh mid/late frames for every beat B00-B15 from final.mp4.

Verified PASS items:
- final.mp4 SHA-256 c5393c66300ed210f6976ff9f8a42cf503aec98cf7d9d6a1130adb6b7c09ea5a,
  6,745,285 bytes, ffprobe 288.600s, 1280x720, 30fps, H.264/AAC mono 48kHz;
  manifest output/values hashes match; all 16 SOURCE_LOCK deck hashes match
  files on disk; beats sum 288.6s.
- Independent recomputation (and verify/compute.py re-run, PASS, values.json
  hash unchanged): die 2/3; aces 4/52 x 3/51 = 1/221 (replaced 1/169);
  tutorial 80/100=0.80, 45/100=0.45, 125/200=0.625, 80/125=0.64, ratio
  1.25 = 0.625/0.50; urn paths 20/15/15/6 over 56, second red 35/56=5/8;
  total probability commute 0.60(0.15)+0.40(0.30)=0.21=42/200, reverse
  18/42=0.429; factory 9/10=0.90 vs 9/108=1/12=0.083; Excel
  =B2/SUM(B2:C2)=0.15 vs =B2/SUM(B2:B3)=0.429. Tutorial/commute/factory/
  email/fig CSVs and verbatim Python output lines match deck files; omitted
  email (0.175/0.058/0.569/0.053), chain three-red 2/17 and seed 0.68 also
  correct — no deck maths defect.
- Crosswalk: 60 frames COVERED, 32 deck frames OMITTED with reasons, plus
  titlepage row; EXTENSION flagged B01/B02/B13; gated exercise/self-study
  answers not used or revealed; Topic 1.4 five-clause text not reproduced;
  no website link; synthetic/illustrative labels present (B01/B06/B09/B10/
  B11/B12); exactly one insight (swap the denominator), tree/total/workflow
  serve it; workflow simulated generic chat/console, verbatim output lines,
  no proprietary UI/logos.
- Captions: 48 cues, max line 42 chars, monotonic, last end 283.55s, caption
  words exactly equal the 536 narration words. Linter independently
  re-run: 0 hits of >=4 consecutive narration words vs deck content.tex.
  Audio: narration -17.2 LUFS, sound stem -34.2 LUFS (17.0 LU below, in
  16-20 target), final -18.2 LUFS, true peak -1.3 dBFS; silencedetect
  longest gap outside predict/credits ~1.1s (gate <=2.5s; producer 1.13s);
  137 wpm on speech time (536 words / ~234.5s non-silence) in 130-145 gate.
- Frames B00-B15 (mid+late): title/credits logo plates correct and
  undistorted, denominator frame morph 100->125 with fixed 80 cell (B07),
  table cells, tree branches/labels, commute/factory bars, signposting and
  symbols otherwise legible; no clipping (B09 42/200 ends inside frame).

S2 defects (block PASS; fix and re-QA):
1. Missing fraction bars (vinculum) in four equations: B07
   0.80/0.64 = 1.25 = 0.625/0.50, B08 20/56 + 15/56 = 5/8, B09 =42/200,
   B10 P(fault|alarm) = 9/108 = 1/12 all render as stacked numbers with no
   horizontal bar at full resolution, while B03/B04/B05 fractions render
   bars correctly. In a denominator video this notation defect must be
   fixed (likely seeded TeX SVG cache) and frames re-checked.
2. B13 EXTENSION option set has no correct answer under the natural
   fixed-population reading: faults ten times commoner = 100/1000 faulty,
   alarm rates fixed (90% of faulty, 10% of healthy) gives 90 genuine and
   90 false alarms = exactly half genuine — neither "majority", "minority"
   nor "stay rare". (Keeping 990 healthy and adding faulty gives a
   minority, so the scenario is also ambiguous.) Add an "about half"
   option and/or pin down what is held fixed; keep it unanswered.

S3 notes (non-blocking): B03 "surviving world {2, 4, 6}" label sits over
faint odd tokens 3/5; B07 "ratio = base rates" label touches the 0.50
denominator; B10 first bar shows 9 alarms without a 10-faulty outline;
B11 spreadsheet chips are not labelled Excel (narration says
"Spreadsheet") and only Python verbatim output is shown (R named in chat
line only); thumbnail is a mid-B09 frame with the 0.12 segment unlabelled.

Verdict: FAIL pending S2 fixes above. No register/PROGRESS/publication/
link changes made by independent QA; producer work preserved.

## Producer fix for independent QA S2 defects (2026-12-13, FAIL above preserved)
1. Fraction bars: root cause was the seeded TeX SVG cache — expressions
   seeded via pdftocairo encoded each vinculum as a thin stroked
   <path fill="none" stroke-width="0.398">, which Manim's SVGMobject drops
   (B07/B08/B09/B10); dvisvgm-cached expressions (B03/B04/B05) used a filled
   <rect> and rendered correctly. verify/seed_tex_cache.py now compiles with
   latex (DVI) + dvisvgm --no-fonts --bbox=min (dvisvgm --pdf unavailable:
   Ghostscript 10.02 unsupported), always regenerates all 21 expressions,
   seeds BOTH media_preview/Tex and media_final/Tex, and asserts a <rect>
   bar per \frac/\dfrac. All 21 SVGs are now dvisvgm; no pdftocairo glyph
   SVGs remain. Full-resolution final frames B07 (0.80/0.64 = 1.25 =
   0.625/0.50), B08 (20/56 + 15/56 = 5/8), B09 (= 0.21 = 42/200) and B10
   (9/108 = 1/12) inspected: every vinculum present and legible
   (render/fix_frames/B07-B10_final.png, contact_B07_B13.png). The S3
   "ratio = base rates" label was also nudged down clear of the denominator.
2. B13 EXTENSION: scenario pinned and correct option added, still
   unanswered with no computation revealed. Narration now: "Suppose, in the
   same one thousand machines, faults become ten times commoner, while alarm
   behaviour within each machine type stays fixed. Predict whether genuine
   alarms become a majority, about half, a minority, or stay rare, ..."
   On screen: "same 1,000 total" + "alarm rates fixed" chips and four
   majority / about half / minority / stay rare chips with ? tokens, none
   highlighted. B13 TTS regenerated fresh (avocado_v2:MAI_03, speed 87,
   measured 27.13s); beat retimed 21.7s -> 27.9s, B14/B15 starts shifted,
   TIME_SCALE B13 1.98 -> 1.89 (animation actual 27.70s / 27.9s beat).
   script.md, beats.csv, brief.md, SLIDE_VIDEO_CROSSWALK.csv and
   audio/SOURCE.md updated; values.json unchanged (B13 still not computed).
Rebuild: preview (854x480) and final (1280x720, 30fps, H.264/AAC mono
48kHz) both rebuilt via build_video.py; silent render 294.7s vs planned
294.8s, beat actuals within 0.5s of beats. Final 294.83s (4:55),
6,947,452 bytes, SHA-256
042781d737f19131bf43092d542f7fa7004e32f6625820670b98e5910568be80
(manifest output_sha256 matches). Preview SHA-256
a1e4583bec0af121b431b8e2cfaf355462ca918faea67b71e5c647e468598245.
Gates (final build, all pass): duration 294.8s in 180-300; linter 0 hits;
wpm (speech) 137 in 130-145, 546 words; longest gap 1.13s at
(288.67, 289.8) <= 2.5s, silence 18.8% informational; ambient stem
-34.2 LUFS, 17.0 LU below narration (-17.21 LUFS, target 16-20);
flow/bullets/Arrow/FadeIn 0; captions 48 cues, lines <=42 chars, caption
words exactly equal the 546 narration words, last cue ends 289.75s.
No website link anywhere student-facing (grep verified). No
register/PROGRESS/publication/link changes made by this fix.
Targeted independent re-QA of B07-B10 fraction bars and the B13 option set
follows; producer does not self-pass.

## Targeted independent re-QA (2026-12-13) — PASS, both S2 defects fixed (no S1/S2)

Reviewer read the prior FAIL and producer fix above, DECISIONS.md,
script.md, beats.csv, brief.md, audio/SOURCE.md, manifest/gate_audit,
and extracted fresh full-resolution (1280x720) frames from the hashed
final.mp4 (not only producer fix_frames).

Verified:
- final.mp4 SHA-256 042781d737f19131bf43092d542f7fa7004e32f6625820670b98e5910568be80,
  6,947,452 bytes, ffprobe 294.833s, 1280x720, 30fps, H.264/AAC mono
  48kHz; manifest output_sha256/duration/values_sha256 match disk;
  all 16 deck hashes in manifest match deck files; beats sum 294.8s,
  B13 243.2+27.9, B14 shifted to 271.1, B15 credits 289.8-294.8.
- Fraction bars restored in fresh frames: B07 (133s) both vincula in
  0.80/0.64 = 1.25 = 0.625/0.50, "ratio = base rates" now clear below
  the denominator; B08 (152s) 20/56 + 15/56 = 5/8 all barred; B09
  (174s) = 0.21 = 42/200 barred, inside frame; B10 (195s)
  P(fault|alarm) = 9/108 = 1/12 barred. Regression spot-check B05
  4/52 x 3/51 = 1/221 and B14 takeaway clean, no clipping/collisions.
- B13 pinned and answerable, still unanswered: narration/script/captions/
  crosswalk/brief all state same one thousand machines, alarm behaviour
  within each type fixed; on-screen "same 1,000 total" + "alarm rates
  fixed" chips and four unhighlighted majority / about half / minority /
  stay rare chips with ? tokens (fresh frame 269s). Independent check:
  100 faulty x 90% = 90 genuine, 900 healthy x 10% = 90 false, exactly
  half — "about half" is the correct option; no computation or answer
  revealed in narration, visuals, or values.json (unchanged hash
  df4da7c7...; verify/compute.py re-run PASS).
- Fresh TTS/retiming: audio/B13.mp3 regenerated (avocado_v2:MAI_03
  speed 87 per audio/SOURCE.md), measured 27.135s in a 27.9s beat;
  other beats unchanged. Captions 48 cues, max line 42 chars, monotonic,
  last end 289.75s, caption words exactly equal the 546 narration words
  incl. new B13 wording at 243.2-271.05s.
- Gates: duration 294.8s in 180-300; wpm (speech) 137 in 130-145;
  anti-teleprompter linter independently re-run 0 hits of >=4 consecutive
  narration words vs deck content.tex; flow/bullets/Arrow/FadeIn 0;
  gate_audit longest gap 1.13s <= 2.5s, ambient stem -34.2 LUFS 17.0 LU
  below narration -17.21 LUFS (16-20 target); independent silencedetect
  on narration.wav: longest gap outside title/predict/credits ~1.06s.
  No website link in script/beats/brief/description/captions/scene (grep).

Verdict: PASS. Prior FAIL and producer fix preserved above. No
register/PROGRESS/publication/link changes made by re-QA. Public release
and TTS licence remain pending Kan (QA_PASSED_PENDING_RELEASE queue).
