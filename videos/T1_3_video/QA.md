# QA — T1_3_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 273.6s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 1.3
- [x] captions cover narration, end<=duration: 41 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 246s / 274s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 478
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.74s at (187.99, 189.73); silence 20.8% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 3, 'animate_move': 73, 'rate_func_easing': 167}
- [x] GATE narration wpm (speech) 130-145: 135

## Manual review
Producer QA 2026-12-12 (rebuild to pilot v5 standard; independent QA pending).
Final: render/final.mp4 273.6s (4:34), 1280x720p30, 5,815,441 bytes,
sha256 cc4ef18a5a700990f2e6a9e4b439a87ab9b6244d4d9c1366bafa562875394b5f.
Silent render 273.8s vs planned 273.6s. Preview.mp4 regenerated as 854x480
downscale of final (see defect 1).

### Hard gates
- [x] Exactly ONE insight: a summary is meaningful only if it survives every
  re-expression allowed by the measurement level. Faculty relabelling moves
  code mean 1.85 -> 2.05 (shares/mode hold); stretching top satisfaction code
  5 -> 10 moves code mean 3.55 -> 4.55 (median category stays 4). Four-scale
  ladder, temperature and study-time beats cut per reaudit.
- [x] Duration 180-300s: 273.6s incl. 4s title + 5s credits, no logo outro.
- [x] Linter 0 hits; wpm_speech 135 (130-145); longest narration gap 1.74s
  (<=2.5s, predict/title/credits excluded); ambient/sound stem 17.0 LU below
  narration (-34.2 vs -17.16 LUFS; gate 16-20), ducked under speech.
- [x] Motion: badges permute on arcs over frozen bars, top code stretches
  elastically, mean markers slide/leap while mode/median hold; no flow/bullets
  (flow 0, bullets 0, Arrow 0, FadeIn 0). Beat animation tails after
  TIME_SCALES retime: max 1.33s (B02 predict), all others <=1.20s.
- [x] Declutter/serif/signposting: Latin Modern Roman labels, MathTex
  equations (x-bar weighted sums, g strictly increasing, median c -> g(c)),
  signposts badge swap / nominal / ordinal / allowed recoding / challenge;
  on-screen text short, narration does not read labels.
- [x] Title B00 (logo plate y=-1.15) and credits B14 (logo plate y=+1.35,
  Department of Statistics and Data Science, CUHK); NO website link anywhere
  (scene, script, description checked).
- [x] Deck-faithful, slight extension flagged: B12 reversed satisfaction
  codes is EXTENSION posed unanswered (no summary computed), flagged in
  beats.csv, brief.md and crosswalk EXTENSION row. No gated/exercise answers.
- [x] Numbers from values.json only: verify/compute.py recomputes from deck
  synthetic CSVs and asserts faculty 40/35/25, props .40/.35/.25, numerators
  185/205, means 1.85/2.05; satisfaction 2/5/10/15/8, cum 2/7/17/32/40,
  median/mode 4, numerators 142/182, means 3.55/4.55. Scene equations and
  labels parameterised from values.json (hardcoded copies removed).
  Synthetic data labelled on screen (n=100, n=40).
- [x] Captions WebVTT 41 cues, lines <=42 chars; chapters.txt B00-B14.
- [x] Narration unchanged in resume, so existing TTS kept (no stale TTS);
  per-beat speeds 76-82 in beats.csv.

### Defects found in resume inspection and fixed
1. CRITICAL: preview.mp4 (19:25 UTC) and the first resume preview build muxed
   the OLD light-theme silent render: build_video.py picks
   next(media.rglob) and stale render/media_{preview,final}/videos/
   variables_measurement/T1_3_video.mp4 (252.7s) sorted before the new
   t1_3_video render. Deleted stale variables_measurement cache dirs
   (preview+final, videos+images); final silent 273.8s is the new scene.
   WARNING for other rebuilds: check for stale module-name dirs before build.
2. Leftover B04 stream tokens 1/2/3 persisted at bottom through credits:
   now fade out after streaming into the equation.
3. B04/B05 equation collided with name/share labels and mean marker sat
   inside the Science bar: shares fade in B04, equation moved clear below
   names, marker now slides on a code line above the bars.
4. B02 summary icons overlapped door bottoms and ? token crossed the
   "Pause. Guess first." text: icons/labels lowered, ? drops beside text.
5. B06/B07 signpost icons overlapped header text ("nominal"/"ordinal"
   clipped): icon/header positions separated.
6. B08 middle-pair tokens 20/21 overlapped count 15/cumulative 32: tokens
   now sit inside the category-4 bar; cumulative row raised.
7. B09 mean label collided with "satisfaction category" and median label
   crowded the still-label: both fade at B09 start.
8. Frozen tails up to 4.8s (B07) / 3.6s (B10) / 3.5s (B04): TIME_SCALES
   retimed per beat (max 1.42, pilot precedent 1.45); tails now <=1.33s.
