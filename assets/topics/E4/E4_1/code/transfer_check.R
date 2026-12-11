# AI-generated code, checked by running (R 4.3.3, base R). Topic folder.
d <- read.csv("data/course_profiles_synthetic.csv")
cat("rows:", nrow(d), " missing (-999):",
    sum(d$mean_grade == -999), "\n")
ok <- d[d$mean_grade != -999, ]  # -999 is a code, not a grade
cat("analysed:", nrow(ok), "\n")
cat("means:", sprintf("%.4f", colMeans(ok)), "\n")
cat("sds (n-1):", sprintf("%.4f", apply(ok, 2, sd)), "\n")
cat("cor class_size-mean_grade:",
    sprintf("%.4f", cor(ok$class_size, ok$mean_grade)), "\n")
# Correlation-matrix PCA: scale. = TRUE must be asked for explicitly.
pc <- prcomp(ok, center = TRUE, scale. = TRUE)
eig <- pc$sdev^2
cat("eigenvalues:", sprintf("%.4f", eig), "\n")
cat("variance shares:", sprintf("%.4f", eig / sum(eig)), "\n")
load1 <- pc$rotation[, 1]
if (load1[2] < 0) load1 <- -load1  # sign: class_size positive
cat("PC1 loadings:", sprintf("%.4f", load1), "\n")
cat("PC1 share:", sprintf("%.4f", eig[1] / sum(eig)), "\n")
