# AI-generated code, checked by running. Topic 4.5 chart audit.
# Run from this topic folder: Rscript code/chart_audit.R
cat(R.version.string, "\n")
p <- read.csv("data/pass_rates_synthetic.csv")
cat("pass rows:", nrow(p),
    " missing:", sum(is.na(p$pass_rate_pct)), "\n")
cat("rates (%):", paste(p$pass_rate_pct, collapse = ", "), "\n")
cat("difference (percentage points):",
    p$pass_rate_pct[2] - p$pass_rate_pct[1], "\n")
cat("true ratio:",
    round(p$pass_rate_pct[2] / p$pass_rate_pct[1], 3), "\n")
cat("visible ratio, axis from 81:", (85 - 81) / (82 - 81), "\n")
g <- read.csv("data/group_scores_synthetic.csv")
cat("group rows:", nrow(g),
    " missing scores:", sum(is.na(g$score)), "\n")
for (grp in c("A", "B", "C")) {
  x <- g$score[g$group == grp]
  cat(grp, "n:", length(x), " mean:", round(mean(x), 1),
      " sd (n-1):", round(sd(x), 1),
      " median:", median(x),
      " range:", min(x), "-", max(x), "\n")
}
d <- read.csv("data/dual_series_synthetic.csv")
cat("dual rows:", nrow(d), " missing:", sum(is.na(d)), "\n")
cat("A growth (%):", 100 * (d$series_a[5] / d$series_a[1] - 1),
    " B growth (%):",
    100 * (d$series_b[5] / d$series_b[1] - 1), "\n")
beta <- (146 - 100) / (54 - 50); alpha <- 100 - 50 * beta
cat("rescale B onto A endpoints: alpha:", alpha,
    " beta:", beta, "\n")
cat("rescaled B:",
    paste(alpha + beta * d$series_b, collapse = ", "), "\n")
cat("index A (period 1 = 100):",
    paste(100 * d$series_a / d$series_a[1],
          collapse = ", "), "\n")
cat("index B (period 1 = 100):",
    paste(round(100 * d$series_b / d$series_b[1], 1),
          collapse = ", "), "\n")
pal <- read.csv("data/palette_synthetic.csv",
                stringsAsFactors = FALSE)
lum <- function(hex) {  # relative luminance (sRGB) check
  v <- strtoi(substring(hex, c(1, 3, 5), c(2, 4, 6)),
              16L) / 255
  v <- ifelse(v <= 0.03928, v / 12.92,
              ((v + 0.055) / 1.055)^2.4)
  sum(v * c(0.2126, 0.7152, 0.0722))
}
cat("luminance A (blue):", round(lum(pal$hex[1]), 3),
    " B (amber):", round(lum(pal$hex[2]), 3), "\n")
m <- read.csv("data/missed_tutorial_synthetic.csv")
cat("missed-tutorial rows:", nrow(m),
    " total n:", sum(m$count), "\n")
cat("shares (%):",
    paste(100 * m$count / sum(m$count),
          collapse = ", "), "\n")
f <- read.csv("data/faculty_failures_synthetic.csv")
cat("faculty rows:", nrow(f), " missing:", sum(is.na(f)), "\n")
f$rate_pct <- 100 * f$failed / f$n
f$one_person_points <- 100 / f$n
phat <- f$failed / f$n
f$wald_plugin_se_points <-
  100 * sqrt(phat * (1 - phat) / f$n)
print(round(f[, c("rate_pct", "one_person_points",
                  "wald_plugin_se_points")], 1),
      row.names = FALSE)
cat("illustrative small-group flag",
    " (n < 5, course rule only):",
    paste(f$faculty[f$n < 5], collapse = ", "), "\n")
