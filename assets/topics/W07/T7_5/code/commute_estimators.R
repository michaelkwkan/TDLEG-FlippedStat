# AI-generated code, checked by running. Run from T7_5 folder.
d <- read.csv("data/commute_synthetic.csv")
cat("rows:", nrow(d), "missing cells:", sum(is.na(d)), "\n")
x <- d$commute_min; n <- length(x)
cat("n:", n, "variable: commute_min (minutes)\n")
cat("mean:", mean(x), " median:", median(x), "\n")
cat("shrinkage 0.8*mean+8:", 0.8 * mean(x) + 8, "\n")
# R var()/sd() divide by n-1; divisor-n version made explicit
cat("s2 divisor n-1:", var(x), " s:", sd(x), "\n")
cat("s2 divisor n:", var(x) * (n - 1) / n, "\n")
for (mu in c(42, 55)) {
  bias <- 0.8 * mu + 8 - mu; v <- 0.8^2 * 12^2 / 25
  cat("mu", mu, "shrink bias", bias, "var", v,
      "MSE", v + bias^2, " mean MSE", 12^2 / 25, "\n")
}
cat(R.version.string, "\n")
