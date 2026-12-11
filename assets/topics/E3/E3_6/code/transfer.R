# AI-generated code, checked by running. Manual ridge/lasso:
# glmnet is not installed in the pinned R, so nothing here calls
# it; conversions to its lambda are algebra only. Base R only.
df <- read.csv("data/transfer_demand_synthetic.csv")
feats <- grep("^w", names(df), value = TRUE)
cat(sprintf("rows=%d cols=%d missing=%d\n", nrow(df), ncol(df), sum(is.na(df))))
tr <- df[df$split == "train", ]; te <- df[df$split == "test", ]
cat(sprintf("train=%d test=%d p=%d\n", nrow(tr), nrow(te), length(feats)))
Xtr <- as.matrix(tr[, feats]); ytr <- tr$demand
Xte <- as.matrix(te[, feats]); yte <- te$demand
sd0 <- function(v) sqrt(mean((v - mean(v))^2))  # population sd, ddof=0
cat(sprintf("w01 sd ddof0=%.4f ddof1=%.4f (R sd uses ddof=1; numpy default ddof=0)\n",
            sd0(Xtr[, 1]), sd(Xtr[, 1])))
ridge <- function(Z, y, lam)  # closed form; intercept removed by centring
  as.numeric(solve(crossprod(Z) + lam * diag(ncol(Z)), crossprod(Z, y)))
lasso <- function(Z, y, lam) {  # coordinate descent, soft threshold
  b <- numeric(ncol(Z))
  for (iter in 1:2000) {
    old <- b
    for (j in seq_along(b)) {
      r <- y - as.numeric(Z %*% b) + Z[, j] * b[j]; rho <- sum(Z[, j] * r)
      b[j] <- sign(rho) * max(abs(rho) - lam, 0) / sum(Z[, j]^2)
    }
    if (max(abs(b - old)) < 1e-10) break
  }
  b
}
fit <- function(kind, Z, y, lam) if (kind == "ridge") ridge(Z, y, lam) else lasso(Z, y, lam)
cv <- function(kind, lam, leak = FALSE) {  # scaler inside folds
  folds <- split(seq_along(ytr), rep(1:5, each = length(ytr) / 5)); fr <- numeric(5)
  for (k in 1:5) {
    f <- folds[[k]]; t <- setdiff(seq_along(ytr), f)
    src <- if (leak) Xtr else Xtr[t, , drop = FALSE]
    mu <- colMeans(src); s <- apply(src, 2, sd0)
    b <- fit(kind, scale(Xtr[t, , drop = FALSE], mu, s), ytr[t] - mean(ytr[t]), lam)
    pred <- mean(ytr[t]) + as.numeric(scale(Xtr[f, , drop = FALSE], mu, s) %*% b)
    fr[k] <- sqrt(mean((ytr[f] - pred)^2))
  }
  c(mean(fr), sd(fr) / sqrt(5), sqrt(mean(fr^2)))
}
mu <- colMeans(Xtr); s <- apply(Xtr, 2, sd0)
Z <- scale(Xtr, mu, s); Zte <- scale(Xte, mu, s); yc <- ytr - mean(ytr)
grids <- list(ridge = c(1, 3, 10, 30, 100, 300), lasso = c(1, 3, 10, 25, 40, 60))
for (kind in names(grids)) {
  rows <- t(sapply(grids[[kind]], function(lam) c(lam, cv(kind, lam))))
  for (i in seq_len(nrow(rows)))
    cat(sprintf("%s lambda=%6g cv_mean_rmse=%.4f se=%.4f pooled=%.4f\n",
                kind, rows[i, 1], rows[i, 2], rows[i, 3], rows[i, 4]))
  best <- rows[which.min(rows[, 2]), ]; thresh <- best[2] + best[3]
  one_se <- max(rows[rows[, 2] <= thresh, 1])
  for (lab in c("lambda_min", "one_se")) {
    lam <- if (lab == "lambda_min") best[1] else one_se
    b <- fit(kind, Z, yc, lam); nnz <- sum(abs(b) > 1e-6)
    alpha <- if (kind == "ridge") lam else lam / length(ytr)
    rmse <- sqrt(mean((yte - (mean(ytr) + as.numeric(Zte %*% b)))^2))
    cat(sprintf("%s %s=%g nnz=%d sklearn_alpha=%.4f oracle_test_rmse=%.4f\n",
                kind, lab, lam, nnz, alpha, rmse))
  }
}
b_ols <- as.numeric(solve(crossprod(Z), crossprod(Z, yc)))
cat(sprintf("ols oracle_test_rmse=%.4f nnz=%d\n",
            sqrt(mean((yte - (mean(ytr) + as.numeric(Zte %*% b_ols)))^2)), length(feats)))
b40 <- lasso(Z, yc, 40); kept <- which(abs(b40) > 1e-6)
cat("lasso lambda=40 kept:", paste(sprintf("w%02d=%.2f", kept, b40[kept]), collapse = ", "), "\n")
cat(sprintf("follow-up convention trap: lasso lambda=10/70 nnz=%d (alpha used as lambda)\n",
            sum(abs(lasso(Z, yc, 10 / 70)) > 1e-6)))
cat(sprintf("follow-up leak check: ridge lambda=10 pooled cv honest=%.4f scaler-outside=%.4f\n",
            cv("ridge", 10)[3], cv("ridge", 10, leak = TRUE)[3]))
cat("versions:", R.version.string, "(base R only; glmnet not installed)\n")