9. Final build first failed: no `latex` binary in environment and
   media_final/Tex cache was cold. Copied preview Tex SVG cache (21 files,
   resolution-independent) into media_final/Tex; rebuild passed. Any new
   MathTex string will need latex restored or cache seeded from preview.

### Remaining S3 (accepted)
B03 count 40 touches mode-ring top edge; B08 cumulative 32 sits close above
count 15; B02 ? token rests beside "shares" label. All readable at 720p.
Independent QA and public-release decision still pending; register/PROGRESS
not edited by producer.

### Independent QA verdict 2026-12-12 — PASS (S3 only; no S1/S2)
Independent reviewer (did not produce this video). Fresh checks, not producer
claims: ffprobe final.mp4 = 273.600s, 1280x720, 30fps, h264+aac mono 48kHz,
5,815,441 bytes, sha256
cc4ef18a5a700990f2e6a9e4b439a87ab9b6244d4d9c1366bafa562875394b5f (matches
manifest/QA claim). Deck source lock verified: fs_slides/topics/W01/T1_3
content.tex and main.pdf sha256 match SOURCE_LOCK.json/manifest.
Numbers recomputed independently from values.json and matched to deck
content.tex: faculty 40/35/25 (n=100), shares .40/.35/.25, mode Arts,
40(1)+35(2)+25(3)=185 -> 1.85, relabelled 40(3)+35(1)+25(2)=205 -> 2.05;
satisfaction 2/5/10/15/8 (n=40), cumulative 2/7/17/32/40, middle pair
20/21 in category 4, median=mode=4, 142/40=3.55, top code 5->10 gives
182/40=4.55, median category stays 4. All deck-faithful (F15-F21); synthetic
labels on screen (n=100, n=40). One insight (invariance under allowed
re-expression) holds throughout; B12 reversed codes posed unanswered, no
summary computed, flagged EXTENSION in beats.csv/brief.md/crosswalk F10 +
EXTENSION row. No gated/exercise answers. No website link in scene, script,
description or captions (grep clean); logo plate present on title B00 and
credits B14 (Department of Statistics and Data Science, CUHK).
Frames extracted fresh from final.mp4 at ~82% of every beat B00-B14 plus
14 mid-beat frames and viewed: decluttered, signposted (badge swap / nominal
/ ordinal / allowed recoding / challenge), MathTex serif equations correct
(x-bar weighted sums, g strictly increasing, median c -> g(c)), no clipping
of text at frame edges, no leftover tokens in credits.
Captions: 41 WebVTT cues, max line 42 chars, 04.000-268.550s within
duration; caption text is word-for-word the beats.csv narration (487 words
hyphen-split / 478 whitespace-split, explaining the two counts in the
automated section vs gate_audit.json); cue starts align to beat starts,
within-beat subdivision is uniform rather than word-aligned (acceptable).
Audio measured with ffmpeg loudnorm: narration -17.16 LUFS, sound_design
-34.20 LUFS (17.0 LU below, gate 16-20), mixed -18.16, final -18.21 LUFS,
true peak -1.47 dBTP. Silence scan of narration.wav (20ms windows, -45dB):
longest gap outside title/predict/credits 1.72s at 188.0-189.7s (gate_audit
1.74s at 187.99-189.73), predict guess pause 2.88s correctly excluded;
wpm 135 per gate_audit speech definition (threshold-dependent; 140-145 at
stricter thresholds, still natural). Anti-teleprompter: independent 4-gram
overlap of narration vs raw deck content.tex = 0 hits (gate linter 0).
Narration spot-check vs deck: paraphrase faithful; nominal = identity /
one-to-one relabelling, ordinal = order / strictly increasing g, equal-gaps
caveat B11 matches deck F22/F24.

Defects (all S3, accepted, none blocking):
- S3 B03 count 40 touches mode-ring top edge (producer-noted); B08 cumulative
  32 close above count 15 and ring top touches 15 (producer-noted in part).
- S3 B08 "cumulative2" label runs into the first cumulative value with no
  separator; readable but tight.
- S3 B04 mean diamond tip touches the "n" of "nobody stands here"; B02
  diamond tip overlaps the "a" of "badge average"; B12 flag icon overlaps
  the "c" of "challenge". All readable at 720p.
- S3 B01 late / B02 doors and badges are heavily dimmed (de-emphasis);
  labels still legible at 720p but low contrast.
- S3 B09 mean diamond sits below the category axis at a schematic position
  (not to category scale) while labelled x-bar=4.55; direction/leap and
  label are correct, position should not be read off the 1-5 axis.
- S3 Body labels render in a sans face despite the scene SERIF constant
  (Latin Modern Roman; apparent font fallback); MathTex is correctly serif.
  Cosmetic only, consistent throughout.

Verdict: PASS for the v5-standard gates. Public-release decision remains
Kan's; register/PROGRESS not edited by independent QA.
