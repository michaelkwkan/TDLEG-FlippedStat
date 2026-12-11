d <- read.csv("data/transfer_lift_synthetic.csv")
cat("rows", nrow(d), "buildings", length(unique(d$building)),
    "excluded leakage: repair_cost_hkd\n")
X <- as.matrix(d[, c("lift_age_years", "trips_per_month")])
y <- d$breakdowns
ridge_pred <- function(Xtr, ytr, Xte) {
  mu <- colMeans(Xtr); sdv <- apply(Xtr, 2, sd)
  A <- cbind(1, scale(Xtr, mu, sdv)); At <- cbind(1, scale(Xte, mu, sdv))
  beta <- solve(t(A) %*% A + diag(c(0, 10, 10)), t(A) %*% ytr)
  as.numeric(At %*% beta)
}
sq <- c()
for (i in 1:4) {
  te <- which(d$building %in% paste0("B", c(i, i + 4)))
  tr <- setdiff(seq_along(y), te)
  sq <- c(sq, (y[te] - ridge_pred(X[tr, ], y[tr], X[te, ]))^2)
}
cat(sprintf("grouped-by-building 4-fold RMSE %.4f\n", sqrt(mean(sq))))
tr <- which(d$month <= 8); te <- which(d$month >= 10)
cat("time split train n", length(tr), "embargo month 9, test n", length(te), "\n")
cat(sprintf("time-split RMSE %.4f\n", sqrt(mean(
  (y[te] - ridge_pred(X[tr, ], y[tr], X[te, ]))^2))))
cat(sprintf("mean-only time RMSE %.4f\n", sqrt(mean((y[te] - mean(y[tr]))^2))))
cat("no randomness: deterministic folds, so no seed is needed\n")
