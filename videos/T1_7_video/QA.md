# QA — T1_7_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 279.3s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 1.7
- [x] captions cover narration, end<=duration: 47 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 259s / 279s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 509
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.22s at (63.29, 64.51); silence 19.9% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 33, 'rate_func_easing': 87}
- [x] GATE narration wpm (speech) 130-145: 140

## Manual review
Pending frame review.
Producer manual review (2026-12-12): inspected 70% qa_frames and 95% frames
(render/contact_sheet.png, render/contact_sheet_95.png, 14 beats each).
- First final (sha 9634c562...) defects fixed and re-rendered via build_video.py
  final (log render/build_final2.log, silent 279.4s vs planned 279.3s): B02
  card label spill, B04/B10 right-edge pill clipping, B06 cross covering the
  reject pill, B09 stamp clipping, editor line numbers clipped at window edge,
  B06/B07 frozen tails (TIME_SCALES raised; beat actuals now within 0.7s of
  planned), B11 overrun trimmed.
- Pipeline note: first final build was interrupted by a runtime restart during
  logo-overlay encode; remaining build steps were resumed with identical
  build_video logic (render/build_final_resume.log) to inspect frames, then the
  fixed version was rebuilt end-to-end with build_video.py. Preview render was
  stopped early (slow CPU, frozen tails) in favour of analytic TIME_SCALES;
  Tex/MathTex rendered in final (latex present), no stale preview cache relied on.
- Verified on final frames: title (B00, logo plate y=-1.15) and credits (B13,
  logo plate y=+1.35) clean; simulated generic editor+console labelled
  "simulated" (B01/B04/B05/B10), no proprietary UI; deck R/Python code typed and
  verbatim console output readable at 720p (20/2/18, mean 60.16667 /
  60.166666666666664, median 61/61.0, sd 10.46141 / 10.46141369369304);
  stale-state trap (page 60 vs memory n=4, fresh 70), verification moment
  (20 tiles, 2 hollow, 1083/18=60.17 vs crossed 1083/20=54.15), hand check
  58.8/60/8.32, blank defaults R NA -> 65.0 vs pandas 65.0 on n=2, seed-42
  divergence, sensor variant posed unanswered with no solution shown;
  synthetic labels present; no website link anywhere (grep clean, no jamovi);
  serif signposting, decluttered stage, markers SOUND_DESIGN/LOGO_OVERLAY/
  NO_LOGO_OUTRO present, ambient stem 16.9 LU below narration.
- Remaining minor (S3): B03 "page != memory" touches the page-panel edge;
  B05 "default made visible" pill slightly covers the end of code line 5;
  B09 first R seed dot touches the "42" label; B10 quotable line sits close to
  the editor window edge. All text remains readable.
- Independent QA + human watch-through still pending; not published, no link.

## Independent QA (2026-12-12, not producer) — PASS

Scope: render/final.mp4 only as claimed; scenes/register/PROGRESS not edited.

- Identity/ffprobe: sha256 b799665cd85faae07ae2e4d37e84d2dc8199473b042502ab247fdc44c1f50978
  matches claim/manifest; 279.333s, 1280x720, h264 30fps, AAC 48kHz mono,
  7,931,401 bytes. Beats B00-B13 sum 279.3s; hook starts 4.0s, predict B02.
- Source lock: all 12 deck 1.7 hashes in SOURCE_LOCK.json re-verified against
  fs_slides/topics/W01/T1_7 (content.tex, both PDFs, metadata, R/Python code,
  both outputs, quiz CSV, expected values, both prompts); values.json sha
  506e7c80... matches manifest.
- Recompute (independent, from deck CSV): 20 rows, blanks ids 7/14, n=18,
  sum 1083, mean 60.166666666666664 (60.17), median 61.0,
  sd 10.46141369369304 (10.46), blanks-as-zero 1083/20=54.15; stale
  50/60/70 mean 60, +100 mean 280/4=70; hand 48/54/60/62/70 ->
  58.8/60/8.31865 (8.32); blank 60/70 -> 65.0 n=2; Python seed-42 draws
  0.6394/0.025/0.275/0.2232/0.7365. All match values.json/narration/screen.
- Fresh run: deck code/run_code_summary.py and .R both re-run in topic folder;
  stdout byte-for-byte the deck outputs (Python 3.12.3/pandas 2.1.4 mean
  60.166666666666664, median 61.0, std 10.46141369369304; R 4.3.3 mean
  60.16667, median 61, sd 10.46141; counts 20/2/18; seed-42 lines as deck).
  On-screen R_CODE/PY_CODE/R_OUT/PY_OUT lines are verbatim deck lines
  (decisive lines only: version/seed/comment lines omitted, not altered).
- Insight/gated: single fresh-run insight carried B01->B12; B06 animated
  1083/18=60.17 vs crossed 1083/20=54.15; B11 sensor (10h, 2 offline)
  posed unanswered, no mean/solution in script/scene/captions/values
  (inputs only); no sensor/exercise/survey solution values, no jamovi,
  no website link (grep clean). Simulated editor/console labelled.
- Crosswalk: 95 rows = F1-F93 (93 deck frames, sequential, no dupes:
  35 covered + 58 omitted-by-design, incl. F55 sensor solution omitted)
  + EXT-1/EXT-2 extensions; every frame dispositioned, gated omitted.
- Captions: 47 cues, monotonic, 4.000-274.250s within duration, max line
  42 chars, text = narration (509 whitespace words; only "eighty-/three"
  hyphen split). Audio: narration -17.24 LUFS, sound stem -34.19 LUFS
  (16.95 LU below, claim 16.9 ok), markers present; silencedetect -40dB
  longest internal gap 1.20s (63.31-64.51), consistent with gate 1.22s;
  wpm 140 on gate hyphen-split tokens (522), 136.5 on whitespace words —
  both inside 130-145. Linter: independent 4-gram narration vs deck
  content.tex = 0 hits. Static heuristics flow/bullets/FadeIn/Transform/
  Arrow = 0 in scene (grep hits are comments only).
- Frames: all 14 beats inspected at 70% + 95% (contact sheets + individual
  B00/B01/B03/B04/B05/B06/B07/B08/B09/B10/B11/B13), plus extracted mid-beat
  B05 (~104s) and B06 (~124s) from final.mp4. Title/credits logo plates
  clean, predict cards, stale-vs-memory, R/Python consoles readable,
  hand-check axis, blank-default split, seed divergence + WRONG-n stamp,
  procedural seal, sensor tiles all correct and legible at 720p.

Findings:
- S1: none. No wrong number, gated leak, or broken gate.
- S2: none.
- S3 (minor, readable, non-blocking): B05 Python line 5 extends past the
  editor window's right edge and the late "default made visible" pill
  covers its tail; B04/B05/B10 console highlight ring overlaps the top of
  the "mean:" line; B01 highlight bar covers line-number "1"; B09 first R
  seed dot covers the "4" of "42"; B03 "page != memory" touches panel
  edge; B06 18 score tiles fade before the fraction appears (blanks +
  equation remain); B10 "60.17 on n=18" sits close to editor/bottom edge.
  Narration "type the deck's script" slightly overstates decisive-lines
  typing (comments/version/seed lines omitted on screen).

Verdict: PASS (S3 minors only). Human watch-through + public-release/TTS
licence decision still pending per producer note; not published.
