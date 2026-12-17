# GitHub backup — manifest v3 (FULL build, all 213 topics) — 2026-12-17

Repo: `michaelkwkan/TDLEG-FlippedStat` (public). Branch: **`rewrite-v12`**.
Additive only: no existing file on any branch was overwritten or deleted except the
two instructed updates below (BUILD_MANIFEST.txt v2 -> v3, REASSEMBLY.md appended with
the FULL standalone chunks); no force-push; `main` untouched; no GitHub Pages.

This push completes the FULL build backup: the v12.x website now covers all 213 topics,
including the not-fully-rewritten topics (frozen-source extracts + sidecars) and the
paused-scope topics, per Kan 2026-12-17 ~21:18 HKT ("They should include all assets
including those that are not fully rewritten").

## Commits on `rewrite-v12` in this push

| Commit | Content |
|---|---|
| `4d29bae0560f65080eaaf07b9a6fa95867264f05` | C1: Manifest v3 + FULL build scripts and verification (BUILD_MANIFEST.txt v2->v3, build_v12x_FULL.py, BUILD_RECORD_FULL.md, build_full_stats.json, verify_full_playwright.py, verify_full_results.json, REASSEMBLY.md appended) (7 paths, 247,267 bytes) |
| `3f53bc081af17043d41c50cd96a55abe714333f9` | C2: FULL standalone part 1/4 (1 paths, 4,000,000 bytes) |
| `67a9441995531f36372c28efced9fe6ee94dc894` | C3: FULL standalone part 2/4 (1 paths, 4,000,000 bytes) |
| `7352157db04bc9597c62bc759a6b3ed68672f1b7` | C4: FULL standalone part 3/4 (1 paths, 4,000,000 bytes) |
| `8ad451ac163ab45e7ed82fc085315dd58278befc` | C5: FULL standalone part 4/4 + frozen-topic gap enumeration (4 paths, 553,565 bytes) |
| `53f674a6f1e0efc219489f0861bd50bfee6a75da` | C6: Frozen-topic extracts batch 1/2 (not fully rewritten topics) (43 paths, 1,339,474 bytes) |
| `11ba99f60d3a231116c9b6c5b60d6700e1401215` | C7: Frozen-topic extracts batch 2/2 (not fully rewritten topics) (43 paths, 1,259,621 bytes) |
| (follow-up commit — see note at the end) | This record itself (`GITHUB_BACKUP_MANIFEST3.md`), pushed as a separate follow-up commit. Its SHA is not inside this file (it postdates the write); it is verifiable by listing the branch, and is recorded in the parent coordinator's report and the sync record. |

- Branch HEAD before this push: `053fc925ae9ea38bc9873ee64a666b40ec6ae6be` (manifest-v2 push record, GITHUB_BACKUP_MANIFEST2.md).
- Branch HEAD after C1–C7: `11ba99f60d3a231116c9b6c5b60d6700e1401215`.
- `main` HEAD before: `a4a805fac0a03baff8b3adfe484510bfc13e1990`; after: (re-verified at the end of this job — see Verification).
- Total pushed in C1–C7: **100 paths, 15,399,927 bytes** (98 new paths + 2 updates).

## What was pushed (100 paths)

### Manifest v3 + FULL build records (C1, 7 paths)

- `rewrite-v12/consistency-2026-12-17/build-v12x/BUILD_MANIFEST.txt`
- `rewrite-v12/consistency-2026-12-17/build-v12x/build_v12x_FULL.py`
- `rewrite-v12/consistency-2026-12-17/build-v12x/BUILD_RECORD_FULL.md`
- `rewrite-v12/consistency-2026-12-17/build-v12x/build_full_stats.json`
- `rewrite-v12/consistency-2026-12-17/build-v12x/verify_full_playwright.py`
- `rewrite-v12/consistency-2026-12-17/build-v12x/verify_full_results.json`
- `rewrite-v12/REASSEMBLY.md`

### FULL standalone, 4 chunks (C2–C5)

- `rewrite-v12/consistency-2026-12-17/build-v12x/FlippedStat_v12x_FULL_standalone.html.part-01`
- `rewrite-v12/consistency-2026-12-17/build-v12x/FlippedStat_v12x_FULL_standalone.html.part-02`
- `rewrite-v12/consistency-2026-12-17/build-v12x/FlippedStat_v12x_FULL_standalone.html.part-03`
- `rewrite-v12/consistency-2026-12-17/build-v12x/FlippedStat_v12x_FULL_standalone.html.part-04`

### Frozen-topic gap enumeration (C5, 3 paths)

- `rewrite-v12/consistency-2026-12-17/work/full_gap/GAP_ENUMERATION.md`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topic_list.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topic_list.csv`

### Frozen-topic extracts + sidecars, batch 1/2 (C6, 43 paths)

- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/1.4.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/1.4.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/2.7.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/2.7.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/6.5.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/6.5.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/6.6.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/6.6.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/6.7.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/6.7.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/6.8.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/6.8.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C1.1.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C1.1.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C1.2.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C1.2.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C1.3.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C1.3.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C1.4.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C1.4.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C3.1.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C3.1.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C3.2.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C3.2.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C3.3.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C3.3.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C3.4.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C3.4.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C3.5.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C3.5.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C3.6.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C3.6.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.1.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.1.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.10.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.10.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.11.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.11.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.2.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.2.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.3.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.3.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.4.html`

### Frozen-topic extracts + sidecars, batch 2/2 (C7, 43 paths)

- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.4.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.5.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.5.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.6.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.6.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.7.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.7.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.8.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.8.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.9.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/C4.9.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.1.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.1.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.10.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.10.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.11.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.11.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.12.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.12.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.13.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.13.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.14.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.14.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.15.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.15.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.16.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.16.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.2.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.2.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.3.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.3.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.4.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.4.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.5.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.5.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.6.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.6.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.7.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.7.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.8.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.8.sidecar.json`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.9.html`
- `rewrite-v12/consistency-2026-12-17/work/full_gap/frozen_topics/D1.9.sidecar.json`

## The two authorised updates (only diffs vs the pre-push branch)

- `rewrite-v12/consistency-2026-12-17/build-v12x/BUILD_MANIFEST.txt`: v2 (134,295 bytes, SHA-256 `4ce6c76187aa445cf31f95d21b1d1750211eb794d37883da4b90038d757337a5`) -> v3 (174,706 bytes, SHA-256 `ba91fa6383adf23cfbc33cc4b75193f33488298c95b6db264922b7fb8f1f273c`). Remote v2 content was hash-verified before pushing.
- `rewrite-v12/REASSEMBLY.md`: 2,643 bytes (SHA-256 `a92b33533f05112baf51da43a39c5b86fe81245a463587ef83181e63fa0b7461`, hash-verified on the branch before pushing) -> 4,565 bytes; the original 2,643 bytes are byte-identical at the head of the new file (verified locally), with the FULL standalone chunk entries appended.

## What was NOT pushed (and why)

- **8 chartshot PNGs** (`rewrite-v12/compiled/chartshots/*.png`, section 10 of the manifest): listed in BUILD_MANIFEST.txt with disk hashes, but NOT on the branch. The GitHub MCP route used for this job (`push_files`) transports UTF-8 text only — it builds a UTF-8 snapshot and rejects non-UTF-8 content. No git-push route is authorised in this job (a future git push with credentials, if Kan ever authorises that route, could carry them). Branch verification therefore records exactly these 8 as missing-on-branch; everything else verifies clean.
- **422 slide PDFs**: NOT copied onto rewrite-v12 — they already live on `main` under `slides/topics/...`. The manifest records their local + main-branch paths and hashes.
- **The two large HTMLs**: STAY as 4,000,000-byte chunks with REASSEMBLY.md (transport limit); no whole-file push was attempted. The FULL standalone (12,415,026 bytes) is stored as 4 chunks (part-01..04); the v1 standalone (10,497,678 bytes) remains as its 3 chunks.

## First-attempt approval expiry (honest record)

An earlier attempt at this same push asked for write approval once (approval_id `connector-attempt-a4ef37a845500a1de19d4cb4a6237e3a01d845816e2e318ad5dec4be6e41692d`) and the approval expired before any write ran. Nothing was pushed by that attempt: branch HEAD was still `053fc925ae9ea38bc9873ee64a666b40ec6ae6be` when this job started, and the full baseline below was re-run before pushing. This push (C1–C7 + this record) ran with fresh per-call approvals, one per push-files call, all approved; no call was retried after an expiry or denial.

## Baseline verification (before pushing, 2026-12-17 ~23:1x HKT)

- Branch HEAD confirmed live: `053fc925ae9ea38bc9873ee64a666b40ec6ae6be` (message: manifest-v2 push record). `main` HEAD confirmed: `a4a805fac0a03baff8b3adfe484510bfc13e1990`.
- Remote BUILD_MANIFEST.txt hash-verified as v2 (134,295 bytes, `4ce6c761…`); remote REASSEMBLY.md hash-verified as the original (2,643 bytes, `a92b3353…`).
- Remote `build-v12x/` listing: v1 files only, no FULL files. Remote `work/` does not exist on the branch, so all 90 full_gap paths are new.
- Staging directory (`~/workspace/flippedstat/website_rebuild/rewrite-staging/`): 273 files = 173 already-on-branch + 100 to push; all 100 c-file paths unique, all present in staging, all NUL-terminated manifests; per-commit sizes all under the 16 MiB snapshot limit (C1 247,267; C2/C3/C4 4,000,000 each; C5 553,565; C6 1,339,474; C7 1,259,621 bytes).
- Staging byte-identity: staging BUILD_MANIFEST.txt hashes to v3 (`ba91fa63…`); FULL parts reassemble to the verified FULL standalone hash (`600d2b51…`); REASSEMBLY.md first 2,643 bytes hash to the original (`a92b3353…`).
- Sync record (`rewrite-staging.muse-github-snapshot-sync.json`) readable, 10 entries, newest entry = the pre-push HEAD; extended with one entry per confirmed commit of this push.

## Manifest v3 + FULL standalone (pushed in C1–C5)

- Local paths: `consistency-2026-12-17/build-v12x/BUILD_MANIFEST.txt`, `consistency-2026-12-17/build-v12x/FlippedStat_v12x_FULL_standalone.html`.
- **BUILD_MANIFEST.txt v3: 174,706 bytes, SHA-256 `ba91fa6383adf23cfbc33cc4b75193f33488298c95b6db264922b7fb8f1f273c`, 730 files listed.**
- **FlippedStat_v12x_FULL_standalone.html: 12,415,026 bytes, SHA-256 `600d2b511e3e79764c9b195f29db1aecf457232f32c12fc1a071d042696d403d`, 213 topics, 490,259 words.**
- The v1 standalone (10,497,678 bytes, `5f5e6c89…`, 171 topics) is untouched on the branch as its 3 chunks; the FULL build is the additional deliverable, not a replacement.

## Verification (after the push — to be filled by the final branch-listing check)

- Expected final branch count: **272 paths** (173 pre-push + 98 new + this record).
- Method and result: see the parent coordinator's final report (branch-listing verification against the manifest).

## This record

- This file (`GITHUB_BACKUP_MANIFEST3.md`) is a branch-side record, like GITHUB_BACKUP.md and GITHUB_BACKUP_MANIFEST2.md before it. It is **not** listed in BUILD_MANIFEST.txt §2 (it records the push, including commit SHAs that postdate the manifest's hash). Local copy in the job dir; branch copy pushed as the follow-up commit above.
- Local staging copy kept at `~/workspace/flippedstat/website_rebuild/rewrite-staging/` (with `rewrite-staging.muse-github-snapshot-sync.json` beside it; sync record updated with every commit of this push, including this record's own commit).
