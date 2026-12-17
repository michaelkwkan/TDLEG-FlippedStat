# Consistency Audit — Electives E1–E2 (Muse-only, read-only)

**Date:** 2026-12-17 (HKT). **Auditor:** consistency-audit subagent (Muse-only job, Kan's instruction 2026-12-17 ~15:05 HKT).
**Scope:** E1 and E2 ONLY. No file was modified; R re-runs were executed in `/tmp/audit_e1e2/` against copies of the data files, so no workspace file was touched.
**Basis:** `~/workspace/flippedstat/website_rebuild/rewrite/consistency-2026-12-17/INVENTORY.md` §9 (open questions Q4, Q6, Q7) read first.

## 0. Files checked and hash verification

| File | Bytes | SHA-256 (as found) | Matches |
|---|---|---|---|
| `e1-browser/draft/E1_FINALISED_v2.md` | 196,443 | `9d5dbcc20de5b7ffcd90e741d4f6fc64cf7161a54dd9cd7d438e0399f4528325` | INVENTORY §1 ✓; **not** `E1_V2_VERIFICATION.md` (196,036, `2f8e6a93…`) — see §1 |
| `e2-browser/draft/E2_FINALISED_v2.md` | 170,053 | `7faab7c55afaac806d5b383f9727533bb0c1fe2b4d87e5b524498b564cccfb20` | INVENTORY §1 ✓; `E2_V2_VERIFICATION.md` ✓ |
| `e1-browser/E1_DRAFT_AUDIT.md` | 25,710 | `55c9b3ae…` | INVENTORY §3 ✓ |
| `e1-browser/E1_R_OUTPUTS.txt` | 27,533 | `696ef684…` | INVENTORY §3 ✓ |
| `e1-browser/draft/E1_V2_VERIFICATION.md` | 6,349 | `b3b150f6…` | INVENTORY §3 ✓ |
| `e2-browser/E2_DRAFT_AUDIT.md` | 43,390 | `59fc9f30…` | INVENTORY §3 ✓ |
| `e2-browser/E2_R_OUTPUTS.txt` | 32,682 | `85bcf19e…` | INVENTORY §3 ✓ |
| `e2-browser/E2_R_OUTPUTS_SEED2483.txt` | 31,190 | `a0a3c832…` | INVENTORY §3 ✓ |
| `e2-browser/E2_R_OUTPUTS_V2.txt` | 31,197 | `92665075…` | INVENTORY §3 ✓ |
| `e2-browser/draft/E2_V2_VERIFICATION.md` | 10,283 | `17145dce…` | INVENTORY §3 ✓ |
| `e2-browser/course_completion.csv` (+ `runs/course_completion_seed2483.csv`) | 3,442 | `719f84d9…` (both) | `E2_V2_VERIFICATION.md` ✓ |
| Cross-checks only (not in scope): `w10-browser/W10_R_OUTPUTS.txt` (10.2-d), `w11-browser/W11_R_OUTPUTS.txt` (11.1-a/b), `w11-browser/draft/W11_FINALISED_R_OUTPUTS.txt` (11.4-a), `w10-browser/runs/sleep_diary.csv`, `w11-browser/runs/sleep_diary_plus.csv` | — | — | used to verify the E1.4.2 diary fit |

## 1. E1 header patch — VERIFIED exactly as claimed

The on-disk E1 v2 (196,443 bytes, mtime 2026-12-16 15:40) is 407 bytes larger than the verified version (196,036 bytes, 15:11). The difference is **exactly** the added Part E row E-13 (line 2360), which measures **407 bytes including its newline**. Title/status swaps are length-neutral (`DRAFT v1` → `FINAL v2`, 8 chars each):

- Line 1: `# FlippedStat v12.x — Elective E1 FINAL v2: Research Design: Experiments, Surveys and Robust Comparisons`
- Line 4: `**Status:** FINAL v2. Not for publication. …`
- Line 2360 (E-13): records the chapter-plan resend **and** states the title/status correction itself.
- Only remaining `Draft v1` / `DRAFT v1` string in the file is inside that E-13 row (1 hit). Zero `Draft v1` elsewhere; `jamovi` 0 hits; `125.75` 0 hits; `−8.90` 0 hits; TODO/XXX/TBD/FIXME 0 hits.
- v1's title (`Elective E1 Draft v1`) and status (`Status: DRAFT v1`, line 4 of `draft_E1_v1.md`) confirm the before-state. **No lesson-content change is visible or claimed beyond the header + E-13 row.** INVENTORY Q4 is answered: no E1 re-verification is needed on this point (the R/content verification below was in any case re-run independently).

## 2. R re-runs (this audit, system R 4.3.3, `/usr/bin/Rscript`)

System R is present again (R 4.3.3, 2024-02-29) and **MASS and nnet are installed** — unlike the local extraction used for the v2 verifications. Blocks were extracted verbatim from the finalised files and run with the program supplied on stdin (`Rscript --vanilla -`); E1 blocks ran in fresh sessions from a `/tmp` copy of `e1-browser/runs/`; E2 blocks ran in study order in one session from a `/tmp` copy holding `course_completion.csv`.

| Unit | Blocks | Exit | vs recorded outputs |
|---|---|---|---|
| E1 | 24/24 | 0, 0 warnings | **Byte-identical** to `E1_R_OUTPUTS.txt` for all 24 blocks |
| E2 | 27/27 | 0 (session exit 0) | **23/27 byte-identical** to `E2_R_OUTPUTS_V2.txt`; 4 differ only as below |

E2 differences (all caused by MASS/nnet now being present, none changing a lesson number):

- **E2.7-a:** the `exp(confint(fit))` profile-CI line now **runs** instead of erroring with `package 'MASS' must be installed`. Profile CIs computed in this audit: intercept (0.0206, 0.0792); sessions **(1.2246, 1.3534)**; group B **(0.6726, 1.7975)**. These agree with the Wald CIs the lesson uses (1.222–1.350; 0.673–1.794) to 2 dp. **C6 is now closable with these values** (see defect M4).
- **E2.11-c:** guarded negative-binomial cross-check now prints `RR_nb 1.763, theta 0.648` (a different model from the Poisson offset RR 1.666; lesson does not cite it).
- **E2.12-a:** guarded `polr` cross-check now prints `2.09602`, agreeing with the lesson's common OR 2.096.
- **E2.12-b:** guarded `multinom` cross-check now prints bus 0.9166, minibus 1.2222, walk **9.1631** vs the lesson's closed-form RRRs 0.917 / 1.222 / **9.167** — agreement to 2 dp; the walk value differs at the 3rd dp (0.04%, fitting-algorithm difference on a cross-check the lesson does not cite).
- Expected warnings only, as recorded: χ²-approximation warnings (E2.5-b, E2.5-c) and glm separation warnings (E2.9-b).

## 3. Content — numbers traceable to R

### E1 — PASS on all briefed items

- **E1.4.2 parenthood panel (restored Extension, lines 621–656):** verified word-for-word against W10 10.2-d and W11 11.4-a/11.1-b. W10 gives intercept **112.8322**, slope **−8.7099** (SE 0.4837, t −18.01), r = −0.876, R² = 0.7679, slope 95% CI (−9.6698, −7.7501); W11 11.4-a re-confirms slope −8.709949 (SE 0.4836858) on the regenerated diary. The panel states `ŷ = 112.83 − 8.71 × sleep (r = −0.876, R² = 0.768; slope SE 0.484, 95% CI −9.67 to −7.75)` and `2 × 8.71 = 17.4 tiredness points` — all correct roundings. Screen fade: W11 11.1-b gives screen-alone 0.1875 (p = 1.7238e-06) and adjusted 0.01014 (p = 0.662); panel states `0.188 (p = 1.7e-06)` → `0.010 (p = 0.66)` ✓. Seeds 1012 / 1111 as stated ✓.
- **Parenthood numbers 125.75 / −8.90:** 0 hits in the whole file ✓. Chico `6.43`: 2 hits, both in Part 0 records (lines 58, 78), never as a lesson number ✓. AFL: Part 0 records only ✓.
- **C3 r_unstable:** lesson E1.9.1 states r = **−0.49** (line 1296); OUTPUT E1.9-a gives −0.4949 ✓; plan's 0.18 appears only in Part E E-12 as non-reproducing ✓.
- **C6 power/peeking:** lesson E1.7.1 states simulated power **79.1% / 80.3% / 50.7%** (n = 99/100/50) ✓; E1.6.3 states peeking **5.5% vs 18.9%** (2,000 studies, seed 1603) ✓; Monte Carlo SE √(0.8×0.2/2000) ≈ 0.009 ✓. Source figures 79.2%/81.8% and 5%/18.7% appear only in Part E E-12 ✓.
- **C2 effective n 6.1:** used consistently (Part 0, E1.15.1, Part E E-4); unrounded R values ICC 0.6227, DEFF 6.60, eff n 6.06 in OUTPUT E1.15-a ✓. **C4** signed-rank label present (OUTPUT E1.12-c: "normal approximation, ties") ✓. **C5** stent question restored in E1.2.6 (lines 403–404, answer as verified against the source) ✓.
- **Spot-checked fills (§8 of the audit):** E1.3.1 means 55.64/43.92 and 48.73/50.71 ✓; E1.5.1 cell means 58.80/62.74, 63.46/64.12, 66.00/72.70 ✓; E1.6.1 paired t 1.615, SD 2.64, t(19) 2.73, CI (0.38, 2.85), Welch CI (−2.54, 5.77), 3.4× ✓; E1.9.1 r 0.98 / −0.49 ✓; E1.12.2 KW χ² 6.49, p 0.039, medians 3/3/4, V = 6, p = 0.032 ✓.
- **Module/numbering:** E1 is Module 6, Topics 1–16 of 25, all 16 topic headers present (lines 133–2110); 39 `###` subtopic headings + 4 Extension subtopics (E1.4.2, E1.6.2, E1.10.2, E1.11.3) = 43 subtopics ✓. "Module 8 post-check" in the study-order line is the preceding unit's post-check (handover 14.6 → E1.1), not a module error.
- **Study time:** headers 60/140/100/55/120/100/65/120/105/65/65/115/70/65/70/80 sum to **1,395 min** ✓; register 693 min stated alongside in Part B ✓.
- **Draws:** E1.1 and E1.16 are fixed sourced 10-item checks (seeds 213/267 per Part 0.E/E-6); Q1–Q8 are new E1-topic items in E1.16, Q9/Q10 the fixed refusal items identical in both ✓. No pool figures used as live claims (the "90 items in 23 topics" / "39 items in 14 topics" strings occur only in the Part 0.E record line 77) ✓. WHO 2023 64% stays labelled invented (H5) in E1.14.2 ✓.

### E2 — PASS on all briefed items, with one lesson-text comparison noted (M5)

- **Seed-2483 spine used everywhere in lesson text:** intercept −3.18 (SE 0.343); sessions 0.250 (SE 0.025, OR 1.28, CI 1.22–1.35); group B 0.094 (SE 0.250, OR 1.10, CI 0.67–1.79); deviance 537.6 → 392.6; LR χ² 145.0 (2 df); McFadden 0.27; confusion TP 108 / FP 46 / FN 51 / TN 195; AUC 0.833; t = 0.2 sens 0.918 / spec 0.560; profiles A 0.127/0.338/0.457/0.641/0.862, B 0.138/0.359/0.481/0.662/0.873; η_A −1.925 (5 sessions), −0.172 (12 sessions) — verified in Part 0, E2.7.2 table (lines 1025–1027), E2.8.1 (lines 1179–1181), E2.9.1, E2.10.2, E2.13.1 and all OUTPUT lines ✓.
- **Old spine:** −3.11 / 0.251 / 1.29 / 0.108 / 1.11 / 389.8 / 147.8 / FP 47 / TN 194 / 0.14/0.15 / 0.48 / −1.855 / −0.098 / 0.68–1.82 occur **only** in Part 0 records (lines 70, 96), Part E rows 2463/2472/2473 (explicit before→after records), and one lesson-text comparison (line 1539, M5). No old value is used as a lesson figure anywhere else ✓.
- **E-2 AGPP:** corrected χ² **12.03**, p = **0.0005226** (OUTPUT E2.5-e; lesson line 785 states p = 0.0005226, "plan: 0.00052") ✓.
- **E2.6.2:** crude **4.267**, MH **4.4375** (CI 2.188–9.001) in OUTPUT E2.6-b and lesson lines 914–915 ✓; source 3.50/4.16 recorded as non-reproducing in Part 0 (line 108) and Part E only ✓.
- **Module/numbering:** E2 is Module 9, Topics 1–15 of 56 — all 15 topic headers verified (lines 130–2138); the plan's wrong "Topics 17–31" is recorded in Part E only ✓. E2.15 closes "▶ E3.1" ✓; E2.1 opens "◀ E1.16 Post-Check and Memo" ✓.
- **Study time:** topic headers 60/60/145/60/70/75/110/50/95/125/75/75/55/45/75 sum to **1,175 min** ✓; subtopic minutes sum to 1,025 + 150 = 1,175 ✓; register 586 min recorded as not reconciled ✓.
- **Draws:** E2.15 Q1–Q5 and Q8 are verbatim copies of the cited Quick Checks (verified line by line: Q1 = line 2054, Q2 = 1945, Q3 = 2125, Q4 = 1042, Q5 = 1520, Q8 = 1190). **Q6 and Q7 are not verbatim** — see M2. Q9/Q10 are the fixed refusal items, identical to E1.1/E1.16 ✓. E2.1 is a fixed sourced 10-item check (Draw 1, seed 214) ✓. No pool figures as live claims ✓.

### Word counts (recounts by this audit)

- **E1 Part B table:** core 25,232 / Extension 2,053 / total 27,285. My recount (whitespace split per TOPIC markers, `<details>` answers excluded, EXT blocks separated) gives core 25,713 (+1.9% method noise: heading/breadcrumb/Reading/study-time lines counted differently) and Extension 2,196 — the +143 difference is exactly the restored E-2 panel, see M1. Study-time basis is unaffected (Extensions carry 0 min).
- **E2 Part B.3:** core 19,299 total. My recount with all blockquote boxes stripped gives 19,854 (+2.9% method noise); per-topic diffs +11 to +80, consistent with heading-line treatment. No defect.
- **Brief-figure correction (not a file defect):** the task brief's "60,194 rendered words" for E1 is Part B's **Source words** total, not the draft's rendered words (draft total 27,285). The brief's "45,044 rendered words" for E2 appears **nowhere** in the E2 file (core 19,299; whole-file whitespace split 28,051; Part A 25,325). Both brief figures should be corrected by the parent.

## 4. Style

- One author voice; British English (no American spellings in lesson text — the only "Center" hits are the proper noun "Pew Research Center"); Title Case topic titles throughout, with one inconsistency (M3).
- HK contexts: E1 — Hong Kong household-survey stratification (line 1460), HK$ survey-sizing widget (line 1515), four-classroom HK school framing; E2 — HK$ discount example (E2.3.2), MTR/bus/minibus/walk mode data (E2.12-b), HK gym-members refusal item (Q9). HK-first holds.
- No audit-note language in Part A of either file (0 hits for "Muse to" / "audit note" / "Part E" / "Part 0" inside Part A). No flag markers in lesson text.
- E1 "TO BE EXECUTED": 6 hits, all Excel instruction lines (E1.4-a, E1.5-a, E1.6-a, E1.11-a, E1.12-c, E1.15-b) — the accepted W11–W13 convention. E2: 0 hits; all 27 OUTPUT lines carry executed summaries.

## 5. Coding

- E1: 24 R blocks, all base R, all pass (this audit + recorded). E2: 27 R blocks, base R except guarded optional MASS/nnet cross-checks (E2.11-c, E2.12-a, E2.12-b) which now produce output on a full R install — values consistent, see §2.
- `jamovi`: 0 hits in both files (whole file, including records) ✓. No invented values found; every lesson number checked traces to an R output or a labelled synthetic/banner-stated dataset.

## 6. Archiving

- **E2 R-outputs authority (INVENTORY Q7 — resolved by this audit):** `E2_R_OUTPUTS_V2.txt` is authoritative — it is the re-run from the finalised v2 file against the promoted `course_completion.csv`, 26/27 OK (the one error being the E2.7-a profile-CI line, now runnable — see §2). `E2_R_OUTPUTS_SEED2483.txt` differs from it only in header (source file name, working directory `runs/` vs `.`, elapsed time) and one code comment (`# D-1: confirm name and path` → `# data file: seed 2483 (see Part C)`); all 27 block outputs are otherwise identical. `E2_R_OUTPUTS.txt` is the superseded v1 run (19/27, the 8 D-1 errors) and should be treated as history. **No file states this explicitly** — recommend a one-line authority note (see M7/observations).
- **E1 (INVENTORY Q6):** no dedicated `E1_FINALISED_R_OUTPUTS.txt` exists; `E1_R_OUTPUTS.txt` is the audit-stage file. The v2 verification re-ran all 24 blocks with identical outputs but saved no separate v2 outputs file. My independent re-run confirms byte-identical outputs, so this is a naming/archiving gap only.
- File naming is otherwise consistent (`*_FINAL*ISED_v2.md`, `*_V2_VERIFICATION.md`, `*_DRAFT_AUDIT.md`, `*_R_OUTPUTS*.txt`); E2's Part 0.A row 3 already records the patched E1 hash (196,443 / `9d5dbcc2…`) ✓.

## 7. Referencing

Independently verified by web search in this audit (exact details as cited):

| Citation as cited | Verdict |
|---|---|
| Hurlbert (1984), *Ecol. Monogr.* 54(2): 187–211, doi 10.2307/1942661 | VERIFIED |
| Kohavi et al. (2009), *Data Min. Knowl. Disc.* 18(1): 140–181, doi 10.1007/s10618-008-0114-1 | VERIFIED |
| Sullivan & Artino (2013), *J. Grad. Med. Educ.* 5(4): 541–542 | VERIFIED by the E1 audit (doi 10.4300/JGME-5-4-18, PMID 24454995); not re-searched here |
| Kerby (2014), *Comprehensive Psychology* 3: 1, doi 10.2466/11.IT.3.1 | VERIFIED (2014/vol. 3 form correct; the "2015, vol. 4" form in one secondary source is the outlier, as the audit noted) |
| Nosek et al. (2018), *PNAS* 115(11): 2600–2606, doi 10.1073/pnas.1708274114 | VERIFIED |
| Chan et al. (2013), SPIRIT 2013, *Ann. Intern. Med.* 158(3): 200–207, doi 10.7326/0003-4819-158-3-201302050-00583 | VERIFIED |
| Cook & Sackett (1995), *BMJ* 310(6977): 452–454, doi 10.1136/bmj.310.6977.452 | VERIFIED |
| Doll & Hill (1950), *BMJ* 2(4682): 739–748, doi 10.1136/bmj.2.4682.739 | VERIFIED |
| Bickel, Hammel & O'Connell (1975), *Science* 187(4175): 398–404, doi 10.1126/science.187.4175.398 | VERIFIED |
| Bertrand & Mullainathan (2004), *Am. Econ. Rev.* 94(4): 991–1013 | VERIFIED (also confirms the lesson's "4,870 résumés" and 9.65% vs 6.45% callback rates) |
| Heinze & Schemper (2002), *Stat. Med.* 21(16): 2409–2419, doi 10.1002/sim.1047 | VERIFIED |
| Altman & Bland (1994), *BMJ* 309: 188 | VERIFIED by the E2 audit; not re-searched here |
| Diez, Barr & Çetinkaya-Rundel (2019), OpenIntro Statistics 4th ed., CC BY-SA 3.0 | VERIFIED by the E1 audit; not re-searched here |

No invented citations found. Web guides (Pew, PSU STAT 503/504/506, UN 2008, Price et al., BMJ Statistics Notes, OSE Ch. 18) are cited by title only — no invented URLs or page numbers. OIS 4e / IMS 2e section references (OIS §1.2, §1.3.4, §1.4, §6.2, §6.4, §7.2, §7.4, §7.5, §9.5, §9.5.3, §9.5.4; IMS §2.2.1, §3.2, §9.2) were verified against the textbook texts by the audits; the PSU STAT 504 Lesson 5 title was verified by course structure only (audit §7) — carried, not re-verified here.

**Licences / LSJ attribution:** E1 carries CC BY-SA attribution for its OIS adaptations **in lesson text** as the licence requires — lines 318 (§1.4/§1.4.1), 388 (§1.4.2), 1067 (§7.4), 1456 (§1.3.5), each "adapted and rewritten for FlippedStat from OpenIntro Statistics 4e (CC BY-SA 3.0) … This adaptation: CC BY-SA 4.0", plus line 114 "OIS 4e (CC BY-SA 3.0)". For the excluded textbook (LSJ/jamovi): **no attribution note exists in Part E or chapter notes of either file.** The recorded handling is Decision C, "replaced, not credited" (E1 line 41: "no excluded-textbook material anywhere, and the workbench rebuilt in R"; E2 line 55: the two E2.5 LSR credit lines dropped, E2.5 R "rewritten from scratch", "the excluded textbook's name appears nowhere in this file"). The audits assert no excluded-textbook material remains. Whether that handling also covers any residual LSJ-derived *structure* (e.g. E2.5's Fisher/McNemar sections mirroring LSJ §10.6/§10.7 in placement, though rewritten) is undecided — see M7.

## 8. Defect table

Severity: Critical = wrong lesson number / unverifiable spine / invented citation; Major = material inconsistency a student would act on; Minor = record/wording/cosmetic, fixable in a small pass.

| # | Location | Defect | Evidence | Severity | Recommended fix |
|---|---|---|---|---|---|
| M1 | E1 Part B, line 2226 (E1.4 row) and line 2239 (E1 totals) | Extension word count stale after the v2 E-2 restoration: E1.4 Extension recorded as 612, but the EXT block in the file is 755 words; the 142-word restored "Recompute" panel (line 650) sits inside it and was never counted. E1 totals understate Extension by ~142 (2,053 → ~2,195; total 27,285 → ~27,427). | EXT block (lines 620–657) = 755 words; panel line 650 alone = 142 words; 755 − 142 = 613 ≈ recorded 612 (pre-restoration figure). Core counts otherwise within method noise (+1.9%). | Minor | Recompute Part B with st.py and update the E1.4 Extension cell and E1 totals; study-time headers unaffected (Extensions carry 0 min). |
| M2 | E2.15.1, lines 2173, 2184–2185; E2 Part 0.F-9/F-10 (line 62) and Part E | E2.15 Q6 and Q7 are **not** verbatim copies of the cited Quick Checks, although the post-check intro (line 2173) and the F-9/F-10 record claim "Q1–Q8 are all verbatim E2 Quick Checks". Q6 option 1: post-check "equal sizes of the strata" vs source (line 931) "equal stratum sizes". Q7 option 2: post-check "all four cells of the table" vs source (line 795) "all four cells". Substantively identical; the verbatim claim is inaccurate for 2 of 8. | Line 931 vs 2184; line 795 vs 2185. Q1–Q5, Q8 verified verbatim (lines 2054/1945/2125/1042/1520/1190 vs 2179–2183/2186). | Minor | Align the two options to the source wording, or soften the claim to "repeated with only wording of two options adjusted". |
| M3 | E1.1 header (line 131) vs E2.1 header (line 128); E1 line 2111 | Title Case inconsistency for the pre-check title: E1 uses "Pre-Check: Readiness **from** the Core (Formative)" (lowercase "from", standard title case) while E2 uses "Pre-Check: Readiness **From** the Core". E1's own nav line 2111 ("▶ E2.1 Pre-Check: Readiness from the Core") disagrees with E2's header. | Line 131 vs line 128; line 2111. | Minor | Pick one capitalisation ("from" per standard title case, or "From" per the E2 form) and apply in both files and the nav line. |
| M4 | E2.7-a OUTPUT line (line 964); E2 Part C / E-6 record of C6 | The OUTPUT line records profile CIs as "NOT run — MASS absent in this environment (C6); Wald CIs govern the lesson". System R 4.3.3 now **has** MASS (verified this audit), and the profile CIs were computed: sessions (1.225, 1.353), group B (0.673, 1.797), intercept (0.021, 0.079) — agreeing with the Wald CIs to 2 dp. The record is stale, not a lesson error; no lesson number changes. The same staleness affects the audit's claim that the E2.11-c/12-a/12-b guarded cross-checks "produce no output" — on a full R install they now print NB RR 1.763/θ 0.648, polr OR 2.09602, multinom 0.917/1.222/9.163 (walk 9.163 vs lesson 9.167, 0.04%). | This audit's re-run (§2); E2_R_OUTPUTS_V2.txt lines 355–356 (recorded MASS error) vs this audit's E2.7-a segment. | Minor | Close C6 in Part C/Part E with the profile CIs above; optionally update the E2.7-a OUTPUT line to record them. No lesson-text change needed. |
| M5 | E2 lesson text, line 1539 | The only old-spine figure surviving in E2 lesson text: "AUC = 0.833 (the source stated 0.836, to be compared)". It is an explicit, labelled comparison, not a used value — but the brief's "the old spine must not survive anywhere" is not literally met. | Line 1539; all other old-spine values are confined to Part 0 (lines 70, 96) and Part E (rows 2463, 2472, 2473). | Minor | Leave as is (deliberate comparison, consistent with the E1 pattern of naming source figures) or move the comparison to Part E. Kan's call; no number changes either way. |
| M6 | E1 end line, line 2363 | End marker carried over verbatim from v1: "**Draft complete: all sixteen topics, E1.1 to E1.16, in study order. Not cut off.**" E2's end line reads "End of FINAL v2". Cosmetic inconsistency in a FINAL v2 file. | Line 2363; identical line in `draft_E1_v1.md`; E2 line 2483. | Minor | Change to "End of FINAL v2. All sixteen topics finalised, E1.1 to E1.16. Output was not cut off." (or leave; it reads as a completeness marker, not a version claim). |
| M7 | E1 Part E / E2 Part E (no row exists) | **No LSJ attribution note in Part E or chapter notes.** Dropping the jamovi/LSJ credits is handled only by Decision C "replaced, not credited" (E1 line 41; E2 line 55). If any LSJ-derived *structure* is retained (e.g. E2.5's Fisher/McNemar sections mirroring LSJ §10.6/§10.7 in placement, though rewritten from scratch), CC BY-SA attribution may still be owed; the audits assert no excluded-textbook material remains, but no Part E row records that judgement for the structure question. | Grep: "LSJ" / "Navarro" / "Learning Statistics" = 0 hits in both files; E1 line 41, E2 line 55. OIS CC BY-SA credits present in E1 lesson text (lines 318, 388, 1067, 1456). | Minor (open question) | Kan to confirm whether Decision C's "replaced, not credited" stands for structure as well as text/data; if not, add a Part E attribution note (never in lesson text). Do not invent an attribution in the meantime. |

**Counts: Critical 0 · Major 0 · Minor 7.**

## 9. Open questions / observations for the parent (not defects)

1. **INVENTORY Q4 (E1 post-verification change) — answered:** the +407 bytes are exactly the E-13 row; title/status swaps are length-neutral; no lesson content changed. No re-verification needed.
2. **INVENTORY Q6 (missing `*_FINAL*ISED_R_OUTPUTS.txt` for E1) — stands as an archiving gap only:** `E1_R_OUTPUTS.txt` is the audit-stage file; the v2 re-run outputs were not saved separately. Values confirmed identical by this audit's independent re-run.
3. **INVENTORY Q7 (E2's three R-outputs variants) — resolved:** `E2_R_OUTPUTS_V2.txt` is authoritative; `E2_R_OUTPUTS.txt` is superseded v1 history; `E2_R_OUTPUTS_SEED2483.txt` is value-identical to V2. Recommend a one-line authority note in Part C or the E2 folder so the next reader does not have to re-derive this.
4. **Brief figures to correct:** E1 "60,194 rendered words" is Part B's Source-words total (draft total 27,285); E2 "45,044 rendered words" appears nowhere in the file (core 19,299).
5. **C6 (E2.7-a profile CIs) is now closable** with the values in §2/M4, because system R has MASS again. The v2 verification's "MASS absent" record describes its environment, not the current one.
6. **E2.13 contract reframe (C3) and E2.15 closing line (C4)** verified present as described in `E2_V2_VERIFICATION.md`; not re-checked line by line in this audit beyond the closing line naming "Predictive Modelling and Machine Learning" (verified present in E2.15).

## 10. Verdict

**E1 and E2 pass consistency audit with 7 minor defects, no major or critical findings.** All briefed content checks hold: the E1.4.2 diary panel matches W10/W11 exactly; the deleted parenthood numbers appear nowhere; Chico/AFL deletions hold; C3/C6 R values are used in the lesson; the E2 seed-2483 spine is used everywhere with the old spine confined to records (plus one labelled lesson-text comparison); AGPP χ² 12.03 / p = 0.00052 and E2.6.2 crude 4.267 / MH 4.4375 are correct; Module 6 / Topics 1–16 of 25 and Module 9 / Topics 1–15 of 56 are exact; study-time headers sum to 1,395 and 1,175 min; all 24 E1 and 27 E2 R blocks pass on system R 4.3.3 (with the E2.7-a profile-CI line now runnable and agreeing with the Wald CIs); zero jamovi in either file; all 13 named journal citations verified real with correct details (10 re-verified by web search in this audit, 3 carried from the audits as noted in §7).
