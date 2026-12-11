# Method transfer: clinic recovery kNN in R (synthetic data).
# AI-generated code, checked by running. Run from the topic folder.
# No randomness (fixed folds, odd k), so no seed is needed.
library(class)  # no scaling inside knn: we scale beforehand
d <- read.csv("data/transfer_clinic_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
cat("recovered counts 0/1:", sum(d$recovered == 0),
    sum(d$recovered == 1), "\n")
X <- as.matrix(d[, c("age_years", "systolic_bp")])
y <- factor(d$recovered); fold <- rep(1:5, each = 48)
for (k in c(1, 3, 5, 9, 15, 25, 41)) {
  wrong <- 0
  for (f in 1:5) {
    tr <- fold != f; te <- fold == f
    mu <- colMeans(X[tr, ]); sdv <- apply(X[tr, ], 2, sd)
    Ztr <- scale(X[tr, ], center = mu, scale = sdv)  # train only
    Zte <- scale(X[te, ], center = mu, scale = sdv)
    wrong <- wrong + sum(knn(Ztr, Zte, y[tr], k = k, use.all = FALSE) != y[te])
  }
  cat(sprintf("k=%d CV error=%.3f\n", k, wrong / nrow(d)))
}
cat(R.version.string, "| class", as.character(packageVersion("class")),
    "\n")
