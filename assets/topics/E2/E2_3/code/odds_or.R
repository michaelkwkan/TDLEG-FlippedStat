cat(R.version.string, "\n")
d <- read.csv("data/reminder_trial_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)),
    " total n:", sum(d$missed + d$attended), "\n")
tab <- as.matrix(d[, c("missed", "attended")])
odds <- tab[, 1] / tab[, 2]                # 0.176, 0.333
or_hat <- (30 * 150) / (170 * 50)          # sample OR 0.529
se_lor <- sqrt(sum(1 / tab))
cat(sprintf("odds %.3f vs %.3f  sample OR %.3f\n", odds[1], odds[2], or_hat))
cat(sprintf("OR 95%% CI (Wald, log scale): %.3f to %.3f\n",
            exp(log(or_hat) - 1.96 * se_lor),
            exp(log(or_hat) + 1.96 * se_lor)))
print(fisher.test(tab))   # exact conditional OR estimate + CI
