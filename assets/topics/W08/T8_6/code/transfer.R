# Transfer: canteen queue waits, unequal n and variances (base R)
d <- read.csv("data/canteen_queue_synthetic.csv")
d$outlet <- factor(d$outlet, levels = c("North", "Middle", "South"))
cat("rows:", nrow(d), " missing:", sum(is.na(d)), "\n")
print(tapply(d$wait_min, d$outlet, function(x) c(n = length(x),
      mean = mean(x), sd = sd(x))))
print(summary(aov(wait_min ~ outlet, data = d)))        # classic (pooled)
print(oneway.test(wait_min ~ outlet, data = d, var.equal = FALSE))  # Welch
med <- tapply(d$wait_min, d$outlet, median)
z <- abs(d$wait_min - med[d$outlet])
print(summary(aov(z ~ d$outlet)))                        # Brown-Forsythe Levene
print(pairwise.t.test(d$wait_min, d$outlet, pool.sd = FALSE,
                      p.adjust.method = "bonferroni"))   # Welch t + Bonferroni
cat(R.version.string, "\n")
