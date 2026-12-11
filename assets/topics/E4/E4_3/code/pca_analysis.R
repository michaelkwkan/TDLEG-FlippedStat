# Correlation PCA of synthetic neighbourhoods (Topic E4.3)
d <- read.csv("data/neighbourhoods_synthetic.csv")
cat("rows:", nrow(d), " cols:", ncol(d),
    " missing cells:", sum(is.na(d)), "\n")
print(round(colMeans(d), 2)); print(round(apply(d, 2, sd), 2))
pc <- prcomp(d, scale. = TRUE)        # correlation PCA
eigenvalues <- pc$sdev^2
cat("eigenvalues:", round(eigenvalues, 3), "\n")
cat("variance proportions:", round(eigenvalues / 4, 3), "\n")
cat("cumulative proportions:",
    round(cumsum(eigenvalues / 4), 3), "\n")
V <- pc$rotation; scores <- pc$x
# sign convention: density on PC1 +, commute on PC2 +
if (V["density", 1] < 0) { V[, 1] <- -V[, 1]; scores[, 1] <- -scores[, 1] }
if (V["commute", 2] < 0) { V[, 2] <- -V[, 2]; scores[, 2] <- -scores[, 2] }
cat("eigenvector loadings PC1:", round(V[, 1], 2), "\n")
cat("eigenvector loadings PC2:", round(V[, 2], 2), "\n")
cat("correlation loadings PC1:",
    round(V[, 1] * sqrt(eigenvalues[1]), 2), "\n")
cat("score SDs:", round(apply(scores, 2, sd), 2), "\n")
cat("PC1 score range:", round(range(scores[, 1]), 2), "\n")
Z <- scale(d)
recon <- scores[, 1:2] %*% t(V[, 1:2])
cat("k=2 reconstruction RMSE (z-units):",
    round(sqrt(mean((Z - recon)^2)), 2), "\n")
cat(R.version.string, "\n")
