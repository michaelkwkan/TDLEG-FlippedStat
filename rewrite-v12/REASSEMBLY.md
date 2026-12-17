# FlippedStat v12.x rewrite backup — reassembly note

Branch `rewrite-v12` (from `main` @ `a4a805fac0a03baff8b3adfe484510bfc13e1990`, 2026-12-17)
holds the v12.x rewrite backup (Weeks 1–14, Electives E1–E4 only) under
`rewrite-v12/`. Nothing outside that directory was touched.

## Why two files are split

The GitHub MCP transport rejects single requests above roughly 4.5–6 MB
(HTTP 413). Two HTML builds exceed that limit, so each is stored as
byte-exact 4,000,000-byte chunks. Concatenating the parts in numeric order
reproduces the original file byte-for-byte; verify with the SHA-256 below.

## Files

### `compiled/FlippedStat_v12x_review_2026-12-15_46topics.html`
- Full file: 8,455,035 bytes
- SHA-256: `ae992ddc8399f5f5796c950faa36f3d4d06e67a5bab783dc074fe0ca98764d08`
- Parts:
  - `FlippedStat_v12x_review_2026-12-15_46topics.html.part-01` — 4,000,000 bytes — SHA-256 `8b130fab0321e9deec4432e89bf4fcb34b833dbb1ed285c59f14b6c83f69d98b`
  - `FlippedStat_v12x_review_2026-12-15_46topics.html.part-02` — 4,000,000 bytes — SHA-256 `ad0f2cf8526e138d70036c1cd412a053819b03f433e34eca58bbed7fdf330699`
  - `FlippedStat_v12x_review_2026-12-15_46topics.html.part-03` — 455,035 bytes — SHA-256 `3e96a0e0c72fa7ec54a1d9807ec6bc5263f3fd2c57096a310a5a95c3cfa90576`

### `consistency-2026-12-17/build-v12x/FlippedStat_v12x_standalone.html`
- Full file: 10,497,678 bytes
- SHA-256: `5f5e6c8969750479cd93587ac6f599e43d220d6289c1e1019c3f537143309657`
- Parts:
  - `FlippedStat_v12x_standalone.html.part-01` — 4,000,000 bytes — SHA-256 `e1bf51179dc03f0b211da4f391073bd25a39533876674456c479ec7f7a435f30`
  - `FlippedStat_v12x_standalone.html.part-02` — 4,000,000 bytes — SHA-256 `06bec0abb4d2eb599bad6ba89eb28b93e53b5e4951e9d01653820e07b89cfed8`
  - `FlippedStat_v12x_standalone.html.part-03` — 2,497,678 bytes — SHA-256 `10e8f37456976887870e8123fb63b6e4c7ff8dcbb43fda165fd2c886898c2468`

## Reassembly

```sh
# from the root of a checkout of branch rewrite-v12:
cat compiled/FlippedStat_v12x_review_2026-12-15_46topics.html.part-* \
  > compiled/FlippedStat_v12x_review_2026-12-15_46topics.html
cat consistency-2026-12-17/build-v12x/FlippedStat_v12x_standalone.html.part-* \
  > consistency-2026-12-17/build-v12x/FlippedStat_v12x_standalone.html
sha256sum compiled/FlippedStat_v12x_review_2026-12-15_46topics.html \
  consistency-2026-12-17/build-v12x/FlippedStat_v12x_standalone.html
# expected: ae992ddc…64d08 and 5f5e6c89…309657 (see above)
```

All other files on this branch are stored whole (115 files, see
`consistency-2026-12-17/GITHUB_BACKUP.md` in the workspace for the full
manifest with bytes + SHA-256).
