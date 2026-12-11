cat("R validation splits; seed 1226 pinned\n")
d <- read.csv("data/shuttle_delay_synthetic.csv")
cat("rows read", nrow(d), "rain -99 missing", sum(d$rain_mm == -99), "\n")
d <- d[d$rain_mm != -99, ]
cat("valid n", nrow(d), "routes", length(unique(d$route)),
    "days", min(d$day), "to", max(d$day), "\n")
cat("excluded leakage column: final_notice_min (recorded after)\n")
feats <- c("rain_mm", "timetable_gap_min", "yesterday_delay_min")
X <- as.matrix(d[, feats]); y <- d$delay_min
ridge_pred <- function(Xtr, ytr, Xte, scaler = NULL) {
  mu <- if (is.null(scaler)) colMeans(Xtr) else scaler$mu
  sdv <- if (is.null(scaler)) apply(Xtr, 2, sd) else scaler$sd
  A <- cbind(1, scale(Xtr, mu, sdv)); At <- cbind(1, scale(Xte, mu, sdv))
  beta <- solve(t(A) %*% A + diag(c(0, 10, 10, 10)), t(A) %*% ytr)
  as.numeric(At %*% beta)
}
cv <- function(folds, leaky = FALSE) {
  sc <- if (leaky) list(mu = colMeans(X), sd = apply(X, 2, sd)) else NULL
  sq <- c()
  for (te in folds) {
    tr <- setdiff(seq_along(y), te)
    sq <- c(sq, (y[te] - ridge_pred(X[tr, ], y[tr], X[te, ], sc))^2)
  }
  sqrt(mean(sq))
}
set.seed(1226); perm <- sample(length(y))
folds <- split(perm, cut(seq_along(perm), 5, labels = FALSE))
cat("random fold sizes", sapply(folds, length), "\n")
ho_tr <- perm[1:141]; ho_te <- perm[142:length(y)]
cat(sprintf("holdout 141/36 RMSE %.4f\n", sqrt(mean(
  (y[ho_te] - ridge_pred(X[ho_tr, ], y[ho_tr], X[ho_te, ]))^2))))
cat(sprintf("random 5-fold CV RMSE %.4f\n", cv(folds)))
cat(sprintf("leaky scaler-on-all CV RMSE %.4f\n", cv(folds, TRUE)))
routes <- paste0("R", 1:10)
gf <- lapply(1:5, function(i) which(d$route %in% routes[c(i, i + 5)]))
cat("grouped fold sizes", sapply(gf, length),
    "route overlap 0 by construction\n")
cat(sprintf("grouped-by-route CV RMSE %.4f\n", cv(gf)))
tr <- which(d$day <= 12); te <- which(d$day >= 14)
cat("time split train n", length(tr), "embargo day 13, test n", length(te), "\n")
cat(sprintf("time-split RMSE %.4f\n", sqrt(mean(
  (y[te] - ridge_pred(X[tr, ], y[tr], X[te, ]))^2))))
cat(sprintf("mean-only time RMSE %.4f\n", sqrt(mean((y[te] - mean(y[tr]))^2))))
