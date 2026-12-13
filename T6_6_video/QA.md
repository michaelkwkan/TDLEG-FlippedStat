# QA — T6_6_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 295.1s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 6.6
- [x] captions cover narration, end<=duration: 51 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 271s / 295s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 545
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.21s at (201.41, 202.62); silence 18.8% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 42, 'rate_func_easing': 79}
- [x] GATE narration wpm (speech) 130-145: 140

## Manual review
Pending frame review.
Producer frame review (final, 19 qa_frames contact sheet + B07/thumbnail
full-size): title/credits logo plates undistorted; signposts clear of
headers; fraction bars visible in all MathTex equations (B03/B04/B10/
B11/B12/B15/B17, seeded via verify/seed_tex_cache.py, standalone.cls
absent); B07 quarter-circle arc stroke-only after fix, darts inside/
outside correctly coloured; B06 running path checkpoints labelled,
axis-zoom signposted; B14 histogram true-height bars (tail counts
187/43/1/1 visible decaying, no floor), verbatim console lines fit;
B13 observed stack 21/24 tokens. Thumbnail replaced from B14 frame
(build 58% frame was a near-blank fade). Beat actuals within 0.6s of
planned (B14 18.0/17.6 worst). No deck defects found; DECK_ISSUES.md
unchanged. Independent QA still to follow (parent dispatch).

## Independent QA verdict (2026-12-13) — FAIL

Independent review of `render/final.mp4` only as shipped: SHA-256
`3bbd92a096362f2762d44f33236ff5c16f92bfdfc14f5e9bf5097afdf8179ab8`,
295.13 s, 1280x720/30 fps H.264 + AAC (matches manifest/task). Frames
were extracted afresh from final.mp4 at 55% and 88% of every beat
(B00-B18, 38 frames; B07/B13/B14/B16 and thumbnail also full-size),
not from producer `qa_frames`. Deck read on disk: 84 frames,
"Simulation and the law of large numbers" (Topic 6.6, v1.4.1);
content.tex/main.pdf/metadata.json hashes match SOURCE_LOCK/manifest.
No register/PROGRESS edit, no publication, Topic 1.4 HOLD untouched.

### S1 (critical): none
- One insight held throughout: phat is an average of hit indicators,
  centred on p, wobbling by sqrt(p(1-p)/B); seeds buy repeatability,
  only B buys precision, neither fixes a wrong model. All beats are
  deck material (crosswalk F1-F61/F77) except B16, flagged EXTENSION
  in crosswalk/brief and posed unanswered on screen
  ("HARDER · UNANSWERED", same/tenfold/100-fold options, correct
  tenfold option present, no answer given in narration, captions or
  values.json). No new theorem/dataset/claim beyond slight extension.
- Numbers independently recomputed (fresh code, not verify/compute.py
  output alone): favourable pairs 6/36 = 1/6; hook SE at B=100 is
  0.0373 and 0.11 is 1.52 SE low; seed 6606 gives 11/100, 159/1000,
  334/2000 (0.110/0.159/0.167), SE 0.0116, interval (0.136, 0.182),
  exact 1/6 inside at 0.66 SE; seed 6607 gives 171/1000; pi seed 6616
  gives 7919/10000 hits, pi-hat 3.1676, SE 0.0162, (3.136, 3.199);
  B table 2500/10000/250000 worst-case (1389/5556/138889 at p=1/6),
  B=1000 buys about +/-0.023; rare-event 22% relative SE, 4900 /
  99900 / 399600; shuffle exact hypergeometric tail 0.024496,
  counts sum to 10000, tail 187+43+1+1 = 232, tail area 0.0232;
  Python 232/0.0232/SE 0.00151, R 244/0.0244/SE 0.00154, both
  intervals cover 0.024496; indicator SD 0.154 vs SE 0.00154.
  All on-screen/narrated values agree with these.
- Gated F70-F75 answers absent (searched script/beats/captions/
  description/scene for 0.185, 0.0194, 31.5, 2228, 7275, 0.0324:
  zero hits). Topic 1.4 five-clause contract (F43/F78) not
  reproduced (all five clause strings absent); B13 shows generic
  prompt ingredients only. No website link anywhere (no http/www/
  domain strings in script, beats, captions, description or scene).

