# QA — T7_7_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 298.5s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 7.7
- [x] captions cover narration, end<=duration: 48 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 278s / 298s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 580
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.27s at (110.83, 112.1); silence 17.2% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 33, 'rate_func_easing': 56}
- [x] GATE narration wpm (speech) 130-145: 143
- [x] GATE no blank run >1.0s outside title/credits (2fps scan): longest 0.0s, total 0.5s

## Manual review (producer, 2026-12-14 HKT)

- Final build inspected full-res: contact sheet (18 beats) + settled frames
  B01, B02, B04, B05 curves/fractions, B06 fractions, B07 (73s), B09,
  B11, B12 (219.5s settled), B13 console, B14, B16, B17 credits, and the
  recomposed thumbnail. No overlaps, clipping, or unreadable fractions
  remain in settled frames.
- Preview round 1 fixes (verified in the retimed preview): B12 bar
  labels now use the deck's displayed rounding (90.3/93.4, not Python
  banker's 90.2/93.3); B09 margin curve starts at n=20 so no y-clamp
  hook at top-left, and both dot labels moved clear of the curve;
  B07 signpost shortened to "EXAMPLE · SYNTHETIC" so the header no
  longer collides; B11 volunteers token/label separated and an axis
  added under the skew curve; B02 "Pause and make a guess." raised
  clear of the option chips; B01 "fish safe ?" chip raised clear of
  the bracket tick; B04 on-screen label aligned to narration ("swapping
  in s adds tail wobble").
- Post-final fix (verified in this final): B12 value labels lifted
  (+0.35 → +0.5) so the 95% dashed line no longer touches the bottom
  of the "84.2" label; all six labels (95.1, 94.8, 90.3, 93.4, 84.2,
  89.2) now sit clearly above the dashed line, bars at true heights
  from the shipped CSVs (90.25/93.35).
- TTS speed: speed 90 gave 154 wpm on the gate's speech basis
  (number-dense narration) and six beats overflowed their planned
  durations, truncating narration. Narration trimmed 636 → 588 words
  (interval endpoints moved on-screen in B07/B13, redundant number
  phrases cut) and TTS regenerated at speed 85; beats retimed to
  measured mp3 + ~0.5s slack. Final: 143 wpm, longest gap outside
  predict/outro 1.27s, no beat overflows.
- Thumbnail: recomposed from the settled B04 frame at 73.0s (t-statistic
  formula, "sigma known → z, normal" / "sigma estimated → t, n − 1 df"
  chips), all content wholly above the 115px (16%) logo strip; logo
  plate undistorted, non-spoiler. The build's auto-thumbnail (B10 at
  58%) was rejected because its bottom equation "SE = s/√n assumes
  all three" was half-covered by the strip. SHA-256
  `4e740f82ca6d9a6a83d611ef5e6abdcb8e3ea63bb3962dfc4e1cf30ddbe9d623`.
- Structure verified by CSV parser: `beats.csv` 18 rows × 11 fields,
  durations sum 298.5s, starts continuous; `SLIDE_VIDEO_CROSSWALK.csv`
  24 rows × 7 fields; captions 48 cues, last end 292.95s ≤ 298.5s,
  longest line 42 chars.
- Gates summary (final): duration 298.5s; narration 143 wpm, 588 words;
  longest gap outside predict/outro 1.27s; linter 0 hits; narration
  −17.3 LUFS, sound stem −34.2 LUFS (16.9 LU below narration, target
  16–20); blank scan 2fps: longest outside title/credits 0.0s,
  total 0.5s (only [0.0, 0.5], excluded title).
- S3 observation: B12's "never silently trim" chip is mid-fade in the
  70% qa frame (animation runs to ~19s in a 24.5s beat); the settled
  frame at 219.5s shows it fully opaque. B11's skew curve renders as
  a solid pink hill (thick stroke on a low, wide curve) — readable as
  a skewed density with its new axis line.
- No deck defect was found; no `DECK_ISSUES.md` entry. Gated exercise
  answers (Ex I 99% CI, Ex II exact n=73, Ex III 90% mercury CI, Ex IV
  transfer) were not computed or revealed; the 90% CI lines were
  withheld from the B13 console even though present in the verbatim
  outputs. This is the producer's own review, not an independent QA
  pass.

## Independent QA (2026-12-14 HKT) — PASS

Verdict: **PASS** — no S1, no S2. Two S3 polish notes only (below).
Final verified: `render/final.mp4`, SHA-256
`f06a8929e753508de01dba5d399fe874d04fa36f1b7dfb56df07f18c8c03d451`,
duration 298.53s, 1280x720, 30fps, H.264/AAC. Deck on disk read in full:
77 `\begin{frame}` in `content.tex`, title "Interval for a mean",
metadata v1.4, RICH-DRAFT; lock hashes match the deck files on disk
(content.tex `bb48324a…`, main.pdf `edc36033…`).

