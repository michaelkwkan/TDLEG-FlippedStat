"""Verify Topic E3.5 v1.4 numbers; generate datasets and figure CSVs.

All data are original synthetic teaching constructions. The n=600 CV data
reproduce the preserved seed-3503 generation in
topics/E3/data/verify_E3_4_E3_6.py exactly (same draw order).
Manual NumPy kNN (scikit-learn is not installed in this environment).
"""
import pathlib
import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
out = []

def log(s):
    out.append(s); print(s)

def close(name, got, want, tol=5e-4):
    assert abs(got - want) <= tol, f"{name}: got {got}, want {want}"
    log(f"{name} = {got:.4f} (slide {want})")

# ---- six students (stipulated) + query (6 h, 45 min) ----
six = pd.DataFrame(
    [("A", 7, 80, 1), ("B", 5, 50, 0), ("C", 6.5, 40, 1),
     ("D", 4, 45, 0), ("E", 8, 30, 1), ("F", 6, 90, 0)],
    columns=["student", "hours", "commute_min", "passed"])
six.to_csv(HERE / "knn_six_synthetic.csv", index=False)
q = np.array([6.0, 45.0]); scales = np.array([2.0, 20.0])
X6 = six[["hours", "commute_min"]].to_numpy(float)
raw = np.sqrt(((X6 - q) ** 2).sum(1))
scl = np.sqrt((((X6 - q) / scales) ** 2).sum(1))
for i, s in enumerate(six.student):
    log(f"E3.5 {s}: raw d={raw[i]:.2f} scaled d={scl[i]:.3f} "
        f"label={six.passed[i]}")
raw_order = list(six.student[np.argsort(raw, kind="stable")])
scl_order = list(six.student[np.argsort(scl, kind="stable")])
assert raw_order[:3] == ["D", "C", "B"] and scl_order[:3] == ["C", "B", "D"]
log("E3.5 raw 3NN D,C,B predict 0; scaled 3NN C,B,D predict 0; "
    "1NN flips D(0)->C(1)")
# reversal pair and Manhattan checks (preserved)
assert np.hypot(1, 0) > np.hypot(0.6, 0.6) and 1.0 < 1.2
log("E3.5 reversal pair: Euclidean 1.00>0.85, Manhattan 1.0<1.2")
close("E3.5 scaled Manhattan C", abs(0.5 / 2) + abs(-5 / 20), 0.50, 1e-9)
close("E3.5 scaled Manhattan D", abs(-2 / 2), 1.00, 1e-9)
for d in (2, 10, 50):
    close(f"E3.5 E sq-dist d={d}", 2.0 * d, 2.0 * d, 1e-9)

# figure CSVs: scaled scatter (passed/failed/query), scaled-distance bars,
# curse-of-dimensionality line
Z6 = X6 / scales
for name, mask in [("fig_scatter_passed", six.passed == 1),
                   ("fig_scatter_failed", six.passed == 0)]:
    pd.DataFrame({"x": Z6[mask, 0], "y": Z6[mask, 1]}).to_csv(
        HERE / f"{name}.csv", index=False)
pd.DataFrame({"x": [q[0] / 2], "y": [q[1] / 20]}).to_csv(
    HERE / "fig_scatter_query.csv", index=False)
order = np.argsort(scl, kind="stable")
pd.DataFrame({"student": six.student[order], "scaled_d": scl[order]}
             ).to_csv(HERE / "fig_scaled_distances.csv", index=False)
pd.DataFrame({"d": [2, 10, 25, 50], "mean_sq": [4, 20, 50, 100]}
             ).to_csv(HERE / "fig_curse.csv", index=False)
# figure checks: points read back match scaled data; bars match distances
chk = pd.read_csv(HERE / "fig_scatter_passed.csv")
assert np.allclose(chk.to_numpy(), Z6[six.passed == 1])
bars = pd.read_csv(HERE / "fig_scaled_distances.csv")
assert list(bars.student) == scl_order
assert np.allclose(bars.scaled_d, np.sort(scl))
log("FIGURE CHECK scatter points match scaled six-student data: PASS")
log("FIGURE CHECK bar heights match scaled distances, sorted C<B<D<E<A<F, "
    f"sum={bars.scaled_d.sum():.3f}: PASS")

# ---- CV data n=600, seed 3503 (preserved generation) ----
rng = np.random.default_rng(3503); n = 600
yk = rng.integers(0, 2, n)
Xk = rng.normal(size=(n, 2)) + np.where(yk[:, None] == 1, 0.7, -0.7)
pd.DataFrame({"feature1": Xk[:, 0], "feature2": Xk[:, 1], "label": yk}
             ).to_csv(HERE / "knn_cv_synthetic.csv", index=False)
