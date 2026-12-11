# Method transfer (Topic E3.8): bagging, random forests, AdaBoost.
# AI-generated code, checked by running (R 4.3.3, base R only;
# randomForest and ranger are not installed, so CART is by hand).
# Run from the topic folder: Rscript code/transfer_court.R
cat(R.version.string, "| randomForest/ranger: not installed\n")
d <- read.csv("data/court_noshow_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)),
    " noshow:", sum(d$noshow), " noshow rate:", round(mean(d$noshow), 3), "\n")
NAMES <- c("lead", "weekend", "group")
X <- as.matrix(d[, NAMES]); y <- d$noshow
trn <- which(d$split == "train"); te <- which(d$split == "test")
cat("train:", length(trn), " test:", length(te),
    " test noshow rate:", round(mean(y[te]), 3), "\n")
gini <- function(p) 2 * p * (1 - p)
best_split <- function(idx, feats, minleaf = 5) {
  best <- NULL
  for (j in feats) {
    o <- order(X[idx, j]); xs <- X[idx, j][o]; ys <- y[idx][o]
    n <- length(idx); cum <- cumsum(ys)
    k <- which(xs[-n] < xs[-1])          # splits between distinct x
    k <- k[k >= minleaf & n - k >= minleaf]
    if (!length(k)) next
    pL <- cum[k] / k; pR <- (cum[n] - cum[k]) / (n - k)
    s <- (k * gini(pL) + (n - k) * gini(pR)) / n
    i <- which.min(s)
    if (is.null(best) || s[i] < best$s - 1e-12)
      best <- list(s = s[i], j = j, t = (xs[k[i]] + xs[k[i] + 1]) / 2)
  }
  best
}
build <- function(idx, depth = 0, mtry = NULL) {
  # Depth at most 4, minimum leaf 5; mtry predictors may compete at
  # each split (mtry = NULL means all 3: bagging / single tree).
  nd <- list(pred = mean(y[idx]), leaf = TRUE)
  if (depth >= 4 || length(idx) < 10 || sd(y[idx]) == 0) return(nd)
  feats <- if (is.null(mtry)) 1:3 else sample.int(3, mtry)
  b <- best_split(idx, feats)
  if (is.null(b) || b$s >= gini(mean(y[idx])) - 1e-9) return(nd)
  L <- idx[X[idx, b$j] <= b$t]; R <- idx[X[idx, b$j] > b$t]
  nd$leaf <- FALSE; nd$j <- b$j; nd$t <- b$t
  nd$L <- build(L, depth + 1, mtry); nd$R <- build(R, depth + 1, mtry)
  nd
}
predict_tree <- function(nd, Xnew) {
  apply(Xnew, 1, function(x) {
    while (!nd$leaf) nd <- if (x[nd$j] <= nd$t) nd$L else nd$R
    nd$pred
  })
}
score <- function(pr) c(acc = mean((pr >= .5) == y[te]),
                        Brier = mean((pr - y[te])^2))
s <- score(rep(0, length(te)))
cat(sprintf("always shows up: test_acc=%.3f test_Brier=%.3f\n",
            s[1], s[2]))
s <- score(predict_tree(build(trn), X[te, , drop = FALSE]))
cat(sprintf("single depth-4 tree: test_acc=%.3f test_Brier=%.3f\n",
            s[1], s[2]))
