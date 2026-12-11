# Follow-up: even-k tie breaking in class::knn (synthetic data).
# AI-generated code, checked by running. Run from the topic folder.
# class::knn breaks vote ties AT RANDOM, so a seed is needed here.
library(class)
six <- read.csv("data/knn_six_synthetic.csv")
X6 <- as.matrix(six[, c("hours", "commute_min")])
Z <- sweep(X6, 2, c(2, 20), "/")          # stipulated scales
query <- matrix(c(6 / 2, 45 / 20), nrow = 1)
set.seed(3505)
preds <- replicate(20, as.character(
  knn(Z, query, factor(six$passed), k = 2)))  # C(1) vs B(0): tie
cat("scaled 2NN tie C(1) vs B(0), 20 seeded R runs:\n")
print(table(preds))
cat("Same data, same k: the answer is a coin flip unless the\n")
cat("tie rule is stated. Prefer odd k for two classes.\n")
cv <- read.csv("data/knn_cv_synthetic.csv")
X <- as.matrix(cv[, c("feature1", "feature2")]); y <- factor(cv$label)
fold <- rep(1:5, each = 120)
cv41 <- function(use.all) { wrong <- 0
  for (f in 1:5) { tr <- fold != f; te <- fold == f
    mu <- colMeans(X[tr, ]); sdv <- apply(X[tr, ], 2, sd)
    Ztr <- scale(X[tr, ], mu, sdv); Zte <- scale(X[te, ], mu, sdv)
    wrong <- wrong + sum(knn(Ztr, Zte, y[tr], k = 41,
                             use.all = use.all) != y[te]) }
  wrong / 600 }
cat(sprintf("k=41 use.all=FALSE error=%.3f\n", cv41(FALSE)))
for (s in 1:3) { set.seed(s)
  cat(sprintf("k=41 use.all=TRUE (default) seed %d error=%.3f\n",
              s, cv41(TRUE))) }
cat(R.version.string, "| class", as.character(packageVersion("class")),
    "\n")
