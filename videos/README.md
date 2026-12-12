# FlippedStat videos backup

QA-passed rendered videos + production assets/scripts, backed up per Kan decision 2026-12-12 (public repo; counts as release).

Binaries are base64 text parts due to connector UTF-8 limit. Restore a video:

```sh
cat videos/<video_id>/render/final.mp4.b64.part* | base64 -d > final.mp4
sha256sum final.mp4  # compare BACKUP_MANIFEST.json
```

Exclusions and hashes: BACKUP_MANIFEST.json. Standing policy: every future QA-passed video backed up the same way.
