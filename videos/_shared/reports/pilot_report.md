# Pilot report — Phase P (3 videos) — 2026-12-11

## 1. Summary
Production system set up at `~/workspace/flippedstat/videos/` and all three pilots
produced to **QA_PASSED_PENDING_RELEASE** (720p final, TTS narration as intended
final voice, captions, chapters, thumbnail with logo strip, 2s logo outro).
Nothing published; nothing uploaded to GitHub/website; no slide content edited.
Total pilot runtime ≈ 11.8 min. Register: 211 decks = 3 QA_PASSED_PENDING_RELEASE
+ 180 PLANNED + 27 EXEMPT (reason recorded per deck) + 1 HOLD (Topic 1.4).

Toolchain: Manim Community **0.19.0** installed into workspace-only `.venv`
(pip freeze in `requirements.txt`; pycairo/manimpango built as wheels, no system
packages). Python 3.12.3, ffmpeg 8.1.2. Final spec per Kan 19:01 decision:
**1280×720, 30 fps, H.264/AAC** (preview 854×480). One-command build:
`.venv/bin/python build_video.py <video_id> --quality final`
(verify → render → TTS → assemble → captions/chapters/thumbnail/outro/manifest/QA).

Branding: Kan's SharePoint logo (.ai, SHA-256 38cd9b83…ca0be) extracted via
Ghostscript pngalpha 300 dpi to `assets/branding/logo_lockup_transparent.png`
(2217×329, undistorted, unrecoloured); used on outro + thumbnail. Provenance in
`ASSETS.md`. Palette from slide theme (no palette file supplied).

## 2. Per video
| id | insight | archetype/M | length | status |
|---|---|---|---|---|
| T7_3_clt (7.3) | Skew melts, centre stays at mu, SD = sigma/√n; bias/data not fixed | B, M1/M2 | 228.9s, 443 words | QA_PASSED_PENDING_RELEASE |
| T7_6_coverage (7.6) | 95% = long-run procedure coverage (1908/2000 in seed-7606 run) | B, M4 | 239.2s, 466 words | QA_PASSED_PENDING_RELEASE |
| T5_10_two_conditionals (5.10) | Rows fixed, columns move: PPV 8.8% (1%) vs 70.4% (20%), LR+ 9.5 | D/C, M5/M7 | 237.8s, 465 words | QA_PASSED_PENDING_RELEASE |

Files (finals):
- `videos/T7_3_clt/render/final.mp4` 4,527,960 B SHA-256 3fcdbbdef954cbc73085cc6dd7b95e6a0fa49daab0fed98caad79bedc34bb117
- `videos/T7_6_coverage/render/final.mp4` 4,088,160 B SHA-256 0ef6935c41ab713d3e54a737f47fa4f32a7adebf7d4fdaf8456c6642c8313451
- `videos/T5_10_two_conditionals/render/final.mp4` 4,722,857 B SHA-256 ed43b3b0ab31eb6c1804024d37866eeef661838498938690a12d28982d695335
Each with `captions/en.vtt`, `render/chapters.txt`, `render/thumbnail.png`,
`render/contact_sheet.png`, `render/manifest.json`, `SOURCE_LOCK.json`,
`SLIDE_VIDEO_CROSSWALK.csv`, `brief.md`, `script.md`, `beats.csv`,
`verify/compute.py`, `values.json`, `scenes/`, `audio/` (+SOURCE.md), `QA.md`.
Preview mp4s exist but are superseded by finals (earlier narration takes).

QA actually run: verify scripts pass and reproduce deck numbers exactly
(CLT SD/skew/commute z=2 tail 0.0228/bias 7SE; coverage counts 1919/1908/1870,
misses 4 & 16, sleep interval 6.00–6.79; PPV 95/1085=8.8%, 1900/2700=70.4%,
LR+ 9.5). Automated checks all pass (duration, captions ≤42 chars covering
narration, silence ≥15%: speech 180/227, 187/237, 196/236 s; hook ≤20s; predict
beat). Frame-checked contact sheets at 720p; defects found and fixed
(axis tick labels, n=100 peak clipping, interval/bar label overlaps).
Independent QA subagent (did not write scenes): **no S1 errors**, CI and
conditional language correct, no gated leakage; its S2 items (synthetic/
illustrative labels, CLT tail conditioning, CI assumptions, z-interval
qualifier, 5.10 accuracy claim, crosswalk value_keys) were fixed and re-rendered.

## 3. Deck issues (evidence in DECK_ISSUES.md)
- 7.6 F25: "about 93.5%" z-with-s coverage is the simulated rate; exact ≈93.1%.
- Pilot deck metadata: RICH-DRAFT / academic_review pending — approval status
  for release to confirm (videos held pending release, not assumed approved).

## 4. Questions for Kan (one-line answers)
1. Are the RICH-DRAFT decks approved as release sources, or does academic review gate video release?
2. TTS voice (Muse spoken-audio default, avocado_v2:MAI_03): accept as final voice, or audition alternatives?
3. 720p finals at ~4–4.7 MB each: acceptable delivery size/quality?
4. EXEMPT list (27 assessment/admin/capstone decks): any you want videos for anyway?
5. Logo outro (2s) + thumbnail strip: branding placement acceptable?
6. Release route when ready: website embed, GitHub, or other — and who signs off per batch?

## 5. Not checked, and why
Full human watch-through with audio; phone playback/legibility on a real device;
screen-reader/caption-player behaviour; website pointer liveness (local paths
recorded); Copilot audit (Manual §13.3 — pending, does not block production
per §1C); TTS licence terms for public release (release held); loudness measured
only via ffmpeg loudnorm target −16 LUFS in assembly, not independently metered.

## 6. Proposed manual changes
- §12.2 output spec → 720p web delivery (Kan decision 2026-12-11).
- Register statuses → add EXEMPT (reason required) and QA_PASSED_PENDING_RELEASE.
- §11.1 voice → TTS as intended final voice (Kan decision), release still gated.

## Next
Per §1C + Kan approval: continue into curriculum batches (batch_1 = next
unblocked decks in curriculum order, EXEMPT/HOLD skipped), same pipeline.
PROGRESS.md holds resume state.
