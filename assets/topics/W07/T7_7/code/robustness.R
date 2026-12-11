cat(R.version.string, "\n")
set.seed(7707); B <- 20000
cover <- function(gen, mu, n) {
  x <- matrix(gen(B * n), nrow = B)
  m <- rowMeans(x); s <- apply(x, 1, sd)
  mean(abs(m - mu) <= qt(0.975, n - 1) * s / sqrt(n))
}
for (n in c(10, 40)) {
  cat("n =", n, "normal", round(cover(function(k) rnorm(k), 0, n), 4),
      "exp", round(cover(function(k) rexp(k), 1, n), 4),
      "lognormal", round(cover(function(k) rlnorm(k), exp(0.5), n), 4), "\n")
}
cat("R RNG stream differs from Python; values differ by MC noise.\n")
