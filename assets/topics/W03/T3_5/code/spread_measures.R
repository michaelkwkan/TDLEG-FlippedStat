# AI-generated code, checked by running.
# Topic 3.5 measures of spread.
# Run from topic folder: Rscript code/spread_measures.R
cat(R.version.string, "\n")
bus <- read.csv("data/bus_routes_synthetic.csv")
cat("bus rows in file:", nrow(bus), "\n")
cat("missing trip_min (-99):",
    sum(bus$trip_min == -99), "\n")
bus <- bus[bus$trip_min != -99, ]  # drop missing
cat("valid bus trips:", nrow(bus), "\n")
summarise_spread <- function(x, label) {
  q7 <- quantile(x, c(0.25, 0.75))  # default type 7
  q6 <- quantile(x, c(0.25, 0.75), type = 6)
  cat(sprintf("%s n=%d mean=%.2f median=%.2f\n",
              label, length(x), mean(x), median(x)))
  cat(sprintf("  range=%.2f IQR type7=%.2f\n",
              max(x) - min(x), q7[2] - q7[1]))
  cat(sprintf("  IQR type6=%.2f var(n-1)=%.2f\n",
              q6[2] - q6[1], var(x)))
  cat(sprintf("  sd(n-1)=%.2f sd(by n)=%.2f\n",
              sd(x),
              sd(x) * sqrt((length(x) - 1) / length(x))))
  cat(sprintf("  CV=%.1f%%\n", 100 * sd(x) / mean(x)))
}
eight <- read.csv("data/eight_values.csv")$value
scores <- read.csv("data/scores_synthetic.csv")
summarise_spread(eight, "eight values:")
g1 <- scores$score_marks[scores$group == "group1"]
g2 <- scores$score_marks[scores$group == "group2"]
summarise_spread(g1, "group 1:")
summarise_spread(g2, "group 2:")
for (r in c("A", "B")) {
  x <- bus$trip_min[bus$route == r]
  summarise_spread(x, paste0("route ", r, ":"))
  cat(sprintf("  mean+2sd buffer=%.1f\n",
              mean(x) + 2 * sd(x)))
  cat(sprintf("  mean-median=%.2f (skew check)\n",
              mean(x) - median(x)))
}
# Figure data: every plotted value is written to CSV
# by this same script, so figures cannot drift.
w <- function(d, f) write.table(
  d, paste0("data/", f), sep = ",", quote = FALSE,
  row.names = FALSE)
w(data.frame(score = g1, y = 2), "fig_scores_g1.csv")
w(data.frame(score = g2, y = 1), "fig_scores_g2.csv")
w(data.frame(x = c(65, 65), y = c(0.4, 2.6)),
  "fig_scores_mean.csv")
ri <- data.frame(
  y = c(2, 1), median = c(65, 65),
  range_minus = c(65 - min(g1), 65 - min(g2)),
  range_plus = c(max(g1) - 65, max(g2) - 65),
  iqr_minus = c(65 - quantile(g1, .25, type = 6),
                65 - quantile(g2, .25, type = 6)),
  iqr_plus = c(quantile(g1, .75, type = 6) - 65,
               quantile(g2, .75, type = 6) - 65))
w(ri, "fig_range_iqr.csv")
dev <- sort(unique(eight - mean(eight)))
w(data.frame(value = mean(eight) + dev,
             deviation = dev,
             du = -dev,
             y = c(2.9, 2.15, 1.4, .7, 1.4, 2.15, 2.9)),
  "fig_deviations.csv")
w(data.frame(value = eight, y = 0),
  "fig_eight_points.csv")
nn <- c(2, 4, 8, 20, 100)
w(data.frame(n = nn,
             extra_pct = (sqrt(nn / (nn - 1)) - 1) * 100),
  "fig_n1_correction.csv")
bx <- seq(-3.5, 3.5, by = 0.05)
w(data.frame(x = bx, density = dnorm(bx)),
  "fig_bell.csv")
comm <- read.csv("data/commute_summary_synthetic.csv")
a <- bus$trip_min[bus$route == "A"]
b <- bus$trip_min[bus$route == "B"]
cv <- c(100 * sd(b) / mean(b), 100 * sd(a) / mean(a),
        100 * comm$sd_min / comm$mean_min,
        100 * sd(eight) / mean(eight))
w(data.frame(pos = 1:4, cv = cv), "fig_cv.csv")
w(data.frame(trip = a, y = 2), "fig_bus_a.csv")
w(data.frame(trip = b, y = 1), "fig_bus_b.csv")
w(data.frame(y = c(2, 1),
             mean = c(mean(a), mean(b)),
             s = c(sd(a), sd(b))),
  "fig_bus_intervals.csv")
w(data.frame(x = c(mean(eight), mean(eight)),
             y = c(-0.5, 3.6)),
  "fig_deviation_mean.csv")
dv <- read.csv("data/fig_deviations.csv")
w(dv[dv$deviation < 0, ], "fig_deviations_neg.csv")
w(dv[dv$deviation > 0, ], "fig_deviations_pos.csv")
