# Decision trees (Topic E3.7): splits, depth, pruning, tracing.
# AI-generated code, checked by running (R 4.3.3, rpart 4.1.23).
# Run from the topic folder: Rscript code/decision_trees.R
suppressMessages(library(rpart))
cat(R.version.string, "| rpart", as.character(packageVersion("rpart")), "\n")
d <- read.csv("data/commute_synthetic.csv")  # ignore its split column here
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)),
    " late:", sum(d$late), " late rate:", round(mean(d$late), 3), "\n")
gini <- function(y) { p <- mean(y); 2 * p * (1 - p) }
cat("root Gini:", round(gini(d$late), 4), "\n")
# Best first split for each predictor, minimum child size 15 (by hand,
# so the contest is visible; rpart alone would only show the winner).
for (v in c("rain", "peak", "walk")) {
  x <- d[[v]]; ths <- (sort(unique(x))[-1] + head(sort(unique(x)), -1)) / 2
  best <- NULL
  for (t in ths) {
    L <- x <= t
    if (sum(L) < 15 || sum(!L) < 15) next
    s <- (sum(L) * gini(d$late[L]) + sum(!L) * gini(d$late[!L])) / nrow(d)
    if (is.null(best) || s < best[1]) best <- c(s, t, sum(L), mean(d$late[L]),
                                                 sum(!L), mean(d$late[!L]))
  }
  cat(sprintf("best %s split <= %.2f: weighted Gini %.4f  L n=%d p=%.3f  R n=%d p=%.3f\n",
              v, best[2], best[1], best[3], best[4], best[5], best[6]))
}
# Depth-3 tree, minimum leaf 15. cp = -1 stops rpart collapsing splits
# that do not reduce misclassification loss (cp = 0 is NOT enough: it
# leaves only 4 leaves, checked below); xval = 0 stops internal CV.
ctl <- rpart.control(maxdepth = 3, minsplit = 30, minbucket = 15,
                     cp = -1, xval = 0)
fit <- rpart(factor(late) ~ rain + peak + walk, data = d,
             method = "class", parms = list(split = "gini"), control = ctl)
print(fit)  # splits, node n, class probabilities (late rate = 2nd prob.)
new <- data.frame(rain = c(2, 12, 20), peak = c(0, 1, 1), walk = c(6, 10, 18))
cat("traced late probabilities:", round(predict(fit, new, type = "prob")[, 2], 3), "\n")
# Depth scan, minimum leaf 5, 5-fold CV Brier (seed 7 for the fold draw).
set.seed(7); fold <- sample(rep(1:5, length.out = nrow(d)))
for (dep in c(1, 2, 3, 4, 6, 10)) {
  c5 <- rpart.control(maxdepth = dep, minsplit = 10, minbucket = 5,
                      cp = -1, xval = 0)
  f <- rpart(factor(late) ~ rain + peak + walk, data = d,
             method = "class", control = c5)
  pr <- predict(f, d, type = "prob")[, 2]
  cv <- numeric(nrow(d))
  for (k in 1:5) {
    fk <- rpart(factor(late) ~ rain + peak + walk, data = d[fold != k, ],
                method = "class", control = c5)
    cv[fold == k] <- predict(fk, d[fold == k, ], type = "prob")[, 2]
  }
  cat(sprintf("depth %d: leaves=%d train_Brier=%.3f CV_Brier=%.3f CV_acc=%.3f\n",
              dep, sum(f$frame$var == "<leaf>"), mean((pr - d$late)^2),
              mean((cv - d$late)^2), mean((cv >= 0.5) == d$late)))
}
# Cost-complexity ingredients: R(T) for depth-limited trees, min leaf 15.
for (dep in 0:4) {
  if (dep == 0) { cat(sprintf("depth 0: leaves=1 R=%.2f\n", sum(d$late) * (1 - mean(d$late)))); next }
  cc <- rpart.control(maxdepth = dep, minsplit = 30, minbucket = 15,
                      cp = -1, xval = 0)
  f <- rpart(factor(late) ~ rain + peak + walk, data = d,
             method = "class", control = cc)
  leaf <- f$where; nn <- table(leaf); pp <- tapply(d$late, leaf, mean)
  cat(sprintf("depth %d: leaves=%d R=%.2f\n", dep, length(nn),
              sum(nn * pp * (1 - pp))))
}
# Follow-up checks: entropy splits, and rpart defaults left switched on.
fe <- rpart(factor(late) ~ rain + peak + walk, data = d, method = "class",
            parms = list(split = "information"), control = ctl)
cat("entropy first split:", as.character(fe$frame$var[1]),
    fe$splits[1, "index"], "\n")
f0 <- rpart(factor(late) ~ rain + peak + walk, data = d, method = "class",
            control = rpart.control(maxdepth = 3, minsplit = 30,
                                    minbucket = 15, cp = 0, xval = 0))
cat("same controls but cp = 0: leaves =", sum(f0$frame$var == "<leaf>"), "\n")
set.seed(7)
fd <- rpart(factor(late) ~ rain + peak + walk, data = d, method = "class")
cat("rpart defaults (cp=0.01, minsplit=20, minbucket=7, xval=10): leaves =",
    sum(fd$frame$var == "<leaf>"), "\n")
