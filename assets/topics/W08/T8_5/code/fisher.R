# AI-generated code, checked by running. Run from the T8_5 folder.
d <- read.csv("data/pilot_trial_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
tab <- as.matrix(d[, c("success", "failure")]); rownames(tab) <- d$group
cat("total n:", sum(tab), "\n"); print(tab)
fit <- fisher.test(tab)  # two-sided, exact conditional CI for the OR
print(fit)
cat("chi-square default (Yates):\n"); print(chisq.test(tab))
cat("chi-square correct = FALSE:\n"); print(chisq.test(tab, correct = FALSE))
cat(R.version.string, "\n")
