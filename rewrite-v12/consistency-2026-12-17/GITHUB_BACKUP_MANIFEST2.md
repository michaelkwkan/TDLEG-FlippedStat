# GitHub backup — manifest v2 (data / chart / quiz assets) — 2026-12-17

Repo: `michaelkwkan/TDLEG-FlippedStat` (public). Branch: **`rewrite-v12`**.
Additive only: no existing file on any branch was overwritten or deleted except the
two instructed updates below (BUILD_MANIFEST.txt v1 -> v2, BUILD_RECORD.md 13,133 ->
14,790 bytes); no force-push; `main` untouched; no GitHub Pages.

## Commits on `rewrite-v12` in this push

| Commit | Content |
|---|---|
| `88cf1079595bf9c94a8eea6bf0ce5b63b226d5f1` | Manifest v2 + 49 newly-pushed files + 2 updates (51 paths, 1,111,299 bytes): BUILD_MANIFEST.txt v2, BUILD_RECORD.md drift fix, GITHUB_BACKUP.md, 7 verify files, 27 canonical CSVs, 8 generator scripts, charts.json, 3 chart tooling scripts, 2 quiz-bank files |
| (follow-up commit — see note at the end) | This record itself (`GITHUB_BACKUP_MANIFEST2.md`), pushed as a separate follow-up commit. Its SHA is not inside this file (it postdates the write); it is verifiable by listing the branch, and is recorded in the parent coordinator's report. |

- Branch HEAD before this push: `8ee8fe1f59d00b6b893859f321075c3a1416e3fe` (Phase 7
  manifest commit, 2026-12-17 11:39:31Z — the v1 manifest, 39,005 bytes, SHA-256
  `84c097a843f68f635e5fb1fd6466b95b6b77d7fe36581f5a9351bee74ba14404`, verified
  byte-identical to the v1 file read at the start of this job).
- Branch HEAD after this push: `88cf1079595bf9c94a8eea6bf0ce5b63b226d5f1`.
- `main` HEAD before: `a4a805fac0a03baff8b3adfe484510bfc13e1990`; after:
  `a4a805fac0a03baff8b3adfe484510bfc13e1990` — untouched.

## What was pushed (51 paths)

### Manifest + records (3)

- `rewrite-v12/consistency-2026-12-17/GITHUB_BACKUP.md`
- `rewrite-v12/consistency-2026-12-17/build-v12x/BUILD_MANIFEST.txt`
- `rewrite-v12/consistency-2026-12-17/build-v12x/BUILD_RECORD.md`

### Verify files (section 2, never pushed before) (8)

- `rewrite-v12/compiled/verify_charts.py`
- `rewrite-v12/consistency-2026-12-17/build-v12x/verify_final.json`
- `rewrite-v12/consistency-2026-12-17/build-v12x/verify_results.json`
- `rewrite-v12/consistency-2026-12-17/build-v12x/verify_run.log`
- `rewrite-v12/consistency-2026-12-17/build-v12x/verify_run2.log`
- `rewrite-v12/consistency-2026-12-17/build-v12x/verify_run3.log`
- `rewrite-v12/consistency-2026-12-17/build-v12x/verify_run4.log`
- `rewrite-v12/consistency-2026-12-17/build-v12x/verify_run5.log`

### Canonical CSVs (section 8) (27)

- `rewrite-v12/e1-browser/runs/allocation_seed1401.csv`
- `rewrite-v12/e1-browser/runs/four_classrooms.csv`
- `rewrite-v12/e1-browser/runs/revision_factorial.csv`
- `rewrite-v12/e1-browser/runs/stress_before_after.csv`
- `rewrite-v12/e1-browser/runs/three_tasks.csv`
- `rewrite-v12/e1-browser/runs/tutorial_ratings.csv`
- `rewrite-v12/e1-browser/runs/two_quizzes.csv`
- `rewrite-v12/e2-browser/runs/course_completion_seed2483.csv`
- `rewrite-v12/e3-browser/runs/dropout_dev.csv`
- `rewrite-v12/e3-browser/runs/dropout_sealed.csv`
- `rewrite-v12/e4-browser/runs/engagement.csv`
- `rewrite-v12/e4-browser/runs/wellbeing_items.csv`
- `rewrite-v12/w10-browser/runs/bursary50.csv`
- `rewrite-v12/w10-browser/runs/hall_heights.csv`
- `rewrite-v12/w10-browser/runs/household_rent.csv`
- `rewrite-v12/w10-browser/runs/power_weekly.csv`
- `rewrite-v12/w10-browser/runs/revision_quiz.csv`
- `rewrite-v12/w10-browser/runs/sleep_diary.csv`
- `rewrite-v12/w11-browser/runs/sleep_diary_plus.csv`
- `rewrite-v12/w11-browser/runs/video_minutes.csv`
- `rewrite-v12/w12-browser/runs/fairness_screen.csv`
- `rewrite-v12/w13-browser/runs/satisfaction300.csv`
- `rewrite-v12/w13-browser/runs/wellbeing300.csv`
- `rewrite-v12/w7-browser/draft/clinic_waits.csv`
- `rewrite-v12/w9-browser/draft/paired_before_after_95.csv`
- `rewrite-v12/w9-browser/draft/runs-final/hk_district_profile_2016_2025.csv`
- `rewrite-v12/w9-browser/draft/runs-final/w8_revision_trial.csv`

