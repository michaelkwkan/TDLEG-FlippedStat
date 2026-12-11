# Shuttle pipeline: ridge logistic regression, base R only
# (tidymodels/glmnet are not installed here, so nothing claims to use them.)
d <- read.csv("data/shuttle_synthetic.csv")
cat("rows:", nrow(d), "columns:", ncol(d),
    "missing cells:", sum(is.na(d)), "\n")
cat("split counts:", paste(names(table(d$split)), table(d$split)),
    "crowded:", sum(d$crowded), "\n")
FEATS <- c("peak", "rain", "headway", "teaching", "event")

fit_predict <- function(train, test, feats, lam = 1.0) {
  # Scaler fitted on training rows only; R sd() divides by n - 1.
  Xtr <- as.matrix(train[, feats]); ytr <- train$crowded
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
test <- d[d$split == "test", ]               # seed-42 stratified split
p_val <- fit_predict(train, val, FEATS)
grid <- c(0.25, 0.30, 0.35, 0.40, 0.45, 0.50)
costs <- sapply(grid, function(t) metrics(val$crowded, p_val, t)$cost)
thr <- grid[which.min(costs)]                # threshold chosen on validation
cat("validation costs FP+2FN at", grid, "=", costs, "-> threshold", thr, "\n")
p_test <- fit_predict(train, test, FEATS)    # test scored once
m <- metrics(test$crowded, p_test, thr)
cat(sprintf("test n=%d crowded=%d Brier=%.3f AUC=%.3f acc@0.50=%.3f\n",
            nrow(test), sum(test$crowded), m$brier, m$auc,
            metrics(test$crowded, p_test)$acc))
cat(sprintf("at threshold %.2f: TP/FP/FN/TN=%d/%d/%d/%d sensitivity=%.3f cost=%d\n",
            thr, m$tp, m$fp, m$fn, m$tn, m$tp / (m$tp + m$fn), m$cost))
ml <- metrics(test$crowded,
              fit_predict(train, test, c(FEATS, "load_factor")))
cat(sprintf("leakage ablation acc@0.50=%.3f AUC=%.3f Brier=%.3f\n",
            ml$acc, ml$auc, ml$brier))

stratified_split <- function(seed) {
  set.seed(seed); parts <- list(c(), c(), c())
  for (cc in c(0, 1)) {
    ii <- sample(which(d$crowded == cc))     # R RNG stream, not numpy's
    a <- floor(.6 * length(ii)); b <- floor(.75 * length(ii))
    parts[[1]] <- c(parts[[1]], ii[1:a])
    parts[[2]] <- c(parts[[2]], ii[(a + 1):b])
    parts[[3]] <- c(parts[[3]], ii[(b + 1):length(ii)])
  }
  lapply(parts, function(x) d[sort(x), ])
}
accs <- aucs <- c()
for (s in 1:8) {                             # rerun with new split seeds
  sp <- stratified_split(s)
  mm <- metrics(sp[[3]]$crowded, fit_predict(sp[[1]], sp[[3]], FEATS))
  accs <- c(accs, round(mm$acc, 3)); aucs <- c(aucs, round(mm$auc, 3))
}
cat("seeds 1-8 test accuracy:", accs, "\n")
cat("seeds 1-8 test AUC:", aucs, "\n")
cat(sprintf("accuracy range %.3f-%.3f; AUC range %.3f-%.3f\n",
            min(accs), max(accs), min(aucs), max(aucs)))
cat(R.version.string, "\n")
