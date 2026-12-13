# QA — T6_1_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 270.8s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 6.1
- [x] captions cover narration, end<=duration: 46 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 238s / 271s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 492
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.83s at (192.37, 194.2); silence 22.1% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 37, 'rate_func_easing': 67}
- [x] GATE narration wpm (speech) 130-145: 143

## Manual review
Producer frame review 2026-12-13: preview + final contact sheets
inspected (all 17 beats). Fixed after preview: B03 equation/x-label
overlap, B05 highlight fill, B06 mode label under fulcrum, B07 note/
equation overlap, B10 signpost/header overlap, B11 gauge position,
B13 spacing, B14 token/chip collisions; beat scales retimed (B04/B12
blank tails, B14 overflow). TTS regenerated fresh at speed 90 after
preview wpm 146 exceeded gate; final wpm 143. Final frames: title/
credits logo plates clean, MathTex serif equations legible, pmf bars,
CDF stairs with gold jump at 2, balance beam fulcrum at 1.95, squared-
gap squares, all-or-nothing morph, generic workflow panels and CROSS
audit all readable, no occlusions at rest. Sequential reveals mean
70% QA frames catch B05 note, B11 gauge and B13 seal mid-fade; all
complete by beat end. Independent QA to follow; not QA_PASSED until then.

Fix round 2026-12-13 (S2-1/S2-2, narration unchanged): B10 square
side now 3.4*sqrt(p(x))*|x-1.95|, so area is proportional to the
weighted contribution p(x)*(x-1.95)^2; on-screen formula plus
p = 0.10/0.25/0.35/0.20/0.10 and contribution labels
approx 0.380/0.226/0.001/0.221/0.420 (x=1 and x=3 near-equal areas,
as the weighted values require). Thumbnail regenerated composed
(verify/make_thumbnail.py, run after final build): title + Topic 6.1
subtitle + B06 balance-beam visual (no E(X)/Var values, no spoiler)
+ logo strip, 1280x720. Preview + final rebuilt, all automated
gates pass (see above; wpm 143, longest gap 1.83s, linter 0);
B10 full-res frame, thumbnail and 17-beat contact sheet inspected.
final.mp4 sha256
ace818e4d13cd8e5586c095c1ea0aad5b6e1c216b4f90417f28ac2b63f5095d8,
270.8s, 1280x720. Targeted independent re-QA to follow; not
QA_PASSED until then. No register/PROGRESS/publication/link changes.

## Independent QA 2026-12-13 — FAIL (S2 present; not QA_PASSED)

Evidence: read DECISIONS.md, brief/script/beats/crosswalk/source-lock/
values, and deck 6.1 content.tex in full (77 frames, F1-F77).
Hash: final.mp4 sha256 81cc5667ea2d81f395b65c089e2c6d23a89e6793deaff83cbe3b223cbd44c528
matches manifest; all 8 SOURCE_LOCK deck hashes match current deck;
values.json sha256 matches manifest. ffprobe: 270.833s, 1280x720,
30fps H.264, AAC 48kHz mono, 6,300,386 bytes.
Recomputed from shipped CSV (14 rows, 0 missing): pmf
0.10/0.25/0.35/0.20/0.10 sum 1; CDF 0.10/0.35/0.70/0.90/1.00;
P(X<2)=0.35 vs P(X<=2)=0.70; P(1<X<=3)=0.55, P(1<=X<=3)=0.80,
P(X>=3)=0.30; contributions 0/0.25/0.70/0.60/0.40, E(X)=1.95,
E(X^2)=5.05, Var=1.2475, SD=1.116915; profit 89/499/22.338;
insurance 120/1005600/1002.796; Z (0.5125/0.4875) 1.95/3.9975/
1.999375; journey 1.85/6.5275/2.554897; unweighted trap 2.00.
All narration/on-screen/description numbers agree with deck
(rounding SD(Z) approx 2.00 on screen). One insight (mass
weighting) holds across pmf/CDF/beam/profit/insurance/Z/workflow/
audit; synthetic + illustrative/invented labels present; generic
simulated chat/console, var() trap correct (deck F49); B14
0.05 mass-move EXTENSION posed unanswered, no gated F62-F66
exercise/transfer values anywhere; no website link, no proprietary
UI/logos, no publication. Captions: 46 cues, max line 42 chars,
4.000-265.750s, text = narration. Independent linter (>=4-word
deck matches): 0 hits. Audio: narration -17.26 LUFS, sound stem
-34.20 LUFS (16.9 LU below, in 16-20 gate); silencedetect on
narration stem confirms gate intervals, longest gap outside
title/predict/credits 1.83s (192.37-194.20, <=2.5s gate);
504 regex words / 211.0s speech = 143 wpm (130-145 gate).
Frames inspected: producer qa_frames all 17 beats plus independent
50%/80%/92% extracts and thumbnail; title/credits logo plates
clean at rest, bars/stairs/beam legible, MathTex symbols correct.

