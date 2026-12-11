# Follow-up: what changes if we forget scale. = TRUE? (Topic E4.3)
d <- read.csv("data/neighbourhoods_synthetic.csv")
pc <- prcomp(d)                       # default: NO scaling
cat("covariance-PCA eigenvalues:", round(pc$sdev^2, 1), "\n")
cat("variance proportions:",
    round(pc$sdev^2 / sum(pc$sdev^2), 3), "\n")
cat("PC1 eigenvector:", round(pc$rotation[, 1], 2), "\n")
cat("column variances:", round(apply(d, 2, var), 1), "\n")
