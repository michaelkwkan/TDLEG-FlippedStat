"""Verify every number in Topic 5.5 (Addition law), style v1.4.

Reads the shipped CSVs in this folder, asserts all slide numbers, writes the
figure CSVs plotted with \\addplot table, and writes the expected-values file.
Run from the topic folder:  python3 data/verify_T5_5_v14.py
"""
import csv
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
out = []


def check(name, value, expected):
    assert value == expected, f"{name}: {value!r} != {expected!r}"
    out.append(f"{name} = {value}")


def read_counts(name):
    with open(HERE / name, newline="") as f:
        return {r["quantity"]: int(r["count"]) for r in csv.DictReader(f)}


# --- Cards: red or face -----------------------------------------------------
with open(HERE / "card_regions.csv", newline="") as f:
    card = {r["region"]: int(r["count"]) for r in csv.DictReader(f)}
check("card regions sum", sum(card.values()), 52)
check("card red", card["only_red"] + card["both"], 26)
check("card face", card["only_face"] + card["both"], 12)
check("card union count", 26 + 12 - 6, 32)
check("card P(red or face)", Fraction(32, 52), Fraction(8, 13))
check("card naive", Fraction(38, 52), Fraction(19, 26))
check("card P(red or face) decimal", round(32 / 52, 2), 0.62)
check("card naive decimal", round(38 / 52, 2), 0.73)
# Exercise 1: heart or ace
check("exercise heart or ace", Fraction(13 + 4 - 1, 52), Fraction(4, 13))
check("exercise heart or ace decimal", round(16 / 52, 2), 0.31)

# --- Subjects survey (synthetic) -------------------------------------------
s = read_counts("subjects_synthetic.csv")
check("subjects union", s["mathematics"] + s["statistics"] - s["both"], 120)
check("subjects P(at least one)", Fraction(120, s["n"]), Fraction(3, 5))
check("subjects neither", s["n"] - 120, 80)

# --- Email counts (adapted aggregate counts; see Credits slide) ------------
with open(HERE / "email_counts.csv", newline="") as f:
    email = list(csv.DictReader(f))
total = sum(int(r["total"]) for r in email)
spam = sum(int(r["spam"]) for r in email)
plain = int(email[0]["total"]); plain_spam = int(email[0]["spam"])
check("email total", total, 3921)
check("email spam total", spam, 367)
check("email spam or plain", spam + plain - plain_spam, 1353)
check("email P(spam or plain) decimal", round(1353 / 3921, 3), 0.345)
check("email neither", total - 1353, 2568)
check("email P(neither) decimal", round(2568 / 3921, 3), 0.655)
check("email plain spam pct", round(100 * 209 / 1195, 1), 17.5)
check("email html spam pct", round(100 * 158 / 2726, 1), 5.8)
check("email naive union", spam + plain, 1562)
check("email naive decimal", round(1562 / 3921, 3), 0.398)
check("email overstatement", round(209 / 3921, 3), 0.053)

# --- Die, mutually exclusive vs independent --------------------------------
check("die P(even or 1)", Fraction(3, 6) + Fraction(1, 6), Fraction(2, 3))
check("die product", Fraction(1, 2) * Fraction(1, 6), Fraction(1, 12))

# --- Triage partition (synthetic) + figure CSV ------------------------------
with open(HERE / "triage_partition_synthetic.csv", newline="") as f:
    triage = [(r["category"], float(r["probability"])) for r in csv.DictReader(f)]
