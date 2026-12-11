# Method transfer (answer): AI-generated code, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/transfer_commute_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
a <- d$minutes[d$mode == "minibus"]; b <- d$minutes[d$mode == "walk_bus"]
cat("minibus n/mean/sd:", length(a), mean(a), sd(a),
    " walk_bus:", length(b), mean(b), sd(b), "\n")
show <- function(name, fit) cat(name, "diff =", round(mean(a)-mean(b), 4),
  " t =", round(unname(fit$statistic), 4), " df =",
  round(unname(fit$parameter), 2), " p =", round(fit$p.value, 4),
  " 95% CI = (", round(fit$conf.int[1], 4), ",",
  round(fit$conf.int[2], 4), ")\n", sep = "")
show("Welch t (var.equal=FALSE, R default): ", t.test(a, b))
show("Pooled t (var.equal=TRUE): ", t.test(a, b, var.equal = TRUE))
