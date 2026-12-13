# FlippedStat deployment bookkeeping

## Current deployed version
- Version: v11.32.1 (Expo edition + lesson videos gallery/embeds, all 47 videos)
- Deployed: 2026-12-14 (HKT) — root promoted to the 47/47-video build on Kan's
  Expo decision (2026-12-14); root now differs from the frozen `expo/` copy,
  which permanently preserves the 5-video Expo edition.
- Public site (poster URL): https://michaelkwkan.github.io/TDLEG-FlippedStat/
- Expo-frozen snapshot: https://michaelkwkan.github.io/TDLEG-FlippedStat/expo/
- Source standalone file: FlippedStat_v11.32.1_standalone.html
  - Bytes: 23,893,577
  - SHA-256: d89f407530a118ccb956829ce1ef7540f38372044e9222ec11b50a3a599acd95

## Versioning policy (Kan, 2026-12-11)
Two tracks are kept:
1. **Expo version** — v11.32.1, frozen once deployed and tested. It is preserved
   permanently under `expo/` in this repository and is never overwritten by
   development builds. The site root serves this Expo version through the
   Teaching and Learning Innovation Expo (15 December 2026), because the
   printed poster points to the root URL.
2. **Ongoing development / public version** — development continues after the
   Expo with separately incrementing version numbers. Promoting a development
   build to the site root is an explicit decision by Kan/Michael after the
   Expo; it never happens automatically. The `expo/` snapshot stays as the
   permanent record of what Expo visitors saw.

## How the site is packaged in this repository
The standalone HTML exceeds the upload size limit of the publishing tool,
so it is split losslessly into six text parts (`part-1.txt` … `part-6.txt`).
`index.html` is a small loader that fetches the parts in order, joins them,
and writes the reconstructed document. Joining the six parts reproduces the
standalone file byte-for-byte (verified before upload; part sizes on the
public site verified after deployment). The `expo/` directory contains an
identical frozen copy (loader + parts).

To reconstruct the standalone file locally:

```sh
cat part-1.txt part-2.txt part-3.txt part-4.txt part-5.txt part-6.txt > FlippedStat_v11.32.1_standalone.html
sha256sum FlippedStat_v11.32.1_standalone.html
```

## Student assets
`assets/` contains student-useful R/Python scripts, prompts, datasets and
outputs (see `assets/README.md`). Slide PDFs/.tex follow after slide fixes.

## Previous versions
- v11.31 (2026-12-11): Perplexity round 2 complete; first live deployment
  (the repository `index.html` had been 2 bytes, serving a blank page).
  SHA-256: 77933ca62acb6a4462f7c92806c8b311230bb43496e04cbfc3d2f9b69063c2c1

## Update procedure
1. Build and test the new standalone HTML; record bytes and SHA-256 here.
2. Split into parts of at most ~4 MB each; update the loader part list.
3. Verify the joined parts reproduce the standalone file exactly.
4. Push loader + parts to `main`; the Pages workflow deploys automatically.
   Never overwrite `expo/` with a development build.
5. Verify each part on the public site (HTTP 200 and exact byte size).

## Hotfix note (2026-12-11)
Companion-slides bar is hidden until slide PDFs are uploaded (its links
would otherwise 404); this also fixes a replication bug in the earlier
collapsing code. Reversible when PDFs are published.

## v11.32.1 lesson videos (2026-12-14)
- #videos gallery + per-topic YouTube embeds (click-to-load facade) + demo watch step.
- Primary viewing: YouTube playlist https://www.youtube.com/playlist?list=PLfaEdJoIJSKc (@cuhk.sta.elearn). At build time 5 videos published (Topics 1.2, 1.3, 1.5, 1.6, 1.7); remaining 42 uploading in batches, gallery structure ready.
- GitHub videos/ contains partial base64 backup chunks pushed before the YouTube decision; GitHub is backup only, not primary viewing. Full 47-video backup continues in batches.
- Standalone SHA-256: 8ffec9ce34c68ed6149ad200b5f0bc429871d7404bc801e68923bfd2a7811301 (23,888,750 bytes).

## v11.32.1 lesson videos — all 47 published (2026-12-14)
- #videos gallery + per-topic YouTube embeds (click-to-load facade) + demo watch step.
- All 47 lesson videos published public on the FlippedStat playlist
  https://www.youtube.com/playlist?list=PLfaEdJoIJSKc (@cuhk.sta.elearn),
  in curriculum order (Topics 1.2–7.6); gallery copy updated from "published
  so far / more being added" to the complete set.
- Canonical IDs (browser-verified): 6.6 = `o3QZyloMgh0`, 7.6 = `0rNL6XitBQw`
  (duplicates X4mPPIKzU0g / vdyZIsI1tO0 added by another process are not used;
  removal from the playlist awaits Kan's decision). 2.2 = `rv19LKWk7Z8`.
- Standalone SHA-256: d89f407530a118ccb956829ce1ef7540f38372044e9222ec11b50a3a599acd95 (23,893,577 bytes).
- Root-vs-expo divergence: root serves this 47-video build; `expo/` remains
  the frozen 5-video Expo edition (SHA-256
  8ffec9ce34c68ed6149ad200b5f0bc429871d7404bc801e68923bfd2a7811301) and was not
  touched by this push.
