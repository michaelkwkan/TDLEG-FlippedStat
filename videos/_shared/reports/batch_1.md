# Batch 1 report — 2026-12-11

## 1. Summary
Batch_1 complete: 10/10 videos QA_PASSED_PENDING_RELEASE (720p, 30fps, H.264/AAC,
TTS voice avocado_v2:MAI_03 accepted by Kan 20:12 as series voice, captions,
chapters, thumbnail+logo, 2s logo outro). Total runtime 41.3 min.
Register: 211 = 13 QA_PASSED_PENDING_RELEASE (3 pilots + 10 batch_1) / 170 PLANNED /
27 EXEMPT / 1 HOLD (Topic 1.4, untouched). Nothing published/uploaded; no slide
content edited; no gated answers revealed (independent QA verified).

Kan 20:12 "All ok" recorded in DECISIONS.md: pilots accepted, TTS voice accepted,
720p accepted, EXEMPT list accepted, logo placement accepted, RICH-DRAFT does not
block production. Not a public-release instruction; release route/sign-off pending.

## 2. Per video
| id | insight | archetype | M | length | status | file |
|---|---|---|---|---|---|---|
| T1_2_video (1.2 What statistics is) | After this video, a student will understand that statistics exists because answers vary twice over: values vary within the data, so a centre | B | M1, M5 | 256.5s, 504 words | QA_PASSED_PENDING_RELEASE | `videos/T1_2_video/render/final.mp4` 4,553,042 B sha256 cf4456ba9c4e42399cac3a88066bb71d8a5145ad3a6073562f9893a17265f2ab |
| T1_3_video (1.3 Variables and measurement) | After this video, a student will understand that a summary is meaningful only if it survives every re-expression that preserves what the mea | B | M3, M5 | 255.0s, 509 words | QA_PASSED_PENDING_RELEASE | `videos/T1_3_video/render/final.mp4` 4,420,572 B sha256 1d80b412746fe897dfa060efebe81028ce092560c46c33a6a9019bac5b0a6e60 |
| T1_5_video (1.5 How a language model produces a number) | After this video, a student will understand that the same-looking numeral can be generated text or the output of executed code, and only an  | C | M6, M5 | 258.0s, 507 words | QA_PASSED_PENDING_RELEASE | `videos/T1_5_video/render/final.mp4` 5,109,403 B sha256 c03c13b01d9bee75476e8bd972f22b02f03d8e76c4198c261e658f29af8de441 |
| T1_6_video (1.6 Excel verification workbench) | After this video, a student will understand that Excel verification starts by counting: blanks stay blank, so AVERAGE divides by the count o | C | M5, M6 | 268.5s, 526 words | QA_PASSED_PENDING_RELEASE | `videos/T1_6_video/render/final.mp4` 5,009,621 B sha256 fad12de07e7dd4fdfafab6c3ad9d145414eb830bebe8b48c317d84036878e485 |
| T1_7_video (1.7 Running code in R or Python) | After this video, a student will understand that a printed mean is trustworthy only when the run is fresh and top-to-bottom and the counts a | C | M5, M6 | 242.5s, 476 words | QA_PASSED_PENDING_RELEASE | `videos/T1_7_video/render/final.mp4` 4,644,493 B sha256 733adfc429443df29ea0cadded4db815c94d2134376362de4c1b9f07dfc2a612 |
| T1_9_video (1.9 Prompt contract, C.R.O.S.S. and the log) | After this video, a student will understand that the five-clause contract does not make a tool correct; it makes its output checkable, and C | C | M5, M6 | 235.5s, 461 words | QA_PASSED_PENDING_RELEASE | `videos/T1_9_video/render/final.mp4` 4,516,432 B sha256 8073388afe5cbe17fd1d3e007ce4857b246b3f22efef8d4795100490d3501534 |
| T2_1_video (2.1 Data rectangles and encoding) | After this video, a student will understand that what one row represents — the grain — decides what every count and proportion means, so the | B | M5, M7, M3 | 213.5s, 428 words | QA_PASSED_PENDING_RELEASE | `videos/T2_1_video/render/final.mp4` 4,393,185 B sha256 a65d0edd91fb4a3075795e8119e0993ad564c64b2615d2042644db255c4a89b3 |
| T2_2_video (2.2 Importing and checking) | After this video, a student will understand that importing is a claim to be checked: in the synthetic survey, six problem cells among three  | C | M5, M7, M3 | 217.0s, 430 words | QA_PASSED_PENDING_RELEASE | `videos/T2_2_video/render/final.mp4` 4,239,426 B sha256 c141bca34ba00a666f465702b01502a5c5867d294112fba29f3073a2f71df88a |
| T2_3_video (2.3 Types of study) | After this video, a student will understand that the design, not the size of a gap, decides what a study may claim: random assignment licens | E | M7, M6 | 264.6s, 504 words | QA_PASSED_PENDING_RELEASE | `videos/T2_3_video/render/final.mp4` 5,139,055 B sha256 998e2e5b6426d0ccfa5f4982e901327864a59e23b0dbf9d0ad414852505c4864 |
| T2_4_video (2.4 Populations, frames and sampling) | After this video, a student will understand that random sampling is fair only inside the frame it is given: cases missing from the frame hav | B | M7, M1, M6 | 268.0s, 532 words | QA_PASSED_PENDING_RELEASE | `videos/T2_4_video/render/final.mp4` 5,109,019 B sha256 21c33589b1a89138b5b2f0b64425e27ae029ef484dfd2819e5e8f420664ed3be |

## 3. Deck issues found
None in batch_1 decks: every verify/compute.py assertion matched deck-stated values
recomputed from deck CSVs/outputs. Standing: decks RICH-DRAFT/academic review
pending (Kan: does not block production); TTS public-release licence to confirm
before release; crosswalk excerpts enriched with deck frame titles after QA note.

## 4. Independent QA (reviewers did not write scenes)
No S1 in any of the 10. S2 found and fixed + re-rendered: T1_5 illustrative-chat
labels; T2_1 citation relabelling to fs21- labels + synthetic labels B08/B10;
T2_2 B03 overlap + B04 sleep/commute column alignment; T2_3 licence-qualification
clauses (frame/response, run-as-planned) + tree label. S3 fixes applied where
cheap (T1_2 B08 labels + CUHK scope, T1_6 badge/brief, brief verbatim wording
T1_7/T1_9, crosswalk citations T1_3/T2_4, missing contact sheets generated).
QA actually run per video: verify script, source-lock hashes vs deck, ffprobe,
captions word-identical to narration ≤42 chars, silence ≥15%, hook ≤20s, predict
beat, preview+final qa_frame inspection, gated-answer comparison vs exercise frames.

## 5. Questions for Kan
1. Release route/sign-off when ready (website embed / GitHub / other) — still pending.
2. Copilot audit of pilots+batch_1 scripts/renders (Manual §13.3) — schedule when convenient; production continues meanwhile.

## 6. Not checked, and why
Full human watch-through with audio; phone playback/legibility; screen-reader/
caption-player behaviour; website pointer liveness (local paths recorded);
Copilot audit; TTS licence for public release; loudness beyond ffmpeg loudnorm
target −16 LUFS in assembly.

## 7. Next
Batch_2 (2.5, 2.6, 2.7, 2.8, 3.1–3.8) in curriculum order, same pipeline,
autonomously per §1C + Kan approval. Topic 2.7 awareness-only, Ordinance prevails.
