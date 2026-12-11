df <- read.csv("data/stations_synthetic.csv")
cat("rows:", nrow(df), "columns:", paste(names(df),
    collapse = ","), "\n")
cat("missing per column:",
    paste(colSums(is.na(df)), collapse = ","), "\n")
cols <- c("morning_entries", "evening_exits",
          "midday_entries", "weekend_ratio")
X <- as.matrix(df[, cols])
Z <- scale(X)  # counts vs a ratio; sample sd

preserve <- function(X, Y, k = 5) {
  knn <- function(W) {
    D <- as.matrix(dist(W)); diag(D) <- Inf
    lapply(seq_len(nrow(W)),
           function(i) order(D[i, ])[seq_len(k)])
  }
  a <- knn(X); b <- knn(Y)
  mean(sapply(seq_len(nrow(X)), function(i)
    length(intersect(a[[i]], b[[i]])) / k))
}

fit <- prcomp(Z, center = TRUE, scale. = FALSE)
shares <- fit$sdev^2 / sum(fit$sdev^2)
cat("PCA variance shares:", round(shares[1:2], 3), "\n")
cat("PCA 5-NN preservation:",
    round(preserve(Z, fit$x[, 1:2]), 3), "\n")
cat("chance level 5/59:", round(5 / 59, 3), "\n")
cat("Rtsne installed:",
    requireNamespace("Rtsne", quietly = TRUE), "\n")
cat("t-SNE not run in R: package absent,",
    "no substitute claimed.\n")
