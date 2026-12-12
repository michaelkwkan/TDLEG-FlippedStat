# Resource decisions — FlippedStat video pilot (Kan, 2026-12-11 23:14 HKT)
Rule: ONLY free and open-source materials.

## Use
- **ManimCE 0.19.0 (MIT)** — rate_functions easing, MovingCameraScene zoom,
  Transform/ReplacementTransform, MoveAlongPath. LICENSE + LICENSE.community
  archived from installed venv to `assets/licences/` (SHA-256 in ASSETS.md).
  All scene mechanics original FlippedStat code (urn/claw/fusion/rain/balance);
  no third-party scene templates.
- **PMobject point-cloud**: prototyped at 720p30 (1,000 points, 3s rain rendered
  in ~3.7s — perf excellent). Pilot rain keeps batched translucent dots for
  per-bin colour (green centre vs cyan), opacity and staggered waves, which a
  single PMobject cannot stagger per point; PMobject is the candidate for
  larger future rains. Fallback condition in Kan's note (opacity/perf) assessed.
- **Kenney CC0 audio** (Impact Sounds / Casino Audio chip-token only /
  Interface Sounds): download attempted from kenney.nl 2026-12-11 — server
  returned 403 Forbidden to this VM for pack pages and zip URLs. Per Kan's
  fallback, pilot keeps **synthesized Foley** (fs_manim/sound.py, no samples);
  Kenney CC0 remains approved for future use once downloadable, with hashes +
  provenance to record then. No casino ambience/reward sounds in any case.
- **Dark slate palette** #1e1e2e, original tokens in fs_manim/style.py.
  WCAG contrast vs slate: text light 13.69:1, muted 7.37:1, cyan 10.54:1,
  coral 7.08:1, gold 12.91:1, pastel green 11.03:1, purple 8.07:1, blue
  7.79:1 — all pass 4.5:1 text and 3:1 graphics; dark token text on pastel
  fills 7.08–12.91:1. Colour always paired with label/position/shape.
- **Ambient bed**: synthesized in code (pad/plucks), separate stem, licence-clean.

## Reject / defer
- **Scott Buckley CC-BY music**: excluded — attribution-obligation music not
  used in pilot despite free licence.
- **Google Cloud / Gemini / OpenAI TTS**: proprietary/paid, excluded. Pilot
  keeps current Muse TTS voice (public-release licence still to confirm
  separately). **Kokoro-82M**: future candidate only after model/voicepack
  licence files verified and archived; no voice switch mid-pilot.
- Any paid, registration-gated, or unknown-licence asset: excluded.
