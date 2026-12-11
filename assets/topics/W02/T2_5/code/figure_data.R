# Figure data for Topic 2.5 (mirror of code/figure_data.py): every
# statistical figure is drawn by \addplot table from a CSV written here.
# Run from topic folder: Rscript code/figure_data.R
w <- function(name, df) { write.csv(df, file.path("data", name),
  row.names = FALSE, na = "nan"); cat("wrote", name, nrow(df), "rows\n") }
# Gallup bar at 50000 = order of magnitude only (sources conflict: about
# 50k secondary vs about 200k reached per Stephan 1938); Digest about 10m mailed
w("fig_polls.csv", data.frame(cat = 1:2, gallup = c(50000, NA),
  digest = c(NA, 10000000)))
t <- seq(0, 40, 4)
w("fig_sensor.csv", data.frame(true = c(t, NA, NA, NA), perfect = c(t, NA, NA, NA),
  sensor = c(1.2 * t + 5, NA, NA, NA), mark_true = c(rep(NA, length(t)), 10, 20, 30),
  mark_sensor = c(rep(NA, length(t)), 17, 29, 41)))
n <- 10^(2 + 4 * (0:80) / 80)
w("fig_mse_curve.csv", data.frame(n = c(n, NA, NA),
  biased = c(sqrt(0.25 / n + 0.0009), NA, NA), unbiased = c(sqrt(0.25 / n), NA, NA),
  floor = c(rep(0.03, length(n)), NA, NA), mark_n = c(rep(NA, length(n)), 100, 1000000),
  mark_rmse = c(rep(NA, length(n)), sqrt(0.25 / 100 + 0.0009), sqrt(0.25 / 1e6 + 0.0009))))
q <- (0:20) / 20
w("fig_sensitivity.csv", data.frame(q = c(q, NA, NA),
  overall = c((180 + 700 * q) / 1000, NA, NA), reported = c(rep(0.6, 21), NA, NA),
  mark_q = c(rep(NA, 21), 0.4, 0.6), mark_overall = c(rep(NA, 21), 0.46, 0.6)))
w("fig_bounds.csv", data.frame(seg_x = c(0.18, 0.88), seg_y = c(1, 1),
  blue_x = c(0.46, NA), blue_y = c(1, NA), red_x = c(NA, 0.6), red_y = c(NA, 1)))
w("fig_dropout.csv", data.frame(x = c(0.82, 1.18, 1.82, 2.18),
  completer = c(8, NA, 5, NA), allrand = c(NA, (160*8+40*2)/200, NA, (180*5+20*2)/200)))
w("fig_ai_accuracy.csv", data.frame(x = 1:2, reported = c(0.9*95+0.1*70, NA),
  deployed = c(NA, 0.5*95+0.5*70)))
w("fig_wording.csv", data.frame(x = 1:2, a = c(72, NA), b = c(NA, 41),
  count = c(288, 164), n = c(400, 400)))
se <- sqrt(0.72 * 0.28 / 400 + 0.41 * 0.59 / 400)
w("fig_gap.csv", data.frame(est = c(0.31, NA), y = c(1, NA), err = c(1.96 * se, NA),
  zero_x = c(0, 0), zero_y = c(0.55, 1.45)))
d <- read.csv("data/survey_frame_synthetic.csv"); r <- d[d$responded == 1, ]
stopifnot(nrow(d) == 1000, nrow(r) == 420)
ra <- r[r$wording == "A", ]  # wording A only: support is wording-specific
ph <- mean(ra$support[ra$residence == "hall"]); pc <- mean(ra$support[ra$residence == "commuter"])
w("fig_dataset.csv", data.frame(x = c(0.82, 1.18, 1.82, 2.18),
  frame_or_resp = c(100*mean(d$residence == "hall"), NA, 100*mean(ra$support), NA),
  resp_or_weighted = c(NA, 100*mean(r$residence == "hall"), NA, 100*(0.4*ph + 0.6*pc)),
  count = c(400, 240, 150, NA), n = c(1000, 420, 210, NA)))
w("fig_two_biases.csv", data.frame(x = c(0.82, 1.18, 1.82, 2.18),
  first = c(100*mean(d$responded[d$residence == "hall"]), NA,
            100*mean(r$support[r$wording == "A"]), NA),
  second = c(NA, 100*mean(d$responded[d$residence == "commuter"]), NA,
             100*mean(r$support[r$wording == "B"])),
  count = c(240, 180, 150, 108), n = c(400, 600, 210, 210)))
w("fig_exercise_mse.csv", data.frame(y = 1:2, var = c(0.16/10000, 0.16/400),
  bias2 = c(0.0016, 0.0016)))
cat("all figure-data checks passed\n")
