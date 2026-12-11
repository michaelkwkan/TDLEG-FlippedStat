# AI-generated code, checked by running (R 4.3.3, base R). Topic folder.
d <- read.csv("data/neighbourhoods_synthetic.csv")
cat("rows:", nrow(d), " missing:", sum(is.na(d)), "\n")
cat("means:", sprintf("%.4f", colMeans(d)), "\n")
# R sd() uses the n - 1 denominator.
cat("sds (n-1):", sprintf("%.4f", apply(d, 2, sd)), "\n")
cat("cov rent-density:", sprintf("%.4f", cov(d$rent, d$density)), "\n")
cat("cor rent-density:", sprintf("%.4f", cor(d$rent, d$density)), "\n")
cat("z for rent = 20:",
    sprintf("%.4f", (20 - mean(d$rent)) / sd(d$rent)), "\n")
# PCA on the correlation matrix: prcomp defaults to scale. = FALSE,
# so standardisation must be requested explicitly here.
pc <- prcomp(d, center = TRUE, scale. = TRUE)
eig <- pc$sdev^2
cat("eigenvalues:", sprintf("%.4f", eig), "\n")
cat("variance shares:", sprintf("%.4f", eig / sum(eig)), "\n")
load1 <- pc$rotation[, 1]
if (load1[1] < 0) load1 <- -load1  # sign convention: rent positive
cat("PC1 loadings:", sprintf("%.4f", load1), "\n")
cat("PC1 share:", sprintf("%.4f", eig[1] / sum(eig)), "\n")