### S2 (major, fix before release)
1. Thumbnail occlusion + spoiler: `render/thumbnail.png` (B14 frame
   + logo strip) has the bottom logo strip covering the console's
   second line entirely and cutting the first line, and
   "permute, never replace" is caught mid-fade. It also spoils the
   workflow result ("232 versus 244 hits") before viewing. Regenerate
   from a frame/time whose content clears the strip (or a non-result
   frame), fully faded in.
2. IMS credit not on screen: description.txt correctly credits
   Introduction to Modern Statistics Ch. 11, CC BY-SA 3.0, same-licence
   sharing, synthetic HK context, invented illustrative AI. On screen
   there is only B13's small "adapted design · credited in
   description"; neither B13/B14 nor the B18 credits scene names IMS
   or the licence. Add the IMS/CC BY-SA credit on screen (credits
   scene is the natural place), matching deck F77.
3. Histogram heights are not true-height: B14 bars use
   `max(h, 0.03)` (scene code), so counts 3 (x=12), 1 (x=23) and
   1 (x=24) are drawn at a floor height equivalent to about 27
   counts; x=22 (43) and x=23/24 (1 each) look near-equal, and the
   drawn tail area exceeds the true 0.0232. This contradicts the
   producer note "true-height bars ... no floor". Either draw true
   heights (slivers may vanish; label tail counts) or explicitly
   signpost a minimum visible height.
