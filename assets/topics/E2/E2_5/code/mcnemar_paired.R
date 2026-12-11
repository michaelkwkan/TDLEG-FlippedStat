# E2.5.2 matched pairs: workshop before/after (synthetic)
d <- read.csv("data/workshop_synthetic.csv")
cat("rows:", nrow(d), " missing:", sum(is.na(d)), "\n")
tab <- table(factor(d$before_pass, c(0,1)),
             factor(d$after_pass, c(0,1)))
print(tab)  # rows before, cols after: discordant 6 and 18
cat(sprintf("pass rate before=%.2f after=%.2f\n",
    mean(d$before_pass), mean(d$after_pass)))
b <- tab[1,2]; c <- tab[2,1]  # improved 18, worsened 6
cat(sprintf("discordant pairs: improved=%d worsened=%d\n", b, c))
plain <- mcnemar.test(tab, correct = FALSE)
yates <- mcnemar.test(tab)  # R default: continuity correction
cat(sprintf("McNemar asymptotic no Yates: X2=%.4f p=%.6f\n",
    plain$statistic, plain$p.value))
cat(sprintf("McNemar Yates (R default): X2=%.4f p=%.6f\n",
    yates$statistic, yates$p.value))
exact <- binom.test(b, b + c, p = 0.5)  # exact McNemar
cat(sprintf("McNemar exact binomial: p=%.6f\n", exact$p.value))
ci <- exact$conf.int  # Clopper-Pearson for b/(b+c), transform
cat(sprintf("matched OR=%.4f exact CI (%.4f, %.4f)\n",
    b/c, ci[1]/(1-ci[1]), ci[2]/(1-ci[2])))
se <- sqrt(1/b + 1/c)
cat(sprintf("matched OR Wald log CI (%.4f, %.4f)\n",
    (b/c)*exp(-1.96*se), (b/c)*exp(1.96*se)))
wrong <- chisq.test(matrix(c(61,39,73,27), 2, byrow = TRUE),
                    correct = FALSE)  # WRONG: ignores pairing
cat(sprintf("wrong unpaired Pearson: X2=%.4f p=%.6f\n",
    wrong$statistic, wrong$p.value))
cat(R.version.string, "\n")
