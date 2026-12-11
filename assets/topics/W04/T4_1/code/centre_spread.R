# AI-generated code, checked by running.
# Run from topics/W04/T4_1: Rscript code/centre_spread.R
cat(R.version.string, "\n")
d <- read.csv("data/tutorial_groups_synthetic.csv")
cat("rows:", nrow(d), "missing score:",
    sum(is.na(d$score)), "\n")
for (g in c("A", "B", "C")) {
  x <- d$score[d$group == g]
  q <- quantile(x, c(.25, .5, .75))  # type 7
  cat(g, "n:", length(x),
      "mean:", round(mean(x), 2),
      "sd (n-1):", round(sd(x), 2), "\n")
  cat(g, "median:", q[2], "IQR:",
      unname(q[3] - q[1]), "range:",
      max(x) - min(x), "min-max:",
      min(x), max(x), "\n")
}
wins <- function(a, b) {
  x <- d$score[d$group == a]; y <- d$score[d$group == b]
  w <- sum(outer(x, y, ">")); t <- sum(outer(x, y, "=="))
  cat(a, "beats", b, ": wins", w, "ties", t,
      "P:", round((w + 0.5 * t) / (length(x)*length(y)), 3), "\n")
}
wins("B", "A"); wins("B", "C"); wins("A", "C")
