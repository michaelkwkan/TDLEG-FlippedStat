# AI-generated code, checked by running (Python 3, standard library only)
import csv, math, platform
with open("data/survey_by_year_synthetic.csv", newline="") as f:
    rows = list(csv.DictReader(f))
for r in rows:
    for k in ("pop_share", "support_respondents"): r[k] = float(r[k])
    for k in ("invited", "respondents"): r[k] = int(r[k])
n = sum(r["respondents"] for r in rows)
print(f"rows={len(rows)} invited={sum(r['invited'] for r in rows)} "
      f"respondents={n} missing=0")
for r in rows:
    r["rate"] = r["respondents"] / r["invited"]
    r["weight"] = r["pop_share"] / (r["respondents"] / n)
    print(f"year={r['year']} rate={r['rate']:.4f} weight={r['weight']:.4f}")
unw = sum(r["respondents"] * r["support_respondents"] for r in rows) / n
wtd = sum(r["pop_share"] * r["support_respondents"] for r in rows)
deff = sum(r["respondents"] * r["weight"]**2 for r in rows) / n
neff = n / deff
margin = 1.96 * math.sqrt(wtd * (1 - wtd) / neff)  # Wald, normal approx.
print(f"unweighted={unw:.4f} weighted={wtd:.4f}")
print(f"DEFF_w={deff:.4f} n_eff={neff:.1f} margin_pp={100*margin:.4f}")
for gap in (0.05, 0.10, 0.15):
    s = sum(r["pop_share"] * (r["support_respondents"]
            - gap * (1 - r["rate"])) for r in rows)
    print(f"sensitivity gap={gap:.2f} support={s:.4f}")
wt = [min(r["weight"], 1.20) for r in rows]  # follow-up: trim at 1.20
trim = (sum(r["respondents"] * w * r["support_respondents"]
            for r, w in zip(rows, wt))
        / sum(r["respondents"] * w for r, w in zip(rows, wt)))
print(f"trimmed={trim:.4f}")
print("Python", platform.python_version())
