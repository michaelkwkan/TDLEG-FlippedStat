# AI-generated code, checked by running (R 4.3.3, base R only).
# The three models are written explicitly, so no package default can
# silently change the method; this mirrors the Python route line by line.
set.seed(42)  # pinned; the split column already fixes the rows
args <- commandArgs(trailingOnly = TRUE)
path <- if (length(args)) args[1] else "data/shuttle_synthetic.csv"
d <- read.csv(path)  # NA strings become NA; none are present here
feats <- c("peak", "rain", "headway", "teaching", "event")  # pre-departure
cat(sprintf("rows=%d cols=%d missing=%d\n", nrow(d), ncol(d), sum(is.na(d))))
for (s in c("train", "validation", "test")) {
  g <- d[d$split == s, ]
  cat(sprintf("%s: n=%d crowded=%d prevalence=%.3f\n",
              s, nrow(g), sum(g$crowded), mean(g$crowded)))
}
stopifnot(!("load_factor" %in% feats))  # leakage guard: after departure
part <- function(s) d[d$split == s, ]
X <- function(g) as.matrix(g[, feats])
Xtr <- X(part("train")); Xva <- X(part("validation")); Xte <- X(part("test"))
ytr <- part("train")$crowded; yva <- part("validation")$crowded
yte <- part("test")$crowded
mu <- colMeans(Xtr)
sd0 <- sqrt(colMeans(sweep(Xtr, 2, mu)^2))  # train only; R sd() uses n-1
Z <- function(M) sweep(sweep(M, 2, mu), 2, sd0, "/")
Ztr <- Z(Xtr); Zva <- Z(Xva); Zte <- Z(Xte)

logistic <- function(Z, y, Znew, lam = 1.0) {  # ridge on slopes only
  A <- cbind(1, Z); B <- cbind(1, Znew); w <- rep(0, ncol(A))
  for (it in 1:50) {  # Newton steps for the penalised log-likelihood
    q <- 1 / (1 + exp(-as.vector(A %*% w))); W <- q * (1 - q) + 1e-9
    g <- as.vector(t(A) %*% (q - y)) + lam * c(0, w[-1])
    H <- t(A * W) %*% A + lam * diag(c(0, rep(1, length(w) - 1)))
    step <- as.vector(solve(H, g)); w <- w - step
    if (max(abs(step)) < 1e-10) break
  }
  1 / (1 + exp(-as.vector(B %*% w)))
}
knn <- function(Z, y, Znew, k = 15) {  # Euclidean, standardised features
  d2 <- outer(rowSums(Znew^2), rowSums(Z^2), "+") - 2 * Znew %*% t(Z)
  apply(d2, 1, function(r) mean(y[order(r)[1:k]]))  # neighbour fraction
}
gini <- function(v) 2 * mean(v) * (1 - mean(v))
build <- function(X, y, depth = 0) {  # CART, Gini, depth <= 3, leaf >= 20
  node <- list(p = mean(y))
  if (depth >= 3 || length(y) < 40 || sum(y) %in% c(0, length(y)))
    return(node)
  best <- NULL
  for (j in 1:ncol(X)) {
    cand <- unique(quantile(X[, j], seq(.1, .9, by = .1), names = FALSE))
    for (t in cand) {  # R quantile default type 7 = linear interpolation
      L <- X[, j] <= t
      if (sum(L) < 20 || sum(!L) < 20) next
      score <- (sum(L) * gini(y[L]) + sum(!L) * gini(y[!L])) / length(y)
      if (is.null(best) || score < best$score)
        best <- list(score = score, j = j, t = t)
    }
  }
  if (is.null(best) || best$score >= gini(y) - 1e-9) return(node)
  L <- X[, best$j] <= best$t
  node$j <- best$j; node$t <- best$t
  node$left <- build(X[L, , drop = FALSE], y[L], depth + 1)
  node$right <- build(X[!L, , drop = FALSE], y[!L], depth + 1)
  node
}
tree_p <- function(node, X) {
  if (is.null(node$j)) return(rep(node$p, nrow(X)))
  L <- X[, node$j] <= node$t; out <- numeric(nrow(X))
  out[L] <- tree_p(node$left, X[L, , drop = FALSE])
  out[!L] <- tree_p(node$right, X[!L, , drop = FALSE]); out
}
metrics <- function(y, p, thr = 0.5) {  # positive crowded=1; flag p >= thr
  pred <- as.integer(p >= thr)
  tp <- sum(pred == 1 & y == 1); fp <- sum(pred == 1 & y == 0)
  fn <- sum(pred == 0 & y == 1); tn <- sum(pred == 0 & y == 0)
  r <- rank(p)  # tied ranks averaged, as in the Python route
  npos <- sum(y == 1); nneg <- sum(y == 0)
  list(tp = tp, fp = fp, fn = fn, tn = tn, acc = (tp + tn) / length(y),
       auc = (sum(r[y == 1]) - npos * (npos + 1) / 2) / (npos * nneg),
       brier = mean((p - y)^2), sens = tp / (tp + fn),
       prec = if (tp + fp) tp / (tp + fp) else 0, cost = fp + 2 * fn)
}
tree <- build(Xtr, ytr)  # tree uses raw features; splits are scale-free
probs <- list(logistic = list(logistic(Ztr, ytr, Zva), logistic(Ztr, ytr, Zte)),
              knn = list(knn(Ztr, ytr, Zva), knn(Ztr, ytr, Zte)),
              tree = list(tree_p(tree, Xva), tree_p(tree, Xte)))
for (name in names(probs)) {  # sealed test scored exactly once
  m <- metrics(yte, probs[[name]][[2]])
  cat(sprintf(paste0("test %s: acc=%.3f AUC=%.3f Brier=%.3f sens=%.3f ",
                     "prec=%.3f cost=%d\n"),
              name, m$acc, m$auc, m$brier, m$sens, m$prec, m$cost))
}
mb <- metrics(yte, rep(mean(ytr), length(yte)))  # prevalence baseline
cat(sprintf("test baseline: acc=%.3f Brier=%.3f sens=%.3f cost=%d\n",
            mb$acc, mb$brier, mb$sens, mb$cost))
a <- probs$logistic[[2]] >= 0.5; b <- probs$tree[[2]] >= 0.5
cat(sprintf("discordant logistic-only=%d tree-only=%d of %d\n",
            sum(a == yte & b != yte), sum(b == yte & a != yte), length(yte)))
grid <- c(0.25, 0.30, 0.35, 0.40, 0.45, 0.50)  # threshold: validation only
costs <- sapply(grid, function(t) metrics(yva, probs$logistic[[1]], t)$cost)
cat("validation logistic cost FP+2FN:",
    paste(sprintf("%s: %d", grid, costs), collapse = ", "), "\n")
thr <- grid[which.min(costs)]
m <- metrics(yte, probs$logistic[[2]], thr)  # fixed thr, then report test
cat(sprintf(paste0("chosen thr=%.2f test TP/FP/FN/TN=%d/%d/%d/%d ",
                   "sens=%.3f prec=%.3f cost=%d\n"),
            thr, m$tp, m$fp, m$fn, m$tn, m$sens, m$prec, m$cost))
cat(R.version.string, "\n")
