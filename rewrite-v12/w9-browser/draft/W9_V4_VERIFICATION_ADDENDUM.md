# Week 9 FINALISED v4 — Verification Addendum (post-verification bytes)

**Date:** 17 December 2026. **Author:** Muse (fix pass; no Copilot involvement).
**Purpose:** close audit finding M2 (`AUDIT_W7-W9.md`): the file on disk differed from the
byte-version `W9_V4_VERIFICATION.md` covers. This addendum names the current hash, describes
exactly what the post-verification bytes are, and confirms the F1–F6 evidence still holds.
**The verification file itself is not edited:** its recorded hash
`e092cfbc39a21d2daed7eff36f294f1e05ad2f8bef652c2dea793841aeb78075` stands as the hash of the
version verified on 16 December 2026.

## 1. Byte history

| State | Bytes | SHA-256 |
|---|---|---|
| Verified 16 Dec 2026 (`W9_V4_VERIFICATION.md` inputs table) | 138,170 | `e092cfbc39a21d2daed7eff36f294f1e05ad2f8bef652c2dea793841aeb78075` |
| On disk before this fix pass (audit M2) | 138,405 | `f143e97741509f57fb6c4265f9d28338b6ab96096f1629d8386031e619b1534f` |
| **Current, after the 17 Dec 2026 fix pass (M1, m3, m4, m6, Part B recount)** | **140,214** | **`a36cdba582b8f4fdb9ff3c4796daf8dabf24172de12d413c512e6e51fcf685e0`** |

Post-verification delta (verified → pre-fix): **+235 bytes**. Fix-pass delta (pre-fix → current):
**+1,809 bytes** (the six executed counterpart outputs, Part B recount, Part 0 annotations,
Part D row, quiz-bank citations — see `FIX_LOG_W7-W9.md`).

## 2. What the +235 post-verification bytes are

Two edits, both applications of the verification's own §5 remaining items. No copy of the
138,170-byte version survives on disk (the only copy of `W9_FINALISED_v4.md` is the current
file; `e092cfbc` appears nowhere else except the verification file and the audit), so the
pre-edit wording below is reconstructed from the verification record's own quotations.

### Edit 1 — Part B reconciliation, line 1264 (verification §5 item 2)

The verification §2 quotes the open question Copilot raised in the Part B reconciliation:
"Muse to confirm the rounding level (per subtopic as in W8, or per topic)". That question
**does not survive** in the current file (grep finds no such text; the only "Muse to confirm"
hit is line 1364, about the W8 anchors, which is unrelated). Line 1264 now reads:

`- I have not adjusted any figure to match. **Resolved by Muse (16 Dec 2026): per-subtopic rounding confirmed, W8 precedent — the headers stand at 785 (815 with the two fixed checks).**`

The annotation itself is 141 characters / 143 bytes (144 bytes with its leading space if read
as a pure append). Because the quoted question is gone, the edit replaced the question rather
than merely appending to the line, so the line-1264 delta is about **+70 bytes**, not +144.

### Edit 2 — Part E row E-1, line 1309 (verification §5 item 1)

The verification §5 item 1 records the bank-count discrepancy as **OPEN, "for Muse to resolve
before the bank is cited anywhere"**, and says Copilot "correctly flagged it in Part E". The
row now reads "**Discrepancies resolved by Muse (16 Dec 2026, no Copilot round needed):** the
48 pooled items span 21 topics as mapped in the candidate file (9.1 and 9.4 have none); 18 of
those 21 are database-backed … so Kan's "18 topics" is the database-backed count and the
candidate's 21 is the mapped count. Thin topics as listed in the candidate: 8.7 has 1 item …;
8.8 has 2 …" — i.e. the discrepancy is now recorded as resolved, with the resolution reasoning.
This is a post-verification change to an appendix/audit-status row, not to lesson text.

### Knock-on: the verification's F4 whole-file grep claim is now stale in one respect

Verification §1 F4 states: 'Grep for "18 topics"/"21 topics" in v4: zero hits.' The phrases
now occur in Part E line 1309 (the E-1 resolution above). The **lesson-text** claim behind F4
— no topic count stated in Part A — still holds: grep over Part A finds zero hits for
"18 topics"/"21 topics". Only the whole-file wording of the grep claim is stale, as a
consequence of Edit 2.

## 3. F1–F6 evidence still holds

All line numbers the verification cites were re-checked in the current file and match exactly:
Part 0 row 0.13 (line 28); 9.1-c output (line 152); 9.7-c output (line 806); bold
"Selecting on the outcome is worse." (line 867); study-time headers 135/105/90/80/210/115/50
(lines 43/191/367/473/580/996/1149); Part B table row (line 1215) and result/reconciliation
lines (1257, 1259); Part C rows (1274); Part D rows (1301–1302); Part G (line 1356);
Part H rows F1/F3/F5 (lines 1384/1386/1388). No line was added or removed before line 1388
in the post-verification edit, and the fix pass likewise changed no line count (all fix-pass
edits are within-line replacements). No lesson-text (Part A) number, R block, or output line
changed in either edit. The F1–F6 verdicts therefore stand on the current bytes
(`a36cdba5…`).

## 4. Open item — residual bytes not attributable to a specific string

The two identified edits account for the bulk of the +235 bytes, but the exact pre-edit
wording of the E-1 row does not survive, so the split cannot be closed byte-for-byte:
under the append reading of the line-1264 edit the residual is ~91 bytes; under the
replacement reading (which the missing question supports) the line-1264 edit is ~+70 bytes
and the E-1 edit carries the rest, with a residual of the same order that cannot be
attributed to any specific string from the surviving records. **This residual is recorded
here as an open item, not papered over.** It can only be closed if a copy of the verified
138,170-byte version is found. What is established: the residual is confined to
within-line changes in appendix text (Part B reconciliation, Part E) — no line was added or
removed, no lesson-text number changed, and the F1–F6 evidence above was re-checked at the
cited lines and holds.
