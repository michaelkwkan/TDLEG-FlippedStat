# FlippedStat consistency job — Phase 1 INVENTORY

**Date:** 2026-12-17 ~15:07–15:30 HKT. **Scope:** Weeks 1–14 and Electives E1–E4 ONLY. E5, C2, C3, C4 were **not** read, audited or modified (their directories exist under `rewrite/` but were excluded from this inventory). **Mode:** read-only; no source file was modified. All sizes in bytes; all hashes SHA-256 of the file as found on disk; times are file mtimes in HKT.

**Base directory:** `~/workspace/flippedstat/website_rebuild/rewrite/`

**Totals inventoried:** **495 files** under the 12 in-scope unit directories + `compiled/` (W1–W6), **80,447,622 bytes** in total. Per-unit counts: W1–W6 (compiled) 21, W7 44, W8 16, W9 74, W10 23, W11 34, W12 20, W13 18, W14 14, E1 20, E2 29, E3 90, E4 92.
The W1–W6 source trees (`topics/` — 1,141 files, `chapters/` — 16 files, `fixpass/` — 367 files, `batches/` — 17 files) are **not** individually hash-listed here: the task names the single compiled build as the W1–W6 canonical file, and those trees are its build inputs / remediation working files. They are counted, not omitted silently.

## 1. Canonical file per unit

| Unit | Canonical file | Bytes | SHA-256 | mtime (HKT) | Basis |
|---|---|---|---|---|---|
| W1–W6 (compiled) | `compiled/FlippedStat_v12x_review_2026-12-15_46topics.html` | 8,436,075 | `8447d223f83d4b173a1e7415742e74d63deef56203153853f09e4957968c711c` | 2026-12-16 02:31 | Task-named canonical; 46-topic review build (see §2). |
| W7 | `w7-browser/draft/W7_CORRECTED_v3.md` | 299,854 | `ff8fc17b36371bb6196b97077a8ba4cf215b4f4558f87f2acc0cb53350231b22` | 2026-12-16 07:58 | Later than FINALISED_v2 (07:58 vs 07:36, 16 Dec); header: 'corrected finalised draft … audit: PASS, one minor correction (C1) applied'. Task named this file, but see open question Q1 — no dedicated verification file names it. |
| W8 | `w8-browser/draft/W8_v3.md` | 247,538 | `2d675c4a4acc68bc392ed77437f192c1e1cff63d93982560c3dfb20394f58e01` | 2026-12-16 08:54 | Latest on disk (08:54, 16 Dec); header 'v3 … three Python Route Extension panels inserted'; targeted verification in W9_V4_VERIFICATION.md covers its changed passages. **Differs from the task's named file** (W8_CORRECTED_v2.md, 07:58) — see Q2. |
| W9 | `w9-browser/draft/W9_FINALISED_v4.md` | 138,405 | `f143e97741509f57fb6c4265f9d28338b6ab96096f1629d8386031e619b1534f` | 2026-12-16 08:58 | Latest version (v4, 08:58, 16 Dec); header 'FINALISED v4 … v3 verification corrections F1–F6 applied'; covered by W9_V4_VERIFICATION.md. |
| W10 | `w10-browser/draft/W10_FINALISED_v2.md` | 159,942 | `a454e428c71b33610c3563091ec89313477e59987937f99bfc4cfc27f3d3bdc6` | 2026-12-16 10:09 | Only FINALISED v2 on disk; header 'FINALISED v2 … C1–C17 applied'; hash matches W10_V2_VERIFICATION.md. |
| W11 | `w11-browser/draft/W11_FINALISED_v2.md` | 139,227 | `8577833e2d792a8819368c57333f09f36c12cea6d9303962b59c8c533485b2f8` | 2026-12-16 10:57 | Only FINALISED v2 on disk; hash matches W11_V2_VERIFICATION.md. **Caveat:** its internal header still reads 'Draft v1' — see Q3. |
| W12 | `w12-browser/draft/W12_FINALISED_v2.md` | 134,036 | `f08d72f158d9aff5edc5f3e1b7e5fd5dfbc60257e14bb970f87ffe0e9a360bb8` | 2026-12-16 11:38 | Only FINALISED v2 on disk; hash matches W12_V2_VERIFICATION.md. **Caveat:** internal header still reads 'Draft v1' — see Q3. |
| W13 | `w13-browser/draft/W13_FINALISED_v2.md` | 105,680 | `cc81f73cbc805aa7c6a8c55f5d517c6ff180ec05338ac68f69c57221765142f4` | 2026-12-16 12:22 | Only FINALISED v2 on disk; hash matches W13_V2_VERIFICATION.md. **Caveat:** internal header still reads 'Draft v1' — see Q3. |
| W14 | `w14-browser/draft/W14_FINALISED_v2.md` | 89,392 | `2bf0c1d3d29a399607837c87167b3c3891d9bcad70e88953c7cbf2146c2221d7` | 2026-12-16 14:32 | Only FINALISED v2 on disk; hash matches W14_V2_VERIFICATION.md. **Caveat:** internal header still reads 'Draft v1' — see Q3. |
| E1 | `e1-browser/draft/E1_FINALISED_v2.md` | 196,443 | `9d5dbcc20de5b7ffcd90e741d4f6fc64cf7161a54dd9cd7d438e0399f4528325` | 2026-12-16 15:40 | Only FINALISED v2 on disk; header 'FINAL v2'. **Caveat:** hash/size do NOT match E1_V2_VERIFICATION.md (file changed after verification) — see Q4. |
| E2 | `e2-browser/draft/E2_FINALISED_v2.md` | 170,053 | `7faab7c55afaac806d5b383f9727533bb0c1fe2b4d87e5b524498b564cccfb20` | 2026-12-16 16:16 | Only FINALISED v2 on disk; header 'FINAL v2'; hash matches E2_V2_VERIFICATION.md. |
| E3 | `e3-browser/draft/E3_FINALISED_v2.md` | 198,651 | `bb5c223c036ab16def5438b1f72687f65065cf0be4051396aff7efd8dfff6e6e` | 2026-12-16 18:39 | Only FINALISED v2 on disk; header 'FINAL v2'; hash matches E3_V2_VERIFICATION.md. |
| E4 | `e4-browser/draft/E4_FINALISED_v2.md` | 193,431 | `60dada57934da716968a47e9c9c99b796830ec027333d0dede015dc97cad4b22` | 2026-12-17 02:49 | Only FINALISED v2 on disk; header 'FINAL v2'; hash matches E4_V2_VERIFICATION.md (which lives at e4-browser/ level, not in draft/ — see §3). |

## 2. W1–W6 — compiled build

Canonical: `compiled/FlippedStat_v12x_review_2026-12-15_46topics.html` — **8,436,075 bytes**, SHA-256 `8447d223f83d4b173a1e7415742e74d63deef56203153853f09e4957968c711c`, mtime 2026-12-16 02:31 HKT. Build script `compiled/build_v12x_46topics.py` (18,869 bytes, 2026-12-15 18:37) exists as named in the task. COMPILE_NOTE.md describes the *earlier* 45-topic build (`FlippedStat_v12x_review_2026-12-15.html`, 3,202,332 bytes, 2026-12-15 09:55; 45 of 213 topics, HOLD topics 1.4/2.7 excluded, 6.1 awaiting verification); there is **no separate compile note for the 46-topic build** — see Q5. The 46-topic build's chart data file is `compiled/charts.json` (471,616 bytes) and 8 chart screenshots sit in `compiled/chartshots/`.

### 2.1 All files under `compiled/`

| File | Bytes | SHA-256 | mtime (HKT) |
|---|---|---|---|
| `compiled/COMPILE_NOTE.md` | 13,681 | `4fa563a45cc211ed45bb6063f0ab7a7d28545c3aa4cf481e8662f6821343f54d` | 2026-12-16 02:33 |
| `compiled/FlippedStat_v12x_review_2026-12-15.html` | 3,202,332 | `e709fa113a086b2e4c8105fef9a62b88d27c81083f23dcf9d3118202a8d5962d` | 2026-12-15 09:55 |
| `compiled/FlippedStat_v12x_review_2026-12-15_46topics.html` | 8,436,075 | `8447d223f83d4b173a1e7415742e74d63deef56203153853f09e4957968c711c` | 2026-12-16 02:31 |
| `compiled/TEST_v12x_charts.html` | 8,435,610 | `b3c4070b44b0bd353421f8991807849af454e9940be4b426d8de673f515384d1` | 2026-12-15 18:14 |
| `compiled/__pycache__/build_v12x.cpython-312.pyc` | 15,028 | `39c6f98c3b1a503f1ffc272e82ebe731b046346bc6076b39c07860d513b65daf` | 2026-12-15 09:57 |
| `compiled/__pycache__/build_v12x_46topics.cpython-312.pyc` | 24,044 | `54a34f15ffcd45453d0bca38a47e366ba595cd9676876d6c342a81455f599224` | 2026-12-15 18:37 |
| `compiled/build_charts.py` | 94,279 | `1f6f8ff5da8751c5c2fb91776536da9d4f6efcc3081975739da0de59c1c61b68` | 2026-12-15 18:12 |
| `compiled/build_v12x.py` | 11,917 | `5db14bde6ade551be2d263eced5bd3939e6fc75fd52dbefeaba40866cdf5ef6b` | 2026-12-15 09:55 |
| `compiled/build_v12x_46topics-pre-chartbuild.py` | 12,528 | `583c80635eaae2e22563b8aacdc4f25352eea2ee366a0ba61d3c295866d8654f` | 2026-12-15 17:24 |
| `compiled/build_v12x_46topics.py` | 18,869 | `d54ac25b989849b9b53fc8595e278a3cd39134b40278cad312c252e07c6bfacf` | 2026-12-15 18:37 |
| `compiled/charts.json` | 471,616 | `b0e58742a599b151335c2721ada1c0401f7013cf068e26727833ab7486b1e6c2` | 2026-12-16 02:31 |
| `compiled/chartshots/4-2-anscombe.png` | 26,923 | `60c43f48c2164bbafb8e3654ab5945a719a2720041ae35a047f459a7b1e993d6` | 2026-12-15 17:42 |
| `compiled/chartshots/4-4-encode-40-44.png` | 22,903 | `30d69256355a3801d42992040e10993e770c75bf2ca48b5e9868bfa07544c39b` | 2026-12-15 18:06 |
| `compiled/chartshots/5-5-venn-three-lang.png` | 48,861 | `f98f7c4ffaafdeeb083ef10bd5cfc3166bd525242d88a67348c2e7f7029ebc2f` | 2026-12-15 18:27 |
| `compiled/chartshots/5-8-tree-sunburst.png` | 26,496 | `89efdfb07c0fefa5089073046b3b53377514ff01f79335529a447b2a2561c802` | 2026-12-15 17:42 |
| `compiled/chartshots/5-9-confusion.png` | 12,090 | `5c925d09e0b3903528eb3f1abdf3f54ab08ba837031d6008c4a657dbe82fc11a` | 2026-12-15 17:42 |
| `compiled/chartshots/6-3-hourly-obs-exp.png` | 20,837 | `1c2b48a8d21dcb0db8f43bd7426ea8b18c1fc2b13617c56587a7cf69f7fd4315` | 2026-12-15 18:27 |
| `compiled/chartshots/6-3-three-pairs.png` | 16,804 | `f6cb68db6296481912423c355083635d98af3e9522a97d99020efdaa74a40523` | 2026-12-15 17:42 |
| `compiled/chartshots/6-4-unif-exp.png` | 24,531 | `19d55eff981fe7f9e337c1ee5a59b463bb07b18a86406f300cea3e6f0ace428b` | 2026-12-15 17:42 |
| `compiled/shot_charts.py` | 1,694 | `22c912133229f0d295eab8671317c81f576ed60b70536d663317b66d2ce9c9d6` | 2026-12-15 17:40 |
| `compiled/verify_charts.py` | 3,524 | `8107ebc5146ebb5a6c03541da07e16f67835cc659f4b0c11a2235b97fa386db5` | 2026-12-15 17:39 |

## 3. Per-unit file tables (audit, R-outputs, verification, data/CSV, scripts, plans, extracts, drafts)

Every file found under each unit directory is listed, relative to `rewrite/`. `__pycache__` `.pyc` files are included for completeness (bytecode, not content).

### W7 — `w7-browser/` (44 files)

