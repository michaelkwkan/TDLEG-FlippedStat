#!/usr/bin/env python3
"""Generate every figure CSV for Topic 4.2 from the shipped data.

Figure protocol (v1.4): statistical figures are plotted with
\\addplot table from these CSVs; no coordinates are hand-typed in
content.tex. Small synthetic panels are defined once here, written to
data/small_examples.csv, and split into per-panel figure CSVs.
Checks: plotted points match the shipped data; panel correlations and
annotations match the values quoted on the slides.
"""
import csv
import os
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

SMALL = {
    "panel_neg": ([1, 2, 3, 4, 5, 6, 7, 8], [9, 8, 8, 6, 6, 4, 3, 2]),
    "panel_weak": ([1, 2, 3, 4, 5, 6, 7, 8], [5, 7, 4, 6, 5, 8, 6, 7]),
    "panel_cluster": ([1, 1, 2, 2, 7, 7, 8, 8], [3, 4, 3, 4, 7, 8, 7, 8]),
    "rescale": ([1, 2, 3, 4, 5, 6], [2, 3, 3, 5, 5, 6]),
    "hand": ([1, 2, 3, 4, 5], [2, 3, 5, 4, 6]),
    "parabola": ([i / 2 for i in range(21)],
                 [25 - (i / 2 - 5) ** 2 for i in range(21)]),
    "parabola_curve": ([i / 4 for i in range(41)],
                       [25 - (i / 4 - 5) ** 2 for i in range(41)]),
    "trio_linear": (list(range(1, 13)), [5, 3, 7, 4, 8, 6, 7, 10, 8, 11, 9, 12]),
    "trio_curved": (list(range(1, 13)),
                    [4.1, 3.5, 3.1, 3.0, 3.1, 3.5, 4.1, 4.9, 6.0, 7.3, 8.9, 10.7]),
    "trio_outlier": ([2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7],
                     [6, 5, 7, 6, 5, 7, 6, 5, 7, 6, 5]),
    "trio_outlier_far": ([14], [16]),
    "monotone_square": (list(range(1, 11)), [v * v for v in range(1, 11)]),
}
EXPECTED_R = {"panel_neg": -0.98, "panel_weak": 0.45, "panel_cluster": 0.96,
              "rescale": 0.97, "hand": 0.90, "parabola": 0.00,
              "trio_linear": 0.85, "trio_curved": 0.85,
              "monotone_square": 0.97}


def write_csv(name, header, rows):
    rows = list(rows)
    path = os.path.join(DATA, name)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print("wrote", name, len(rows), "rows")


def main():
    rows = list(csv.DictReader(open(os.path.join(
        DATA, "study_hours_synthetic.csv"))))
    assert len(rows) == 45
    # Pooled scatterplot and mean guide lines (annotation values checked)
    h = [float(r["study_hours"]) for r in rows]
    s = [int(r["score"]) for r in rows]
    assert abs(st.mean(h) - 4.82) < 0.005 and abs(st.mean(s) - 63.38) < 0.005
    write_csv("fig_scatter_all.csv", ["x", "y"], zip(h, s))
    write_csv("fig_scatter_mean_v.csv", ["x", "y"],
              [(round(st.mean(h), 4), 38), (round(st.mean(h), 4), 90)])
    write_csv("fig_scatter_mean_h.csv", ["x", "y"],
              [(0, round(st.mean(s), 4)), (10, round(st.mean(s), 4))])
    # Subgroup scatterplot, one file per group; correlations annotated
    for g, want in [("A", -0.06), ("B", 0.70), ("C", 0.63)]:
        pts = [(float(r["study_hours"]), int(r["score"]))
               for r in rows if r["group"] == g]
        assert len(pts) == 15
        r = st.correlation([p[0] for p in pts], [p[1] for p in pts])
        assert abs(r - want) < 0.005, (g, r)
        write_csv(f"fig_scatter_group_{g}.csv", ["x", "y"], pts)
    assert abs(st.correlation(h, s) - 0.49) < 0.005
    # Small examples: one shipped long-format file + per-panel figure CSVs
    long_rows = []
    for name, (xs, ys) in SMALL.items():
        long_rows += [(name, x, y) for x, y in zip(xs, ys)]
        write_csv(f"fig_{name}.csv", ["x", "y"], zip(xs, ys))
        if name in EXPECTED_R:
            r = st.correlation(xs, ys)
            assert abs(r - EXPECTED_R[name]) < 0.005, (name, r)
    write_csv("small_examples.csv", ["dataset", "x", "y"], long_rows)
    # Trio outlier panel: full r and r without the far point
    ox = SMALL["trio_outlier"][0] + [14]
    oy = SMALL["trio_outlier"][1] + [16]
    assert abs(st.correlation(ox, oy) - 0.82) < 0.005
    assert abs(st.correlation(ox[:-1], oy[:-1]) - (-0.09)) < 0.005
    print("ALL FIGURE CHECKS PASSED")


if __name__ == "__main__":
    main()
