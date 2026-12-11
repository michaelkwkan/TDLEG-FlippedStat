cat(R.version.string, "\n")
d <- read.csv("data/reminder_trial_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)),
    " total n:", sum(d$missed + d$attended), "\n")
tab <- as.matrix(d[, c("missed", "attended")])
p <- tab[, 1] / rowSums(tab)               # risks 0.15, 0.25
rd <- p[1] - p[2]; rr <- p[1] / p[2]
se_rd <- sqrt(sum(p * (1 - p) / rowSums(tab)))   # unpooled
cat(sprintf("risks %.3f vs %.3f  RD %.3f  RR %.3f\n", p[1], p[2], rd, rr))
cat(sprintf("RD 95%% CI (unpooled Wald): %.3f to %.3f\n",
            rd - 1.96 * se_rd, rd + 1.96 * se_rd))
se_lrr <- sqrt(1/30 - 1/200 + 1/50 - 1/200)
cat(sprintf("RR 95%% CI (Wald, log scale): %.3f to %.3f\n",
            exp(log(rr) - 1.96 * se_lrr), exp(log(rr) + 1.96 * se_lrr)))
print(prop.test(tab, correct = FALSE))     # pooled z, Yates OFF
print(prop.test(tab, correct = TRUE))      # Yates ON (R default)