check("triage probabilities sum", round(sum(p for _, p in triage), 10), 1.0)
check("triage P(routine or urgent)", round(triage[0][1] + triage[1][1], 10), 0.80)
with open(HERE / "fig_triage_partition.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["x", "prob"])
    for i, (_, p) in enumerate(triage, start=1):
        w.writerow([i, f"{p:.2f}"])

# --- Transport survey (synthetic) -------------------------------------------
t = read_counts("transport_synthetic.csv")
check("transport union", t["mtr"] + t["bus_minibus"] - t["both"], 180)
check("transport P(at least one)", Fraction(180, t["n"]), Fraction(3, 4))
check("transport neither", t["n"] - 180, 60)

# --- Clubs (synthetic): counts file vs row-level file must agree ------------
c = read_counts("clubs_counts_synthetic.csv")
with open(HERE / "clubs_synthetic.csv", newline="") as f:
    rows = list(csv.DictReader(f))
check("clubs rows", len(rows), c["n"])
for col, key in [("club_a", "A"), ("club_b", "B"), ("club_c", "C")]:
    check(f"clubs {key} from rows", sum(int(r[col]) for r in rows), c[key])
for cols, key in [(("club_a", "club_b"), "AB"), (("club_a", "club_c"), "AC"),
                  (("club_b", "club_c"), "BC")]:
    check(f"clubs {key} from rows",
          sum(int(r[cols[0]]) and int(r[cols[1]]) for r in rows), c[key])
check("clubs ABC from rows",
      sum(int(r["club_a"]) and int(r["club_b"]) and int(r["club_c"]) for r in rows), c["ABC"])
union = c["A"] + c["B"] + c["C"] - c["AB"] - c["AC"] - c["BC"] + c["ABC"]
check("clubs union (inclusion-exclusion)", union, 73)
check("clubs union (direct row count)",
      sum(1 for r in rows if int(r["club_a"]) or int(r["club_b"]) or int(r["club_c"])), 73)
check("clubs none", c["n"] - union, 27)
check("clubs naive total", c["A"] + c["B"] + c["C"], 105)
check("clubs overcount", 105 - union, 32)
check("clubs pairwise sum", c["AB"] + c["AC"] + c["BC"], 37)
check("clubs bounds lower", max(c["A"], c["B"], c["C"]) / c["n"], 0.40)
check("clubs discrepancy", round(1.05 - 0.73, 10), 0.32)

# Eight Venn regions, derived from the row-level file (figure CSV + labels)
region_names = {(1, 0, 0): "A only", (0, 1, 0): "B only", (0, 0, 1): "C only",
                (1, 1, 0): "AB only", (1, 0, 1): "AC only", (0, 1, 1): "BC only",
                (1, 1, 1): "ABC", (0, 0, 0): "none"}
regions = {}
for r in rows:
    key = (int(r["club_a"]), int(r["club_b"]), int(r["club_c"]))
    regions[key] = regions.get(key, 0) + 1
check("club region counts",
      [regions[k] for k in [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1),(0,0,0)]],
      [18, 15, 13, 10, 7, 5, 5, 27])
check("club regions sum to n", sum(regions.values()), 100)
check("club regions inside circles", sum(v for k, v in regions.items() if k != (0, 0, 0)), 73)
order = [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1),(0,0,0)]
with open(HERE / "fig_club_regions.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["x", "count"])
    for i, k in enumerate(order, start=1):
        w.writerow([i, regions[k]])

# --- Exercises 2-4 -----------------------------------------------------------
check("exercise 2 union", Fraction(3, 10) + Fraction(1, 2) - Fraction(1, 10), Fraction(7, 10))
q = read_counts("exercise_quadrats_synthetic.csv")
q_union = q["X"] + q["Y"] + q["Z"] - q["XY"] - q["XZ"] - q["YZ"] + q["XYZ"]
check("exercise quadrats union", q_union, 54)
check("exercise quadrats proportion", Fraction(54, q["n"]), Fraction(27, 40))
check("exercise quadrats none", q["n"] - q_union, 26)
check("exercise 4 bound", max(0.5, 0.4, 0.3), 0.5)

(HERE / "T5_5_v14_expected_values.txt").write_text(
    "Topic 5.5 Addition law -- expected values (style v1.4)\n"
    "Generated by data/verify_T5_5_v14.py; every value asserted.\n\n"
    + "\n".join(out) + "\n")
print(f"ALL {len(out)} CHECKS PASSED")
print("\n".join(out))