| File | Bytes | SHA-256 | mtime (HKT) |
|---|---|---|---|
| `w7-browser/SEND_PLAN.md` | 14,201 | `7c423e4abb77c731798b8f70d843ba1292f1af1cf7a09954ff82fab0815e73d2` | 2026-12-15 18:41 |
| `w7-browser/W7_CHAPTER_PLAN.md` | 10,186 | `493cc81f36e62544a55a6e9e58b97c901302586f0861a699aec9daa3ade9311d` | 2026-12-15 18:39 |
| `w7-browser/W7_CHAPTER_PLAN.txt` | 10,186 | `493cc81f36e62544a55a6e9e58b97c901302586f0861a699aec9daa3ade9311d` | 2026-12-15 23:23 |
| `w7-browser/W7_DECISIONS.md` | 6,377 | `20bf12accab0d3719ee2c59d5e591aa932c20bc0d26499fe71ab58b8302d10b1` | 2026-12-16 01:00 |
| `w7-browser/W7_FIRST_MESSAGE.md` | 11,129 | `446763aec19ce01291a0b0ad175e04bb541d7db868531724e4d22668199eccc2` | 2026-12-15 18:40 |
| `w7-browser/W7_FROZEN_SOURCE_EXTRACT.txt` | 317,029 | `d1d31e7f14167b5e25c7b2a24eb080d885c6e68753e2ede3ce3b096c3c7bb852` | 2026-12-15 18:39 |
| `w7-browser/draft/W7_CORRECTED_v3.md` | 299,854 | `ff8fc17b36371bb6196b97077a8ba4cf215b4f4558f87f2acc0cb53350231b22` | 2026-12-16 07:58 |
| `w7-browser/draft/W7_DRAFT_7.1-7.10.md` | 240,152 | `8ef0f920591de26fc03c3b1ca13efb511971cfe2a85bf99eb4bc468d83f6350e` | 2026-12-16 00:47 |
| `w7-browser/draft/W7_FINALISED_AUDIT.md` | 8,714 | `90e86d6806cf0bce5ba281d8579010b00da6ccb13c452974060450e77cbde8f8` | 2026-12-16 07:40 |
| `w7-browser/draft/W7_FINALISED_R_OUTPUTS.txt` | 10,491 | `338135bb11df41c9ebfab5bd42ae8c8c51e078764fe12c4d2b9a82860dafa22e` | 2026-12-16 07:37 |
| `w7-browser/draft/W7_FINALISED_v2.md` | 294,897 | `fbcb0a295bbaf59c37703d94a9dc71ce4fa4c9331f6e6fddf99e5b805beffb07` | 2026-12-16 07:36 |
| `w7-browser/draft/W7_R_AUDIT.md` | 9,398 | `7ecbd9f8cb6d8d6f28374862f1fa3bbea702580ed2174d48580f8a5d4e435d13` | 2026-12-16 02:04 |
| `w7-browser/draft/W7_R_OUTPUTS_VERBATIM.txt` | 33,686 | `67ff7e4741f31aa987ce39dc0a4fa40ca6e80e3dbb0d21dfe933284e3e9c53a7` | 2026-12-16 02:02 |
| `w7-browser/draft/W7_R_SCRIPTS.R` | 21,325 | `4472211a2a41691f9fdfa9c7ab46276c2a30fb02f1ffd4562db1cf1fd5f3c991` | 2026-12-16 00:47 |
| `w7-browser/draft/clinic_waits.csv` | 1,767 | `7c0eefb6e072aeb7b50691f1945cffc0e010822a3a530052b4af5443f2b938c8` | 2026-12-16 00:47 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part01-of-23.txt` | 1,048,576 | `24c6c821da9a0405b94727418cdff5812b47ea470e778f2a344a0d5f711f3fd3` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part02-of-23.txt` | 1,048,576 | `aa71568f0521ee6ea5ad95f5b3dcad23ded19dd1155665dfa0db8363cc1825f1` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part03-of-23.txt` | 1,048,576 | `5fd84888a2d8706c8c73be826580da33de205b641472e23727321b6094f0a2cc` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part04-of-23.txt` | 1,048,576 | `4c295b9b1ea55785c4122b5c7f4c3b918cf2b553106bd7b85818841c968c4ebb` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part05-of-23.txt` | 1,048,576 | `449f2c7b3d60a1d33d726b54670dc2d50b4cea0acacd7f86d67644a66890bf31` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part06-of-23.txt` | 1,048,576 | `12da3a84ca8b262c0294e64b629c56e2459ac10f0c75e3ae7ee54240786bf130` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part07-of-23.txt` | 1,048,576 | `864e635d3bac4d55a7c023fa50ca9a88b26f3d0a622c952d8f9d39fc9261fa77` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part08-of-23.txt` | 1,048,576 | `f8696a1d56c2d4badda8282d9e7450e5b756021c5424e5c6abbf1ce4ed446c61` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part09-of-23.txt` | 1,048,576 | `1972d4daa5bf119f23bcd65318ca1b4bbb0a63ee572c3ed6d63a16f10cf4e116` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part1-of-2.txt` | 11,941,794 | `a904fc73a46a74a37e1a292e35708bdab98cb05cef9271bd3681dcc0264c0285` | 2026-12-15 23:45 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part10-of-23.txt` | 1,048,576 | `b1603762813e04151f3f2c6f2cbb9fa64132a4b15c25b94372e351234a358e6f` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part11-of-23.txt` | 1,048,576 | `d8d47fa6e4787e343b9789f334cdc3a2c17e39afaafac1e56010426e54526d4e` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part12-of-23.txt` | 1,048,576 | `2c40906614ff26182ea93666a5dcdfd70c9cdc2e1cda1e197d788371672818eb` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part13-of-23.txt` | 1,048,576 | `edde8dc395fd48cd498530ce0a3201f37a718325a1eabeb2755dd1c8cfaf761a` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part14-of-23.txt` | 1,048,576 | `03f3864521ca97e7084d89c5c20d21e3f133279a34520ec330c1f4230d93c2bb` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part15-of-23.txt` | 1,048,576 | `77c26019cd705aeda730110e18d7f91bae0f99c5d71bab00c541098b551dfc0a` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part16-of-23.txt` | 1,048,576 | `5ca43f55e116f2335a87a4c10b1da4fda50e6d8bcdee4f5de968d5e29ed92e0f` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part17-of-23.txt` | 1,048,576 | `2ad451f4da45483b8d772963c49d6d61d2c246b4de18cd51c0f0338d3bf1bc60` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part18-of-23.txt` | 1,048,576 | `e6d48198777aee9047040c66720231720795164bbd89332c5fa59d9bcfec9b8a` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part19-of-23.txt` | 1,048,576 | `29dfa1a36d2251c01a6a68ba37cf5ebc0a3019dde204e306c68ab15941ed286b` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part2-of-2.txt` | 11,941,794 | `dc506fffea6b9e43b267536f9e95e38413b9ae163a437348684887be60a3262e` | 2026-12-15 23:45 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part20-of-23.txt` | 1,048,576 | `f692861efeac685c90ca4a8c04fa87283acd6a7b2a3a2603db956982c35d23e7` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part21-of-23.txt` | 1,048,576 | `311db8f72a0ef6cc78008b28fbd0582c3d96552aa14e54e99491e85d581dbfc1` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part22-of-23.txt` | 1,048,576 | `fe740fbd957593b45889404132af59993291c2bb04dba0c2fc7b455ed5f9e862` | 2026-12-15 18:38 |
| `w7-browser/whole-build/FlippedStat_v11.33_standalone.part23-of-23.txt` | 814,916 | `78a41b21d9be37a1c265db8befd001f3b37a8e26656059b4e2419d2bbaa00558` | 2026-12-15 18:38 |
| `w7-browser/whole-build/MANIFEST-2CHUNK.txt` | 1,379 | `bf10ff8ccc29d43b4dc2a8cc228383e29da544061b12b50567fdf558c23b8c8a` | 2026-12-15 23:45 |
| `w7-browser/whole-build/MANIFEST.json` | 4,789 | `b9664acdf95cb2073878193fcd3cc318fa6a80df527cc76ef7a9d357bd5c000b` | 2026-12-15 18:38 |
| `w7-browser/whole-build/MANIFEST.md` | 4,444 | `af0977e2f3c3d616a2beec5a423aa01ba14561ee9e0a23350df6e2e421b12c4c` | 2026-12-15 18:38 |
| `w7-browser/whole-build/MANIFEST.txt` | 4,444 | `af0977e2f3c3d616a2beec5a423aa01ba14561ee9e0a23350df6e2e421b12c4c` | 2026-12-15 23:23 |

### W8 — `w8-browser/` (16 files)

| File | Bytes | SHA-256 | mtime (HKT) |
|---|---|---|---|
| `w8-browser/SEND_PLAN.md` | 14,306 | `6e019c78edd955577bb07c3be87fb57076cd1df7d1f0f2c22e0ec0941844f175` | 2026-12-16 01:07 |
| `w8-browser/W8_CHAPTER_PLAN.md` | 20,020 | `944116c470ecc0caba74ceb0f7e0d386d75e73a137340b5550a25a80d1d7a3d4` | 2026-12-16 01:05 |
| `w8-browser/W8_CHAPTER_PLAN.txt` | 20,020 | `944116c470ecc0caba74ceb0f7e0d386d75e73a137340b5550a25a80d1d7a3d4` | 2026-12-16 01:06 |
| `w8-browser/W8_DECISIONS.md` | 3,438 | `c8e04855f74541ca15775d4d46887c0be8f931941bab26a049baf8bd5ecf7c14` | 2026-12-16 01:30 |
| `w8-browser/W8_FIRST_MESSAGE.md` | 14,377 | `3dcec16761a70e43b3152acbaf36bb655653ea4c08f205dbb09b68c966595ff0` | 2026-12-16 01:06 |
| `w8-browser/W8_FROZEN_SOURCE_EXTRACT.txt` | 399,935 | `78cb59d0d76ffdaa7643755ea440da4668ca7027dcaf2da8e3a7108e554b5fb4` | 2026-12-16 01:06 |
| `w8-browser/draft/W8_CORRECTED_v2.md` | 240,495 | `5b5c3dd0d0bbf259d6407c2e720ef8a7641bb50fdaf7c4e0e6f2d24ca328c316` | 2026-12-16 07:58 |
| `w8-browser/draft/W8_DRAFT_8.1-8.9.md` | 195,797 | `a168b6d1e8ca40a6c41edf80eb387daea6124ec245ecb76b61b5ba2b9832cd2c` | 2026-12-16 01:56 |
| `w8-browser/draft/W8_FINALISED.md` | 235,692 | `321c7298a1c919a4d61aca731044e0e260838f08336143534328e8bd88c0e390` | 2026-12-16 07:36 |
| `w8-browser/draft/W8_FINALISED_AUDIT.md` | 11,354 | `04615305c1dc3a356c22c8e24c161e6cd9d3f2156edb0c6d5b0d287af13f0b5f` | 2026-12-16 07:41 |
| `w8-browser/draft/W8_FINALISED_R_OUTPUTS.txt` | 10,310 | `71b21dbcc01654bf47f6e2ca9538220eb68a593dfbb575caaee81a20f776c524` | 2026-12-16 07:37 |
| `w8-browser/draft/W8_PYTHON_ROUTE_PATCH.md` | 7,158 | `e6a4699aaaf0e889d376ae10ed194e831453a8fd15cc6ab6d2b270f1e360fcf0` | 2026-12-16 08:34 |
| `w8-browser/draft/W8_R_AUDIT.md` | 11,135 | `e6cb962b1c9351c250572ad15b050d920a5d47502e1874371be27927f0793ef5` | 2026-12-16 02:05 |
| `w8-browser/draft/W8_R_OUTPUTS_VERBATIM.txt` | 34,401 | `922ae772cabb4ba9df9860931bdd91b14b1153e7fb8dbbb73a7e8afb88c6ca7b` | 2026-12-16 02:02 |
| `w8-browser/draft/W8_R_SCRIPTS.R` | 19,564 | `a69c105ec2df3e7faaa5abfa2872ac7b72a91226ee3445e4f5054ab7dd1a554b` | 2026-12-16 01:56 |
| `w8-browser/draft/W8_v3.md` | 247,538 | `2d675c4a4acc68bc392ed77437f192c1e1cff63d93982560c3dfb20394f58e01` | 2026-12-16 08:54 |

### W9 — `w9-browser/` (74 files)

