df <- read.csv("data/survey_synthetic.csv")
cat("rows:", nrow(df), "columns:", paste(names(df),
    collapse = ","), "\n")
cat("missing per column:",
    paste(colSums(is.na(df)), collapse = ","), "\n")
X <- as.matrix(df)  # common synthetic scale: no rescaling

preserve <- function(X, Y, k = 5) {
  knn <- function(Z) {
    D <- as.matrix(dist(Z)); diag(D) <- Inf
    lapply(seq_len(nrow(Z)),
           function(i) order(D[i, ])[seq_len(k)])
  }
  a <- knn(X); b <- knn(Y)
  mean(sapply(seq_len(nrow(X)), function(i)
    length(intersect(a[[i]], b[[i]])) / k))
}

fit <- prcomp(X, center = TRUE, scale. = FALSE)
shares <- fit$sdev^2 / sum(fit$sdev^2)
cat("PCA variance shares:", round(shares[1:2], 3), "\n")
cat("PCA 5-NN preservation:",
    round(preserve(X, fit$x[, 1:2]), 3), "\n")
set.seed(411)
Y_rand <- scale(X, center = TRUE, scale = FALSE) %*%
  matrix(rnorm(8 * 2), nrow = 8)
cat("random projection 5-NN preservation:",
    round(preserve(X, Y_rand), 3), "\n")
cat("chance level 5/89:", round(5 / 89, 3), "\n")
cat("Rtsne installed:",
    requireNamespace("Rtsne", quietly = TRUE), "\n")
cat("umap installed:",
    requireNamespace("umap", quietly = TRUE), "\n")
cat("t-SNE/UMAP not run in R: packages absent,",
    "no substitute claimed.\n")
