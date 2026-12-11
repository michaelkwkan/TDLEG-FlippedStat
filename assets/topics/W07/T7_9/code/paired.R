# Paired differences: AI-generated, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/paired_scores_synthetic.csv")
cat("rows (pairs):", nrow(d), " missing cells:",
    sum(is.na(d)), "\n")
d$diff <- d$after - d$before  # subtraction order fixed
cat("mean before =", round(mean(d$before), 4),
    " mean after =", round(mean(d$after), 4), "\n")
cat("mean diff =", round(mean(d$diff), 4),
    " sd diff =", round(sd(d$diff), 4),
    " SE =", round(sd(d$diff) / sqrt(nrow(d)), 4),
    " cor =", round(cor(d$before, d$after), 4), "\n")
fit <- t.test(d$after, d$before, paired = TRUE)
cat("Paired t: t =", round(unname(fit$statistic), 4),
    " df =", unname(fit$parameter),
    " p =", round(fit$p.value, 4),
    " 95% CI = (", round(fit$conf.int[1], 4), ",",
    round(fit$conf.int[2], 4), ")\n", sep = "")
# Wrong analysis for comparison: ignores the pairing.
wrong <- t.test(d$after, d$before)  # Welch, unpaired
cat("Unpaired Welch (WRONG here): t =",
    round(unname(wrong$statistic), 4),
    " df =", round(unname(wrong$parameter), 2),
    " p =", round(wrong$p.value, 4),
    " 95% CI = (", round(wrong$conf.int[1], 4), ",",
    round(wrong$conf.int[2], 4), ")\n", sep = "")
