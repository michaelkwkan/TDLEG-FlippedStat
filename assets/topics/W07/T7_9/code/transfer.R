# Method transfer (cycling): AI-generated, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/cycling_transfer_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
print(tapply(d$minutes, d$route,
             function(x) c(n = length(x), mean = mean(x),
                           sd = sd(x))))
a <- d$minutes[d$route == "riverside"]
b <- d$minutes[d$route == "road"]
fit <- t.test(a, b, var.equal = FALSE)  # Welch, R default
cat("Welch riverside - road: diff =",
    round(mean(a) - mean(b), 4),
    " t =", round(unname(fit$statistic), 4),
    " df =", round(unname(fit$parameter), 2),
    " p =", round(fit$p.value, 4),
    " 95% CI = (", round(fit$conf.int[1], 4), ",",
    round(fit$conf.int[2], 4), ")\n", sep = "")
