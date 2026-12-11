# Difference of proportions: AI-generated, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/completion_counts_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)),
    " total n:", sum(d$total), "\n")
print(d)
x <- d$completed; n <- d$total; p <- x / n
se_unpooled <- sqrt(sum(p * (1 - p) / n))  # for the interval
diff <- p[1] - p[2]
cat("p1 =", p[1], " p2 =", p[2], " diff =", diff, "\n")
cat("Unpooled Wald SE =", round(se_unpooled, 6),
    " 95% CI = (", round(diff - 1.96 * se_unpooled, 6),
    ",", round(diff + 1.96 * se_unpooled, 6), ")\n", sep = "")
p_pool <- sum(x) / sum(n)  # pooled only under H0: p1 = p2
se_pooled <- sqrt(p_pool * (1 - p_pool) * sum(1 / n))
cat("Pooled p =", round(p_pool, 6), " pooled SE =",
    round(se_pooled, 6), " z =", round(diff / se_pooled, 4),
    " p =", round(2 * pnorm(-abs(diff / se_pooled)), 4), "\n")
# R prop.test applies Yates' correction by default.
yates <- prop.test(x, n)                 # correct = TRUE
plain <- prop.test(x, n, correct = FALSE)
cat("prop.test Yates (default): X2 =",
    round(unname(yates$statistic), 4), " p =",
    round(yates$p.value, 4), " CI = (",
    round(yates$conf.int[1], 6), ",",
    round(yates$conf.int[2], 6), ")\n", sep = "")
cat("prop.test no Yates:        X2 =",
    round(unname(plain$statistic), 4), " p =",
    round(plain$p.value, 4), " CI = (",
    round(plain$conf.int[1], 6), ",",
    round(plain$conf.int[2], 6), ")\n", sep = "")
