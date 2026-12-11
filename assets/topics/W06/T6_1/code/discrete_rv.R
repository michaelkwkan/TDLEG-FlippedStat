# AI-generated code, checked by running. Topic 6.1.
# Run from this topic folder: Rscript code/discrete_rv.R
cat(R.version.string, "\n")
d <- read.csv("data/discrete_distributions_synthetic.csv")
cat("rows:", nrow(d), " missing codes:",
    sum(d$value == -99 | d$probability == -99), "\n")
for (nm in unique(d$distribution)) {
  s <- d[d$distribution == nm, ]; x <- s$value; p <- s$probability
  stopifnot(all(p >= 0), abs(sum(p) - 1) < 1e-9)  # valid pmf check
  mu <- sum(x * p); v <- sum(x^2 * p) - mu^2      # E(X), Var(X)
  cat(nm, "sum_p=", sum(p), "E=", mu, "Var=", v, "SD=", sqrt(v), "\n")
}
r <- d[d$distribution == "requests_per_hour", ]
cat("P(requests >= 3) =", sum(r$probability[r$value >= 3]), "\n")
cat("P(1 < requests <= 3) =",
    sum(r$probability[r$value > 1 & r$value <= 3]), "\n")
j <- d[d$distribution == "journey_extra_minutes", ]
cat("P(extra minutes >= 5) =", sum(j$probability[j$value >= 5]), "\n")
mu <- sum(r$value * r$probability)
v <- sum(r$value^2 * r$probability) - mu^2
cat("profit 50+20X: E =", 50 + 20 * mu, "Var =", 400 * v,
    "SD =", 20 * sqrt(v), "\n")
# No randomness, so no seed is needed.
