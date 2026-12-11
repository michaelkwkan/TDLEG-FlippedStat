# PCA of the synthetic student survey (correlation matrix).
survey <- read.csv("data/pca_survey_synthetic.csv")
cat("rows:", nrow(survey), " columns:", ncol(survey), "\n")
cat("missing per column:", colSums(is.na(survey)), "\n")
# prcomp centres by default but does NOT scale: scale. = TRUE is essential.
pc <- prcomp(survey, center = TRUE, scale. = TRUE)
eigenvalues <- pc$sdev^2
cat("eigenvalues:", round(eigenvalues, 3),
    " sum:", round(sum(eigenvalues), 3), "\n")
shares <- 100 * eigenvalues / sum(eigenvalues)
cat("variance shares %:", round(shares, 1), "\n")
cat("cumulative %:", round(cumsum(shares), 1), "\n")
rotation <- pc$rotation
scores <- pc$x
# Sign convention: study positive on PC1, social positive on PC2.
if (rotation["study", 1] < 0) {
  rotation[, 1] <- -rotation[, 1]; scores[, 1] <- -scores[, 1] }
if (rotation["social", 2] < 0) {
  rotation[, 2] <- -rotation[, 2]; scores[, 2] <- -scores[, 2] }
loadings <- rotation %*% diag(pc$sdev)
cat("PC1 loadings:", round(loadings[, 1], 2), "\n")
cat("PC2 loadings:", round(loadings[, 2], 2), "\n")
cat("communalities k=2:", round(rowSums(loadings[, 1:2]^2), 2), "\n")
cat("PC2 scores: mean", round(mean(scores[, 2]), 3),
    " variance", round(var(scores[, 2]), 3), "\n")
cat(R.version.string, "\n")
