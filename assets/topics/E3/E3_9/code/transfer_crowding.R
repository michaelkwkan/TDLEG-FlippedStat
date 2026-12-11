# Method transfer (Topic E3.9): SVM + MLP on crowding data.
# AI-generated code, checked by running (R 4.3.3, nnet 7.3-19;
# e1071/kernlab not installed, manual hinge SVM as in svm_nn.R).
# Run from the topic folder: Rscript code/transfer_crowding.R
suppressMessages(library(nnet))
cat(R.version.string, "| nnet", as.character(packageVersion("nnet")), "\n")
d <- read.csv("data/transfer_crowding_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)),
    " crowded:", sum(d$crowded), "\n")
X <- as.matrix(d[, c("rain", "peak", "queue")]); y <- d$crowded
itr <- which(d$split == "train"); ite <- which(d$split == "test")
cat("train rows:", length(itr), " test rows:", length(ite),
    " majority baseline test acc:",
    round(max(mean(y[ite]), 1 - mean(y[ite])), 4), "\n")
mu <- colMeans(X[itr, ]); sdv <- apply(X[itr, ], 2, sd)
Z <- scale(X, mu, sdv)

svm_fit <- function(Ztr, ytr, C) {
  yv <- ifelse(ytr == 1, 1, -1)
  fn <- function(v) {
    m <- yv * (as.vector(Ztr %*% v[1:3]) + v[4])
    0.5 * sum(v[1:3]^2) + C * sum(pmax(0, 1 - m))
  }
  gr <- function(v) {
    m <- yv * (as.vector(Ztr %*% v[1:3]) + v[4]); act <- as.numeric(m < 1)
    c(v[1:3] - C * as.vector(t(Ztr) %*% (act * yv)), -C * sum(act * yv))
  }
  best <- NULL
  for (st in list(rep(0, 4), c(0.6, 0.2, 0, -0.6), c(1, 0, 0, 0))) {
    o <- optim(st, fn, gr, method = "BFGS",
               control = list(maxit = 10000, reltol = 1e-15))
    if (is.null(best) || o$value < best$value) best <- o
  }
  list(w = best$par[1:3], b = best$par[4])
}
acc <- function(Zz, yy, f) mean((as.vector(Zz %*% f$w) + f$b >= 0) == yy)

cv <- c()
for (C in c(0.01, 0.1, 1)) {
  correct <- 0
  for (k in 1:5) {
    tri <- itr[d$fold[itr] != k]; vai <- itr[d$fold[itr] == k]
    m_ <- colMeans(X[tri, ]); s_ <- apply(X[tri, ], 2, sd)
    f_ <- svm_fit(scale(X[tri, ], m_, s_), y[tri], C)
    correct <- correct + sum((as.vector(scale(X[vai, ], m_, s_) %*%
                              f_$w) + f_$b >= 0) == y[vai])
  }
  cv[as.character(C)] <- correct / length(itr)
  cat(sprintf("SVM C=%g: CV acc %.4f\n", C, cv[as.character(C)]))
}
best_c <- as.numeric(names(which.max(cv)))
f <- svm_fit(Z[itr, ], y[itr], best_c)
cat(sprintf("chosen C=%g: margin %.2f  test acc (scored once) %.4f\n",
            best_c, 1 / sqrt(sum(f$w^2)), acc(Z[ite, ], y[ite], f)))

Ztr <- data.frame(Z[itr, ], crowded = factor(y[itr]))
Zte <- data.frame(Z[ite, ])
for (s in 0:4) {
  set.seed(s)
  fit <- nnet(crowded ~ rain + peak + queue, data = Ztr, size = 8,
              decay = 0.01, trace = FALSE, maxit = 500)
  pr <- predict(fit, Zte, type = "class")
  cat(sprintf("nnet H=8 decay=0.01 seed %d: test acc %.4f\n",
              s, mean(as.integer(as.character(pr)) == y[ite])))
}
