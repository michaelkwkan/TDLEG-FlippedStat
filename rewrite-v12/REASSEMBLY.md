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

## FULL standalone (added 2026-12-17, manifest v3)

A third HTML build exceeds the transport limit, so it is stored the same
way — byte-exact 4,000,000-byte chunks under
`consistency-2026-12-17/build-v12x/`. This is the full-scope build (171
rewritten topics plus the not-fully-rewritten assets: E5, C2, frozen
v11.33 topics). It is NOT a replacement for the 171-topic standalone
above; both builds are kept.

### `consistency-2026-12-17/build-v12x/FlippedStat_v12x_FULL_standalone.html`
- Full file: 12,415,026 bytes
- SHA-256: `600d2b511e3e79764c9b195f29db1aecf457232f32c12fc1a071d042696d403d`
- Parts:
  - `FlippedStat_v12x_FULL_standalone.html.part-01` — 4,000,000 bytes — SHA-256 `997e88bbcb92090364f60f217d88cc0a8af51ad4dcdd71a88bceada837c1e794`
  - `FlippedStat_v12x_FULL_standalone.html.part-02` — 4,000,000 bytes — SHA-256 `36866acde11dbda66455d0227f6129e0c6afb33458fb8961f0cadae564b6b18d`
  - `FlippedStat_v12x_FULL_standalone.html.part-03` — 4,000,000 bytes — SHA-256 `220da57315dc942b1afa1aca021a9ea50b0180b9a6d140f179cb5a9abf27e624`
  - `FlippedStat_v12x_FULL_standalone.html.part-04` — 415,026 bytes — SHA-256 `0e029e3dde3ccdcd5847e10532f9b31741d915c677b3fbc39e4ef7d21471f4b1`

```sh
# from the root of a checkout of branch rewrite-v12:
cat consistency-2026-12-17/build-v12x/FlippedStat_v12x_FULL_standalone.html.part-* \
  > consistency-2026-12-17/build-v12x/FlippedStat_v12x_FULL_standalone.html
sha256sum consistency-2026-12-17/build-v12x/FlippedStat_v12x_FULL_standalone.html
# expected: 600d2b511e3e79764c9b195f29db1aecf457232f32c12fc1a071d042696d403d
```

Note: the manifest v3 (`BUILD_MANIFEST.txt`, 174,706 bytes) records this
file's whole-file hash in its section 19; the manifest's section 2 row for
`REASSEMBLY.md` still records the pre-append hash (2,643 bytes) — the
append above is the authorised v3 update, recorded in
`consistency-2026-12-17/GITHUB_BACKUP_MANIFEST3.md`.
