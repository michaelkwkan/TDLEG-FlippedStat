# Follow-ups: AI-generated, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/capstone_synthetic.csv")
vars <- c("hours", "prior", "tutor", "score")
cc <- d[complete.cases(d[, vars]), ]
crude <- lm(score ~ hours, data = cc)
adj <- lm(score ~ hours + prior + tutor, data = cc)
cat("crude slope =", round(coef(crude)["hours"], 4),
    " adjusted slope =",
    sprintf("%.4f", coef(adj)["hours"]), "\n")
sw <- shapiro.test(residuals(adj))
cat("residual Shapiro-Wilk W =",
    round(unname(sw$statistic), 4),
    " p =", sprintf("%.4f", sw$p.value), "\n")
hat <- hatvalues(adj)
cat("max leverage =", round(max(hat), 4),
    " rows above 2p/n =", sum(hat > 2 * 4 / nrow(cc)), "\n")