### Generator scripts (section 9) (8)

- `rewrite-v12/e2-browser/runs/gen_seed2483.R`
- `rewrite-v12/e3-browser/runs/E3.2-a_block.R`
- `rewrite-v12/e3-browser/runs/block_E3.2-a.R`
- `rewrite-v12/e4-browser/runs/blocks/E4.2-b.R`
- `rewrite-v12/e4-browser/runs/blocks/E4.7-a.R`
- `rewrite-v12/e4-browser/runs/v2_check/blocks/E4.2-b.R`
- `rewrite-v12/e4-browser/runs/v2_check/blocks/E4.7-a.R`
- `rewrite-v12/w9-browser/draft/make_paired_95b.R`

### Chart assets (section 10, text only) (4)

- `rewrite-v12/compiled/build_charts.py`
- `rewrite-v12/compiled/charts.json`
- `rewrite-v12/compiled/shot_charts.py`
- `rewrite-v12/compiled/verify_charts.py`

### Quiz bank (section 11, CANDIDATE) (2)

- `rewrite-v12/w9-browser/QUIZ_BANK_CANDIDATE.md`
- `rewrite-v12/w9-browser/QUIZ_BANK_COVERAGE.md`

## What was NOT pushed (and why)

- **8 chartshot PNGs** (`rewrite-v12/compiled/chartshots/*.png`, section 10 of the
  manifest): listed in BUILD_MANIFEST.txt with disk hashes, but NOT on the branch.
  The GitHub MCP route used for this job (`push_files` / `create_or_update_file`)
  transports UTF-8 text only — `push_files` builds a UTF-8 snapshot and rejects
  non-UTF-8 content, and `create_or_update_file` takes string content that the server
  base64-encodes. No git-push route is authorised in this job (a future git push with
  credentials, if Kan ever authorises that route, could carry them). Branch
  verification therefore records exactly these 8 as missing-on-branch; everything
  else verifies clean (see below).
- **422 slide PDFs**: NOT copied onto rewrite-v12 — they already live on `main` under
  `slides/topics/...`. The manifest records their local + main-branch paths and hashes.
- **The two large HTMLs**: STAY as 4,000,000-byte chunks with REASSEMBLY.md (unchanged
  from the original backup); no whole-file push was attempted.

## V1 gap fixed by this push

The v1 manifest (§2) listed 9 files with branch paths that the original 7-commit backup
never actually pushed (the 122-path file manifest in GITHUB_BACKUP.md omits them, and a
branch directory listing confirmed their absence): `GITHUB_BACKUP.md` and the 7 verify
files (`verify_final.json`, `verify_results.json`, `verify_run.log`, `verify_run2.log`,
`verify_run3.log`, `verify_run4.log`, `verify_run5.log`). All 9 are pushed in commit
`88cf1079...` above, so the manifest's §2 claims now verify in full.

## Verification (after the push, 2026-12-17 ~12:21 HKT)

- Method: `get_file_contents` per directory under `rewrite-v12/` (all directories in the
  expected set), comparing every remote blob SHA-1 (via local `git hash-object` of the
  staging copy) and byte size. Expected set = 122 original backup paths + 51 pushed
  paths (dedup) = **172 paths**.
- Result: **PASS — 172 remote files, 0 missing, 0 extra, 0 SHA mismatches,
  0 size mismatches.** The 8 chartshot PNGs are confirmed absent from the branch (0 on
  branch), as documented above — the only items the manifest lists that are not on
  rewrite-v12.
- Standalone HTML re-verified from disk after the manifest write: 10,497,678 bytes,
  SHA-256 `5f5e6c8969750479cd93587ac6f599e43d220d6289c1e1019c3f537143309657` — unchanged.
- Drift: BUILD_RECORD.md re-push resolves the v1 drift item; drift vs GITHUB_BACKUP.md
  is now **ZERO** (branch BUILD_RECORD.md = disk: 14,790 bytes,
  `a4e0c9650ae46f977713c2175b6a30964dc85a8f26a935cca66994cda2886a00`).

## Manifest v2 (pushed in this commit)

- Local path: `consistency-2026-12-17/build-v12x/BUILD_MANIFEST.txt`
- **134,295 bytes, SHA-256 `4ce6c76187aa445cf31f95d21b1d1750211eb794d37883da4b90038d757337a5`**
- Files listed: **597** (126 §2 + 27 §8 + 8 §9 + 12 §10 + 2 §11 + 422 §12 PDFs);
  total bytes 232,480,227; 97 video references (93 in-scope + 4 out-of-scope).
- §2 re-hashed from disk at manifest time: 0 mismatches vs v1. §8 duplicates (14 copies)
  verified byte-identical. §12 PDF hashes cross-checked against
  `work/slide_hashes.tsv`: 0 mismatches (422/422).

## This record

- This file (`GITHUB_BACKUP_MANIFEST2.md`) is a branch-side record, like
  GITHUB_BACKUP.md before it. It is **not** listed in BUILD_MANIFEST.txt §2 (it records
  the push, including commit SHAs that postdate the manifest's hash). Local copy in the
  job dir; branch copy pushed as the follow-up commit above.
- Local staging copy kept at
  `~/workspace/flippedstat/website_rebuild/rewrite-staging/` (with
  `rewrite-staging.muse-github-snapshot-sync.json` beside it; sync record updated with
  both commits of this push).
