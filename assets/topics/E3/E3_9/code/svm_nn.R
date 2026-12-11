# SVM and neural network (Topic E3.9): margin, scaling, seeds.
# AI-generated code, checked by running (R 4.3.3, nnet 7.3-19).
# e1071/kernlab are NOT installed in this environment, so the
# linear soft-margin SVM is fitted in hinge form with optim();
# the network uses nnet::nnet on manually standardised inputs.
# Run from the topic folder: Rscript code/svm_nn.R
suppressMessages(library(nnet))
cat(R.version.string, "| nnet", as.character(packageVersion("nnet")),
    "| e1071/kernlab not used (not installed)\n")
d <- read.csv("data/commute_synthetic.csv")
folds <- read.csv("data/commute_folds.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)),
    " late:", sum(d$late), "\n")
tr <- d[d$split == "train", ]; te <- d[d$split == "test", ]
cat("train rows:", nrow(tr), " test rows:", nrow(te),
    " majority baseline test acc:", round(1 - mean(te$late), 4), "\n")
cols <- c("rain", "peak", "walk")
X <- as.matrix(d[, cols]); y <- d$late
itr <- which(d$split == "train"); ite <- which(d$split == "test")
fold <- folds$fold[match(itr, folds$row)]

# Standardise with TRAINING means/sds only (sd() uses n - 1).
mu <- colMeans(X[itr, ]); sdv <- apply(X[itr, ], 2, sd)
Z <- scale(X, mu, sdv)
cat("training means:", round(mu, 2), " sds:", round(sdv, 2), "\n")

svm_fit <- function(Ztr, ytr, C) {
  # Linear soft-margin SVM: min 0.5||w||^2 + C*sum(hinge).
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

# C grid; C chosen by 5-fold CV inside training (scaler refit
# per fold, same shipped folds as Python); test scored once.
for (C in c(0.01, 0.1, 1)) {
  f <- svm_fit(Z[itr, ], y[itr], C)
  yv <- ifelse(y[itr] == 1, 1, -1)
  xi <- pmax(0, 1 - yv * (as.vector(Z[itr, ] %*% f$w) + f$b))
  correct <- 0
  for (k in 1:5) {
    tri <- itr[fold != k]; vai <- itr[fold == k]
    m_ <- colMeans(X[tri, ]); s_ <- apply(X[tri, ], 2, sd)
    f_ <- svm_fit(scale(X[tri, ], m_, s_), y[tri], C)
    correct <- correct + sum((as.vector(scale(X[vai, ], m_, s_) %*%
                              f_$w) + f_$b >= 0) == y[vai])
  }
  cat(sprintf(paste0("SVM C=%g: margin %.2f  xi>0.01 rows %d  ",
                     "train acc %.4f  CV acc %.4f\n"),
              C, 1 / sqrt(sum(f$w^2)), sum(xi > 0.01),
              acc(Z[itr, ], y[itr], f), correct / length(itr)))
}
f <- svm_fit(Z[itr, ], y[itr], 0.1)  # CV-chosen C
cat(sprintf("chosen C=0.1: w %s b %.3f  test acc (scored once) %.4f\n",
            paste(round(f$w, 3), collapse = " "), f$b,
            acc(Z[ite, ], y[ite], f)))
for (C in c(0.01, 0.1, 1)) {  # illustration only, not selection
  f <- svm_fit(X[itr, ], y[itr], C)
  cat(sprintf("SVM raw units C=%g: test acc %.4f\n", C,
              acc(X[ite, ], y[ite], f)))
}

# nnet does NOT standardise for you: inputs are already scaled.
# decay is nnet's weight-decay dial; set.seed fixes the starts.
Ztr <- data.frame(Z[itr, ], late = factor(y[itr]))
Zte <- data.frame(Z[ite, ])
for (s in 0:4) {  # report every seed, not just the best
  set.seed(s)
  fit <- nnet(late ~ rain + peak + walk, data = Ztr, size = 8,
              decay = 0.01, trace = FALSE, maxit = 500)
  pr <- predict(fit, Zte, type = "class")
  cat(sprintf("nnet H=8 decay=0.01 seed %d: test acc %.4f\n",
              s, mean(as.integer(as.character(pr)) == y[ite])))
}
