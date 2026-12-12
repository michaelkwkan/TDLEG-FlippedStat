#!/usr/bin/env python3
"""Verify Topic 2.7 video values against deck synthetic CSV + expected values.
Legal material is awareness-only summary as in deck (Cap. 486 Schedule 1,
official sources named in deck); no legal detail is asserted by this script.
Gated exercise data/answers are not read."""
import csv, json, pathlib
from collections import Counter
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W02/T2_7"
rows = list(csv.DictReader(open(DECK / "data/survey_synthetic.csv")))
assert len(rows) == 60 and len(rows[0]) == 6
facs = ["Arts", "Business", "Engineering", "Medicine", "Science", "Social Science"]
matrix = [[sum(1 for r in rows if r["faculty"] == f and int(r["year"]) == y)
           for y in (1, 2, 3, 4)] for f in facs]
expected = [[5,4,2,2],[7,5,0,1],[6,3,1,0],[2,2,1,2],[4,0,1,1],[5,4,1,1]]
assert matrix == expected, matrix
flat = [c for row in matrix for c in row]
faculty_totals = [sum(row) for row in matrix]
assert faculty_totals == [13, 13, 10, 7, 6, 11], faculty_totals
cells = {"n": 60, "faculties": facs, "years": [1,2,3,4], "matrix": matrix,
         "faculty_totals": faculty_totals,
         "total_cells": len(flat), "occupied": sum(c > 0 for c in flat),
         "empty": sum(c == 0 for c in flat),
         "below5": sum(0 < c < 5 for c in flat),
         "singletons": sum(c == 1 for c in flat),
         "sizes2_4": sum(2 <= c <= 4 for c in flat),
         "size_ge5": sum(c >= 5 for c in flat), "threshold": 5,
         "smallest_occupied": min(c for c in flat if c > 0)}
assert (cells["total_cells"], cells["occupied"], cells["empty"],
        cells["below5"], cells["singletons"], cells["size_ge5"],
        cells["smallest_occupied"]) == (24, 21, 3, 16, 7, 5, 1)
singleton_cells = [[facs[i], j + 1] for i, row in enumerate(matrix)
                   for j, c in enumerate(row) if c == 1]
assert len(singleton_cells) == 7
merged = [[row[0], row[1], row[2] + row[3]] for row in matrix]
mflat = [c for row in merged for c in row]
cells["merged_y34"] = {"matrix": merged, "cells": len(mflat),
                       "occupied": sum(c > 0 for c in mflat),
                       "below5": sum(0 < c < 5 for c in mflat),
                       "empty": sum(c == 0 for c in mflat)}
assert (cells["merged_y34"]["cells"], cells["merged_y34"]["occupied"],
        cells["merged_y34"]["below5"], cells["merged_y34"]["empty"]) == (18, 17, 12, 1)
# third quasi-identifier split (deck fs27-26): faculty x year x satisfaction
sat = Counter((r["faculty"], int(r["year"]), int(r["satisfaction_1to5"])) for r in rows)
sat_cells = [{"faculty": f, "year": y, "satisfaction": s, "count": sat[(f, y, s)]}
             for f in facs for y in (1, 2, 3, 4) for s in (1, 2, 3, 4, 5)
             if sat[(f, y, s)] > 0]
sat_sizes = sorted((c["count"] for c in sat_cells), reverse=True)
assert len(sat_cells) == 43 and sum(1 for c in sat_cells if c["count"] == 1) == 31
assert sum(sat_sizes) == 60
principles = [
 {"n": 1, "name": "Purpose and manner of collection"},
 {"n": 2, "name": "Accuracy and duration of retention"},
 {"n": 3, "name": "Use of personal data"},
 {"n": 4, "name": "Security of personal data"},
 {"n": 5, "name": "Information to be generally available"},
 {"n": 6, "name": "Access to personal data"}]
assert len(principles) == 6
vals = {"cells": cells, "singleton_cells": singleton_cells,
        "satisfaction_split": {"occupied": len(sat_cells),
                               "singletons": sum(1 for c in sat_cells if c["count"] == 1),
                               "sizes_desc": sat_sizes, "cells": sat_cells},
        "principles": principles,
        "disclaimer": "Awareness only. Not legal advice. The Ordinance prevails.",
        "sources_named_in_deck": ["Hong Kong e-Legislation (Cap. 486)",
                                  "PCPD: 6 Data Protection Principles",
                                  "CUHK Personal Data (Privacy) Ordinance policy page"],
        "accessed": "2026-12-11 (per deck fs27-12/fs27-65)",
        "source": "deck fs27-status/3/12/13/14/15/19/20/21/22/23/24/26/27/28/29/30/34/56/65; "
                  "data/survey_synthetic.csv SYNTHETIC n=60; threshold 5 = policy choice, "
                  "not law/theorem; hall variant posed unsolved, not computed"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T2_7 verify PASS: occupied/below5/singletons",
      cells["occupied"], cells["below5"], cells["singletons"],
      "merged", cells["merged_y34"]["occupied"], cells["merged_y34"]["below5"],
      "satisfaction split", len(sat_cells), vals["satisfaction_split"]["singletons"])