| File | Bytes | SHA-256 | mtime (HKT) |
|---|---|---|---|
| `w9-browser/QUIZ_BANK_CANDIDATE.md` | 32,179 | `d21765651c6c8da12f6b1e8e8e97e7230b5a41f0a2a50f9b64fd38a9d501ef67` | 2026-12-16 08:58 |
| `w9-browser/QUIZ_BANK_COVERAGE.md` | 56,632 | `10b02b0e301a87ab31fdaccad3c69cc81ff1c176ff419af0f28853c01c94c1eb` | 2026-12-16 08:34 |
| `w9-browser/SEND_PLAN.md` | 15,435 | `466a5067c2c61a4b4d0e29faf091f417be232c1de1b31004a865b70e8d42dd80` | 2026-12-16 05:23 |
| `w9-browser/THINK_STATS_PRACTICE.md` | 3,100 | `5d9a7ceaae2fdcaab5becb4ef863d9d02ae077a1a3872f6f80c8da8329408ae7` | 2026-12-16 08:25 |
| `w9-browser/W9_CHAPTER_PLAN.md` | 27,376 | `3c0a8b71ce656ecbba2608e4064ae75e5477e76d612cf96bde53ecd441a558cc` | 2026-12-16 05:23 |
| `w9-browser/W9_CHAPTER_PLAN.txt` | 27,376 | `3c0a8b71ce656ecbba2608e4064ae75e5477e76d612cf96bde53ecd441a558cc` | 2026-12-16 05:23 |
| `w9-browser/W9_CHAPTER_PLAN_COPILOT_DRAFT.txt` | 15,210 | `ab368c3101d2fdd98479a2bd18c308f2613c90a022ee89a011ad06b3936ccd78` | 2026-12-16 05:21 |
| `w9-browser/W9_FIRST_MESSAGE.md` | 9,506 | `1179363a05563b14cb2a3cdc1ec567e5cb497575e2a1e890db2180e6e2f3bfed` | 2026-12-16 05:23 |
| `w9-browser/W9_FROZEN_SOURCE_EXTRACT.txt` | 150,958 | `d407b13f5cd2e36e81593dc788fc0128915108416d27689c82a150e60618f367` | 2026-12-16 05:21 |
| `w9-browser/draft/W9_DRAFT_AUDIT.md` | 39,451 | `eaa9d49ba5bacb6b5ba2bfff38c195096606a851266084fda06c918b1f5faae8` | 2026-12-16 08:23 |
| `w9-browser/draft/W9_DRAFT_AUDIT_parallel-20261216.md` | 26,631 | `c1945b7cdbefe3bd5e9db3d9bacd4bea13a35e03c65713f7fb0136743443bc80` | 2026-12-16 08:22 |
| `w9-browser/draft/W9_DRAFT_R_OUTPUTS.txt` | 8,519 | `3265226d58af632ffc13ccbddb46d5059308bf9d629650d284f4bab5b502f07a` | 2026-12-16 08:19 |
| `w9-browser/draft/W9_FINALISED_AUDIT.md` | 27,332 | `b335cd346fb130c4a3c2eb7144c53642ca4dda30b38a2f5070c8d4270ccbc3c9` | 2026-12-16 08:42 |
| `w9-browser/draft/W9_FINALISED_R_OUTPUTS.txt` | 3,434 | `41f05240efc0ab0eef3e25f47c458a92787aa4495055365b9cc1d72e4dd07999` | 2026-12-16 08:41 |
| `w9-browser/draft/W9_FINALISED_v2.md` | 128,180 | `822d835d2d3dc3b7afe3989471c625139c46e16da0a1f83ee6d39c33526e8879` | 2026-12-16 08:34 |
| `w9-browser/draft/W9_FINALISED_v3.md` | 134,295 | `da65b0e0c346429403ca9d6217799b132167f8da61a4d3850964d3153f2e3382` | 2026-12-16 08:34 |
| `w9-browser/draft/W9_FINALISED_v4.md` | 138,405 | `f143e97741509f57fb6c4265f9d28338b6ab96096f1629d8386031e619b1534f` | 2026-12-16 08:58 |
| `w9-browser/draft/W9_R_AUDIT.md` | 7,090 | `ad932e657b4295ab76ea87fc2da1ec9198912f19a68303d6799c94639ef256bc` | 2026-12-16 08:15 |
| `w9-browser/draft/W9_R_OUTPUTS_VERBATIM.txt` | 12,480 | `0659942b137ceb6a0ad22b4044f4f8e22196047d1226a8a9cc02d8ea32dcef6a` | 2026-12-16 08:15 |
| `w9-browser/draft/W9_V4_VERIFICATION.md` | 14,973 | `f1776ee864c64f2b349722886b732fd10d3eb9a024b7eeea84e5d3e549eba65c` | 2026-12-16 08:57 |
| `w9-browser/draft/make_paired_95.R` | 1,124 | `d12a35c481e8dd54f9ea40e51d8898866074a2018819f34b36cf8a7ddf189eb3` | 2026-12-16 08:17 |
| `w9-browser/draft/make_paired_95b.R` | 764 | `3fb28aaa3c19f7b3b7501991e2ce27823ca75c5f2d2214b31fc31e8e8daaf7fb` | 2026-12-16 08:17 |
| `w9-browser/draft/paired_before_after_95.csv` | 246 | `b1e9fdf5faf8de46af26a3a110e2e6c50cd47c73605ad5d87c842a438a464339` | 2026-12-16 08:22 |
| `w9-browser/draft/run_w9_audit.py` | 6,477 | `f3e94816fa858faa3bbc5bdde22ca4b46fb435643352c24441ab7cb49e123445` | 2026-12-16 08:17 |
| `w9-browser/draft/run_w9_blocks.py` | 4,198 | `c34bce6a84fc10be9c2648fc7613157d232706a0327268eb555126bd32c8aef5` | 2026-12-16 08:12 |
| `w9-browser/draft/runs-audit/9.1-a.R` | 275 | `c64361d8015ea63d0b9a64ed9c26d3f8ed4e851cbd809be6a48abcffdb5f9980` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/9.1-b.R` | 591 | `4e152b72a9db642a4f8bdd0cd497ff803e550fc39f3ca55d678dcf9a4db0cd19` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/9.1-c.R` | 324 | `776b3b40650728112c1a420b33915a3e55cb6b71cee175ce6a481b59fd2c28fe` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/9.2-a.R` | 547 | `aa443af56e9b7d93480df4d8f2624e078c095b7230461917b7b408a67bbf63f4` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/9.2-b.R` | 267 | `d84d23e71abf27e67c6bc7d91e8977e64516342a6ecbac29eb562952d8e2ba45` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/9.2-ext.R` | 333 | `3c23d118e35b1bcf3a2bacfd8b50c9f60891fb850ae9235d7cf77a40a1a26758` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/9.5-a.R` | 231 | `d90c1c7e91e339e6cb0067cd9be91c83ea07ca52e74ad18ea888f8f8a985db43` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/9.5-b.R` | 125 | `280fd5cd937dd5ec0a708499acc2478ea70f0e5dedad21f9d8815f9864e795da` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/9.7-a.R` | 300 | `f2d9717d79b783bf792ead7bfc2cb6806b2b6e7a566318d06161f9d5ef2dd5a6` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/9.7-b.R` | 326 | `bca9d36ba88eb156a3c527e70dc130ffc359bc1c49642094909d15ecc64ca682` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/9.7-c.R` | 487 | `a99e2bd9f6ce3cb571764b1cc7c98130d63aa8a0fc18fc8054971ef3c97bc495` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/9.7-d.R` | 424 | `4da47cf803d7e3bc716a41950229ad61c3a669fe63e8d7554d3ddc9cf8d8d294` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/9.7-e.R` | 476 | `aa25a3a2f788f825bcd47a00ad33a12d0c7fabd2ef51ba427b4f4a3b3f7680cc` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/9.7-ext-a.R` | 339 | `c3a92225aba54104fe796da00afcd5d3d267c4fa6183f512cf6ae1b4d1d5544a` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/S1-9.1-bc-combined-SUPPLEMENTARY.R` | 985 | `45e9246ad80289169d36e7d4f4f6ecb2655fc991a24489453cb6f7176b6a1b4a` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/S2-9.7-d-seed9704-SUPPLEMENTARY.R` | 354 | `f58df8d6326ff5bcccc02c3af8517718bf46df40ce7bc18ff5541751b05d5817` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/S3-9.7-c-corrected-SUPPLEMENTARY.R` | 299 | `3bc49d227a16f8b145a3e5efc3e28aa58fc7e2e230197f2ac40cbda855847b49` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/S4-F-tail-2.60-SUPPLEMENTARY.R` | 72 | `94ca9af7af7de6d439f8557364a7402cbd769fa47d35947af000b2251acb6944` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/S5-Fisher-z-r-0.38-SUPPLEMENTARY.R` | 117 | `90c82c1e677b2ac6873180097eea6b65dd72b8a67cfbccbd1e49e7679bcddfe1` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/results.json` | 6,586 | `b32a5a2db88fc5f5e62ab50cbc9d54916b09d1a1d739f649bc070aeb222c2b34` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-audit/w8_revision_trial_reconstructed.csv` | 160 | `442c9bcabfec407be6d4fb8a6398be808d9b6f036b33822c48d41d1e4bb28804` | 2026-12-16 08:17 |
| `w9-browser/draft/runs-final/9.1-c.R` | 323 | `69149773dc0329b1d2a498625d4a006a7e549081d46df08567201b4fc554ea92` | 2026-12-16 08:36 |
| `w9-browser/draft/runs-final/9.1-c.err` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 2026-12-16 08:36 |
| `w9-browser/draft/runs-final/9.1-c.out` | 215 | `cafeb337486e6f5051017caeeca2b7196ab8d65bc0dec1c5149de1d56f10b183` | 2026-12-16 08:36 |
| `w9-browser/draft/runs-final/9.7-c.R` | 428 | `f5b831a1e7c11c251dc309c466fe2ce6007bba62f4624615809171cae0f54671` | 2026-12-16 08:36 |
| `w9-browser/draft/runs-final/9.7-c.err` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 2026-12-16 08:36 |
| `w9-browser/draft/runs-final/9.7-c.out` | 308 | `25ef86db5d45ae92a0b5c8dd426a4511ba900f86ffd6a202e62747050950c564` | 2026-12-16 08:36 |
| `w9-browser/draft/runs-final/hk_district_profile_2016_2025.csv` | 1,577 | `563243b9794485ac2eacbf6d3b5e001a3835ded1503f5e3e382735ca8881b501` | 2026-12-16 08:36 |
| `w9-browser/draft/runs-final/w8_revision_trial.csv` | 160 | `442c9bcabfec407be6d4fb8a6398be808d9b6f036b33822c48d41d1e4bb28804` | 2026-12-16 08:36 |
| `w9-browser/draft/runs/9.1-a.R` | 275 | `c64361d8015ea63d0b9a64ed9c26d3f8ed4e851cbd809be6a48abcffdb5f9980` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/9.1-b.R` | 651 | `05251ea0692b7c4da37c2bb58b86f2b75fa54c38c6287bccae6815031a3b77fa` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/9.1-bc-combined-SUPPLEMENTARY.R` | 965 | `fa5ffa71e1e13b4b8e402c11e5cc0fa5d8f1983aaabc3026ecc6b619667e75cc` | 2026-12-16 08:13 |
| `w9-browser/draft/runs/9.1-c.R` | 324 | `776b3b40650728112c1a420b33915a3e55cb6b71cee175ce6a481b59fd2c28fe` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/9.2-a.R` | 547 | `aa443af56e9b7d93480df4d8f2624e078c095b7230461917b7b408a67bbf63f4` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/9.2-b.R` | 267 | `d84d23e71abf27e67c6bc7d91e8977e64516342a6ecbac29eb562952d8e2ba45` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/9.2-ext.R` | 333 | `3c23d118e35b1bcf3a2bacfd8b50c9f60891fb850ae9235d7cf77a40a1a26758` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/9.5-a.R` | 231 | `d90c1c7e91e339e6cb0067cd9be91c83ea07ca52e74ad18ea888f8f8a985db43` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/9.5-b.R` | 125 | `280fd5cd937dd5ec0a708499acc2478ea70f0e5dedad21f9d8815f9864e795da` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/9.7-a.R` | 300 | `f2d9717d79b783bf792ead7bfc2cb6806b2b6e7a566318d06161f9d5ef2dd5a6` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/9.7-b.R` | 326 | `bca9d36ba88eb156a3c527e70dc130ffc359bc1c49642094909d15ecc64ca682` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/9.7-c-corrected-SUPPLEMENTARY.R` | 206 | `5d5055c393cf6bc46c428782fd9be29dc4287a34ef51014df0e5523b1611127c` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/9.7-c.R` | 487 | `a99e2bd9f6ce3cb571764b1cc7c98130d63aa8a0fc18fc8054971ef3c97bc495` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/9.7-d.R` | 354 | `f58df8d6326ff5bcccc02c3af8517718bf46df40ce7bc18ff5541751b05d5817` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/9.7-e.R` | 476 | `aa25a3a2f788f825bcd47a00ad33a12d0c7fabd2ef51ba427b4f4a3b3f7680cc` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/9.7-ext-a.R` | 339 | `c3a92225aba54104fe796da00afcd5d3d267c4fa6183f512cf6ae1b4d1d5544a` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/results.json` | 4,615 | `b669f7dd18f4826124277da968cb938a63f2071e2e43ddaeae7fe17407ad9158` | 2026-12-16 08:12 |
| `w9-browser/draft/runs/w8_revision_trial.csv` | 160 | `442c9bcabfec407be6d4fb8a6398be808d9b6f036b33822c48d41d1e4bb28804` | 2026-12-16 08:12 |
| `w9-browser/draft/w8_revision_trial.csv` | 160 | `442c9bcabfec407be6d4fb8a6398be808d9b6f036b33822c48d41d1e4bb28804` | 2026-12-16 08:17 |
| `w9-browser/draft_W9_v1.md` | 122,563 | `8d1e23cf139e65496b91ce4ea856a8e8a3dd810051dae11285e1a64808321667` | 2026-12-16 08:11 |

### W10 — `w10-browser/` (23 files)

| File | Bytes | SHA-256 | mtime (HKT) |
|---|---|---|---|
| `w10-browser/SEND_PLAN.md` | 7,352 | `46a81069a3abaa9acf0b993b06562ef3be1437b0f6d0f30742312105aada7790` | 2026-12-16 09:00 |
| `w10-browser/W10_CHAPTER_PLAN.md` | 22,226 | `79f17971ab7dd6d8ff758494e3c360f46359493762997a3f0fdd592e0a8a03de` | 2026-12-16 09:00 |
| `w10-browser/W10_CHAPTER_PLAN.txt` | 22,226 | `79f17971ab7dd6d8ff758494e3c360f46359493762997a3f0fdd592e0a8a03de` | 2026-12-16 09:00 |
| `w10-browser/W10_DRAFT_AUDIT.md` | 49,640 | `f4351e1ac4683603cccf4a714fdb9a42a48e1ceeb2af3d0aa8b976527138db79` | 2026-12-16 10:03 |
| `w10-browser/W10_FINALISED_R_OUTPUTS.txt` | 2,242 | `ad6eac308c33e626b1f0950450eddd8f8c93d81d253359d64148574eecf7222f` | 2026-12-16 10:07 |
| `w10-browser/W10_FIRST_MESSAGE.md` | 7,153 | `a7853504f61ef956bc458bdbaa3da175157bb85a54c06290bd92950c7a665b72` | 2026-12-16 09:00 |
| `w10-browser/W10_FROZEN_SOURCE_EXTRACT.txt` | 252,473 | `6d555da9460ffdebd38e824035a8194eb4db2e85e88c340ce4bf8c5502b7d8d3` | 2026-12-16 08:58 |
| `w10-browser/W10_R_OUTPUTS.txt` | 30,734 | `695c6334ba3b6f37f4334886ddd09924dd20cc20cf7df6b88c49445497f8cf84` | 2026-12-16 10:01 |
| `w10-browser/apply_v2_edits.py` | 25,116 | `a144775df5f21a098e260b03f97402afd2e9aa08dbdb4627b17fc530c1079e6f` | 2026-12-16 10:08 |
| `w10-browser/draft/W10_FINALISED_v2.md` | 159,942 | `a454e428c71b33610c3563091ec89313477e59987937f99bfc4cfc27f3d3bdc6` | 2026-12-16 10:09 |
| `w10-browser/draft/W10_V2_VERIFICATION.md` | 6,919 | `1ef092143316d41386b6c5460b758065b100373b5d7b6a7fefdd08b720089347` | 2026-12-16 10:09 |
| `w10-browser/draft_W10_v1.md` | 155,465 | `6e6941069a2856b24011ade892214f1a9ac22f5e14795c9f70606a33fa61cad8` | 2026-12-16 09:22 |
| `w10-browser/lab_rows_from_build.csv` | 1,246 | `28f7f5d7b0a9ec9c96b8580dea68e990ca064e16a10f16c917080830ab4d28d6` | 2026-12-16 09:22 |
| `w10-browser/runs/bursary50.csv` | 492 | `71d505978c4257b831074d1c9ae3973653fc17df8e61d7e4e477d7c19c50204f` | 2026-12-16 09:59 |
| `w10-browser/runs/diag_10.5a.png` | 101,535 | `5de73cae6ea18196aa8de147d76a18e01f5f506ee73c0438ae5b7dcfd99b4e18` | 2026-12-16 10:02 |
| `w10-browser/runs/diag_household.png` | 78,978 | `8a1666f5831ae19a2f648b013390303bf78d11eaa48def5ff8a466e970fdadfb` | 2026-12-16 10:02 |
| `w10-browser/runs/diag_power.png` | 31,683 | `a16d77dfc1a2c8e3f7a2b25ef8e7a4392cc26699ab755b54b65710e36635599c` | 2026-12-16 10:02 |
| `w10-browser/runs/hall_heights.csv` | 1,183 | `7599a8efab58122348babc70b651f872e1a1b23ef797847b37a670728052d572` | 2026-12-16 09:59 |
| `w10-browser/runs/hk_district_profile_2016_2025.csv` | 1,577 | `563243b9794485ac2eacbf6d3b5e001a3835ded1503f5e3e382735ca8881b501` | 2026-12-16 09:29 |
| `w10-browser/runs/household_rent.csv` | 2,557 | `7ce239489041f18132d8431828b0c747f9400dd49cecfadd44b502d8710d854d` | 2026-12-16 10:01 |
| `w10-browser/runs/power_weekly.csv` | 684 | `474b5776763f023efcda0b52cdfc4aab4c83c2887b4de68ef1e617b97de75672` | 2026-12-16 10:00 |
| `w10-browser/runs/revision_quiz.csv` | 1,246 | `28f7f5d7b0a9ec9c96b8580dea68e990ca064e16a10f16c917080830ab4d28d6` | 2026-12-16 09:29 |
| `w10-browser/runs/sleep_diary.csv` | 996 | `bb04ff1362c968e56a7805a77e86d575c5aac93610658080bde810086e8b5773` | 2026-12-16 10:00 |

### W11 — `w11-browser/` (34 files)

| File | Bytes | SHA-256 | mtime (HKT) |
|---|---|---|---|
| `w11-browser/SEND_PLAN.md` | 7,763 | `133900076dcc41cc7ae3f1df22922d8a6a67275ef4c2627cb391aa7333636ca2` | 2026-12-16 09:24 |
| `w11-browser/W11_CHAPTER_PLAN.md` | 29,936 | `ae78e4314ef0c48e030ed064b37367e850c197de716f90ed04dfb6d5e5bd1011` | 2026-12-16 09:58 |
| `w11-browser/W11_CHAPTER_PLAN.txt` | 29,826 | `26d44fdb36b76bcc4d86f2e21e92d9542f626a1c6ca13622b4b17f91443a02b1` | 2026-12-16 09:24 |
| `w11-browser/W11_DRAFT_AUDIT.md` | 28,607 | `bb6f98cf0f30ebc69aac62005ebd97fa1d7f81606fbb63fd3de366e178ac80e6` | 2026-12-16 10:46 |
| `w11-browser/W11_FIRST_MESSAGE.md` | 9,029 | `1f6c6a1577bf5e303f656997492c7cb9d05b08e48a6deae8fcd6ea6242e469f5` | 2026-12-16 10:10 |
| `w11-browser/W11_FROZEN_SOURCE_EXTRACT.txt` | 191,620 | `523ab19a2d4a0f3ed4cac680e2190fe59f64ecb03c08baef814db1c64b8ec3f4` | 2026-12-16 09:22 |
| `w11-browser/W11_R_OUTPUTS.txt` | 34,235 | `e021f1a1e20b27c1215f1b556f5674acc52a03265c66aee24d88cd77456980d1` | 2026-12-16 10:44 |
| `w11-browser/append_corrected.py` | 3,761 | `c63ddc022ac660a068134c624627b0be90ea5828c7420a7e625af30801b2b58e` | 2026-12-16 10:44 |
| `w11-browser/draft/W11_FINALISED_R_OUTPUTS.txt` | 36,467 | `664ded0ffc9751a6e492e2d1408200532842490afaf3fede80c172b60a2669ca` | 2026-12-16 10:57 |
| `w11-browser/draft/W11_FINALISED_v2.md` | 139,227 | `8577833e2d792a8819368c57333f09f36c12cea6d9303962b59c8c533485b2f8` | 2026-12-16 10:57 |
| `w11-browser/draft/W11_V2_VERIFICATION.md` | 7,999 | `446fa68f04be2eb1f1267c26c6c326c2b0b85227bdaeb10e677e0bf3101a91fe` | 2026-12-16 10:58 |
| `w11-browser/draft_W11_v1.md` | 136,121 | `af5fb948a59a5912e846547ad08c0aef366c0f3a71445de2ba19d709a1c6e753` | 2026-12-16 10:32 |
| `w11-browser/fix_w11_v2.py` | 21,326 | `b72c4c6d17cb4ca6cc3fa0a4c41243823d5a195176b2ba433b654aa4643ce06d` | 2026-12-16 10:53 |
| `w11-browser/lab_rows_from_build.csv` | 2,179 | `a92bda09cb9d05c28c72219a32d2585b1190d5412c3dac9dde70425a5b3e729f` | 2026-12-16 10:32 |
| `w11-browser/recount_w11.py` | 3,309 | `d637a7b0ead4244c34cbe4101cdfc3c7d8b83cb412af981e47ef11571e177edc` | 2026-12-16 10:55 |
| `w11-browser/run_w11_blocks.py` | 3,751 | `54d65de3c1fcbc46aa4a7850ceab98e3f117e44b27c613852e716dd8701b59f6` | 2026-12-16 10:33 |
| `w11-browser/runs-v2/11.2-ext.R` | 460 | `034f7962905587c7fb1d9051e2ca2351be14d8d5fb89a083a46eb899e29e8074` | 2026-12-16 10:57 |
| `w11-browser/runs-v2/11.2-ext.out.txt` | 543 | `fe3986407544bee9f3c41794a640e9ac7213b57e74eb29e100f26cc65f0260d6` | 2026-12-16 10:57 |
| `w11-browser/runs-v2/11.4-d.R` | 390 | `580986dd06820d455ce0ef2c8e51a594af4d4e76aef953c8b33f14417703adbd` | 2026-12-16 10:56 |
| `w11-browser/runs-v2/11.4-d.out.txt` | 497 | `debc987fde900f861681498d3f301734ad4784e622b83dd775ca16b288ff0a63` | 2026-12-16 10:56 |
| `w11-browser/runs-v2/11.5-a.R` | 551 | `f5372bc862d84506ff65f83add39bbd28fc305652b9646453ddb8bfe203c75c8` | 2026-12-16 10:56 |
| `w11-browser/runs-v2/11.5-a.out.txt` | 515 | `e580186ef660a84bdd9acf4e519023931b2171f4ef761139464f552045840931` | 2026-12-16 10:56 |
| `w11-browser/runs-v2/11.5-ext.R` | 1,047 | `2f9e7f8d99434f8a8fbf2322b617921ca0712fa9a15fd2ab0c092d583b8ddd8c` | 2026-12-16 10:56 |
| `w11-browser/runs-v2/11.5-ext.out.txt` | 573 | `240a7d9d7ac03fe63795d58c9a6ec89e86d7796fbd6ce1f67ccb9bb4ffff21fa` | 2026-12-16 10:57 |
| `w11-browser/runs-v2/hk_district_profile_2016_2025.csv` | 1,577 | `563243b9794485ac2eacbf6d3b5e001a3835ded1503f5e3e382735ca8881b501` | 2026-12-16 10:56 |
| `w11-browser/runs/check_loans2.R` | 1,443 | `c8bf9bbf1655380a284e2d26dad73c51a09da4beadabd976320bff1cbbb1eca5` | 2026-12-16 10:40 |
| `w11-browser/runs/check_loans3.R` | 888 | `118b7246c741fb542072bfc799fc481ca2c9d3da7b83daf524baf92186a62f7c` | 2026-12-16 10:42 |
| `w11-browser/runs/fix_11.4d.R` | 393 | `f14d5925abf964d967ce4a413e1d3698703b3065fcf1f2f943e7100bdcb67d76` | 2026-12-16 10:35 |
| `w11-browser/runs/fix_11.5a.R` | 441 | `c1919c37bdbb7e624c824657e988f6f55b8d3d3939af3e156c2af166b5c4262c` | 2026-12-16 10:35 |
| `w11-browser/runs/hk_district_profile_2016_2025.csv` | 1,577 | `563243b9794485ac2eacbf6d3b5e001a3835ded1503f5e3e382735ca8881b501` | 2026-12-16 10:33 |
| `w11-browser/runs/run_11.5ext.R` | 838 | `71e9d45293b280d8787dedb60dcd8625fadf04ac477beccc4550ecbd04f1699a` | 2026-12-16 10:40 |
| `w11-browser/runs/sleep_diary.csv` | 996 | `bb04ff1362c968e56a7805a77e86d575c5aac93610658080bde810086e8b5773` | 2026-12-16 10:33 |
| `w11-browser/runs/sleep_diary_plus.csv` | 1,653 | `316bbbbfee9b25e0b7af71e71fbe3a6d788f9f741231dd1cdc56c292d081c6a9` | 2026-12-16 10:33 |
| `w11-browser/runs/video_minutes.csv` | 2,179 | `a92bda09cb9d05c28c72219a32d2585b1190d5412c3dac9dde70425a5b3e729f` | 2026-12-16 10:33 |

### W12 — `w12-browser/` (20 files)

| File | Bytes | SHA-256 | mtime (HKT) |
|---|---|---|---|
| `w12-browser/SEND_PLAN.md` | 7,418 | `a0bf086d3d2c2d6d032b3c1c9a2176034528b6685e212734452b916ec62c9f2e` | 2026-12-16 10:33 |
| `w12-browser/W12_CHAPTER_PLAN.md` | 33,430 | `967ed86744ee45ed03db18465220c24e157263272e0e82873008ca2f9039f97b` | 2026-12-16 10:33 |
| `w12-browser/W12_CHAPTER_PLAN.txt` | 33,430 | `967ed86744ee45ed03db18465220c24e157263272e0e82873008ca2f9039f97b` | 2026-12-16 10:33 |
| `w12-browser/W12_DRAFT_AUDIT.md` | 30,957 | `39a471864d9d3854ce420f59130dc920dd61fdbd9495e2dec43a5f38abd81c62` | 2026-12-16 11:32 |
| `w12-browser/W12_FIRST_MESSAGE.md` | 10,542 | `87e8a1ea74d3760a7c8ae29745fc876198b0fd450b0809042c20b8988dea483c` | 2026-12-16 10:58 |
| `w12-browser/W12_FROZEN_SOURCE_EXTRACT.txt` | 176,406 | `b154e33e4ba745d6f79ad260562de36277cf594e19d4d5f9814bd73a460a2de4` | 2026-12-16 10:31 |
| `w12-browser/W12_R_OUTPUTS.txt` | 19,281 | `adee09dc3e5dba6c74e3bacdb870c091c96a88286c7cbe5def722756654a3ab7` | 2026-12-16 11:30 |
| `w12-browser/draft/W12_126C_FRESH_RERUN.txt` | 1,132 | `8e108fa81ae436b2e0457f011c7edd8846c15d3065f350eda8c7f60a4afc1458` | 2026-12-16 12:23 |
| `w12-browser/draft/W12_FINALISED_v2.md` | 134,036 | `f08d72f158d9aff5edc5f3e1b7e5fd5dfbc60257e14bb970f87ffe0e9a360bb8` | 2026-12-16 11:38 |
| `w12-browser/draft/W12_V2_VERIFICATION.md` | 7,348 | `46528e31cfdc3035839bf588901c4a81575839eaaaded3d0b4514231391053c6` | 2026-12-16 11:42 |
| `w12-browser/draft_W12_v1.md` | 130,608 | `240525cc6499f0ccbbea448aec419ade6c9581fac5389512f5f3c9d368605e55` | 2026-12-16 11:17 |
| `w12-browser/fixpass_w12_v2.py` | 23,625 | `8aa0950fce5480ebb27d451299b41df030ce826948b37f3c9c9fcf35bf556f82` | 2026-12-16 11:38 |
| `w12-browser/recount_w12.py` | 3,423 | `2ae6452bfad8fe65c2abf63afe814e615cd685feb25d0fad51e27dc7413761bf` | 2026-12-16 11:24 |
| `w12-browser/run_w12_blocks.py` | 2,516 | `c6398d875a62c3c988ce041a5dc3979087a22db9616481d7f2de3c885939845d` | 2026-12-16 11:17 |
| `w12-browser/runs/fairness_screen.csv` | 16,028 | `3664321c226dcd586d222867a08145213a1195ca2de7815972aa639a3cc3d3a1` | 2026-12-16 11:18 |
| `w12-browser/runs/hk_district_profile_2016_2025.csv` | 1,577 | `563243b9794485ac2eacbf6d3b5e001a3835ded1503f5e3e382735ca8881b501` | 2026-12-16 11:17 |
| `w12-browser/runs/revision_quiz.csv` | 1,246 | `28f7f5d7b0a9ec9c96b8580dea68e990ca064e16a10f16c917080830ab4d28d6` | 2026-12-16 11:17 |
| `w12-browser/runs/sleep_diary.csv` | 996 | `bb04ff1362c968e56a7805a77e86d575c5aac93610658080bde810086e8b5773` | 2026-12-16 11:17 |
| `w12-browser/runs/w12_126c_FIXED.R` | 785 | `bdb0ca3aea94d2e32cb616fa90dc29662d2b346d3202f9459d24942aeed40b89` | 2026-12-16 11:29 |
| `w12-browser/wait_for_r_126c.sh` | 1,350 | `4bf725e12c0d59c8653e3bf52df57366672c2b9ad999bb3d7c9cf1d938b2441e` | 2026-12-16 11:56 |

### W13 — `w13-browser/` (18 files)

| File | Bytes | SHA-256 | mtime (HKT) |
|---|---|---|---|
| `w13-browser/SEND_PLAN.md` | 7,629 | `1ef6d64db2813ae699a16dc813fc2cac638ceeffffc5cdac23697846afa32f92` | 2026-12-16 11:19 |
| `w13-browser/W13_CHAPTER_PLAN.md` | 33,445 | `ab92da1d200c5c33a32b33d8cfa345c6f7b250b1b5380c6e7f8fdbdc53b4a442` | 2026-12-16 11:18 |
| `w13-browser/W13_CHAPTER_PLAN.txt` | 33,445 | `ab92da1d200c5c33a32b33d8cfa345c6f7b250b1b5380c6e7f8fdbdc53b4a442` | 2026-12-16 11:18 |
| `w13-browser/W13_DRAFT_AUDIT.md` | 20,109 | `89955ed68a953357454305c7f5103886535073c64b39533430a0a0cf1517b711` | 2026-12-16 12:07 |
| `w13-browser/W13_FIRST_MESSAGE.md` | 10,746 | `b57acb920bbe1eb45394a9bb7339276cb4fd4d3b13a815f4540b61c253e46952` | 2026-12-16 11:42 |
| `w13-browser/W13_FROZEN_SOURCE_EXTRACT.txt` | 115,699 | `0bfc1a38024acc696b21e8054769125d45cc8beaa99ce55f809cd2cbc12b2187` | 2026-12-16 11:17 |
| `w13-browser/W13_R_OUTPUTS.txt` | 11,973 | `a180e95c40a0fcef9bdf9d2b8727f24175feb28c7b7d801e386c9ae0152f6c5e` | 2026-12-16 12:22 |
| `w13-browser/__pycache__/fixpass_w13_v2.cpython-312.pyc` | 22,028 | `8a1fae9dc8bdbfb5a6c1a4c68b310f45d7a8ba799c4f00a255396b121db87597` | 2026-12-16 12:11 |
| `w13-browser/check_w13_draft.py` | 2,439 | `2069765f31eb13e62a9dc93f3a7c94b239fdf3ba0185b1c507a81a95bd536bc4` | 2026-12-16 11:59 |
| `w13-browser/draft/W13_FINALISED_v2.md` | 105,680 | `cc81f73cbc805aa7c6a8c55f5d517c6ff180ec05338ac68f69c57221765142f4` | 2026-12-16 12:22 |
| `w13-browser/draft/W13_V2_VERIFICATION.md` | 7,279 | `7ecce76b2a53978504ca478cb398135f43e9e993770b9aaa9484d9543326df8f` | 2026-12-16 12:23 |
| `w13-browser/draft_W13_v1.md` | 103,210 | `02ea6263ff0d1ac5ac0504413308168d3eb79069a5af8aefd3e4ed450d7d1e32` | 2026-12-16 12:01 |
| `w13-browser/fixpass_w13_v2.py` | 23,440 | `5b21614118a0fa0902bc6c2e45085ec0109e9bc299e803a31b7f8615e7825b69` | 2026-12-16 12:22 |
| `w13-browser/py_crosscheck.py` | 7,582 | `82456cfc54fa24d85d9a51db2e4290ad5e61696d692f2e193830de750139460a` | 2026-12-16 12:03 |
| `w13-browser/run_w13_blocks.py` | 2,734 | `763ae2793df21aba08545722c196c2645a55a59385c4935d7bfc44b5ab4502b6` | 2026-12-16 11:59 |
| `w13-browser/runs/satisfaction300.csv` | 7,028 | `4758606afa9dfc9966cb3dd92423da876b49c5981d7056eee845e80ffe504aa1` | 2026-12-16 12:01 |
| `w13-browser/runs/video_minutes.csv` | 2,179 | `a92bda09cb9d05c28c72219a32d2585b1190d5412c3dac9dde70425a5b3e729f` | 2026-12-16 12:02 |
| `w13-browser/runs/wellbeing300.csv` | 8,003 | `0d6ec4d5d55febbbb7cf763186bea1d4117a0ac54abfbd7d3f5cc6d73d4a6601` | 2026-12-16 12:01 |

### W14 — `w14-browser/` (14 files)

| File | Bytes | SHA-256 | mtime (HKT) |
|---|---|---|---|
| `w14-browser/SEND_PLAN.md` | 8,202 | `8210a36c13cbeecc8674b9814071096a9728df100a86c56f5ed28702f035b0a1` | 2026-12-16 12:01 |
| `w14-browser/W14_CHAPTER_PLAN.md` | 36,440 | `b1d5abf46ef8c0a6c976a781b924482c8d104d4193d6325e20aa462b24761d55` | 2026-12-16 12:00 |
| `w14-browser/W14_CHAPTER_PLAN.txt` | 36,440 | `b1d5abf46ef8c0a6c976a781b924482c8d104d4193d6325e20aa462b24761d55` | 2026-12-16 12:01 |
| `w14-browser/W14_DRAFT_AUDIT.md` | 25,953 | `b5cdb646bbc6fd5b7d2f7fcff0c9fc147937fc6902c009837e79a741eb26c539` | 2026-12-16 14:27 |
| `w14-browser/W14_FIRST_MESSAGE.md` | 13,723 | `6c77a31b3e8ff1992a78f5382e1907ff4b092f8d1436dcdc500b0ea9f8353274` | 2026-12-16 12:00 |
| `w14-browser/W14_FROZEN_SOURCE_EXTRACT.txt` | 79,052 | `1feb910feddc35d92f42bddbd6d75483d4367c75ea7c989d0574fd2b0cbf607e` | 2026-12-16 11:59 |
| `w14-browser/W14_R_OUTPUTS.txt` | 10,299 | `e8f8b91c7d4729c7aaaa3e2fdf03e2e0b4ece12d9cc2eabd42d16f3e621ee01a` | 2026-12-16 14:32 |
| `w14-browser/check_w14_draft.py` | 3,628 | `2287221721446871e76d7b2fd8f704ab8df73117f82dffd69a619916c8d8a6ee` | 2026-12-16 14:22 |
| `w14-browser/draft/W14_FINALISED_v2.md` | 89,392 | `2bf0c1d3d29a399607837c87167b3c3891d9bcad70e88953c7cbf2146c2221d7` | 2026-12-16 14:32 |
| `w14-browser/draft/W14_V2_VERIFICATION.md` | 6,392 | `137b7b511147b4cb3d02e6f0ca0bda0165799a4c56b6f68c31e0632cc02c7f4e` | 2026-12-16 14:33 |
| `w14-browser/draft_W14_v1.md` | 85,750 | `ae4b0247099de4b268b7247706a29c348c72ef3f0dd11114b3fb19bc6e995911` | 2026-12-16 14:20 |
| `w14-browser/fixpass_w14_v2.py` | 22,423 | `40d8cbe1ac74b60e2c04ec9498f81bcb0507c040d9c3d40bfea98c4748813527` | 2026-12-16 14:32 |
| `w14-browser/run_w14_blocks.py` | 3,019 | `a84955386b58ff5b9a87b3a6a3f8257547fea48f1f2a59ef93d2def5c49111b3` | 2026-12-16 14:23 |
| `w14-browser/runs/wellbeing300.csv` | 8,003 | `0d6ec4d5d55febbbb7cf763186bea1d4117a0ac54abfbd7d3f5cc6d73d4a6601` | 2026-12-16 14:20 |

### E1 — `e1-browser/` (20 files)

| File | Bytes | SHA-256 | mtime (HKT) |
|---|---|---|---|
| `e1-browser/E1_CHAPTER_PLAN.md` | 43,305 | `fadd283df2c5e7f9ba552f2c1fca012ef6cf4a2b504682615d32a45b588552a6` | 2026-12-16 14:25 |
| `e1-browser/E1_CHAPTER_PLAN.txt` | 43,305 | `fadd283df2c5e7f9ba552f2c1fca012ef6cf4a2b504682615d32a45b588552a6` | 2026-12-16 14:25 |
| `e1-browser/E1_DRAFT_AUDIT.md` | 25,710 | `55c9b3ae3542288188de6437c1a48c4fbfb73c2e19412d188c626187eca91c0f` | 2026-12-16 15:06 |
| `e1-browser/E1_FIRST_MESSAGE.md` | 17,705 | `103c9d9b11fc6a499614faaf224319861a810569f316d8905fc068c8f021d144` | 2026-12-16 14:26 |
| `e1-browser/E1_FROZEN_SOURCE_EXTRACT.txt` | 376,748 | `aa4bdde28af4bc7a1831cb53ad6a1dabfce0d51eb8387bbdfee307eb5a299006` | 2026-12-16 14:23 |
| `e1-browser/E1_R_OUTPUTS.txt` | 27,533 | `696ef6848fff452bb873f499c0f9d4379c8db7c1294aecc9ec14d47faad4092e` | 2026-12-16 14:58 |
| `e1-browser/SEND_PLAN.md` | 8,943 | `7aa0a189f7c8e6e1e914165de11d8b7f50fb8d7f78b2c871dafe41ec94305a7f` | 2026-12-16 14:26 |
| `e1-browser/check_e1_draft.py` | 3,748 | `eb5777a281f9baae6526ccc907ec2b26c5c338717c91914f526abc52e037966f` | 2026-12-16 14:57 |
| `e1-browser/draft/E1_FINALISED_v2.md` | 196,443 | `9d5dbcc20de5b7ffcd90e741d4f6fc64cf7161a54dd9cd7d438e0399f4528325` | 2026-12-16 15:40 |
| `e1-browser/draft/E1_V2_VERIFICATION.md` | 6,349 | `b3b150f67ccffd0a17ea29cd91d1da83abb8d1311f28bcca9a6a4165be214ca8` | 2026-12-16 15:11 |
| `e1-browser/draft_E1_v1.md` | 191,888 | `debc3b7760c7779e2a3eea0dd1ae541bbaba5b6f250788de2b9eaf7eb7c147cd` | 2026-12-16 14:56 |
| `e1-browser/fixpass_e1_v2.py` | 21,061 | `147e0e3bc93b9c6f901013c90420397834b57ac29f717f77e2c26bbb97b41c41` | 2026-12-16 15:10 |
| `e1-browser/run_e1_blocks.py` | 3,008 | `d34c924d8c941f742d2759d5671597fca9a504fcd2d2b0d7f8185e5cc5599b5e` | 2026-12-16 14:57 |
| `e1-browser/runs/allocation_seed1401.csv` | 281 | `deca4079fb6c9842ec7b0eb6b23b98510311d12e770d044d98f2b1e1f77d0a2a` | 2026-12-16 15:09 |
| `e1-browser/runs/four_classrooms.csv` | 749 | `a8fd992d7124fce2f84c6368e8eb12f3d02184b56827b2b67b5265ad6b5df8fd` | 2026-12-16 15:09 |
| `e1-browser/runs/revision_factorial.csv` | 730 | `31bd18d3031e6e2173377c227fc57bc2730368dc4ae58ec4ddec7722d0f0efd0` | 2026-12-16 15:09 |
| `e1-browser/runs/stress_before_after.csv` | 107 | `ad1b8772613c064e10f3349c4421ac3ca7692d897975cb2041145a12d50dabb6` | 2026-12-16 15:09 |
| `e1-browser/runs/three_tasks.csv` | 141 | `3a8c44d6db47b6a0062c3be2ea5d0b2a284852f98bb2c0d58e196ff3528307c6` | 2026-12-16 15:09 |
| `e1-browser/runs/tutorial_ratings.csv` | 486 | `cc9221fa3da813743f1e7c57203f46ce95f4e1fb5535d7bbee0e33fa16f4011c` | 2026-12-16 15:09 |
| `e1-browser/runs/two_quizzes.csv` | 269 | `7e793afd8f5b3812efd1fc44d7170ad5cd23d32e21e8cebf6e28dc40c16f511f` | 2026-12-16 15:09 |

### E2 — `e2-browser/` (29 files)

| File | Bytes | SHA-256 | mtime (HKT) |
|---|---|---|---|
| `e2-browser/E2_CHAPTER_PLAN.md` | 45,259 | `50e21ee5d5ba590718395dd536dad23046cdafa45e284066a51ba05a8398d884` | 2026-12-16 15:04 |
| `e2-browser/E2_CHAPTER_PLAN.txt` | 45,259 | `50e21ee5d5ba590718395dd536dad23046cdafa45e284066a51ba05a8398d884` | 2026-12-16 15:04 |
| `e2-browser/E2_DRAFT_AUDIT.md` | 43,390 | `59fc9f306394658d48ba47f4fe40c9310d36e841e1029aaf243240cd155950e0` | 2026-12-16 15:59 |
| `e2-browser/E2_FIRST_MESSAGE.md` | 12,329 | `8f1e54f2eec6e5cdade26f8260289b3f4edf261ad1b26a592c60b550b19532c8` | 2026-12-16 15:04 |
| `e2-browser/E2_FROZEN_SOURCE_EXTRACT.txt` | 275,211 | `b1d9b407f2ed57501abec4a48646b261e041cd0c62e99762f5ffb77a60e22649` | 2026-12-16 14:54 |
| `e2-browser/E2_R_OUTPUTS.txt` | 32,682 | `85bcf19e22dcf898790afa17225255a1adf4b1670381eee98e0f3380962c66aa` | 2026-12-16 15:46 |
| `e2-browser/E2_R_OUTPUTS_SEED2483.txt` | 31,190 | `a0a3c832baa08c3ac8d59c766c27659b1c1126591fb2f544a6a41f7f821882e4` | 2026-12-16 15:52 |
| `e2-browser/E2_R_OUTPUTS_V2.txt` | 31,197 | `92665075456acfc865bdf7888189a88d2105d84d3eedca4c813ab3d751a0fc57` | 2026-12-16 16:17 |
| `e2-browser/SEND_PLAN.md` | 8,866 | `3ac30225fb47a88c9acc7291a9b520fc98c8e5dce3f02c388564c76b63c9428d` | 2026-12-16 15:04 |
| `e2-browser/analyse_e2.py` | 2,679 | `63c45076d9b5e447dd9aa02fa65c913c89486cd5c5a143d2315624f197c37dc4` | 2026-12-16 14:54 |
| `e2-browser/build_extract.py` | 2,949 | `cc6e5abefbe93d9ff806ad776841d4aca1e4b02a906c85836edc492ecb2464c0` | 2026-12-16 14:54 |
| `e2-browser/check_e2_draft.py` | 3,737 | `5fb5c6930ee3a42877175ce09bf7fc8bfc01428cf9c9795ee05d3ed1efd450e0` | 2026-12-16 15:45 |
| `e2-browser/course_completion.csv` | 3,442 | `719f84d925df2e01ba8cfbd61163b3376f363440aba43e2aea4b913d6803371d` | 2026-12-16 16:13 |
| `e2-browser/draft/E2_FINALISED_v2.md` | 170,053 | `7faab7c55afaac806d5b383f9727533bb0c1fe2b4d87e5b524498b564cccfb20` | 2026-12-16 16:16 |
| `e2-browser/draft/E2_V2_VERIFICATION.md` | 10,283 | `17145dceec05b298f46816dc80dff825dbfed393d1a5fc71d319144d2eb33435` | 2026-12-16 16:17 |
| `e2-browser/draft_E2_v1.md` | 162,911 | `03d6a3036a046543b90e3ef380b2fe791f2780454386e1204299cef9cfc9de06` | 2026-12-16 15:40 |
| `e2-browser/fix_e2_v2.py` | 34,701 | `308899e1a82efb5521b7891e59dfad86c65c2e38678639e9b9d3a15d0fcd1f96` | 2026-12-16 16:16 |
| `e2-browser/notes_E2.1-E2.5.md` | 44,273 | `4ab038e00dbfa45108e9f02846dfbed42ab9606daa54db3d7c151e52c4f5fd19` | 2026-12-16 14:57 |
| `e2-browser/notes_E2.11-E2.15.md` | 50,652 | `f5f1ed8d78e528587470a4eb1ecf2a832ae36960bc77ca586178e62383c2cf18` | 2026-12-16 14:58 |
| `e2-browser/notes_E2.6-E2.10.md` | 48,300 | `158c8fbf0bb99866043840c69aa6018a89ddb0ad48fd9b325d6a563e728ccfa3` | 2026-12-16 14:59 |
| `e2-browser/run_e2_blocks.py` | 4,894 | `045229d94c12f5fa3d066707f3bc695c53abee6cd7a04d192e44ab97bf2e272a` | 2026-12-16 15:46 |
| `e2-browser/runs/course_completion_seed2483.csv` | 3,442 | `719f84d925df2e01ba8cfbd61163b3376f363440aba43e2aea4b913d6803371d` | 2026-12-16 15:52 |
| `e2-browser/runs/d1_debug.R` | 351 | `de8978d8a040a3955914ae1a3387fa5de585fbe7a0615bddd2862255768aa10e` | 2026-12-16 15:48 |
| `e2-browser/runs/d1_debug2.R` | 1,014 | `8003754408f2aaf051bba3c8610c82f697c6ac2991e183384050dfe48d53ffe8` | 2026-12-16 15:48 |
| `e2-browser/runs/d1_search.R` | 2,911 | `2e7f981942b203cdf056e2ba3a92f98dd8418713a05a48803fca8533bea7e0be` | 2026-12-16 15:47 |
| `e2-browser/runs/d1_search2.R` | 3,331 | `de66fb5457131823b87806c181dc7e59e4f057eaa41c1f2e1286fe33bc8af8e1` | 2026-12-16 15:48 |
| `e2-browser/runs/d1_search2_out.txt` | 6,921 | `27df565b8daeec651301fa915a013ba9579bcc8c1691a1ec105b9470a7ede37d` | 2026-12-16 15:52 |
| `e2-browser/runs/d1_search_out.txt` | 382 | `736ddfe7b1d17f604d98352ef69b61f0dc3ced6fcd77aefaa1685cf9ed99cdfb` | 2026-12-16 15:48 |
| `e2-browser/runs/gen_seed2483.R` | 1,239 | `72cd4eaa6d95c217e8b35306d695836318ff9c0a3ae33248d00384a71d04b03b` | 2026-12-16 15:52 |

### E3 — `e3-browser/` (90 files)

| File | Bytes | SHA-256 | mtime (HKT) |
|---|---|---|---|
| `e3-browser/E3_CHAPTER_PLAN.md` | 55,408 | `98250b183eff636f1d55b23a9fbb541630374c0a2939bd97086668abed31925f` | 2026-12-16 15:47 |
| `e3-browser/E3_CHAPTER_PLAN.txt` | 55,408 | `98250b183eff636f1d55b23a9fbb541630374c0a2939bd97086668abed31925f` | 2026-12-16 15:48 |
| `e3-browser/E3_DRAFT_AUDIT.md` | 46,647 | `ac21ce15c9f09b23cd81543ae0287745171ad44b3cbea33a1fba80de931e7029` | 2026-12-16 17:21 |
| `e3-browser/E3_FIRST_MESSAGE.md` | 21,095 | `557c9384b609e7bd0443d85afcc7e1e6765122e2acd8b8214d3956d3068ae33c` | 2026-12-16 15:48 |
| `e3-browser/E3_FROZEN_SOURCE_EXTRACT.txt` | 266,032 | `9c16d020cadde5800c32eea6ba370d7cdefaed9c22b1fb42d53394d62276296d` | 2026-12-16 15:38 |
| `e3-browser/E3_R_OUTPUTS.txt` | 9,011 | `ecca090505b4d30dc70b73e9255fd6926a8e476d99a2890aa48c7985f201f986` | 2026-12-16 17:05 |
| `e3-browser/E3_R_OUTPUTS_CORRECTED.txt` | 11,936 | `396e9fefb9f4f72c2a1e510691fe575dc38aa9c21991c98b98bf66943763be96` | 2026-12-16 18:31 |
| `e3-browser/SEND_PLAN.md` | 10,476 | `b6bd53a1fe71c9d67ee0041e1bb33e5261fab4a18b3b24283d958da19926b8ae` | 2026-12-16 15:48 |
| `e3-browser/__pycache__/fix_e3_v2.cpython-312.pyc` | 21,331 | `4012ba00e616be68d695388dcf84fb10e908e0bd0607c99d2621634d985f077a` | 2026-12-16 18:37 |
| `e3-browser/__pycache__/make_fills.cpython-312.pyc` | 30,143 | `884d192034c5ebaad662888ddb01598308d691af07c04dd1185abd1c85482ed8` | 2026-12-16 17:43 |
| `e3-browser/analyse_e3.py` | 2,707 | `117570a1e9b5bc2fea4697fecfffb78541f6d8a5613f31196d11f948defa5ad3` | 2026-12-16 15:38 |
| `e3-browser/analyse_e3_out.txt` | 3,411 | `449baf239486b301759110bc33b6827ca60316a7082832fa587df2746f7e6c46` | 2026-12-16 15:38 |
| `e3-browser/build_extract.py` | 3,110 | `463175db1efa8baef178c346979f58d1ce80e259af4cfa2d1d66d5a125151431` | 2026-12-16 15:38 |
| `e3-browser/check_e3_draft.py` | 4,159 | `1a265eddd895717870805e587ba80136b40bfa474a37bef2051f273bc5397bb2` | 2026-12-16 16:42 |
| `e3-browser/check_study_time.py` | 3,225 | `9876ec95e0666c7eb51b7107187206c008cb0c0d80581c34e677a489b8251806` | 2026-12-16 16:56 |
| `e3-browser/diag2.py` | 2,432 | `1a648327033205d4c076499668ed814301240b6b815d9f18c393f2a7f735433a` | 2026-12-16 17:07 |
| `e3-browser/diag3.py` | 2,189 | `259dea315e55c0e58df1b64bd4c667453b636a916b01e84de6718e2e161cc10a` | 2026-12-16 17:10 |
| `e3-browser/diag_34a.py` | 2,730 | `75aa81bc72df887ff4a981d37ac7bdeeac2d20a82963fa2575b0373ce6a4727a` | 2026-12-16 17:02 |
| `e3-browser/draft/E3_FINALISED_v2.md` | 198,651 | `bb5c223c036ab16def5438b1f72687f65065cf0be4051396aff7efd8dfff6e6e` | 2026-12-16 18:39 |
| `e3-browser/draft/E3_V2_VERIFICATION.md` | 9,130 | `1d52dfeeaacc3ee0603dede6b732764899a3b328153a3f78fd23274f46f18291` | 2026-12-16 18:39 |
| `e3-browser/draft_E3_v1.md` | 184,799 | `b1b1f91a5acd50cac77444a44f910f060708dd8c4a9d1441cbcce633fc27d975` | 2026-12-16 16:38 |
| `e3-browser/fills.json` | 8,388 | `d3b03a15d8f6dc8304da76b79bf6bc38156f0c99aa8399883673b0a9b384cd01` | 2026-12-16 18:35 |
| `e3-browser/fix_e3_v2.py` | 20,911 | `8944932a4dac7f0ace26f4a4b22ecdc0abcdcf089d65ac217fa31f065f9e940f` | 2026-12-16 18:39 |
| `e3-browser/make_fills.py` | 26,769 | `b0199e501eab260005e60ae8cf38833704dfdfe05e14c927070537c7d255874d` | 2026-12-16 18:35 |
| `e3-browser/notes_E3.1-E3.6.md` | 52,556 | `6e5f35a7b8349b6d7d95e26dddfdaf83b06a74d77205a3ce67b18044ccaf1443` | 2026-12-16 15:44 |
| `e3-browser/notes_E3.13-E3.17.md` | 55,436 | `38cea57e5a5a98264c497cddb5b9252213f9151cfabbd3878d978cd8532f0242` | 2026-12-16 15:44 |
| `e3-browser/notes_E3.7-E3.12.md` | 54,177 | `197f7b8cf8c1f4ceec276fa57901f8016e3b120fefbbd72567fdeed8cefffbbd` | 2026-12-16 15:42 |
| `e3-browser/run_e3_blocks.py` | 2,943 | `12b6b8294df3bcd0211b132e0224ddc11957828745f626848c6fc595195e024f` | 2026-12-16 16:42 |
| `e3-browser/run_e3_corrected.py` | 7,648 | `5c9fa9ec121b438c5062653450f05ee804139bccfdc01bce4e8c71166facb8aa` | 2026-12-16 17:16 |
| `e3-browser/run_e3_session.py` | 5,099 | `92c3c48fa7bf22c706f3cac9263f88e13b5aa623841a89159923d12255bc75f2` | 2026-12-16 16:53 |
| `e3-browser/runs/E3.10-b_block.R` | 811 | `2a9cb6c462788b972e989ac8e6e7549902fa79490eba1159c8e67cfbc0b7b7d5` | 2026-12-16 17:13 |
| `e3-browser/runs/E3.11-a_block.R` | 1,160 | `da46f15d3e1a209a63b331e8e97202fdb7937617dddd25eb90ace3c50bcbe801` | 2026-12-16 17:13 |
| `e3-browser/runs/E3.11-b_block.R` | 441 | `3d42bebbb16196daa51e6cae6bfcc0f66149be2ee119ba449b51cbb020307b7f` | 2026-12-16 17:13 |
| `e3-browser/runs/E3.12-c_block.R` | 505 | `55a563a692371607dfba04bc8a146c72e143f2087b68b785661fb72d87ab1b90` | 2026-12-16 17:13 |
| `e3-browser/runs/E3.14-b_block.R` | 249 | `811a3624e97af8ebba2f03d586052d3357a34fe6f3fcab54646f4058b8106f3e` | 2026-12-16 17:15 |
| `e3-browser/runs/E3.15-a_block.R` | 825 | `d1725f7048e6e816532093e802433c792fa47790ad723e56d508c6ae15898d2c` | 2026-12-16 17:13 |
| `e3-browser/runs/E3.16-a_block.R` | 1,285 | `604e879ba884f5faf96bee838f85da6de0af350699b8e73ff584a778bf9d0b06` | 2026-12-16 17:13 |
| `e3-browser/runs/E3.2-a_block.R` | 2,619 | `b4f1e38aa81507f286cd76a14493a448f079eceb6a278a2afe8454e10fbd574a` | 2026-12-16 17:07 |
| `e3-browser/runs/E3.4-a_block.R` | 3,787 | `265523974888623e405aaa8185c5fc7c522d6bcc87130a32a50f2f5887deeafd` | 2026-12-16 17:01 |
| `e3-browser/runs/E3.4-b_block.R` | 570 | `5df84b75b27ff776d98bb6f9c87caca2976cb3455397fbe1ffdd6c56af61e57f` | 2026-12-16 17:13 |
| `e3-browser/runs/E3.6-a_block.R` | 2,055 | `533962fe0649ce4210619a165c468b7c322bf3bc517e17676107a72dbe994600` | 2026-12-16 17:14 |
| `e3-browser/runs/E3.7-a_block.R` | 839 | `e07ace556b68d30edf8386de16007a731409639fbabf16de6db9f27c2c9537b7` | 2026-12-16 17:17 |
| `e3-browser/runs/E3.7-b_block.R` | 473 | `f509237dc8af1495072ff17bafe13999890c9dfa4a956472dee6fe6fdd2b62cb` | 2026-12-16 17:17 |
| `e3-browser/runs/E3.7-c_block.R` | 1,885 | `c8fc82190331845ea95b72cdc520c0bdc45b27f3b4b5b6eb655e206d2bf8a9da` | 2026-12-16 17:15 |
| `e3-browser/runs/E3.8-a_block.R` | 527 | `94a8f129ad835147828fd54952ca659ed1e0b388f9887c9982ce3ff0566f0366` | 2026-12-16 17:13 |
| `e3-browser/runs/block_E3.10-a.R` | 455 | `d8ffe1c0f1a8d7edcea354ea25dd028406cfef975eb510f5125f603441124b59` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.10-b.R` | 701 | `7d465c40b9fb4fefe03d55fa7e27e0ac9e46a1cb3153940db2ced4bee243f299` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.11-a.R` | 1,051 | `d1907d208c5b4829b3c3368e1469db5112542d975e0f6671a65cf2c896e17d58` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.11-b.R` | 329 | `1decea0de386f5573bf8904d28df5eaf5b65b74edb3105b588499a7de2b07b79` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.12-a.R` | 330 | `be19812f9239fdd4051da477f6d48ca475c21b93f827c5453ba9560bbef888ba` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.12-b.R` | 375 | `6b1220cc258908f7c455a9914522a4a60fd621a1008dbc7e168faa73c853fa8d` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.12-c.R` | 401 | `9bbe83036d3f23cceecb8a67ed5b26679f908ccdba707af62196bb24d5c2d329` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.13-a.R` | 478 | `1d8532089902b3a51373132edbdf31268ec86ecc5dfd887cf59cee4b0f390b60` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.14-a.R` | 314 | `4578f1f1532eed47c3c03f6cf2fe133fb2dd3d1470408fd16f744055fb4bbfc4` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.14-b.R` | 193 | `3c2496275401584b29a8776682b2cce22d901b773df7247544b1c0833020c4aa` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.15-a.R` | 717 | `ffb630c53e8ee33783f608fd36a1d3a555e2eacc9cc8a3ea55f79aa2b26b472d` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.16-a.R` | 1,185 | `eb864f633e8c63a1e25878803269e88f8b3555e99708b042cd586b747a6726a3` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.17-a.R` | 631 | `1a0ae20913a5d42e5dc1d7aaef8f77ba926122dbeff66d04e1195f50efb34563` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.2-a.R` | 2,538 | `bd9d9f9826069cd3cd8054ed98afafd938aab6732c8e9073d297823520872265` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.2-b.R` | 522 | `ec09cd1b9395e73c5782c7cc3efbd22992027e6d826e552d456c78c66e7cd0a4` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.2-c.R` | 857 | `d4e9f4ab62b159f871049ae1e68d95528fd0963053c8025ce5978eaf880a90c3` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.3-a.R` | 534 | `2235b82f3ead8da193c693849ef84e80146f32e886c62a8ad9f42265a2c747c6` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.4-a.R` | 3,751 | `ffc63e3a9d4a77083522a8990e1344db68ddb1e5e0233a536609f8c8a1d1641f` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.4-b.R` | 478 | `d863a5c8c83809ffa248fd90504f392d4f201a1e2cde8000b2c1f63616e85a77` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.4-c.R` | 561 | `640da683622214a507c6a4ed7ff2b7923bba2df24026d31c1a48698b135334cf` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.4-d.R` | 1,108 | `456718e5fe1c2f52ad3b50170dc2cc40dcef633bc3f90c92f7537efe840bb536` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.5-a.R` | 827 | `171882756298703dbd3bfc87f0575ba6f1bf42e6c1e67f790a7ce4759d1517fb` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.6-a.R` | 1,978 | `afebc7d212ff475ca218f89cf0ba8b67d07e371daed7f52ba5f225efa5102621` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.7-a.R` | 751 | `5570484eb7e25d83d50a5af25a370b811bfae3b7ed887e3a0ee1f0b217c5a082` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.7-b.R` | 390 | `7bbe6005839b33dbcfea80f72d93143eb5a99af063714f94c46b6c197576a65b` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.7-c.R` | 1,820 | `40d7a2444257ec83f7b63ee44e511ff8695cd03a7ccfd594241b1088879807e4` | 2026-12-16 17:16 |
| `e3-browser/runs/block_E3.8-a.R` | 452 | `5ff7402f37a53e1643c0a156af53d7346003236b58b7d53c3ecf25a1d5aab452` | 2026-12-16 17:16 |
| `e3-browser/runs/corrected_driver.log` | 987 | `5a5f84c595380015e57487c6b08e491fce6dae2e2446d5f71986f55ac6e9520b` | 2026-12-16 17:16 |
| `e3-browser/runs/corrected_err.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 2026-12-16 17:16 |
| `e3-browser/runs/corrected_err2.log` | 76 | `b93c4be32356f51699c2e16781869718dd6a4ed0350c7c98a42c0bcf344ec030` | 2026-12-16 17:47 |
| `e3-browser/runs/corrected_program.R` | 6,700 | `0b212f0fba9262ddc886efe12c08a1ef47996b52e81bc50fdc3e6f63ed64189d` | 2026-12-16 17:16 |
| `e3-browser/runs/corrected_run.log` | 1,358 | `84532667d1d46daca97f4c3437e1cee46c5b6c4f1835ea030bffea9e1739dec2` | 2026-12-16 17:16 |
| `e3-browser/runs/corrected_run2.log` | 11,383 | `7cdf542f255a82e30c3061e17322e9b8143ffcacc77fa6d7c5b5d54f93ae117b` | 2026-12-16 18:30 |
| `e3-browser/runs/diag2.log` | 679 | `ed79465fd50cfd1c1048f68c780bc587975e89508df1e62e09fbb32f505bfee4` | 2026-12-16 17:08 |
| `e3-browser/runs/diag3.log` | 486 | `778a20cdc7ddaf9618568820a043f638a09e0cf264ca5831cdc4eb804a713e43` | 2026-12-16 17:13 |
| `e3-browser/runs/diag_34a.log` | 443 | `64b0518167a884b28f34c62480dc285452a082579c1cbd54c1b92c024b87905d` | 2026-12-16 17:04 |
| `e3-browser/runs/dropout_dev.csv` | 86,067 | `83da8589c3f6532d4fe354725211271ef1d43df9d5bc85ae1cc9d7d858b71312` | 2026-12-16 17:38 |
| `e3-browser/runs/dropout_sealed.csv` | 17,497 | `42f4548302f18b0b26800aa57865e9e5614f7fc6f74e2a3317d341ba1f53cad6` | 2026-12-16 17:38 |
| `e3-browser/runs/scratch_quick.R` | 5,284 | `01c0b993e7f1754566383e17920e700e16bcc7198d82be9f6cdcab7197345a2d` | 2026-12-16 16:51 |
| `e3-browser/runs/session_driver.log` | 802 | `ecc37771abdcc7ee4ba72f8e0a127322137cad20ffacaa80302ae183b6d5313f` | 2026-12-16 17:05 |
| `e3-browser/runs/session_err.log` | 76 | `b93c4be32356f51699c2e16781869718dd6a4ed0350c7c98a42c0bcf344ec030` | 2026-12-16 16:58 |
| `e3-browser/runs/session_program.R` | 6,700 | `0b212f0fba9262ddc886efe12c08a1ef47996b52e81bc50fdc3e6f63ed64189d` | 2026-12-16 16:53 |
| `e3-browser/runs/session_run.log` | 10,366 | `84ff0796b857029e3327835abb555d2a3e0283f9ae49aa3ba6d3a554bbc94176` | 2026-12-16 17:05 |
| `e3-browser/runs/w11/11.5.4_polynomial.R` | 471 | `a5a8a6690749f5b28c1b29193bc364907125cda50a347c1215052b914b26310b` | 2026-12-16 17:16 |
| `e3-browser/scratch_e3_quick.py` | 3,533 | `80851284b161778c520d464344f28116edf29c9310afb4e7db323e953a00b831` | 2026-12-16 16:51 |

### E4 — `e4-browser/` (92 files)

| File | Bytes | SHA-256 | mtime (HKT) |
|---|---|---|---|
| `e4-browser/E4_CHAPTER_PLAN.md` | 86,488 | `23f2714a0ff2e8a341015bd1945b0e7052b16766420b9db042e6f696f3739df0` | 2026-12-16 16:51 |
| `e4-browser/E4_CHAPTER_PLAN.txt` | 86,488 | `23f2714a0ff2e8a341015bd1945b0e7052b16766420b9db042e6f696f3739df0` | 2026-12-16 16:52 |
| `e4-browser/E4_DRAFT_AUDIT.md` | 24,985 | `d94d89c966c48d38ec21a320be4c4d2507bb92a5acb1fcd3415533f06cf95036` | 2026-12-17 02:57 |
| `e4-browser/E4_FIRST_MESSAGE.md` | 21,776 | `6dfbea39786cbe942837d258e3478f569acf3e99952d1d1b6118f4c37e9209c4` | 2026-12-16 16:52 |
| `e4-browser/E4_FROZEN_SOURCE_EXTRACT.txt` | 265,393 | `5d43e9e1fdd1ecb8420bd071f0e357e6f906764ba9fbb4d8b1628de618c6cd94` | 2026-12-16 16:47 |
| `e4-browser/E4_R_OUTPUTS.txt` | 12,542 | `348fe9e8585f69b5add1d1a97da80d09e75252f94ecc1a37d45e7f473de2e818` | 2026-12-17 02:31 |
| `e4-browser/E4_V2_VERIFICATION.md` | 4,937 | `c06159db8c4096b84ea1646ff74a9276ffe33f3c4aca4c01a2b9c1b1e2dc972b` | 2026-12-17 02:58 |
| `e4-browser/SEND_PLAN.md` | 6,162 | `b9fb487d2411ffbfcd7b4d139688eeb82d94655ce63da831b23c13c79f0d403b` | 2026-12-16 16:53 |
| `e4-browser/analyse_e4.py` | 2,670 | `f7e617b7150770a0a7d4bb464871c8ac1f35235ca02669f5ea6d16e76a9f41e6` | 2026-12-16 16:39 |
| `e4-browser/analyse_e4_out.txt` | 6,090 | `f0c1492d54c903891b431f153a8e4340d45a63c1087fd1b10df74ebff5e27211` | 2026-12-16 16:39 |
| `e4-browser/build_extract.py` | 2,925 | `28bb5867208a0270f2c2672bf82348f9f92c602385d9778d8d9c7c0acf124622` | 2026-12-16 16:39 |
| `e4-browser/check_study_time.py` | 5,809 | `95135868cc0b2ac626d158a95e3b158e439b9a6fb79f7aa6d8e15eee75da7397` | 2026-12-17 02:50 |
| `e4-browser/draft/E4_FINALISED_v2.md` | 193,431 | `60dada57934da716968a47e9c9c99b796830ec027333d0dede015dc97cad4b22` | 2026-12-17 02:49 |
| `e4-browser/draft_E4_v1.md` | 183,552 | `5be59e1499f93beef41f193889032fa9b19573135da72f460740dfacd122b008` | 2026-12-17 02:11 |
| `e4-browser/fills.json` | 6,266 | `7b4fe3ce734508781f3d30be6cfc999c531826970ba167825086406c151f3b09` | 2026-12-17 02:42 |
| `e4-browser/fix_e4_v2.py` | 14,385 | `43b1d015078bf33c20ffd2ad49271eb56d88bc9d01684fd7e7a969b3c60e91e9` | 2026-12-17 02:46 |
| `e4-browser/make_fills.py` | 8,423 | `2844071cf89b53a1a4dec0d141c89b88b454c4a31b6337310a6e97f4795accbf` | 2026-12-17 02:42 |
| `e4-browser/notes_E4.1-E4.5.md` | 55,229 | `d2c8e50fc14a595e53d76579db3bc2e0179d1dd314cc88df8084d95b4c9313ea` | 2026-12-16 16:43 |
| `e4-browser/notes_E4.10-E4.14.md` | 65,952 | `2c754290e62941088f6cda540bfa588717d8de7a16056c274ddc4e47da7798a8` | 2026-12-16 16:42 |
| `e4-browser/notes_E4.6-E4.9.md` | 52,321 | `7a96d04da4525db4359bfe5da1e532ac460d26cf0af771a3bffe2b3c36ba54f9` | 2026-12-16 16:43 |
| `e4-browser/runs/E4_R_RUN.log` | 12,001 | `8d7e7db7d1b051809cc4d3568e2822b9ad38790f5eb36cc174d114186654d5cc` | 2026-12-17 02:14 |
| `e4-browser/runs/blocks/E4.10-a.R` | 359 | `5c4121977e2e34ff660477b95b7992f0ecc767fd89168d4415ae08363799c5fb` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.10-b.R` | 712 | `adc919994b4c0511f8c4113d39f5d427ce45bc07322c0b57d57ac596cf7693d3` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.12-a.R` | 514 | `84f7e615d8387c3c5132e0b0f63fa87f6be5455bd373c871b8d56f9213932c5d` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.12-b.R` | 662 | `0cbe162a739af1563c14c2779139d2b25038488d5de9de992bc1d8a5bd267f2a` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.13-a.R` | 670 | `cfb6108bf14cfc2cb0677335e7c431b2b3b3541fcd61d1fecdd526d6b2537057` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.14-a.R` | 468 | `bbf0ba71c2c0b22ca881a7c662aa69afe5f2afbe3b72202a97d7291ddd009bce` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.2-a.R` | 606 | `c6224e928985d6c746d0965144d9e3627fd918fb21e55a76fc7950bd9c8d0087` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.2-b.R` | 1,371 | `098b4b78019d3ebe09629266d5ae7b6393f71eb06ca2982675de90fe57d1c313` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.2-c.R` | 535 | `d31049e5e04d4183cc032bd6bef6c7a609f8c361662f093b6b7bba57b00e883c` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.3-a.R` | 837 | `71ff282ee5fb291984988d7616ef62510916d47362c93c4bc6bbb2d282fb0ed5` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.3-b.R` | 255 | `c53e6224c99bdb92609438d48ee16ce6020340df863a80fd4747f2c4a236c403` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.3-c.R` | 579 | `e488a9a4bb6015d21a4dbbf31b48518d3d4487e391cf4440563f6b8d8617fa3b` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.3-d.R` | 493 | `47c744920056c5959a2ba380a3ddeca5d17634616a5a1b406eb8048ed955f2df` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.4-a.R` | 483 | `2d093a4588fe03c825d62ca90587ea9bbcb09244ec254232a8d62dca22f22f7b` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.5-a.R` | 351 | `d4250f8f41bb299eb2d4b991b7615234ddd410e115935e12ca6a19c2de2453f4` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.5-b.R` | 932 | `15ca0f2c18eeb3feac54dd3a1ed41b12d98701cc08ff350bfd5b2806e3ff49de` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.5-c.R` | 303 | `8a324b300a89d75a3c79b14cb03134c4972d440ac5ed3347c8b0f243e63bf544` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.6-a.R` | 518 | `d169b882d404867248e0a6086cf4410946c268b46183746b3a4d7dd027d6bdb9` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.6-b.R` | 984 | `491114e0e80bdbd007779e147cd37c8d3767f4bbed100b5da67b8b3e45867625` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.6-c.R` | 502 | `36a85bcb16bf869762e4949f306823df953607f0d17285e5b2ff7edc58308000` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.7-a.R` | 1,169 | `2cf30bc2b189bd5b558b4350bee3e82bfab10b5630b40c46a12aedbbbeb5198d` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.7-b.R` | 1,267 | `87cbb40e44f68c418a2bd5595a3ec713af6b252fd7fc42d6db3c4c7963d21e4f` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.7-c.R` | 409 | `4161de8cf8e3344b36c75f1d0412252afd70a869060a8f931ec884c622def58f` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.7-d.R` | 1,172 | `658962d976ed0c8fdc44350ed407caf263cea60d0c1be3a3c7d98af9583e6af9` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.8-a.R` | 454 | `d40223f33717b93e65b250a7b304a1815f56335bf26672ea86adc0ec5707a10d` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.8-b.R` | 891 | `0f8876244cf05b9d281da01cdfaf09e04b70a89528a2d02cd95082149107d6d4` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.9-a.R` | 367 | `0920008d656145a968fe4f357fcc40398ad5540217bfdf0e821fb245130ab77c` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.9-b.R` | 990 | `d559c1abc8df020cb710e105fe041c4e379994959e63c5f15aeba51eea30268b` | 2026-12-17 02:12 |
| `e4-browser/runs/blocks/E4.9-c.R` | 984 | `1ac2938fe25fd95dbb483b9a1b00a2aa31d4f8c511bac5c1451493e1c322681d` | 2026-12-17 02:12 |
| `e4-browser/runs/engagement.csv` | 7,848 | `eaef4a4569fe6087c0641e2e49f5c48da8b68c59c16e24ca3b5eb0f78d3a1ba0` | 2026-12-17 02:14 |
| `e4-browser/runs/run_all.R` | 6,434 | `43d8b6cdf057795a2d766bfd42e5d459a85c90e879546352721f901e2594d9f3` | 2026-12-17 02:14 |
| `e4-browser/runs/study_time_outputs.txt` | 3,244 | `8d130a7df27524670c3a1469da79d2a1d345647a3671a681445f64431dff4785` | 2026-12-17 02:48 |
| `e4-browser/runs/study_time_outputs_v2.txt` | 1,900 | `67033f9762bc2b0e5cc91c06d024f2721f462fd85238f8bfe45f258638cc1007` | 2026-12-17 02:50 |
| `e4-browser/runs/supp_diagnostics.R` | 3,384 | `f12ed0e1f6bc2230bc90d3b43c3830dc6ebf65a478bc8a464c94fe4e952df1cf` | 2026-12-17 02:31 |
| `e4-browser/runs/supp_diagnostics.log` | 813 | `dd441a72420f6ab497a900def25dcd8af47c01cbe35889d7c7922dfe08113754` | 2026-12-17 02:31 |
| `e4-browser/runs/v2_check/E4_R_RUN_V2.log` | 11,986 | `5b38b92196791156f96664f6a4cab2f4e029888cd892084064d042c34c3c9ec1` | 2026-12-17 02:56 |
| `e4-browser/runs/v2_check/blocks/E4.10-a.R` | 384 | `999314abf7c6c253339e941fad69bb74d9429b3526a3bcecaedc452f569af939` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.10-b.R` | 737 | `85f2ae02aa0945b1dd445e217e2673faba981a4c1011f55d224a10fd1dfa503b` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.12-a.R` | 539 | `53c09d3c86873e997ace3f9b45587bfbce18052bb3db26c7d5a55ff9923c4280` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.12-b.R` | 687 | `51d82d9a0b8a1bd0ee45b23f65a0a2981c896a3d4b61ba2a57a7137f03e87310` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.13-a.R` | 695 | `3f1eba9e1e5c789ee49ece63be711dbc42d8802ebe9d875e9f13730ededa360a` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.14-a.R` | 493 | `a51efab0d436282f21d60adc6f7b683d421773aa6acec427acfb712e985b5c88` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.2-a.R` | 631 | `a2851efc9d1062ecf3de7cdbb54365365a8438140fb2a449382a9dc356ab9439` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.2-b.R` | 1,396 | `4f36a3965cbee5171370e80ab2cb345d84fb5ce9af6c9a080557af916d01a568` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.2-c.R` | 560 | `0677a5b16a568f78b278f286431888787e6e20d62276522213daf1684b596707` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.3-a.R` | 862 | `bfc9babc421b2de0b038e0d0ba332271f219b6dbc7d1ec5fe25f16a115d730ab` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.3-b.R` | 280 | `907ce1e66290558074306bc816c7bbb90a8df30110d9a907556dabf1f5be8df4` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.3-c.R` | 604 | `76357e0f1b597135827400e40bba051d48b299a396399e6841c1d43ba7f88876` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.3-d.R` | 518 | `3326d030bcec89cbd1e565c7982c0641460a2737ca0e226669c362c87a2300bc` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.4-a.R` | 508 | `a04a3deda4de544f47a700ebbbd3d793bd919174688334b6b5d01092d886f7c5` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.5-a.R` | 376 | `0d5dc3273e83f8a5f5a19b4ecbd4a86b88dfc56c4a531b6c91758c7def104cf8` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.5-b.R` | 957 | `a6861409ba56f4368bd8c1849225dd891f917290a9f842403f909fb194ad38a1` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.5-c.R` | 328 | `8ef2fee00845cef81168f6730020a2899794efef06a2fcf513a796d4593b9400` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.6-a.R` | 543 | `20ee5a0ef74abd39b6193a8c812dc95e1c4573acc1712b5390672ff16e2eb16e` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.6-b.R` | 1,009 | `9c6bf405385bcf1e5c768b78085e7f99d313998020427779502e1d46104bbc61` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.6-c.R` | 527 | `3e2f942aae2059ad3e2a992bef7f0febad74635e7a45a2db5248856ea83ca7a2` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.7-a.R` | 1,194 | `b15916b6dfd501d637f6881870ddac687c8b6efcdd582f710778765d93086cee` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.7-b.R` | 1,292 | `9b94889864c0be59d0891c3c3764f740323c8d361cf4ab3d14a99bf3187a2474` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.7-c.R` | 434 | `4882b9a4748f25d09dc97884e3037bc7ec6d0358d0df2ba2840212e73b887078` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.7-d.R` | 1,197 | `9680b8d135279d9cb3df39db68c5797bf5edde433f50912e6561db419318df89` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.8-a.R` | 479 | `0336fe498fded3ebb2efa02a1c55b84151296fc6d98ea99c12c5855c1b95a7e9` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.8-b.R` | 916 | `4c126f603d58774a5d606614c5ea4dd3a7027113f111be07911ec1fd02d300f2` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.9-a.R` | 392 | `9accd5ca4370c364ac43757383aeea4049f72117802d9ee5ea9d228f0f2b942a` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.9-b.R` | 1,015 | `104a6d1cca114ccc3d955cf3e7a51a3c5bfe49117fbbe9f73ffc1d5ebf27c30c` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/blocks/E4.9-c.R` | 1,009 | `239285f7fb81efcaaeafe34c8ff50579e9784ab8a2f14a0ff0194419cadabc89` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/engagement.csv` | 7,848 | `eaef4a4569fe6087c0641e2e49f5c48da8b68c59c16e24ca3b5eb0f78d3a1ba0` | 2026-12-17 02:55 |
| `e4-browser/runs/v2_check/run_all.R` | 6,409 | `e8587a1c0aa035564b5c1408328d07b57d1420a21c4ac546b26f01911878bc8c` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check/wellbeing_items.csv` | 5,747 | `7f69c8cd54ec2f552b34691416195238feb23440e6845d476e28b375a6f364a9` | 2026-12-17 02:54 |
| `e4-browser/runs/v2_check_rerun.py` | 2,384 | `46d7c85a5c6aed167a9a76b563c98254e0e4faac9d09c22807397922da75171a` | 2026-12-17 02:54 |
| `e4-browser/runs/wellbeing_items.csv` | 5,747 | `7f69c8cd54ec2f552b34691416195238feb23440e6845d476e28b375a6f364a9` | 2026-12-17 02:14 |
| `e4-browser/set_headers_e4_v2.py` | 6,284 | `4c4bccefb57e8fbfc118041c8a4a13e5e5a8cd65958e8f052eae93bf93d697c7` | 2026-12-17 02:49 |

