# FlippedStat deployment bookkeeping

## Current deployed version
- Version: v11.31 (Perplexity round 2 complete)
- Deployed: 2026-12-11 (HKT)
- Public site: https://michaelkwkan.github.io/TDLEG-FlippedStat/
- Source standalone file: FlippedStat_v11.31_standalone.html
  - Bytes: 23,871,455
  - SHA-256: 77933ca62acb6a4462f7c92806c8b311230bb43496e04cbfc3d2f9b69063c2c1

## How the site is packaged in this repository
The standalone HTML exceeds the upload size limit of the publishing tool,
so it is split losslessly into six text parts (`part-1.txt` … `part-6.txt`).
`index.html` is a small loader that fetches the parts in order, joins them,
and writes the reconstructed document. Joining the six parts reproduces the
standalone file byte-for-byte (verified before upload; part sizes on the
public site verified after deployment).

To reconstruct the standalone file locally:

```sh
cat part-1.txt part-2.txt part-3.txt part-4.txt part-5.txt part-6.txt > FlippedStat_v11.31_standalone.html
sha256sum FlippedStat_v11.31_standalone.html
```

## Previous state
Before this deployment the repository `index.html` was 2 bytes (blank page)
and the public site served an empty page. Older bundle text files in the
repository were left untouched.

## Update procedure
1. Build and test the new standalone HTML; record bytes and SHA-256 here.
2. Split into parts of at most ~4 MB each; update the loader part list.
3. Verify the joined parts reproduce the standalone file exactly.
4. Push loader + parts to `main`; the Pages workflow deploys automatically.
5. Verify each part on the public site (HTTP 200 and exact byte size).

## Student assets (2026-12-11)
Uploaded `assets/` (see `assets/README.md`): per-topic R/Python code,
prompts, datasets, and verbatim outputs for W01–W14, E1–E5, C2–C4, plus
the prompt library, quiz linter, and pinned `requirements.txt`.
Excluded: slide PDFs/TeX (follow after slide fixes), Topic 1.4 (HOLD,
pending official wording), internal production/audit files (build and
verify scripts, expected-values files, figure manifests, changelogs),
and obsolete artefacts. Files were scanned for credentials/personal data
(none found) before upload.
`shuttle_full_synthetic.csv` (8.3 MB) was rejected by the upload size
limit (HTTP 413) and is excluded; its 2,000-row sample is included.
