# Drink trial: two-sample comparison (base R)
d <- read.csv("data/drink_trial_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
drink <- d$improvement[d$group == "drink"]
placebo <- d$improvement[d$group == "placebo"]
summ <- function(x) c(n = length(x), mean = mean(x),
                      sd = sd(x), median = median(x))
print(round(rbind(drink = summ(drink),
                  placebo = summ(placebo)), 2))
# Welch two-sample t: R default var.equal = FALSE
welch <- t.test(drink, placebo)
cat(sprintf("Welch: diff %.2f, 95%% CI (%.2f, %.2f)\n",
            mean(drink) - mean(placebo),
            welch$conf.int[1], welch$conf.int[2]))
cat(sprintf("Welch t = %.2f, df = %.2f, p = %.4f\n",
            welch$statistic, welch$parameter, welch$p.value))
# Pooled-variance version, for the defaults comparison
pooled <- t.test(drink, placebo, var.equal = TRUE)
cat(sprintf("Pooled: 95%% CI (%.2f, %.2f), df = %.0f, p = %.4f\n",
            pooled$conf.int[1], pooled$conf.int[2],
            pooled$parameter, pooled$p.value))
cat(R.version.string, "\n")
