# Transfer library pipeline: ridge logistic regression, base R only
# (tidymodels/glmnet are not installed here, so nothing claims to use them.)
d <- read.csv("data/transfer_library_synthetic.csv")
cat("rows:", nrow(d), "columns:", ncol(d),
    "missing cells:", sum(is.na(d)), "\n")
cat("split counts:", paste(names(table(d$split)), table(d$split)),
    "full:", sum(d$full), "\n")
FEATS <- c("peak", "rain", "exam_week", "event")

fit_predict <- function(train, test, feats, lam = 1.0) {
  # Scaler fitted on training rows only; R sd() divides by n - 1.
  Xtr <- as.matrix(train[, feats]); ytr <- train$full
  mu <- colMeans(Xtr); sdv <- apply(Xtr, 2, sd)   # ddof = 1 in R
  A <- cbind(1, scale(Xtr, mu, sdv))
  B <- cbind(1, scale(as.matrix(test[, feats]), mu, sdv))
  w <- rep(0, ncol(A))                            # ridge penalty on slopes
  for (it in 1:50) {                              # Newton steps
    q <- 1 / (1 + exp(-as.vector(A %*% w))); W <- q * (1 - q) + 1e-9
    g <- as.vector(t(A) %*% (q - ytr)) + lam * c(0, w[-1])
    H <- t(A * W) %*% A + lam * diag(c(0, rep(1, length(w) - 1)))
    step <- as.vector(solve(H, g)); w <- w - step
    if (max(abs(step)) < 1e-10) break
  }
  1 / (1 + exp(-as.vector(B %*% w)))
}

metrics <- function(y, p, thr = 0.5) {
  pred <- as.integer(p >= thr)
  tp <- sum(pred == 1 & y == 1); fp <- sum(pred == 1 & y == 0)
  fn <- sum(pred == 0 & y == 1); tn <- sum(pred == 0 & y == 0)
  npos <- sum(y == 1); nneg <- length(y) - npos
  auc <- (sum(rank(p)[y == 1]) - npos * (npos + 1) / 2) / (npos * nneg)
  list(tp = tp, fp = fp, fn = fn, tn = tn, acc = (tp + tn) / length(y),
       auc = auc, brier = mean((p - y)^2), cost = fp + 2 * fn)
}

train <- d[d$split == "train", ]; val <- d[d$split == "validation", ]
test <- d[d$split == "test", ]               # seed-7 stratified split
p_val <- fit_predict(train, val, FEATS)
grid <- c(0.25, 0.30, 0.35, 0.40, 0.45, 0.50)
costs <- sapply(grid, function(t) metrics(val$full, p_val, t)$cost)
thr <- grid[which.min(costs)]                # threshold chosen on validation
cat("validation costs FP+2FN at", grid, "=", costs, "-> threshold", thr, "\n")
p_test <- fit_predict(train, test, FEATS)    # test scored once
m <- metrics(test$full, p_test, thr)
cat(sprintf("test n=%d full=%d Brier=%.3f AUC=%.3f acc@0.50=%.3f\n",
            nrow(test), sum(test$full), m$brier, m$auc,
            metrics(test$full, p_test)$acc))
cat(sprintf("at threshold %.2f: TP/FP/FN/TN=%d/%d/%d/%d sensitivity=%.3f cost=%d\n",
            thr, m$tp, m$fp, m$fn, m$tn, m$tp / (m$tp + m$fn), m$cost))
ml <- metrics(test$full,
              fit_predict(train, test, c(FEATS, "seats_after")))
cat(sprintf("leakage ablation acc@0.50=%.3f AUC=%.3f Brier=%.3f\n",
            ml$acc, ml$auc, ml$brier))

cat(R.version.string, "\n")
