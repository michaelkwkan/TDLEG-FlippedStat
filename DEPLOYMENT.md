# FlippedStat deployment bookkeeping

## Current deployed version
- Version: v11.32 (Expo teacher trial layer on v11.31)
- Deployed: 2026-12-11 (HKT)
- Public site (poster URL): https://michaelkwkan.github.io/TDLEG-FlippedStat/
- Expo-frozen snapshot: https://michaelkwkan.github.io/TDLEG-FlippedStat/expo/
- Source standalone file: FlippedStat_v11.32_standalone.html
  - Bytes: 23,883,414
  - SHA-256: 1082c6a7c83f379501f4f7da4c96a0ac1c78113d2dac67534104f182f856488f

## Versioning policy (Kan, 2026-12-11)
Two tracks are kept:
1. **Expo version** — v11.32, frozen once deployed and tested. It is preserved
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
cat part-1.txt part-2.txt part-3.txt part-4.txt part-5.txt part-6.txt > FlippedStat_v11.32_standalone.html
sha256sum FlippedStat_v11.32_standalone.html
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