## 4. Variant analysis — which file is canonical and why

| Unit | Variants found on disk | Canonical (this inventory) | Why |
|---|---|---|---|
| W7 | `W7_DRAFT_7.1-7.10.md` (240,152; R marked TO BE EXECUTED, 44 ⟦…⟧ placeholders) → `W7_FINALISED_v2.md` (294,897; 'finalised draft … for Muse's audit') → `W7_CORRECTED_v3.md` (299,854; 'corrected finalised draft … audit: PASS, C1 applied') | `W7_CORRECTED_v3.md` | Latest mtime (07:58), latest version number, header records audit PASS + correction applied. Note: `W7_FINALISED_AUDIT.md` audited FINALISED_v2 (hash matches), **not** CORRECTED_v3; no verification file names CORRECTED_v3. |
| W8 | `W8_DRAFT_8.1-8.9.md` (195,797; R to be executed) → `W8_FINALISED.md` (235,692; 'finalised draft … for Muse's audit', no version number) → `W8_CORRECTED_v2.md` (240,495; 'corrected finalised draft … audit: PASS, C1+C2 applied', 07:58) → `W8_v3.md` (247,538; 'v3 … three Python Route Extension panels inserted', 08:54) | `W8_v3.md` | Latest mtime and highest version; `W8_PYTHON_ROUTE_PATCH.md` is the *proposal* ('PROPOSED … W8_FINALISED.md is not modified') that v3 implements; `W9_V4_VERIFICATION.md` (16 Dec) verifies v3's changed passages only. **The task named W8_CORRECTED_v2.md; v3 supersedes it on disk.** |
| W9 | `draft_W9_v1.md` (122,563; DRAFT v1) → `W9_FINALISED_v2.md` (128,180) → `W9_FINALISED_v3.md` (134,295; audited — `W9_FINALISED_AUDIT.md` hash matches) → `W9_FINALISED_v4.md` (138,405; 'FINALISED v4 … F1–F6 applied') | `W9_FINALISED_v4.md` | Latest version/mtime; v4 covered by `W9_V4_VERIFICATION.md`. |
| W10 | `draft_W10_v1.md` (155,465; DRAFT v1) → `W10_FINALISED_v2.md` (159,942; FINALISED v2) | `W10_FINALISED_v2.md` | Only finalised version; verification hash matches. |
| W11 | `draft_W11_v1.md` (136,121; DRAFT v1) → `W11_FINALISED_v2.md` (139,227) | `W11_FINALISED_v2.md` | Only finalised version; verification hash matches. Internal header stale ('Draft v1') — Q3. |
| W12 | `draft_W12_v1.md` (130,608; DRAFT v1) → `W12_FINALISED_v2.md` (134,036) | `W12_FINALISED_v2.md` | Only finalised version; verification hash matches. Internal header stale ('Draft v1') — Q3. Extra: `draft/W12_126C_FRESH_RERUN.txt` (fresh re-run of block 12.6c). |
| W13 | `draft_W13_v1.md` (103,210; DRAFT v1) → `W13_FINALISED_v2.md` (105,680) | `W13_FINALISED_v2.md` | Only finalised version; verification hash matches. Internal header stale ('Draft v1') — Q3. |
| W14 | `draft_W14_v1.md` (85,750; DRAFT v1) → `W14_FINALISED_v2.md` (89,392) | `W14_FINALISED_v2.md` | Only finalised version; verification hash matches. Internal header stale ('Draft v1') — Q3. |
| E1 | `draft_E1_v1.md` (191,888; DRAFT v1) → `E1_FINALISED_v2.md` (196,443; FINAL v2) | `E1_FINALISED_v2.md` | Only finalised version. **But** verification mismatch — Q4. |
| E2 | `draft_E2_v1.md` (162,911; DRAFT v1) → `E2_FINALISED_v2.md` (170,053; FINAL v2) | `E2_FINALISED_v2.md` | Only finalised version; verification hash matches. Extra R-output variants: `E2_R_OUTPUTS.txt`, `E2_R_OUTPUTS_SEED2483.txt`, `E2_R_OUTPUTS_V2.txt`. |
| E3 | `draft_E3_v1.md` (184,799; DRAFT v1) → `E3_FINALISED_v2.md` (198,651; FINAL v2) | `E3_FINALISED_v2.md` | Only finalised version; verification hash matches. Extra: `E3_R_OUTPUTS_CORRECTED.txt` alongside `E3_R_OUTPUTS.txt`. |
| E4 | `draft_E4_v1.md` (183,552; DRAFT v1) → `E4_FINALISED_v2.md` (193,431; FINAL v2) | `E4_FINALISED_v2.md` | Only finalised version; verification hash matches. Verification file sits at `e4-browser/E4_V2_VERIFICATION.md`, not in `draft/` like the other units. |

## 5. Verification cross-check (hashes claimed in audit/verification files vs files on disk)

| Check | Result |
|---|---|
| W7_FINALISED_AUDIT.md vs W7_FINALISED_v2.md | ✅ MATCH (294,897 bytes, `fbcb0a29…`) — but it audited v2, not the canonical CORRECTED_v3. |
| W8_FINALISED_AUDIT.md vs W8_FINALISED.md | ✅ MATCH (235,692 bytes, `321c7298…`) — audited the unversioned FINALISED file, not CORRECTED_v2 or v3. |
| W9_FINALISED_AUDIT.md vs W9_FINALISED_v3.md | ✅ MATCH (134,295 bytes, `da65b0e0…`) — v4 covered separately by W9_V4_VERIFICATION.md (changed passages only). |
| W10_V2_VERIFICATION.md vs W10_FINALISED_v2.md | ✅ MATCH (159,942 bytes, `a454e428…`). |
| W11_V2_VERIFICATION.md vs W11_FINALISED_v2.md | ✅ MATCH (139,227 bytes, `8577833e…`). |
| W12_V2_VERIFICATION.md vs W12_FINALISED_v2.md | ✅ MATCH (134,036 bytes, `f08d72f1…`). |
| W13_V2_VERIFICATION.md vs W13_FINALISED_v2.md | ✅ MATCH (105,680 bytes, `cc81f73c…`). |
| W14_V2_VERIFICATION.md vs W14_FINALISED_v2.md | ✅ MATCH (89,392 bytes, `2bf0c1d3…`). |
| E1_V2_VERIFICATION.md vs E1_FINALISED_v2.md | ❌ **NO MATCH** — verification (15:11, 16 Dec) claims 196,036 bytes, SHA-256 `2f8e6a93…`; file on disk is 196,443 bytes, SHA-256 `9d5dbcc2…`, mtime 15:40 (29 min later). The file was edited after verification. |
| E2_V2_VERIFICATION.md vs E2_FINALISED_v2.md | ✅ MATCH (170,053 bytes, `7faab7c5…`). |
| E3_V2_VERIFICATION.md vs E3_FINALISED_v2.md | ✅ MATCH (198,651 bytes, `bb5c223c…`). |
| E4_V2_VERIFICATION.md vs E4_FINALISED_v2.md | ✅ MATCH (193,431 bytes, `60dada57…`). |

## 6. Per-unit supporting-file notes (audit / R / verification / data)

- **W7:** audit `W7_FINALISED_AUDIT.md` + `W7_R_AUDIT.md`; R outputs `W7_FINALISED_R_OUTPUTS.txt`, `W7_R_OUTPUTS_VERBATIM.txt`; scripts `W7_R_SCRIPTS.R`; data `draft/clinic_waits.csv`. `w7-browser/whole-build/` holds the frozen v11.33 standalone split into 23 parts + 2 chunks with manifests (source material, not W7 content). **No `*_VERIFICATION.md` file exists for W7.** Chapter plan + frozen extract + SEND_PLAN + decisions file at `w7-browser/` top level.
- **W8:** audit `W8_FINALISED_AUDIT.md` + `W8_R_AUDIT.md`; R outputs `W8_FINALISED_R_OUTPUTS.txt`, `W8_R_OUTPUTS_VERBATIM.txt`; scripts `W8_R_SCRIPTS.R`; patch proposal `W8_PYTHON_ROUTE_PATCH.md`. **No `*_VERIFICATION.md` file exists for W8** (v3's changed passages are covered inside `w9-browser/draft/W9_V4_VERIFICATION.md`). No CSV data file (draft header: 'No data files are needed').
- **W9:** audits `W9_DRAFT_AUDIT.md`, `W9_DRAFT_AUDIT_parallel-20261216.md`, `W9_FINALISED_AUDIT.md`, `W9_R_AUDIT.md`; verification `W9_V4_VERIFICATION.md`; R outputs `W9_DRAFT_R_OUTPUTS.txt`, `W9_FINALISED_R_OUTPUTS.txt`, `W9_R_OUTPUTS_VERBATIM.txt`; R scripts in `draft/runs/`, `draft/runs-audit/`, `draft/runs-final/` (39 .R files + results.json files); data CSVs `paired_before_after_95.csv`, `w8_revision_trial.csv`, `runs/w8_revision_trial.csv`, `runs-final/hk_district_profile_2016_2025.csv`, `runs-final/w8_revision_trial.csv`, `runs-audit/w8_revision_trial_reconstructed.csv`. Also `QUIZ_BANK_CANDIDATE.md`, `QUIZ_BANK_COVERAGE.md`, `THINK_STATS_PRACTICE.md` at `w9-browser/` level.
- **W10:** audit `W10_DRAFT_AUDIT.md`; verification `draft/W10_V2_VERIFICATION.md`; R outputs `W10_R_OUTPUTS.txt` and `W10_FINALISED_R_OUTPUTS.txt` (both at `w10-browser/` level); data CSVs in `runs/` (8: bursary50, hall_heights, hk_district_profile_2016_2025, household_rent, power_weekly, revision_quiz, sleep_diary) + `lab_rows_from_build.csv`; 3 diagnostic PNGs in `runs/`.
- **W11:** audit `W11_DRAFT_AUDIT.md`; verification `draft/W11_V2_VERIFICATION.md`; R outputs `W11_R_OUTPUTS.txt` (top level) and `draft/W11_FINALISED_R_OUTPUTS.txt`; scripts `run_w11_blocks.py`, `fix_w11_v2.py`, `recount_w11.py`, `append_corrected.py`; R blocks in `runs/` and `runs-v2/` (9 .R files + .out.txt); data CSVs: hk_district_profile (×2 copies, runs/ and runs-v2/), sleep_diary, sleep_diary_plus, video_minutes.
- **W12:** audit `W12_DRAFT_AUDIT.md`; verification `draft/W12_V2_VERIFICATION.md`; R outputs `W12_R_OUTPUTS.txt` only — **no `W12_FINALISED_R_OUTPUTS.txt` exists** (contrast W10/W11); extra `draft/W12_126C_FRESH_RERUN.txt` + `runs/w12_126c_FIXED.R` + `wait_for_r_126c.sh`; data CSVs in `runs/` (fairness_screen, hk_district_profile, revision_quiz, sleep_diary).
- **W13:** audit `W13_DRAFT_AUDIT.md`; verification `draft/W13_V2_VERIFICATION.md`; R outputs `W13_R_OUTPUTS.txt` only — **no `W13_FINALISED_R_OUTPUTS.txt`**; scripts `run_w13_blocks.py`, `fixpass_w13_v2.py`, `check_w13_draft.py`, `py_crosscheck.py`; data CSVs in `runs/` (satisfaction300, video_minutes, wellbeing300).
- **W14:** audit `W14_DRAFT_AUDIT.md`; verification `draft/W14_V2_VERIFICATION.md`; R outputs `W14_R_OUTPUTS.txt` only — **no `W14_FINALISED_R_OUTPUTS.txt`**; scripts `run_w14_blocks.py`, `fixpass_w14_v2.py`, `check_w14_draft.py`; data: `runs/wellbeing300.csv` only.
- **E1:** audit `E1_DRAFT_AUDIT.md`; verification `draft/E1_V2_VERIFICATION.md` (hash mismatch — §5); R outputs `E1_R_OUTPUTS.txt` only; scripts `run_e1_blocks.py`, `fixpass_e1_v2.py`, `check_e1_draft.py`; data CSVs in `runs/` (7: allocation_seed1401, four_classrooms, revision_factorial, stress_before_after, three_tasks, tutorial_ratings, two_quizzes).
- **E2:** audit `E2_DRAFT_AUDIT.md`; verification `draft/E2_V2_VERIFICATION.md`; R outputs `E2_R_OUTPUTS.txt`, `E2_R_OUTPUTS_SEED2483.txt`, `E2_R_OUTPUTS_V2.txt` (three variants — which is authoritative is not stated in the filenames); scripts `run_e2_blocks.py`, `fix_e2_v2.py`, `analyse_e2.py`, `build_extract.py`; data `course_completion.csv` + `runs/course_completion_seed2483.csv`; notes files `notes_E2.1-E2.5.md`, `notes_E2.6-E2.10.md`, `notes_E2.11-E2.15.md`.
- **E3:** audit `E3_DRAFT_AUDIT.md`; verification `draft/E3_V2_VERIFICATION.md`; R outputs `E3_R_OUTPUTS.txt`, `E3_R_OUTPUTS_CORRECTED.txt`; 46 .R block files + logs in `runs/`; data CSVs `runs/dropout_dev.csv`, `runs/dropout_sealed.csv`; `fills.json` + `make_fills.py` (fill values).
- **E4:** audit `E4_DRAFT_AUDIT.md`; verification `E4_V2_VERIFICATION.md` (at `e4-browser/` level, not `draft/`); R outputs `E4_R_OUTPUTS.txt`, `runs/E4_R_RUN.log`, `runs/study_time_outputs.txt`, `runs/study_time_outputs_v2.txt`, `runs/v2_check/E4_R_RUN_V2.log`; 61 .R block files across `runs/blocks/` and `runs/v2_check/blocks/` (v2_check is a full second copy of the block set); data CSVs `runs/engagement.csv`, `runs/wellbeing_items.csv` (+ copies under `runs/v2_check/`). Note: E4 v2 header contains a duplicated sentence ('The live site (v11.33) stays frozen and untouched.' twice).

## 7. Top-level survey — `~/workspace/flippedstat/website_rebuild/`

| Directory | Contents (summary) |
|---|---|
| `build/` | Frozen-site build tooling: standalone HTML builds v11.29–v11.33 (`FlippedStat_v11.33_standalone.html` is the frozen source); ~30 versioned builders `build_v115.py` … `build_v11323.py` (`build_v11321.py`, `build_v11323.py`); audit/measurement scripts (`axe_audit.py`, `dom_diff.py`, `number_check.py`, `perf_measure.py`, `jargon_measure.py`, `fsq_linter.py`, `sweep_obsolete.py`, `webr_smoke.py`, `verify_site.js`, `verify_all_routes.js`, `test_section10*.py`); layer builders (`make_fs133.py`, `fs131–fs134_layer.html`, `fs133_videos.json`); backup/restore (`make_backup.py`, `make_essentials_backup.py`, `restore_bundle.py`); sentence extractors per week range (`extract_sentences_w01_w02.py` … `extract_sentences_e3_e5.py`, `extract_sentences_c2c4_nonlesson.py`); `generate_stage2_decks.py`. No README in `build/`. |
| `tools/` | Minimal: only `quiz_linter.py` (+ `__pycache__`). No README. |
| `backup/` | Versioned essentials bundles only: `FlippedStat_essentials_v11.29.zip` … `v11.32.3.zip` (7 zips) each with a `_bundle.txt` manifest. No v11.33 bundle here. |
| `audit/` | Large pre-rewrite audit corpus (~150 files): strand audits A/B/C (`audit_strand*.py`, `strand*_findings.md`, `strand*_issues.csv`), FSQ rounds (`fsq_*`), number-check logs v11.16–v11.31, section-10 test logs, jamovi measurement, Perplexity claim tables, week reviews/edits (`week5_review.md` … `week14_review.md`, `week*_edits.py`), elective reviews (`electiveE1_review.md` … `electiveE5_review.md` — E5 files here are pre-rewrite audit artefacts, outside this job's scope), `sitewide_consistency_review.md`, `AUDIT_REPORT_v11.5-dev.md`, `study_time.py`/`study_time_register.csv`, `crosswalk_website_slides.csv`. `audit/stage2/` and `audit/deeprewrite/` subdirectories not itemised. |
| `video_url_patch/` | `README.md`, `patch_video_urls.py`, `dry_run_report.json` — a small, self-contained patch tool. |
| Top-level files | `AUDIT.md`, `CHANGELOG.md` (101,874 bytes), `COPILOT_INSTRUCTION_MANUAL.md`, `FINAL_SUMMARY.md`, `MORNING_REPORT.md`, `PROJECT_MEMORY.md` (64,297 bytes). `scratch_v11323/` directory also present (not surveyed in detail). |

## 8. Local GitHub repo clone (TDLEG-FlippedStat)

**No local clone of the TDLEG-FlippedStat GitHub repo was found under `~/workspace`.** What exists:
- `~/workspace/flippedstat/fs_slides/` is a git repo (branch `master`, **no remote configured** — `git remote -v` returns nothing), last 3 commits: `a60de16` (2026-12-10, 'v1.4 Weeks4-5'), `8f6a652` (2026-12-10, 'v1.4 pilots 3.3 8.5 9.7 + v1.3 W1-W3'), `9f9e275` (2026-12-10, 'v1.3 pilots + W5-W7 enhance'). It is a slides repo, not the website repo, and has no TDLEG remote.
- `~/workspace/flippedstat/github_pages_v11321/`, `github_pages_v11322/`, `github_pages_v11323/`, `github_slides_v11322/`, `github_assets_v1131/`, `github_videos_v11321/` etc. are **snapshot-sync directories** (with `.muse-github-snapshot-sync.json` manifests naming repo `TDLEG-FlippedStat`), not git clones — no `.git` inside them was found. Read-only git commands only were used; no fetch/push.

## 9. Open questions (for the parent / Kan — nothing fixed)

1. **W7 canonical vs verification gap.** The task names `W7_CORRECTED_v3.md` and it is the latest file, but no audit/verification file names or hashes it — `W7_FINALISED_AUDIT.md` covers only FINALISED_v2. Is CORRECTED_v3 accepted as canonical on the strength of its header ('audit: PASS, C1 applied'), or does it need its own verification note?
2. **W8 canonical conflict.** The task names `W8_CORRECTED_v2.md`, but `W8_v3.md` (08:54, 16 Dec — 56 min later, +7,043 bytes, Python Route panels inserted) is later and higher-versioned, and `W9_V4_VERIFICATION.md` verifies its changed passages. Is W8_v3 the canonical W8 file, superseding CORRECTED_v2? (Same pattern as W7: the audit covers the earlier file only.)
3. **Stale 'Draft v1' headers in W11–W14 FINALISED_v2 files.** All four files are named `*_FINAL*ISED_v2.md`, their verification notes confirm the v2 hashes, but each file's own header line still reads 'Status: DRAFT v1' (copied from the v1 draft and never updated). Cosmetic header fix, or leave as-is for the consistency pass to decide?
4. **E1 v2 changed after verification.** `E1_FINALISED_v2.md` on disk (196,443 bytes, `9d5dbcc2…`, mtime 16 Dec 15:40) does not match `E1_V2_VERIFICATION.md` (15:11), which records 196,036 bytes, `2f8e6a93…` (+407 bytes, ~29 min later). What was changed in that window, and does E1 need re-verification? No other unit shows this mismatch.
5. **No compile note for the 46-topic build.** `compiled/COMPILE_NOTE.md` documents only the 45-topic build; the canonical 46-topic HTML (8,436,075 bytes, 16 Dec 02:31) has no corresponding note stating its topic list / exclusions (e.g. whether 6.1 is now included). Confirm the 46th topic and that the build is the intended W1–W6 canonical.
6. **Missing `*_FINAL*ISED_R_OUTPUTS.txt` for W12, W13, W14, E1, E4.** W10 and W11 have a dedicated finalised-R-outputs file; W12–W14, E1 and E4 have only the draft-stage `*_R_OUTPUTS.txt` (W12 additionally has the 12.6c fresh re-run; E4 has run logs + a v2_check re-run). Is the draft-stage R-outputs file the authoritative record for these units, or is a finalised outputs file missing?
7. **E2 has three R-outputs variants** (`E2_R_OUTPUTS.txt`, `E2_R_OUTPUTS_SEED2483.txt`, `E2_R_OUTPUTS_V2.txt`) with no statement of which is authoritative for the v2 text. Same question in smaller form for E3 (`E3_R_OUTPUTS.txt` vs `E3_R_OUTPUTS_CORRECTED.txt`).
8. **E4 verification file location.** `E4_V2_VERIFICATION.md` is at `e4-browser/` level while every other unit's verification file is in `draft/`. Placement only — confirm it is intentional or move it in a later tidy-up (not done here).
9. **W9 v2/v3 superseded files retained.** `W9_FINALISED_v2.md` and `v3.md` remain alongside v4; v3 is the audited file, v4 the verified one. No conflict (versions are explicit), but the consistency pass should confirm v2/v3 are kept deliberately as history.
10. **E4 v2 duplicated sentence.** The header of `E4_FINALISED_v2.md` repeats 'The live site (v11.33) stays frozen and untouched.' twice in one paragraph. Trivial; flagged for the fix pass, not fixed here.

---
*End of inventory. 495 files hashed; no files modified.*
