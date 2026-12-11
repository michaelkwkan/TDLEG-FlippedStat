# Stratified tables: Simpson check + Mantel-Haenszel (base R)
d <- read.csv("data/tutorials_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
print(table(d$programme, d$prior_band))
# Fix level order explicitly: A before B, pass (1) before fail (0)
d$programme <- factor(d$programme, levels = c("A", "B"))
d$passed_f <- factor(d$passed, levels = c(1, 0))
d$prior_band <- factor(d$prior_band, levels = c("high", "low"))
arr <- xtabs(~ programme + passed_f + prior_band, data = d)
rate <- function(prog, band) {
  x <- d$passed[d$programme == prog & d$prior_band == band]
  sprintf("%s/%d = %.0f%%", sum(x), length(x), 100 * mean(x))
}
cat("high: A", rate("A", "high"), " B", rate("B", "high"), "\n")
cat("low:  A", rate("A", "low"), " B", rate("B", "low"), "\n")
cat(sprintf("pooled: A %.0f%%  B %.0f%%\n",
            100 * mean(d$passed[d$programme == "A"]),
            100 * mean(d$passed[d$programme == "B"])))
or2 <- function(t) (t[1, 1] * t[2, 2]) / (t[1, 2] * t[2, 1])
cat(sprintf("ORs A vs B: crude %.3f  low %.2f  high %.2f\n",
            or2(apply(arr, c(1, 2), sum)), or2(arr[, , "low"]),
            or2(arr[, , "high"])))
# mantelhaen.test defaults to correct = TRUE (continuity correction)
mh_def <- mantelhaen.test(arr)
mh_raw <- mantelhaen.test(arr, correct = FALSE)
cat(sprintf("MH OR %.2f  95%% CI (%.2f, %.2f)  [RBG]\n",
            mh_def$estimate, mh_def$conf.int[1], mh_def$conf.int[2]))
cat(sprintf("CMH corrected:   X2 %.2f  p %.4f\n",
            mh_def$statistic, mh_def$p.value))
cat(sprintf("CMH uncorrected: X2 %.2f  p %.4f\n",
            mh_raw$statistic, mh_raw$p.value))
cat(R.version.string, "\n")