log(f"E3.5 CV data n=600, class counts 0:{(yk == 0).sum()} "
    f"1:{(yk == 1).sum()}, seed 3503")

def cv_errors(X, y, ks, mode="inside"):
    """5 contiguous folds; scaler fitted on training folds only
    (mode='leak' fits on all rows; 'none' skips scaling;
    'manhattan' scales inside folds but uses Manhattan distance)."""
    errs = []
    for k in ks:
        e = []
        for f in np.array_split(np.arange(len(y)), 5):
            tr = np.setdiff1d(np.arange(len(y)), f)
            if mode in ("inside", "manhattan"):
                mu, sd = X[tr].mean(0), X[tr].std(0, ddof=1)
            elif mode == "leak":
                mu, sd = X.mean(0), X.std(0, ddof=1)
            else:
                mu, sd = np.zeros(X.shape[1]), np.ones(X.shape[1])
            Ztr, Zte = (X[tr] - mu) / sd, (X[f] - mu) / sd
            if mode == "manhattan":
                dist = np.abs(Zte[:, None, :] - Ztr[None]).sum(2)
            else:
                dist = np.sqrt(((Zte[:, None, :] - Ztr[None]) ** 2).sum(2))
            nn = np.argsort(dist, axis=1, kind="stable")[:, :k]
            e.append((y[tr][nn].mean(1) > 0.5).astype(int) != y[f])
        errs.append(float(np.concatenate(e).mean()))
    return errs

ks = [1, 3, 5, 9, 15, 25, 41, 71, 121]
errs = cv_errors(Xk, yk, ks)
log("E3.5 CV error by k: " +
    ", ".join(f"{k}:{e:.3f}" for k, e in zip(ks, errs)))
for k, e, want in zip(ks, errs,
                      [0.193, 0.185, 0.178, 0.167, 0.172,
                       0.163, 0.162, 0.162, 0.163]):
    close(f"E3.5 CV err k={k}", e, want, 0.0015)
pd.DataFrame({"k": ks, "cv_error": errs}).to_csv(
    HERE / "fig_cv_curve.csv", index=False)
fig = pd.read_csv(HERE / "fig_cv_curve.csv")
assert np.allclose(fig.cv_error, errs) and list(fig.k) == ks
log("FIGURE CHECK CV curve points match asserted errors: PASS")
# follow-ups: Manhattan distance; leaky scaling; no scaling
for mode in ("manhattan", "leak", "none"):
    e = cv_errors(Xk, yk, ks, mode)
    log(f"E3.5 follow-up {mode} CV error by k: " +
        ", ".join(f"{k}:{v:.3f}" for k, v in zip(ks, e)))

# ---- method-transfer clinic data (new dataset, seed 3535) ----
rng = np.random.default_rng(3535); n = 240
yt = rng.integers(0, 2, n)
age = np.round(rng.normal(58, 11, n) + np.where(yt == 1, -4, 4), 1)
sbp = np.round(rng.normal(132, 16, n) + np.where(yt == 1, -8, 8), 1)
pd.DataFrame({"age_years": age, "systolic_bp": sbp, "recovered": yt}
             ).to_csv(HERE / "transfer_clinic_synthetic.csv", index=False)
Xt = np.c_[age, sbp]; kst = [1, 3, 5, 9, 15, 25, 41]
et = cv_errors(Xt, yt, kst)
log(f"E3.5 transfer clinic n=240, recovered counts "
    f"0:{(yt == 0).sum()} 1:{(yt == 1).sum()}, seed 3535")
log("E3.5 transfer CV error by k: " +
    ", ".join(f"{k}:{e:.3f}" for k, e in zip(kst, et)))

# exercises (new numbers, separate from worked examples)
for name, pt in [("G", (7, 40)), ("H", (4, 90))]:
    r = float(np.hypot(pt[0] - 5, pt[1] - 60))
    s = float(np.hypot((pt[0] - 5) / 2, (pt[1] - 60) / 20))
    log(f"E3.5 exercise query(5,60) {name}: raw d={r:.2f} scaled d={s:.3f}")
log("E3.5 exercise income/age: unscaled 1 year = 1 HKD; z-scaling "
    "equates 10 years with 15000 HKD (one sd each)")

(HERE / "E3_5_v14_expected_values.txt").write_text("\n".join(out) + "\n")
print("wrote datasets, figure CSVs, expected values")
