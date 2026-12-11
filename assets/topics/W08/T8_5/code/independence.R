# AI-generated code, checked by running. Run from the T8_5 folder.
d <- read.csv("data/study_mode_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
tab <- as.matrix(d[, c("pass", "fail")]); rownames(tab) <- d$mode
cat("total n:", sum(tab), "\n"); print(tab)
fit <- chisq.test(tab)  # 3x2 table: no Yates correction is applied
print(fit)
cat("expected counts:\n"); print(round(fit$expected, 2))
cat("adjusted residuals (stdres):\n"); print(round(fit$stdres, 4))
cat("Cramer's V (from uncorrected X2):",
    sqrt(unname(fit$statistic) / sum(tab)), "\n")
# 2x2 transport table: Yates is the DEFAULT here; show both.
t2 <- matrix(c(68, 44, 32, 56), nrow = 2,
             dimnames = list(c("Rainy", "Dry"), c("MTR", "Bus")))
cat("transport, default (Yates):\n"); print(chisq.test(t2))
cat("transport, correct = FALSE:\n"); print(chisq.test(t2, correct = FALSE))
cat(R.version.string, "\n")