- S1 (statistical error / misleading / gated leak / licence): none.
  One insight only — a t interval prices two uncertainties (mean wobbles,
  sigma only estimated), so the multiplier is t* > 1.96 and the 95%
  promise holds only while conditions hold — stated in B03/B04/B05/B16
  and nowhere contradicted. Distinct from T7_6 coverage (long-run
  procedure property, intervals raining on a fixed truth) and T7_2 SE
  (SE as SD of the statistic); the shared width-law/commute material is
  a supporting beat here, derived from the pivot, not a second insight.
  Numbers recomputed independently from deck schemes/CSVs (scipy):
  t* 2.776/2.262/2.064/2.000 (df 4/9/24/60), 2.093 (df 19), 2.131
  (df 15); commute SE 2.50, margin 5.16, interval (37.44, 47.76),
  z margin 4.90, ratio 25→100 0.48, margin at n=100 2.48; battery
  SE 0.24, margin 0.51, (7.91, 8.93); mercury n=20, mean 0.3660,
  s 0.1119, SE 0.0250, margin 0.0524, 95% CI (0.3136, 0.4184),
  z margin 0.0490, z interval (0.317, 0.415), 6.8% wider; sd (ddof=0)
  0.1091; adjusted skew 0.3961 vs unadjusted 0.3658; max 2.1807 SDs;
  coverage CSVs 95.10/90.25/84.16 (n=10) and 94.80/93.35/89.23 (n=40),
  displayed with deck rounding 95.1/94.8, 90.3/93.4, 84.2/89.2;
  MC SE 0.15pp, seed 7707, B=20,000. All match values.json (SHA
  `8b0452b0…` per manifest) and the on-screen values. True geometry:
  B05 t4 peak 0.375 below normal 0.3989, fatter tails, dashed cutoffs
  at 1.960/2.776; B12 bars at true heights from shipped CSVs, labels
  clear above the 95% dashed line. Licence: IMS Ch.19 CC BY-SA 3.0
  attribution + share-alike on the B17 credits scene AND in
  description.txt, matching deck F72. Gated answers not revealed:
  no gated exercise value appears in narration, captions, scene
  source, description, or any inspected frame (B13 console shows the
  95% CI only — checked at 235s, 246s and 247s; the 90% lines are
  absent); B15 poses the 95%→99% variant with grow/shrink options
  only, no margin computed. No website link anywhere in beats /
  script / description / captions / chapters (grep: no URL). Topic
  1.4 HOLD untouched: no five-clause contract text reproduced;
  workflow shows generic prompt ingredients only.
- S2 (confusing / deck mismatch / accessibility): none. Deck
  cross-check: crosswalk 24 rows × 7 fields, beats 18 rows × 11
  fields, durations sum 298.5s, starts continuous; every beat maps
  to its cited deck frames (spot-checked F1–F60, F69, F72 in full
  text). Settled frames inspected at one per beat (plus B05 mid,
  B12 mid, B13 mid/late): no collisions or clipping in settled
  frames; fraction bars (B04/B06/B07/B09/B10/B16) complete and
  readable; crossed-out wrong claims (B07/B08/B14) remain legible
  under the strikethrough by design. Captions: 48 cues, last end
  292.95s ≤ 298.5s, longest line 42 chars, text exactly matches
  beats narration (normalised comparison, 589 words). Audio: every
  per-beat mp3 fits its beat with 0.39–1.0s slack, no overflow/
  truncation; narration.wav = mixed.wav = 298.5s.
- Gates (rerun of tools_gate_audit.py reproduced shipped
  gate_audit.json field-for-field): duration 298.5s (180–300);
  longest non-speech gap outside predict/title/credits/outro 1.27s
  at (110.83, 112.10) ≤ 2.5s; wpm 143 (130–145, 588 gate-counted
  words over speech); anti-teleprompter linter 0 hits ≥4 words;
  flow/bullets/arrow/FadeIn/Transform 0, 33 animate moves, 56
  easing; ambient stem −34.2 LUFS vs narration −17.3 LUFS =
  16.9 LU below (target 16–20); blank scan 2fps: longest run
  outside title/credits 0.0s, total 0.5s (title only). Thumbnail
  SHA `4e740f82…`: B04 pivot frame, all content above the 115px
  logo strip, logo plate undistorted, non-spoiler (no interval
  answer shown).
- S3 notes (log only, no fix required): (1) B05 tail shading from
  deck F9 is present but very low-contrast on the dark canvas —
  the dashed 1.960/2.776 cutoffs carry the reading. (2) B13
  console's last line ("max in SDs above mean: 2.1807") sits tight
  against the box's bottom edge; legible, not clipped. Producer's
  S3 notes confirmed in settled frames: B12 "never silently trim"
  chip fully opaque at 219.5s; B11 skew curve reads as a skewed
  density with its axis line.
- No register/PROGRESS edit made; no publication.
