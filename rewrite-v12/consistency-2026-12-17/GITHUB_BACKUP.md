# GitHub backup — FlippedStat v12.x rewrite (2026-12-17)

Repo: `michaelkwkan/TDLEG-FlippedStat` (public; owner resolved via the GitHub connector, default branch `main`).
Branch: **`rewrite-v12`** (new branch, created 2026-12-17 from `main` @ `a4a805fac0a03baff8b3adfe484510bfc13e1990`).
Branch HEAD: **`d97904b56929a030b30c33d7ce1382c15f47bd50`**. All content lives under the single new top-level directory `rewrite-v12/`; no existing file on any branch was overwritten or deleted, and `main` was not touched.

Scope: Weeks 1–14 and Electives E1–E4 only. Nothing from E5, C2, C3, C4, the frozen site, or the live site is included.

## Commits on `rewrite-v12` (7, additive only)

| Commit | Content |
|---|---|
| `98915ada8120c600bd652764abfa794eb4fa29f7` | Probe: `compiled/COMPILE_NOTE.md` (transport-size probe) |
| `e798e966bcbdee87bea6d535531286563cb04dc5` | 115 files: 12 canonical drafts, build tooling, consistency logs, R outputs / verifications, W1–W6 topic sources, `build_v12x_46topics.py`, `COMPILE_NOTE.md` |
| `e4734ed5cf9dae133491f9aeabd45d4695eff667` | 46-topic review build, part 1 of 3 |
| `e71ab24b5121d538088b67bbdc6cddfc043abd83` | 46-topic review build, parts 2–3 of 3 |
| `504857901a4a3126119c78c8406e065f337557ce` | v12x standalone build, part 1 of 3 |
| `2452988e64433ff85912f22d65e5d7024ee8b28e` | v12x standalone build, part 2 of 3 |
| `d97904b56929a030b30c33d7ce1382c15f47bd50` | v12x standalone build, part 3 of 3 + `REASSEMBLY.md` |

Note: the task asked for one commit, but the GitHub MCP transport rejects single requests above roughly 4.5–6 MB (HTTP 413; a 6,000,000-byte file and an 8,455,035-byte file both failed, while a 4,464,600-byte snapshot succeeded). The backup therefore went up as 7 additive commits on the same new branch instead. No force-push was used at any point.

## Split files (transport limit)

Two HTML builds exceed the MCP transport limit, so each is stored as byte-exact 4,000,000-byte chunks. Concatenating the parts in numeric order reproduces the original file byte-for-byte; see `rewrite-v12/REASSEMBLY.md` on the branch for the reassembly commands and hashes.

- `rewrite-v12/compiled/FlippedStat_v12x_review_2026-12-15_46topics.html [stored as .part-01/02/03, see REASSEMBLY.md]` — 8,455,035 bytes — SHA-256 `ae992ddc8399f5f5796c950faa36f3d4d06e67a5bab783dc074fe0ca98764d08`
- `rewrite-v12/consistency-2026-12-17/build-v12x/FlippedStat_v12x_standalone.html [stored as .part-01/02/03, see REASSEMBLY.md]` — 10,497,678 bytes — SHA-256 `5f5e6c8969750479cd93587ac6f599e43d220d6289c1e1019c3f537143309657`

## Verification (2026-12-17, after all pushes)

- Branch HEAD confirmed as `d97904b56929a030b30c33d7ce1382c15f47bd50` via `list_commits` on `rewrite-v12` (7 backup commits on top of `main` @ `a4a805fa…`).
- `main` HEAD re-checked after all pushes: still `a4a805fac0a03baff8b3adfe484510bfc13e1990` — untouched.
- Full branch listing verified via the connector (`get_file_contents` per directory, 76 directories): **122 paths under `rewrite-v12/`**, every remote blob SHA-1 and byte size matching the local staged file — **0 missing, 0 extra, 0 SHA mismatches, 0 size mismatches**.
- Reassembly check: concatenating the 3 parts of each split HTML reproduces the original SHA-256 (`ae992ddc…64d08` for the 46-topic review build, `5f5e6c89…309657` for the standalone build).
- **Verification result: PASS — branch listing match Y.**

## File manifest (122 remote paths, 23,419,956 bytes on branch)

Paths are repo-relative on branch `rewrite-v12`. SHA-256 is of the exact bytes pushed (re-verified locally before staging).

