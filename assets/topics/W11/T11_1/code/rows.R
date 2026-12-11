# Which rows? AI-generated code, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/revision_seed111_synthetic.csv")
cat("rows in file:", nrow(d), " missing hours/prior/score:",
    sum(is.na(d$hours)), sum(is.na(d$prior)), sum(is.na(d$score)), "\n")
cat("missing both hours and prior:",
    sum(is.na(d$hours) & is.na(d$prior)), "\n")
# TRAP: lm default na.action = na.omit drops rows PER MODEL, silently.
crude_full <- lm(score ~ hours, data = d)
adj_full <- lm(score ~ hours + prior, data = d)
cat("default drops: crude n =", nobs(crude_full), "slope =",
    round(coef(crude_full)["hours"], 4), "| adjusted n =",
    nobs(adj_full), "slope =", round(coef(adj_full)["hours"], 4), "\n")
cc <- na.omit(d)  # fix the rows first, then compare like with like
cat("same complete rows: n =", nrow(cc), "crude slope =",
    round(coef(lm(score ~ hours, data = cc))["hours"], 4),
    "adjusted slope =",
    round(coef(lm(score ~ hours + prior, data = cc))["hours"], 4), "\n")
