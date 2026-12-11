#!/usr/bin/env python3
"""
FlippedStat Psychometric Quiz Linter
Audits FSQ_DATA (#assess), FSE_DATA (#m8kit), and FSP_DATA (#placement)
embedded in a FlippedStat standalone HTML build.

Usage:
    python3 quiz_linter.py FlippedStat-v11.30-standalone-HTML.html
"""

import json
import re
import statistics
import sys
from collections import Counter

STUB_PAT = re.compile(
    r"^(none|nothing|correct|reliable|the font|your password|a perfect fit|"
    r"a data error|the data get worse|no validation|always|never|impossible|yes|no)$",
    re.I,
)
ABS_PAT = re.compile(
    r"\b(only|always|never|all|every|none|nothing|guaranteed|proves?|certainly|impossible)\b",
    re.I,
)
HEDGE_PAT = re.compile(r"\b(usually|often|typically|generally|may|might|can|could|tends?|likely|approximately|about|roughly)\b", re.I)
ABBREV_PAT = re.compile(
    r"\b(ACF|PACF|MAE|MAPE|RMSE|IQR|CI|DOI|FDR|ANOVA|OLS|PCA|VIF|ROC|AUC|AIC|BIC|SARIMA)\b"
)


def extract_json_var(html: str, var_name: str):
    pat = re.compile(rf"window\.{var_name}\s*=\s*(\{{.*?\}});", re.S)
    m = pat.search(html)
    if not m:
        return None
    return json.loads(m.group(1))


def lint_item(bank: str, iid: str, stem: str, opts: list, key: int):
    issues = []
    if not isinstance(opts, list) or len(opts) < 3:
        return [("ERROR", "Fewer than 3 options")]
    if not isinstance(key, int) or not (0 <= key < len(opts)):
        return [("ERROR", f"Invalid answer key: {key}")]

    lens = [len(o) for o in opts]
    other_lens = [lens[i] for i in range(len(opts)) if i != key]
    oavg = sum(other_lens) / max(1, len(other_lens))
    ratio = lens[key] / max(1, oavg)
    mm = max(lens) / max(1, min(lens))
    cv = statistics.stdev(lens) / max(1, statistics.mean(lens))

    if ratio > 1.35:
        issues.append(("WARN", f"Length cue: key/distractor ratio = {ratio:.2f}x"))
    if mm >= 3.0 or cv >= 0.45:
        issues.append(("WARN", f"High option-length variance: max/min={mm:.1f}x, CV={cv:.2f}"))

    has_punct = [bool(re.search(r"[;:]", o)) for o in opts]
    if has_punct[key] and sum(has_punct) == 1:
        issues.append(("WARN", "Compound punctuation (;/ :) appears uniquely in keyed option"))

    alpha_opts = [o for o in opts if o and o[0].isalpha()]
    if len(alpha_opts) >= 2:
        uppers = [o[0].isupper() for o in alpha_opts]
        if any(uppers) and not all(uppers):
            issues.append(("INFO", "Inconsistent option capitalisation"))

    for i, o in enumerate(opts):
        if i != key and STUB_PAT.match(o.strip()):
            issues.append(("WARN", f"Weak/stub distractor: {o!r}"))
        if i != key and ABS_PAT.search(o):
            issues.append(("INFO", f"Absolute determiner in distractor: {o!r}"))

    if stem.strip().endswith(("…", "...")):
        issues.append(("INFO", "Sentence-completion stem (prefer direct '?')"))

    abbs = sorted(set(ABBREV_PAT.findall(stem)))
    if abbs:
        issues.append(("INFO", f"Unexpanded acronym(s) in stem: {', '.join(abbs)}"))

    return issues


def lint_bank(name: str, records: list):
    keys = Counter(r["key"] for r in records)
    n = len(records)
    longest_correct = 0
    flagged = []

    for r in records:
        opts, k = r["opts"], r["key"]
        lens = [len(o) for o in opts]
        if lens[k] == max(lens) and lens.count(max(lens)) == 1:
            longest_correct += 1
        iss = lint_item(name, r["id"], r["stem"], opts, k)
        if iss:
            flagged.append((r["id"], iss))

    print(f"\n=== {name} ({n} items) ===")
    print(f"  Key distribution: {dict(sorted(keys.items()))}")
    if n >= 10:
        max_share = max(keys.values()) / n
        min_share = min(keys.get(i, 0) for i in range(4)) / n
        if max_share > 0.35 or min_share < 0.15:
            print(f"  [WARN] Key position imbalance: max={max_share:.0%}, min={min_share:.0%}")

    long_pct = 100 * longest_correct / max(1, n)
    tag = "[WARN]" if long_pct > 35 else "[OK]"
    print(f"  {tag} Longest option uniquely correct: {longest_correct}/{n} ({long_pct:.1f}%)")

    sev_counts = Counter(sev for _, iss in flagged for sev, _ in iss)
    hk = sum(1 for r in records if HEDGE_PAT.search(r["opts"][r["key"]]))
    hd = sum(1 for r in records for i, o in enumerate(r["opts"]) if i != r["key"] and HEDGE_PAT.search(o))
    nd = sum(len(r["opts"]) - 1 for r in records)
    print(f"  Hedging: key {hk}/{n} ({100*hk/max(1,n):.1f}%) vs distractors {hd}/{nd} ({100*hd/max(1,nd):.1f}%)")
    print(f"  Flags: ERROR={sev_counts['ERROR']}, WARN={sev_counts['WARN']}, INFO={sev_counts['INFO']}")
    return sev_counts["ERROR"], sev_counts["WARN"]


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 quiz_linter.py <FlippedStat.html>")
        sys.exit(2)

    with open(sys.argv[1], "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()

    total_err, total_warn = 0, 0

    fsq = extract_json_var(html, "FSQ_DATA")
    if fsq:
        recs = [{"id": k, "stem": v["stem"], "opts": v["opts"], "key": v["key"]} for k, v in fsq["items"].items()]
        e, w = lint_bank("FSQ_DATA (#assess)", recs)
        total_err += e
        total_warn += w

    fse = extract_json_var(html, "FSE_DATA")
    if fse:
        recs = [{"id": f"M8Q{i+1}", "stem": q["stem"], "opts": q["opts"], "key": q["key"]} for i, q in enumerate(fse["quiz"])]
        e, w = lint_bank("FSE_DATA (#m8kit)", recs)
        total_err += e
        total_warn += w

    fsp = extract_json_var(html, "FSP_DATA")
    if fsp:
        recs = [{"id": it["id"], "stem": it["stem"], "opts": it["opts"], "key": it["key"]} for it in fsp["items"]]
        e, w = lint_bank("FSP_DATA (#placement)", recs)
        total_err += e
        total_warn += w

    print(f"\nSUMMARY: {total_err} errors, {total_warn} warnings")
    sys.exit(1 if total_err > 0 else 0)


if __name__ == "__main__":
    main()