| Bytes | SHA-256 | Path |
|---|---|---|
| 2,643 | `a92b33533f05112baf51da43a39c5b86fe81245a463587ef83181e63fa0b7461` | `rewrite-v12/REASSEMBLY.md` |
| 15,937 | `05af04a5badc866db995a8efbaa4bddeb39cabbed51de0d4ee361969b620e3d1` | `rewrite-v12/compiled/COMPILE_NOTE.md` |
| 4,000,000 | `8b130fab0321e9deec4432e89bf4fcb34b833dbb1ed285c59f14b6c83f69d98b` | `rewrite-v12/compiled/FlippedStat_v12x_review_2026-12-15_46topics.html.part-01` |
| 4,000,000 | `ad0f2cf8526e138d70036c1cd412a053819b03f433e34eca58bbed7fdf330699` | `rewrite-v12/compiled/FlippedStat_v12x_review_2026-12-15_46topics.html.part-02` |
| 455,035 | `3e96a0e0c72fa7ec54a1d9807ec6bc5263f3fd2c57096a310a5a95c3cfa90576` | `rewrite-v12/compiled/FlippedStat_v12x_review_2026-12-15_46topics.html.part-03` |
| 19,638 | `34a533d1c9c1f0dce45c9346953a617edc71947620f032cba1a2e257a7152fca` | `rewrite-v12/compiled/build_v12x_46topics.py` |
| 25,333 | `70f2e19ffd1ada9c864a3ac164beaa83e4591665cb8b2b9df2801a42ad8101c6` | `rewrite-v12/consistency-2026-12-17/AUDIT_E1-E2.md` |
| 25,699 | `2cf74ecba1f80afe2f1b08b1559da30871cf9378f2924fe758133352fd0154a5` | `rewrite-v12/consistency-2026-12-17/AUDIT_E3-E4.md` |
| 25,616 | `6a21fc4928b1bd2faa875d2d5c53ff0123feaba09345a81edf4a1e92a9ff1978` | `rewrite-v12/consistency-2026-12-17/AUDIT_W1-W6.md` |
| 21,855 | `3c30e06f8d35e1b578eb123c48ce5ac478b6cce19f53162b75262443efdffa3e` | `rewrite-v12/consistency-2026-12-17/AUDIT_W10-W12.md` |
| 19,444 | `f463883b884c1d2010bc17a6c169c6239426d7a6ad034daed91b7706b9c5406e` | `rewrite-v12/consistency-2026-12-17/AUDIT_W13-W14.md` |
| 24,816 | `b59aeeaafb15354994787565ba3d5c74d33928f79a481b2ab0b7026a6010db5c` | `rewrite-v12/consistency-2026-12-17/AUDIT_W7-W9.md` |
| 11,909 | `f36548d821380790acb5bf8bc62d77454f81a6b8e8c0882f05a4ada9dbca1bb3` | `rewrite-v12/consistency-2026-12-17/FIX_LOG_E1-E2.md` |
| 14,065 | `76ea128eb196eb7bac8dd0956b04dd8a4c87c03950bf41e426233405f35d9197` | `rewrite-v12/consistency-2026-12-17/FIX_LOG_E3-E4.md` |
| 21,568 | `107478daeee5097939a4858fc49fa7143bb9074b938b7938f5f33bf2d8da311a` | `rewrite-v12/consistency-2026-12-17/FIX_LOG_W1-W6.md` |
| 13,528 | `68880862f7648e938b18dfc8345066df8ce7faa2c6003630cca8d797cdec23c6` | `rewrite-v12/consistency-2026-12-17/FIX_LOG_W10-W12.md` |
| 8,791 | `414d15b2e4f0857406a8509cc14b59d79c16ca948aa8223e2cc4aecec3e63c8d` | `rewrite-v12/consistency-2026-12-17/FIX_LOG_W13-W14.md` |
| 20,260 | `592c8b62b15c3757b15af9df93edd3c15c1fb20fef7e20cbeb0a5f07210efb65` | `rewrite-v12/consistency-2026-12-17/FIX_LOG_W7-W9.md` |
| 92,370 | `92dc6cb7b8cc67b3bb3049cd4cdd667b03953a545cbf1a50cb1c95dba03cb801` | `rewrite-v12/consistency-2026-12-17/INVENTORY.md` |
| 51,094 | `ace93621f51ef8f638292bd90fda9c602f9330d7ee022f7e91386026caf0b146` | `rewrite-v12/consistency-2026-12-17/LINKING_LOG.md` |
| 55,158 | `327a70c6d31a239f30e7c949d96c0c197637da2a20d0a360ba3852502832729f` | `rewrite-v12/consistency-2026-12-17/VIDEO_SLIDE_MAPPING.md` |
| 13,133 | `e66961109a887595b70f63b05a6a3fe7902cfe9957ea1c0fe92d64f0fd34fb70` | `rewrite-v12/consistency-2026-12-17/build-v12x/BUILD_RECORD.md` |
| 4,000,000 | `e1bf51179dc03f0b211da4f391073bd25a39533876674456c479ec7f7a435f30` | `rewrite-v12/consistency-2026-12-17/build-v12x/FlippedStat_v12x_standalone.html.part-01` |
| 4,000,000 | `06bec0abb4d2eb599bad6ba89eb28b93e53b5e4951e9d01653820e07b89cfed8` | `rewrite-v12/consistency-2026-12-17/build-v12x/FlippedStat_v12x_standalone.html.part-02` |
| 2,497,678 | `10e8f37456976887870e8123fb63b6e4c7ff8dcbb43fda165fd2c886898c2468` | `rewrite-v12/consistency-2026-12-17/build-v12x/FlippedStat_v12x_standalone.html.part-03` |
| 21,064 | `50907b6883764f5831768014e3b70e7b1d238fecce6cec6a42a51738ceae97ba` | `rewrite-v12/consistency-2026-12-17/build-v12x/build_v12x_full.py` |
| 24,484 | `19fabf0c35a4cf9456539390113a14109ec0c0caa9c097b694a56b9c854eb04e` | `rewrite-v12/consistency-2026-12-17/build-v12x/md_to_html.py` |
| 5,265 | `c02e985a362bd47a8d96a3b354b76b0709687a4af13b13ade814868874100629` | `rewrite-v12/consistency-2026-12-17/build-v12x/verify_playwright.py` |
| 27,533 | `696ef6848fff452bb873f499c0f9d4379c8db7c1294aecc9ec14d47faad4092e` | `rewrite-v12/e1-browser/E1_R_OUTPUTS.txt` |
| 201,190 | `72e54aacf9628babc12f27e34d72f260af24e021a5fa90aa0bde6b37a77a49be` | `rewrite-v12/e1-browser/draft/E1_FINALISED_v2.md` |
| 6,349 | `b3b150f67ccffd0a17ea29cd91d1da83abb8d1311f28bcca9a6a4165be214ca8` | `rewrite-v12/e1-browser/draft/E1_V2_VERIFICATION.md` |
| 32,682 | `85bcf19e22dcf898790afa17225255a1adf4b1670381eee98e0f3380962c66aa` | `rewrite-v12/e2-browser/E2_R_OUTPUTS.txt` |
| 31,190 | `a0a3c832baa08c3ac8d59c766c27659b1c1126591fb2f544a6a41f7f821882e4` | `rewrite-v12/e2-browser/E2_R_OUTPUTS_SEED2483.txt` |
| 31,197 | `92665075456acfc865bdf7888189a88d2105d84d3eedca4c813ab3d751a0fc57` | `rewrite-v12/e2-browser/E2_R_OUTPUTS_V2.txt` |
| 174,711 | `a65d9d9190ff2a95bc356b946958ba9d48ff68baf456b01b85118fa886def8fd` | `rewrite-v12/e2-browser/draft/E2_FINALISED_v2.md` |
| 10,283 | `17145dceec05b298f46816dc80dff825dbfed393d1a5fc71d319144d2eb33435` | `rewrite-v12/e2-browser/draft/E2_V2_VERIFICATION.md` |
| 9,011 | `ecca090505b4d30dc70b73e9255fd6926a8e476d99a2890aa48c7985f201f986` | `rewrite-v12/e3-browser/E3_R_OUTPUTS.txt` |
| 11,936 | `396e9fefb9f4f72c2a1e510691fe575dc38aa9c21991c98b98bf66943763be96` | `rewrite-v12/e3-browser/E3_R_OUTPUTS_CORRECTED.txt` |
| 203,197 | `88b94e599275ca169fd3b06786153d91f4aad69c676f06827230f112a1d38c08` | `rewrite-v12/e3-browser/draft/E3_FINALISED_v2.md` |
| 9,130 | `1d52dfeeaacc3ee0603dede6b732764899a3b328153a3f78fd23274f46f18291` | `rewrite-v12/e3-browser/draft/E3_V2_VERIFICATION.md` |
| 12,542 | `348fe9e8585f69b5add1d1a97da80d09e75252f94ecc1a37d45e7f473de2e818` | `rewrite-v12/e4-browser/E4_R_OUTPUTS.txt` |
| 4,937 | `c06159db8c4096b84ea1646ff74a9276ffe33f3c4aca4c01a2b9c1b1e2dc972b` | `rewrite-v12/e4-browser/E4_V2_VERIFICATION.md` |
| 196,888 | `a994e03bb406a353b644985736fca1c37c8b35d49bb0ab522a5be550164e585d` | `rewrite-v12/e4-browser/draft/E4_FINALISED_v2.md` |
| 4,937 | `c06159db8c4096b84ea1646ff74a9276ffe33f3c4aca4c01a2b9c1b1e2dc972b` | `rewrite-v12/e4-browser/draft/E4_V2_VERIFICATION.md` |
| 21,318 | `c595f29b1f58413f6c60652d3b727d916c94e06e0f50117ac650762c6c0d7617` | `rewrite-v12/topics/1.1/revision.md` |
| 24,003 | `7b160e745280f60a23cd6f2c7011c31eb68a22d3d2c3a7d47d30aafd545cbbcb` | `rewrite-v12/topics/1.2/revision.md` |
| 22,887 | `e858be945e385aa2b95a3a6f2586fe8685f97da891e1a5e9a4f744bbd826ba18` | `rewrite-v12/topics/1.3/revision.md` |
| 21,141 | `63fef11dba501fb75a40b72736678ab92732d5197d4258292291e129a14b59d0` | `rewrite-v12/topics/1.5/revision.md` |
| 16,177 | `7ad1bebf0f44b4337bd40a2a3699b3d5b89060c385d131acb3c9a9491ad49147` | `rewrite-v12/topics/1.6/revision.md` |
| 20,342 | `1375a3a2d7405d3e004ab79ec1c16da2207031f825ebcff1ee3b57988c34d730` | `rewrite-v12/topics/1.7/revision.md` |
| 32,757 | `2deb6a96151b825480939ce372b1377a7ce6667831bb975370f23c220881a6a2` | `rewrite-v12/topics/1.8/assembled-draft.md` |
| 45,199 | `5612466f5816f4cf0e2d8106fbae362b5dc49e4f8ee7d10db21bbae04730990b` | `rewrite-v12/topics/1.9/assembled-draft.md` |
| 28,503 | `3b16cb8f1a0f4cff6e2dc50eb5c3eed4eb1e78502c91803bbb9f080218110e9f` | `rewrite-v12/topics/2.1/revision.md` |
| 30,786 | `99bbc214c030748e36e6c2e940f81759a48c414e3e03bd29eef2a698ef7afc9d` | `rewrite-v12/topics/2.2/revision.md` |
| 28,558 | `58e193fa1f1e64a21f08c252d67fc0068d4d4ab3069ffb9b998ef39f193c1f7e` | `rewrite-v12/topics/2.3/revision.md` |
| 65,834 | `52550f56e9e0fe6cc79c87a71403611ec9cb4db8d232f7f7d2733e6e949ae978` | `rewrite-v12/topics/2.4/assembled-draft.md` |
| 33,453 | `1b13f991a44abbd9f35ed6e7ee5f4cffe0ab1762f572013bfcac8b24140c5da7` | `rewrite-v12/topics/2.5/assembled-draft.md` |
| 44,575 | `4292b5f38e806a870f8f8e7235762b88f3ced1db5cefafc31bb6ba58e6b714b9` | `rewrite-v12/topics/2.6/assembled-draft.md` |
| 67,805 | `5d4ddedb1f7fd6c82ebf3e061045ce4190fa83e6936ee628caf549371e9bb995` | `rewrite-v12/topics/2.8/assembled-draft.md` |
| 21,986 | `4223e08ba7e6f3ecaec87470435dd2ae17e86028140701020c969d26a705d69d` | `rewrite-v12/topics/3.1/revision.md` |
| 19,959 | `c3778648e0b5ed47809341e74e8b903e6057814bf0625f8cbf4376615c2e863d` | `rewrite-v12/topics/3.2/revision.md` |
| 17,501 | `5b0c0bdd10f1d1d225c91a08ce89fc2b4a9ba4b2a0ea84365bfd2dd7a7909637` | `rewrite-v12/topics/3.3/revision.md` |
| 17,827 | `75a30ce13628327966750e92b878a05eafd65391906d48bfd0fbe9dcca7e0a0f` | `rewrite-v12/topics/3.4/revision.md` |
| 17,830 | `ffef1652f81a3e9fb8b9631f75c5ce58497ff22fe07aafbd197f2b552fcdcbf7` | `rewrite-v12/topics/3.5/revision.md` |
| 19,738 | `f283831f76b8175b3db1d183017d5303d1e570d270eb6b8aad6f12b3df681034` | `rewrite-v12/topics/3.6/revision.md` |
| 19,714 | `8519bc979543cf2fa15b9e02e6714d9677209566ca20427648320406e354020b` | `rewrite-v12/topics/3.7/revision.md` |
| 18,102 | `85e853d199ccce72bca25f6d4617eab1e72aecf9abaa86bef806f669219e6259` | `rewrite-v12/topics/3.8/revision.md` |
| 23,218 | `f9a698e6a496011df3238faad14a878fe4946199732a990ad8818767d664a2aa` | `rewrite-v12/topics/4.1/revision.md` |
| 25,409 | `f9d47f7d66dd44c39b27323f64057529620e00f97e26f92c09a014918c3707a2` | `rewrite-v12/topics/4.2/revision.md` |
| 36,973 | `6c9f72f9bbe3d5fedc67a4390ad40a511d31ab69576183d20baaf19db43b3216` | `rewrite-v12/topics/4.3/assembled-draft.md` |
| 16,453 | `de7257100f9ddb35e9819ed4e2c01f7a5d178120d889e3e774807ad338f4bde7` | `rewrite-v12/topics/4.4/revision.md` |
| 21,535 | `b15327ac5c59baebdbea48832d45e34008843fa8055609056110d33be6c64e1e` | `rewrite-v12/topics/4.5/revision.md` |
| 62,238 | `5ca40566e1028ac3303e12f74791d0e3dd6ac1b2dfe25b8106189d43513b2dbf` | `rewrite-v12/topics/4.6/assembled-draft.md` |
| 17,467 | `39f9e16950f442b3b8d8bdeac246393fb678790ec3040955e614d4aff2f99761` | `rewrite-v12/topics/4.7/revision.md` |
| 16,875 | `a68f71408a0340b85d7fbc15255a3e5abbd538a2f7e06ffd37632268ed1263b5` | `rewrite-v12/topics/4.8/revision.md` |
| 27,737 | `95f8d8b39756dc392a5125d1a39e980b81eef10984db36c2d3cb7866c088a51d` | `rewrite-v12/topics/4.9/assembled-draft.md` |
| 14,780 | `9a54f9dea2c0d56c910ccf47225dcd8b313813bfe00cbf7fd3a7ce157144ee19` | `rewrite-v12/topics/5.1/revision.md` |
| 11,889 | `91cdef7c9b30b41d13c3bdb94a24b6e4685570ec5775ea2f7b10a26e5a05d25f` | `rewrite-v12/topics/5.10/revision.md` |
| 21,093 | `3b9c968df5f53370f4f0fe59f6828d45ca262dffde316ee739e70cb7c12724ae` | `rewrite-v12/topics/5.2/revision.md` |
| 17,205 | `42c1f36f56bc548fb32dd980072f3ad1e3f77a97d109d725dc274f25ce432fb9` | `rewrite-v12/topics/5.3/revision.md` |
| 16,229 | `c06febfd74a1052615f85e7c4fe3174689dbd334994abad852be8ead34a5a452` | `rewrite-v12/topics/5.4/revision.md` |
| 14,835 | `5c5592834404216e2f9abd534b184191c994309c7fb8594a82728dcfdac6d33b` | `rewrite-v12/topics/5.5/revision.md` |
| 19,341 | `d30a07d5fcb05bfa9bd9ea7c333f3c0849051c2ea032649334998c10b91190b2` | `rewrite-v12/topics/5.6/revision.md` |
| 18,094 | `b1019cd290055c66b3b9911c7bb950cdae48ce0c852e0f7c188a12278c47b4c9` | `rewrite-v12/topics/5.7/revision.md` |
| 19,136 | `f5aaa496dd1159b593c539867d33f96ffd8852f8e933a6ca309cf67010f965de` | `rewrite-v12/topics/5.8/revision.md` |
| 15,082 | `1345bbb78e69bf10c2b8b5e851a70a45d496c45793bd508803166f69347dd1eb` | `rewrite-v12/topics/5.9/revision.md` |
| 24,050 | `5bdae643efcbabce9c1ecea263055f59e260ef90478ea9b1362340eb3d91ab27` | `rewrite-v12/topics/6.1/revision.md` |
| 70,392 | `b9cd30e6ae8651080db2bb8ee2e15d2e1db09e6368820e54f5d016539b4ad9be` | `rewrite-v12/topics/6.2/assembled-draft.md` |
| 75,210 | `0bda95d4b63e2cc669f8d49d9ff096e7a94c9a4c2645692136df3fe21588319e` | `rewrite-v12/topics/6.3/old-rules/revision.md` |
| 35,570 | `fe51abf7f786ac0e508b8fdd052628434644929cb89f6dbd11f4c9e6701532b0` | `rewrite-v12/topics/6.4/assembled-draft.md` |
| 2,242 | `ad6eac308c33e626b1f0950450eddd8f8c93d81d253359d64148574eecf7222f` | `rewrite-v12/w10-browser/W10_FINALISED_R_OUTPUTS.txt` |
| 30,734 | `695c6334ba3b6f37f4334886ddd09924dd20cc20cf7df6b88c49445497f8cf84` | `rewrite-v12/w10-browser/W10_R_OUTPUTS.txt` |
| 162,212 | `2280289b6b64fdc12b1cc61b2a0f8e0751654a49ab84d66764f9a8337574648a` | `rewrite-v12/w10-browser/draft/W10_FINALISED_v2.md` |
| 6,919 | `1ef092143316d41386b6c5460b758065b100373b5d7b6a7fefdd08b720089347` | `rewrite-v12/w10-browser/draft/W10_V2_VERIFICATION.md` |
| 34,235 | `e021f1a1e20b27c1215f1b556f5674acc52a03265c66aee24d88cd77456980d1` | `rewrite-v12/w11-browser/W11_R_OUTPUTS.txt` |
| 36,467 | `664ded0ffc9751a6e492e2d1408200532842490afaf3fede80c172b60a2669ca` | `rewrite-v12/w11-browser/draft/W11_FINALISED_R_OUTPUTS.txt` |
| 141,561 | `5cc35258e41e50fda47cc392fe298488559dc3e459417cac33273e4ac9b02794` | `rewrite-v12/w11-browser/draft/W11_FINALISED_v2.md` |
| 7,999 | `446fa68f04be2eb1f1267c26c6c326c2b0b85227bdaeb10e677e0bf3101a91fe` | `rewrite-v12/w11-browser/draft/W11_V2_VERIFICATION.md` |
| 19,281 | `adee09dc3e5dba6c74e3bacdb870c091c96a88286c7cbe5def722756654a3ab7` | `rewrite-v12/w12-browser/W12_R_OUTPUTS.txt` |
| 18,472 | `107e00929a04f8b8995729ef6e9fdfec0fd130be9a5ba781e4d788ee4951e032` | `rewrite-v12/w12-browser/draft/W12_FINALISED_R_OUTPUTS.txt` |
| 136,194 | `e5fedbedd7b37d96df726f5deb5bc40aabf8f210e601cdc06620336a282f66c1` | `rewrite-v12/w12-browser/draft/W12_FINALISED_v2.md` |
| 7,348 | `46528e31cfdc3035839bf588901c4a81575839eaaaded3d0b4514231391053c6` | `rewrite-v12/w12-browser/draft/W12_V2_VERIFICATION.md` |
| 11,973 | `a180e95c40a0fcef9bdf9d2b8727f24175feb28c7b7d801e386c9ae0152f6c5e` | `rewrite-v12/w13-browser/W13_R_OUTPUTS.txt` |
| 11,973 | `4e795e198cc066be337b6b198a0de4ff5dfb29a5696d49b960ec6e08cf17e250` | `rewrite-v12/w13-browser/draft/W13_FINALISED_R_OUTPUTS.txt` |
| 107,639 | `38dfa95a5b3cf9e62a7d2f73841e75f9a9219680d0baa0f2647c70ca04d8172a` | `rewrite-v12/w13-browser/draft/W13_FINALISED_v2.md` |
| 7,279 | `7ecce76b2a53978504ca478cb398135f43e9e993770b9aaa9484d9543326df8f` | `rewrite-v12/w13-browser/draft/W13_V2_VERIFICATION.md` |
| 10,299 | `e8f8b91c7d4729c7aaaa3e2fdf03e2e0b4ece12d9cc2eabd42d16f3e621ee01a` | `rewrite-v12/w14-browser/W14_R_OUTPUTS.txt` |
| 10,299 | `15597ef386886c2db16afa3f11652a5c028de55315a51044ce165bb6c161419f` | `rewrite-v12/w14-browser/draft/W14_FINALISED_R_OUTPUTS.txt` |
| 90,969 | `cd76e12db8b499c393f3accb19448d030300f377845a4336c434ac0286ea893e` | `rewrite-v12/w14-browser/draft/W14_FINALISED_v2.md` |
| 6,392 | `137b7b511147b4cb3d02e6f0ca0bda0165799a4c56b6f68c31e0632cc02c7f4e` | `rewrite-v12/w14-browser/draft/W14_V2_VERIFICATION.md` |
| 302,502 | `b06d8c16c84e3a69eab38ae53b5257bb0f30f4946314e565ae035a10d52ad0bf` | `rewrite-v12/w7-browser/draft/W7_CORRECTED_v3.md` |
| 10,491 | `338135bb11df41c9ebfab5bd42ae8c8c51e078764fe12c4d2b9a82860dafa22e` | `rewrite-v12/w7-browser/draft/W7_FINALISED_R_OUTPUTS.txt` |
| 33,686 | `67ff7e4741f31aa987ce39dc0a4fa40ca6e80e3dbb0d21dfe933284e3e9c53a7` | `rewrite-v12/w7-browser/draft/W7_R_OUTPUTS_VERBATIM.txt` |
| 10,310 | `71b21dbcc01654bf47f6e2ca9538220eb68a593dfbb575caaee81a20f776c524` | `rewrite-v12/w8-browser/draft/W8_FINALISED_R_OUTPUTS.txt` |
| 34,401 | `922ae772cabb4ba9df9860931bdd91b14b1153e7fb8dbbb73a7e8afb88c6ca7b` | `rewrite-v12/w8-browser/draft/W8_R_OUTPUTS_VERBATIM.txt` |
| 249,891 | `31d97e4acc1d07c3bde01c083e9c219b8ca2b65686aba6040f2044effbc67f6c` | `rewrite-v12/w8-browser/draft/W8_v3.md` |
| 8,519 | `3265226d58af632ffc13ccbddb46d5059308bf9d629650d284f4bab5b502f07a` | `rewrite-v12/w9-browser/draft/W9_DRAFT_R_OUTPUTS.txt` |
| 3,434 | `41f05240efc0ab0eef3e25f47c458a92787aa4495055365b9cc1d72e4dd07999` | `rewrite-v12/w9-browser/draft/W9_FINALISED_R_OUTPUTS.txt` |
| 142,049 | `5df196e94ce962eab1320a341c4faa831ce4d5f2feab42358ac648cf83a31cd5` | `rewrite-v12/w9-browser/draft/W9_FINALISED_v4.md` |
| 12,480 | `0659942b137ceb6a0ad22b4044f4f8e22196047d1226a8a9cc02d8ea32dcef6a` | `rewrite-v12/w9-browser/draft/W9_R_OUTPUTS_VERBATIM.txt` |
| 14,973 | `f1776ee864c64f2b349722886b732fd10d3eb9a024b7eeea84e5d3e549eba65c` | `rewrite-v12/w9-browser/draft/W9_V4_VERIFICATION.md` |
| 5,831 | `79b886f32975d023a6fea99d20c19adc16b29405c0ef4c9ef3f587240685169b` | `rewrite-v12/w9-browser/draft/W9_V4_VERIFICATION_ADDENDUM.md` |

## Open items

- Phase 7 build-txt manifest is to be pushed to this same branch afterwards as a separate additive commit (not created here).
- The two split HTMLs exist on the branch only as `.part-01/02/03` chunks; anyone needing the whole files must run the `cat` reassembly in `REASSEMBLY.md` and check the SHA-256. A future single-file upload (e.g. via a git push with credentials, if Kan ever authorises that route) could replace the chunks with the whole files.
- Local staging copy kept at `~/workspace/flippedstat/website_rebuild/rewrite-staging/` (with `rewrite-staging.muse-github-snapshot-sync.json` beside it); the two unsplit HTML originals also remain in the workspace source tree.