ensemble <- function(label, mtry) {
  set.seed(123)  # same seed number as Python; different generator
  oob_sum <- numeric(length(trn)); oob_cnt <- numeric(length(trn))
  preds <- matrix(0, length(te), 200); trees <- list()
  for (b in 1:200) {
    boot <- sample(trn, length(trn), replace = TRUE)
    tree <- build(boot, mtry = mtry); trees[[b]] <- tree
    preds[, b] <- predict_tree(tree, X[te, , drop = FALSE])
    oob <- setdiff(trn, unique(boot)); pos <- match(oob, trn)
    oob_sum[pos] <- oob_sum[pos] +
      predict_tree(tree, X[oob, , drop = FALSE])
    oob_cnt[pos] <- oob_cnt[pos] + 1
  }
  pr <- rowMeans(preds); oobp <- oob_sum / pmax(oob_cnt, 1)
  s <- score(pr)
  cat(sprintf(paste0("%s B=200: test_acc=%.3f test_Brier=%.3f ",
                     "OOB_acc=%.3f OOB_Brier=%.3f ",
                     "mean OOB trees/row=%.1f\n"), label, s[1], s[2],
              mean((oobp >= .5) == y[trn]),
              mean((oobp - y[trn])^2), mean(oob_cnt)))
  list(trees = trees, pr = pr)
}
invisible(ensemble("bagging", NULL))
f1 <- ensemble("forest mtry=1", 1)
invisible(ensemble("forest mtry=2", 2))
base <- mean((f1$pr - y[te])^2)
for (j in 1:3) {  # permutation importance, held-out rows, seed 99
  Xp <- X[te, , drop = FALSE]; set.seed(99)
  Xp[, j] <- sample(Xp[, j])
  pp <- rowMeans(sapply(f1$trees, predict_tree, Xnew = Xp))
  cat(sprintf("perm importance %s: Brier %.3f -> %.3f (+%.3f)\n",
              NAMES[j], base, mean((pp - y[te])^2),
              mean((pp - y[te])^2) - base))
}
cat("P(row out of bag) =", round((1 - 1 / 160)^160, 3),
    " limit e^-1 =", round(exp(-1), 3), "\n")
for (eps in c(0.1, 0.3, 0.45, 0.5)) {
  al <- if (eps < 0.5) 0.5 * log((1 - eps) / eps) else 0
  cat(sprintf("alpha(eps=%g) = %.3f\n", eps, al))
}
yy <- ifelse(y == 1, 1, -1)
stump_fit <- function(idx, w) {
  best <- NULL
  for (j in 1:3) {
    o <- order(X[idx, j]); xs <- X[idx, j][o]
    ws <- w[o]; ys <- yy[idx][o]; n <- length(idx)
    wp <- cumsum(ws * (ys == 1)); wn <- cumsum(ws * (ys == -1))
    k <- which(xs[-n] < xs[-1])
    err <- wp[k] + (wn[n] - wn[k])  # predict +1 above the threshold
    i <- which.min(pmin(err, 1 - err))
    e <- min(err[i], 1 - err[i])
    if (is.null(best) || e < best$err)
      best <- list(err = e, j = j, t = (xs[k[i]] + xs[k[i] + 1]) / 2,
                   s = if (err[i] <= 0.5) 1 else -1)
  }
  best
}
adaboost <- function(idx, upto = 100) {
  w <- rep(1 / length(idx), length(idx)); out <- list()
  for (m in 1:upto) {
    st <- stump_fit(idx, w)
    st$alpha <- 0.5 * log((1 - st$err) / st$err)
    ptr <- ifelse(st$s * (X[idx, st$j] - st$t) > 0, 1, -1)
    w <- w * exp(-st$alpha * yy[idx] * ptr); w <- w / sum(w)
    out[[m]] <- st
  }
  out
}
boost_acc <- function(stumps, idx, m) {
  F <- numeric(length(idx))
  for (st in stumps[1:m])
    F <- F + st$alpha * ifelse(st$s * (X[idx, st$j] - st$t) > 0, 1, -1)
  mean(sign(F) == yy[idx])
}
stumps <- adaboost(trn)
for (m in 1:3) {
  st <- stumps[[m]]
  cat(sprintf("stump %d: %s>%.2f s=%d werr=%.3f alpha=%.3f\n",
              m, NAMES[st$j], st$t, st$s, st$err, st$alpha))
}
# Rounds chosen by 5-fold CV inside training (fold seed 7); the
# held-out column is reported once and never used as the selector.
set.seed(7); folds <- split(sample(trn), rep(1:5, each = 32))
fold_stumps <- lapply(folds, function(f) adaboost(setdiff(trn, f)))
for (m in c(1, 2, 3, 5, 10, 20, 50, 100)) {
  cv <- mean(mapply(function(st, f) boost_acc(st, f, m),
                    fold_stumps, folds))
  cat(sprintf("AdaBoost m=%d: CV_acc=%.3f train_acc=%.3f test_acc=%.3f\n",
              m, cv, boost_acc(stumps, trn, m),
              boost_acc(stumps, te, m)))
}
