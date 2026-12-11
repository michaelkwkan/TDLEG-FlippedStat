source_lines <- readLines("code/embedding_survey.R")
eval(parse(text = source_lines[1:17]))  # data + preserve()

# Follow-up 2 in R: standardise first (sample sd via scale)
Z <- scale(X)
fit_z <- prcomp(Z, center = TRUE, scale. = FALSE)
shares_z <- fit_z$sdev^2 / sum(fit_z$sdev^2)
cat("standardised PCA variance shares:",
    round(shares_z[1:2], 3), "\n")
cat("standardised PCA 5-NN preservation:",
    round(preserve(Z, fit_z$x[, 1:2]), 3), "\n")
cat("prcomp defaults: center = TRUE, scale. = FALSE",
    "(centres, does not scale)\n")
