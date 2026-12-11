# AI-generated code, checked by running.
# Run from topics/W04/T4_1: Rscript code/boxplots.R
cat(R.version.string, "\n")
d <- read.csv("data/tutorial_groups_synthetic.csv")
cat("rows:", nrow(d), "missing score:",
    sum(is.na(d$score)), "\n")
for (g in c("A", "B", "C")) {
  x <- d$score[d$group == g]
  q <- quantile(x, c(.25, .5, .75))  # type 7
  iqr <- unname(q[3] - q[1])
  lo <- q[1] - 1.5 * iqr; hi <- q[3] + 1.5 * iqr
  inside <- x[x >= lo & x <= hi]
  cat(g, "n:", length(x), "Q1/med/Q3:",
      q, "IQR:", iqr, "\n")
  cat(g, "fences:", lo, hi, "whiskers:",
      min(inside), max(inside),
      "outliers:", x[x < lo | x > hi], "\n")
  cat(g, "boxplot.stats (hinges):",
      boxplot.stats(x)$stats,
      "out:", boxplot.stats(x)$out, "\n")
}