4. "VERBATIM OUTPUT" is not verbatim: B14 console line 2 concatenates
   two deck output lines and drops the interval
   ("seed=6606 B=10000 hits=232 phat=0.0232 SE=0.00151" vs deck
   "seed=6606 B=10000 hits=232" + "phat=0.0232 SE=0.00151 95%
   interval=(0.0202, 0.0262)"); version line omitted and R output is
   only a "R: 244 hits" chip, while narration claims both intervals
   cover the exact referee without either interval on screen. Show
   the shipped output lines exactly (Python and R), or relabel the
   signpost and show both intervals.

### S3 (minor)
- B09 seed-shopping chips (0.141/0.183/0.166) are invented
  illustrative values, not in deck/values.json and not labelled
  illustrative/synthetic on that beat.
- B07 shows 46 illustrative darts beside "7919/10000 hits" without
  labelling them a subset/illustration; one pink dart overlaps the
  square's top border. Quarter-circle geometry itself is true:
  arc centre at the square's corner, radius = side, inside/outside
  colouring by the correct inequality, area ratio pi/4.
- B13 visual shows only the observed 24-token stack (21 ones, 3
  zeros, tokens overlapping) although narration says 48 files dealt
  into two stacks; no actual shuffle/deal motion.
- B04 bell morph is schematic: width thirds while height grows only
  1.5 -> 2.3, so area is not preserved; acceptable as a spread
  schematic but not a density. B06 running path, B05 interval bar,
  B10 SE-halving gauge and B12 error bars are linearly true;
  B06 axis zoom is signposted, checkpoints labelled.
- Intentional cross-outs (B08 Excel, B09 kept seed, B11 zero-hits,
  B15 SD chip) reduce legibility of the crossed text; no other
  collisions or clipping found in the 38 extracted frames. Fraction
  bars render correctly in B03/B04/B10/B11/B12/B15/B17 equations.
  Title and credits logo plates are undistorted/unrecoloured;
  signposts clear of headers (ILLUSTRATIVE · INVENTED B01,
  PREDICT · SYNTHETIC B02, SEEDED RUN · SYNTHETIC B05,
  TRANSFER · SYNTHETIC B07, WORKFLOW/VERBATIM · SYNTHETIC B13/B14).

### Gates (independent measurements)
- Duration 295.13 s (180-300 pass). Longest narration-stem gap
  outside title/credits 1.21 s at 201.4-202.6 s (<=2.5 pass;
  ambient carries pauses, final-audio silencedetect at -45 dB finds
  only head/tail). Narration 545 words (558 hyphen-split), gate
  wpm_speech 140 (130-145 pass). Anti-teleprompter linter
  independently re-run against deck content.tex: 0 hits of >=4
  consecutive matching words. Loudness: narration -17.28 LUFS,
  sound stem -34.20 LUFS, ambient 16.9 LU below narration
  (16-20 pass). Captions: 51 cues, 4.000-290.050 s, max line
  42 chars, normalised caption text identical to beats narration.
  beats.csv: 19 beats, every row 11 fields, timings contiguous
  0.0-295.1 s. gate_audit.json/manifest consistent with the above.

Verdict: FAIL — no S1, four S2 (thumbnail, on-screen IMS credit,
histogram floor, verbatim-output claim), S3s as listed. Statistics,
one-insight discipline, gated/HOLD boundaries and audio/caption
gates pass; fix S2s and re-QA the changed frames/thumbnail only.

## Fix round (2026-12-13, producer; independent FAIL above preserved)

Rebuilt preview then final with build_video.py (.venv/bin/python,
--skip-tts; narration unchanged, so no fresh TTS and captions
regenerated identical in text). New final: render/final.mp4,
295.13 s, 1280x720/30 fps H.264 + AAC,
SHA-256 76591a96ef2919d3ae5ee858793b4f6d18d8c004e24d63a73c1d5b5d00f470b8.
Gates (final build + gate_audit.json): all automated checks pass;
longest narration gap 1.21 s at 201.41-202.62 s (<=2.5), wpm_speech
140 (130-145), anti-teleprompter linter 0 hits, no flow/bullets,
captions 51 cues lines <=42 chars, beats.csv 19 rows x 11 fields,
silent render 295.0 s vs planned 295.1 s (B14 actual 17.57/17.6 s).

S2 fixes:
1. Thumbnail: recomposed after the final build from the settled,
   non-spoiler B02 frame at 33.0 s, scaled proportionally to
   1075x605 wholly above the 115 px logo strip (no occlusion, no
   232/244 spoiler, fully faded in). CAVEAT: build_video.py
   overwrites thumbnail.png on every build (58% frame + strip), so
   this recompose must be repeated after any rebuild; noted in
   brief.md. Thumbnail SHA-256
   1bab0526b177c55379fd630ad514add7a5fc655781331a233d06a88d8fd8f1bb.
2. IMS credit on screen: B18 credits now carry "Shuffle design
   adapted from Introduction to Modern Statistics, Ch. 11" and
   "CC BY-SA 3.0 - shared under the same licence" (legible at full
   res, consistent with description.txt/deck F77); B13 note now
   reads "adapted from IMS Ch. 11 - CC BY-SA 3.0". Brief/crosswalk/
   script/beats visuals corrected.
3. Histogram true-height: max(h, 0.03) floor removed; bar height =
   count x scale exactly (counts 3/1/1 are true slivers), tail
   counts 187/43/1/1 labelled, on-screen tail 232/10000 = 0.0232.
4. Verbatim output: B14 console now shows the deck's shipped
   Python and R outputs in full, read from values.json
   py_output_lines/r_output_lines (asserted line-for-line in
   verify/compute.py against outputs/shuffle_python.txt and
   outputs/shuffle_r.txt): version lines, rows line, seed/hits
   lines, and phat/SE/95% interval lines (0.0202, 0.0262) and
   (0.0214, 0.0274), with "exact referee 0.0245" on screen, so the
   unchanged narration claim that both intervals cover the exact
   referee is supported on screen.

Cheap S3s also fixed: B09 seed tries labelled "illustrative seed
tries"; B07 labelled "46 darts shown" and darts inset from the
square border; B04 bell labelled "schematic spread, not to scale".
B13 shuffle-motion S3 left as is (not cheap).

Producer frame review (final): changed beats B04/B07/B09/B13/B14/
B18 inspected full-res from final.mp4 plus 19-frame qa_frames
contact sheet and thumbnail; no collisions/clipping, fraction bars
visible (B04 SE equation full-res), console lines legible, IMS
credit legible, thumbnail content wholly above strip. No website
link, gated F70-F75 answers unused, Topic 1.4 HOLD untouched, no
register/PROGRESS edit, no publication. Awaiting independent
re-QA of changed frames/thumbnail.

## Independent re-QA verdict (2026-12-13) — PASS

Targeted re-QA after the 4xS2 fix round, of `render/final.mp4` as
shipped: SHA-256
`76591a96ef2919d3ae5ee858793b4f6d18d8c004e24d63a73c1d5b5d00f470b8`
(matches task/manifest), 295.13 s, 1280x720/30 fps H.264 + AAC.
Read DECISIONS.md, the FAIL + fix sections above, brief/script/
beats/crosswalk/values/description/gate_audit/manifest, and deck
credits (F77: IMS2 Ch. 11, CC BY-SA 3.0, same-licence sharing;
content.tex/main.pdf/metadata.json and both shipped output files
hash-match SOURCE_LOCK/manifest). Frames extracted afresh from
final.mp4 (55% and 88% of every beat B00-B18; thumbnail, B04, B07,
B09, B13, B14, B18 also full-size), plus a 2 fps blank-frame scan
of the whole file. No register/PROGRESS edit, no publication,
Topic 1.4 HOLD untouched.

### S1 (critical): none
No regression: one insight, deck-consistent beats, B16 EXTENSION
still posed unanswered, gated F70-F75 answers and any website
link absent from script/beats/captions/description (searched),
five-clause contract not reproduced.

### S2 (major): all four fixes verified in final.mp4 frames
1. Thumbnail: settled B02 predict frame ("Totals of ten or more",
   6 of 36 pairs p = 1/6, broken?/wobble? chips), fully faded in,
   non-spoiler (no 232/244 or workflow result). Pixel check:
   content bounding box y 32-424, logo strip top at y=605
   (115 px strip), so all content sits wholly above the strip
   with no occlusion. Thumbnail SHA-256
   `1bab0526b177c55379fd630ad514add7a5fc655781331a233d06a88d8fd8f1bb`
   matches the fix note. Caveat stands: recompose after any
   rebuild (build_video.py overwrites it).
2. IMS credit on screen: B18 credits legibly carry "Shuffle
   design adapted from Introduction to Modern Statistics, Ch. 11"
   and "CC BY-SA 3.0 - shared under the same licence", matching
   description.txt and deck F77; B13 note legibly reads "adapted
   from IMS Ch. 11 - CC BY-SA 3.0".
3. Histogram true-height: B14 bars decay 187 (small bar) / 43
   (sliver) / 1 / 1 (invisible, labels only); pixel-measured bar
   heights are proportional to count (~0.061 px/count: 36->1 px,
   214->12, 704->42, 1641->99, 2383->146, 2409->148, 187->11),
   no floor tail. Counts sum to 10000, tail 187+43+1+1 = 232,
   on-screen "tail X>=21: 232/10000 = 0.0232" is the true drawn
   tail proportion.
4. Verbatim output: B14 console shows both shipped outputs in
   full, line-for-line vs deck outputs/shuffle_python.txt and
   outputs/shuffle_r.txt (R version line's trailing space aside):
   version, rows, seed/hits, and phat/SE/95% interval lines with
   (0.0202, 0.0262) Python and (0.0214, 0.0274) R, all legible.
   "exact referee 0.0245" is on screen; independently recomputed
   hypergeometric tail 0.024496 rounds to 0.0245 and lies inside
   both intervals, so the narration claim that both intervals
   cover the exact referee is supported on screen.

### S3 (minor)
- Fixed and verified: B09 "illustrative seed tries" label beside
  the 0.141/0.183/0.166 chips; B07 "inside = hit - 46 darts
  shown" label beside 7919/10000, darts now inset from the square
  border; B04 "schematic spread, not to scale" label, SE fraction
  bar clean.
- Remaining (non-blocking, as before): B13 shows the observed
  24-token stack only, no shuffle/deal motion for the second
  stack; intentional cross-outs (B08/B09/B11/B15) still reduce
  legibility of the crossed text. No other collisions/clipping
  in the 38 extracted frames or the 19-frame 88% contact sheet;
  fraction bars render in B03/B04/B10/B11/B12/B15/B17.

### Gates / regression checks (independent)
- Blank-frame scan at 2 fps (590 frames): blank samples only as
  isolated single samples (max 2 consecutive, 3 at the
  289-290 s credits transition after narration ends) at beat
  fade transitions, each just before a beat start in a narration
  gap; no multi-second blank during narration.
- Duration 295.13 s (180-300); longest narration gap 1.21 s
  (<=2.5); wpm_speech 140 (130-145); anti-teleprompter linter
  independently re-run against deck content.tex: 0 hits of >=4
  consecutive matching words. Captions: 51 cues, max line
  42 chars, normalised text identical to beats narration.
  beats.csv: 19 beats, every row 11 fields, timings contiguous
  0.0-295.1 s. gate_audit.json/manifest consistent.

Verdict: PASS — no S1, all four S2 fixes verified from final.mp4
frames, cheap S3 labels in place, two pre-existing non-blocking
S3s remain (B13 shuffle motion, cross-out legibility). Queues as
QA-passed pending Kan's release decision; thumbnail recompose
caveat after any rebuild stands.
