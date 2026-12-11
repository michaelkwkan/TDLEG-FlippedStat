# Conditions check: AI-generated code, checked by running (base R).
cat("R version:", R.version.string, "\n")
d <- read.csv("data/conditions_gains_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
g <- d$gain_marks
cat("gains:", paste(g, collapse = ","), "\n")
cat("n/mean/sd/median:", length(g), round(mean(g), 4),
    round(sd(g), 4), median(g), "\n")
print(shapiro.test(g))  # Shapiro-Wilk normality check on differences
show <- function(name, x) { fit <- t.test(x)
  cat(name, "mean =", round(mean(x), 4), " t =",
      round(unname(fit$statistic), 4), " df =",
      round(unname(fit$parameter), 2), " p =",
      round(fit$p.value, 4), "\n", sep = "") }
show("Paired t, all 12 gains: ", g)
show("Sensitivity, without -15 (audit, not deletion): ", g[g != -15])
cat("median either way:", median(g), median(g[g != -15]), "\n")
