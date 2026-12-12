# QA — T1_6_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 241.1s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 1.6
- [x] captions cover narration, end<=duration: 38 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 220s / 241s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 426
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.34s at (162.75, 164.08); silence 21.1% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 36, 'rate_func_easing': 63}
- [x] GATE narration wpm (speech) 130-145: 134

## Manual review
Final 720p30, 241.13s, 7,398,987 bytes,
SHA-256 e9b476fd27dfd2b83050e7b9a99bea7e76c3b12319d97cf87277a682ce97c154.
Build: `build_video.py T1_6_video --quality final` (resume3 log; two earlier
final attempts interrupted by restart, superseded). Gates: duration 241.1s
(180-300), linter 0, wpm 134 (130-145), longest gap 1.34s (<=2.5),
ambient/sound stem 16.8 LU below narration (16-20), flow/bullets/Arrow/FadeIn 0.
- [x] One insight, deck-faithful simulated generic spreadsheet (labelled
  "generic sheet · simulated", formula bar, live typing/selection/recalc);
  no proprietary UI/logos. Values from verify/compute.py: COUNT 18,
  COUNTBLANK 2, COUNTA 18/20, SUM 1083, AVERAGE 60.17, median 61, min 33,
  max 82; absent 18/19/1 mean unchanged; zeros 20/54.15 + undo restore;
  "" helper counts in both COUNTA and COUNTBLANK. Illustrative/synthetic
  claim labelled on screen (B01, B11).
- [x] Google Sheets B10 brief labelled transfer ("Transfer: Google Sheets",
  "equivalent formulas"); COUNT/COUNTBLANK/SUM/AVERAGE syntax+results
  identical for B2:B21, logged EXTENSION in crosswalk. Clinic B11 posed
  unanswered, no solution computed.
- [x] Declutter/serif/signposting: DejaVu Serif headings/takeaway, mono only
  for grid/formula text; stage cleared per beat; signposting headers, pills,
  seal/tick, ? token, H1 stamp; no website link; credits logo plate.
- [x] Frame review (final qa_frames B00-B13 + contact_sheet regenerated from
  final + B09 end frame): no clipping/collisions remaining.
Defects found in preview/first final and fixed before this final:
  1. S1 blank-index bug: blanks=[6,14] highlighted/edited row 16 (score 60)
     instead of blank row 15; fixed to [6,13] (rows 8 and 15) — verified
     B01 ring, B04 red blanks, B07 absent, B08 zeros all on rows 8/15.
  2. "generic sheet · simulated" label clipped at window edge — left-aligned
     inside window. 3. Pulse fill opacity 0.92 hid scores — reduced to 0.62,
     numbers readable. 4. H1 stamp clipped right — smaller/recentred, fully
     in frame. 5. B05 median/min/max chips overlapped — respaced.
  6. B09 helper label/caption clipped — helper shifted, caption shortened to
     "Inspect contents first." and verified in final end frame.
  7. B11 claim label overflowed card (pre-preview edit) — verified inside.
S3 remaining: B05 animation actual 22.35s vs beat 21.5s (tail trimmed by
mux, chips visible); caption sync beat-proportional; audio judged by metrics
not listening; TTS public-release licence pending Kan. No publish.
Crosswalk: 94 deck frames + 3 EXTENSION rows (simulated grid, Sheets
transfer, clinic posed). Register/PROGRESS not edited by this agent.

## Independent QA (not producer) — 2026-12-12 — PASS
Verified independently from final.mp4 + deck 1.6 source (not producer claims):
- Hash/ffprobe: SHA-256 e9b476fd27dfd2b83050e7b9a99bea7e76c3b12319d97cf87277a682ce97c154
  matches manifest/QA claim; 7,398,987 bytes, 241.133s, 1280x720 h264 30fps,
  AAC 48kHz mono. Source-lock: all 9 deck file hashes match current deck files.
- Gates: gate_audit linter 0, wpm 134 (recomputed 426 words / 190.2s speech =
  134.4), longest gap 1.34s claimed (independent 50ms-window silence scan of
  narration.wav: longest ~1.30s outside title/predict/outro, at ~162.8-164.1s;
  threshold difference only), ambient/sound stem 16.8 LU below narration per
  gate_audit (LUFS -17.42 vs -34.20; RMS corroboration narration -18.32 vs
  sound stem -33.19 dBFS, mixed peak -1.90 dBFS, no clipping). Scene scan:
  flow/bullets/Arrow/FadeIn/Transform calls 0 ("flow" hit is a comment),
  animate 36, rate_func easing throughout.
- Recompute from deck data/w01_quiz_synthetic.csv (B2:B21): 20 rows,
  COUNT 18, COUNTBLANK 2, COUNTA scores 18, COUNTA ids 20, 18+2=20,
  SUM 1083, AVERAGE 1083/18=60.17, median 61, min 33, max 82; blank Excel
  rows 8 and 15 (cells[6], cells[13]; scene blanks=[6,13] correct);
  "absent" in one blank: COUNT 18 / COUNTA 19 / COUNTBLANK 1, mean 60.17;
  zeros in both: COUNT 20, mean 54.15. Deck content.tex F4/F5/F7/F13/F14
  formula semantics and values agree. "" helper (B09) counted by both COUNTA
  and COUNTBLANK per deck F6, shown correctly.
- Frames: extracted own mid+end frames for all beats B00-B13 from final.mp4
  and inspected (contact sheets + full-res B02/B05/B08/B10). Spreadsheet is
  labelled "generic sheet · simulated" with formula bar, live formula typing
  (=COUNT/=COUNTBLANK/=COUNTA/=SUM/=AVERAGE/=SUM/COUNT check), blanks hollow
  at rows 8/15 in B01-B10, absent typed at row 8 (B07), zeros at rows 8/15
  then undo/restore 60.17 (B08), illustrative/synthetic claim labelled (B01).
  No clipping/collisions blocking reading.
- Sheets transfer B10: on-screen "Transfer: Google Sheets" + "equivalent
  formulas", COUNT 18 / COUNTBLANK 2 / SUM 1083 / AVERAGE 60.17 — syntax and
  results identical for B2:B21, labelled transfer, logged EXTENSION.
- Clinic B11: posed unanswered on screen ("Your turn — unanswered",
  synthetic/illustrative, claim 14.8 min over 10, denominator question);
  values.json/script/captions/scene contain inputs only, no solution.
- Crosswalk: 97 rows = 94 deck frames F1-F94 each exactly once (18 covered,
  76 omitted by design) + 3 EXTENSION rows (simulated grid, Sheets transfer,
  clinic posed). Gated frames (clinic/minibus/ToolPak solutions, exercise
  answers F81-F82) omitted, no gated answer used.
- Captions/audio/4-gram: 38 cues, 04.000-236.050s (<= duration), max line
  42 chars, caption words identical to beats narration (426). Independent
  4-gram (and 5-gram) overlap of narration vs deck content.tex: 0 hits.
- S1: none. S2: none.
- S3 (minor, non-blocking): B02 "recorded scores" label touches its card
  borders (fully readable); grid "B · score" header letters sit tight against
  the score column; B05 animation tail-trim/caption beat-proportional sync
  and TTS public-release licence remain as producer noted. No publish.
Verdict: PASS. Scenes/register/PROGRESS not edited by this QA.