S1: none.
S2-1 (B10): squared-gap squares are NOT p-weighted despite header
"Distance, squared, weighted" and brief/crosswalk claim "squares
weighted by p". Scene code side = |XS-mu_x|*0.42, so area is
proportional to (x-mu)^2 only. x=1 vs x=3 square areas ratio 0.82,
but weighted contributions are 0.225625 vs 0.2205 (ratio 1.02,
nearly equal) — the visual ordering contradicts the video's one
insight. Fix: side proportional to sqrt(p(x))*|x-mu| (area =
weighted contribution), or relabel as unweighted squared distance
and show the p(x) weighting explicitly; re-render + re-QA.
S2-2 (thumbnail): render/thumbnail.png is near-blank — only
"SQUARED GAPS" signpost and logo strip, no title/bars/beam.
Regenerate from a composed frame; re-QA.
S3: B04 CDF has filled dots only, no open left-limit dots as
brief/crosswalk claim (equation P(X<2)/P(X<=2) correct); vertical
jump segments drawn. B12 console is not verbatim output
("requests" for requests_per_hour, line split) though values are
exact; chat lines omit deck file name/missing code. B11/B15
fulcrum apex overlaps the "2" axis label. B13 CROSS circles touch
fraction numerator; strike line coincides with fraction bar.
B03 ghost 2.5 token overlaps bars 2/3, no on-screen P=0 label.
B05 visual is bars, not stairs as crosswalk states; B08 has no
beam shift/scale as brief states. Caption hyphen splits
"two-/and-a-half", "eighty-/nine". Narration says "dollars"
where deck/screen say HK$. B11 "SD reaches two" unqualified
(screen approx 2.00 correct). Crosswalk source_excerpt column is
one generic sentence repeated for every beat; B00 mapped to F3.
Producer QA word count 492 (split) vs gate 504 (regex);
"incl 2s outro" vs NO_LOGO_OUTRO and 270.8s of beats.
Credits logo overlay remains visible as plate fades (92% frame).
Verdict: FAIL until S2-1 and S2-2 fixed and independently
re-checked. No register/progress/publication/link changes made.

## Targeted independent re-QA 2026-12-13 — PASS (S2 fix verified)

Scope: S2-1/S2-2 fix only, against prior FAIL above; full-content
findings there stand except as superseded here. Hash: final.mp4
sha256 ace818e4d13cd8e5586c095c1ea0aad5b6e1c216b4f90417f28ac2b63f5095d8
matches task claim and render/manifest.json output_sha256; manifest
deck hashes = SOURCE_LOCK.json and all 8 re-hashed deck files match;
values.json sha256 018481ade31745644bed6902754cfc4aa79982ef450aa6f9a6860b158119d6e2
matches manifest (verify/compute.py re-run: assertions passed, hash
unchanged). ffprobe: 270.800s, 1280x720, 30fps H.264, AAC 48kHz mono,
6,413,609 bytes. Gates (gate_audit.json, independently spot-checked):
duration in 180-300, wpm 143 (130-145), longest gap 1.83s
(192.37-194.20, <=2.5), linter 0 hits, no flow/bullets, narration
-17.26 LUFS vs sound stem -34.20 LUFS (16.9 LU below, in 16-20) —
identical to prior FAIL values, confirming narration/audio unchanged
(beats.csv/script.md untouched since before the fix; audio stems
predate final rebuild).
S2-1 FIXED (B10): scene code side = 3.4*sqrt(p)*|x-1.95|, so area =
11.56 * p(x)*(x-1.95)^2 exactly. Recomputed contributions
0.38025/0.225625/0.000875/0.2205/0.42025 (sum 1.2475); on-screen
formula "square area = p(x) x (x - 1.95)^2", p labels
0.10/0.25/0.35/0.20/0.10 and contribution labels
approx 0.380/0.226/0.001/0.221/0.420 all correct. Independent frame
extract at 170s: ordering x=4 > x=0 > x=1 approx x=3 >> x=2, x=1/x=3
areas near-equal (ratio 1.023) as weighted values require; labels
legible, no occlusions; Var(X)=1.2475, SD approx 1.117 correct.
S2-2 FIXED (thumbnail): render/thumbnail.png 1280x720 composed
(verify/make_thumbnail.py from B06 beam crop at 101.7s): FlippedStat +
"Where the Mass Balances" + Topic 6.1 subtitle + beam/weights visual
+ "probability mass as weights" + logo strip; no E(X)/Var/SD values,
no spoiler. Inspected full-res.
No regressions: captions 46 cues, 4.000-265.750s, max line 42 chars,
text = beats narration modulo known hyphen splits; neighbouring B11
frame (185s) clean, E(Z)=1.95/SD(Z) approx 2.00 correct; producer
qa_frames regenerated with final. Prior S3 list preserved unchanged
(none worsened, none blocking).
S1: none. S2: none remaining.
Verdict: PASS. No register/PROGRESS/publication/link changes made.
