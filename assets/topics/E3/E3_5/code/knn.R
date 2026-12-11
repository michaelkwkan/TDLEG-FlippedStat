# kNN: distance, scaling, choosing k by CV (synthetic teaching data).
# AI-generated code, checked by running. Run from the topic folder.
# No randomness in this script (fixed folds), so no seed is needed.
library(class)  # class::knn does no scaling; we scale beforehand
six <- read.csv("data/knn_six_synthetic.csv")
cv  <- read.csv("data/knn_cv_synthetic.csv")
cat("six rows:", nrow(six), " missing cells:", sum(is.na(six)), "\n")
cat("cv rows:", nrow(cv), " missing cells:", sum(is.na(cv)), "\n")
cat("cv class counts 0/1:", sum(cv$label == 0), sum(cv$label == 1), "\n")

# Step 1: raw vs scaled distances to the query student (6 h, 45 min).
# Stipulated scales from a larger training file: 2 hours, 20 minutes.
query <- c(6, 45); scales <- c(2, 20)
X6 <- as.matrix(six[, c("hours", "commute_min")])
raw <- sqrt(rowSums(sweep(X6, 2, query)^2))
scl <- sqrt(rowSums(sweep(X6, 2, query, "-")^2 /
                    matrix(scales^2, 6, 2, byrow = TRUE)))
for (i in 1:6) cat(sprintf("%s raw=%.2f scaled=%.3f passed=%d\n",
  six$student[i], raw[i], scl[i], six$passed[i]))
vote <- function(d, k) six$student[order(d)][1:k]
cat("raw 1NN:", vote(raw, 1), " raw 3NN:", vote(raw, 3), "\n")
cat("scaled 1NN:", vote(scl, 1), " scaled 3NN:", vote(scl, 3), "\n")
cat("scaled 3NN labels:", six$passed[order(scl)][1:3],
    "-> predict 0 (vote 1 of 3)\n")

# Step 2: choose k by 5-fold CV; scaler fitted on training folds ONLY.
# Folds are the five contiguous blocks of 120 rows, fixed in advance.
X <- as.matrix(cv[, c("feature1", "feature2")]); y <- factor(cv$label)
ks <- c(1, 3, 5, 9, 15, 25, 41, 71, 121)
fold <- rep(1:5, each = 120)
for (k in ks) {
  wrong <- 0
  for (f in 1:5) {
    tr <- fold != f; te <- fold == f
    mu <- colMeans(X[tr, ]); sdv <- apply(X[tr, ], 2, sd)  # sd: ddof 1
    Ztr <- scale(X[tr, ], center = mu, scale = sdv)
    Zte <- scale(X[te, ], center = mu, scale = sdv)
    # use.all=FALSE: exactly k neighbours. The default TRUE also
    # includes kth-distance ties, which can make the vote even
    # and then broken at random (see the follow-up script).
    pred <- knn(Ztr, Zte, y[tr], k = k, use.all = FALSE)
    wrong <- wrong + sum(pred != y[te])
  }
  cat(sprintf("k=%d CV error=%.3f\n", k, wrong / nrow(cv)))
}
cat("Plateau k=25..71 near 0.162; report the curve, not only argmin.\n")
cat(R.version.string, "| class", as.character(packageVersion("class")),
    "\n")
