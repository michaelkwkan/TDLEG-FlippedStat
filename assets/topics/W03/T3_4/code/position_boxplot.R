# AI-generated code, checked by running.
# Topic 3.4 position and the boxplot.
# Run: Rscript code/position_boxplot.R
cat(R.version.string, "\n")
j <- read.csv("data/journeys_synthetic.csv")
cat("journeys rows:", nrow(j),
    "missing:", sum(is.na(j$time_min)), "\n")
for (m in c("MTR", "bus")) {
  x <- j$time_min[j$mode == m]
  cat(m, "valid n:", length(x), "\n")
  cat(m, "type 7 (default) percentiles:\n")
  print(quantile(x, c(.25, .5, .75, .9)))
  cat(m, "type 6 (exclusive):\n")
  print(quantile(x, c(.25, .75), type = 6))
  q <- quantile(x, c(.25, .75))
  iqr <- unname(q[2] - q[1])
  cat(m, "IQR:", iqr, "fences:",
      q[1] - 1.5 * iqr, q[2] + 1.5 * iqr, "\n")
  b <- boxplot.stats(x)  # Tukey hinges!
  cat(m, "boxplot.stats:", b$stats,
      "out:", b$out, "\n")
}
s <- read.csv("data/sleep_synthetic.csv")
sleep <- suppressWarnings(
  as.numeric(s$sleep_hours))  # ""/"unknown" -> NA
cat("sleep rows:", nrow(s), "missing:",
    sum(is.na(sleep)), "valid:",
    sum(!is.na(sleep)), "\n")
sleep <- sleep[!is.na(sleep)]
print(quantile(sleep, c(0, .25, .5, .75, .9, 1)))
q <- quantile(sleep, c(.25, .75))
iqr <- unname(q[2] - q[1])
cat("sleep IQR:", iqr, "fences:",
    q[1] - 1.5 * iqr, q[2] + 1.5 * iqr, "\n")
b <- boxplot.stats(sleep)
cat("sleep boxplot.stats:", b$stats,
    "out:", b$out, "\n")
x <- c(1, 2, 3, 3, 5, 6, 7, 9)  # small example
cat("small type 7 Q1/Q3:",
    quantile(x, c(.25, .75)), "\n")
cat("small type 6 Q1/Q3:",
    quantile(x, c(.25, .75), type = 6), "\n")
cat("small fivenum (hinges):", fivenum(x), "\n")
cat("percentile rank of 3:",
    (sum(x < 3) + .5 * sum(x == 3)) /
      length(x) * 100, "%\n")
