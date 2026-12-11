# AI-generated code, checked by running. Topic 8.3.2 power/sample size.
# Run from this topic folder: Rscript code/power_design.R
cat(R.version.string, "\n")  # base R only; no packages needed
# No randomness in this calculation, so no seed is needed.
d <- read.csv("data/design_power_synthetic.csv")  # synthetic data
cat("rows in file:", nrow(d), "\n")                  # n/missing first
cat("missing values (coded -999):", sum(d == -999), "\n")
m <- d[d$scenario == "main_one_sample", ]            # delta 3, sigma 9
cat("main scenario: delta =", m$delta_marks, " sigma =", m$sigma_marks,
    " alpha =", m$alpha, " target power =", m$target_power, "\n")
z <- qnorm(1 - m$alpha/2); zb <- qnorm(m$target_power)
n_norm <- ((z + zb) * m$sigma_marks / m$delta_marks)^2
cat(sprintf("normal-approx n = %.2f -> plan n = %d (total)\n",
            n_norm, ceiling(n_norm)))
pw <- function(n) pnorm(-z + m$delta_marks/(m$sigma_marks/sqrt(n))) +
                  pnorm(-z - m$delta_marks/(m$sigma_marks/sqrt(n)))
cat(sprintf("normal-approx power at n=36: %.4f  at n=71: %.4f\n", pw(36), pw(71)))
# Defaults compared: power.t.test defaults to type = "two.sample"!
t_one <- power.t.test(delta = 3, sd = 9, power = 0.8, type = "one.sample")
cat(sprintf("power.t.test one.sample (t-based): n = %.2f -> %d\n",
            t_one$n, ceiling(t_one$n)))
cat(sprintf("t-based power at n=71: %.4f\n",
            power.t.test(n = 71, delta = 3, sd = 9, type = "one.sample")$power))
cat(sprintf("default two.sample would give n = %.2f PER GROUP\n",
            power.t.test(delta = 3, sd = 9, power = 0.8)$n))
